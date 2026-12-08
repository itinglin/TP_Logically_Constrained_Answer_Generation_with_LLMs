"""Frozen comparison protocol, offline baseline reuse and inverse scoring."""

import json
import shutil
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from evaluation import model_comparison as compare


def test_plan_never_calls_api_and_retains_failures(tmp_path, monkeypatch):
    import openai

    def forbidden(*args, **kwargs):
        pytest.fail("Planning must not create an API client or call a model")

    monkeypatch.setattr(openai, "OpenAI", forbidden)
    monkeypatch.setattr(compare.mg, "_existing_call_llm", forbidden)
    monkeypatch.delenv("MAKI_API_KEY", raising=False)
    rows, plan, lock = compare.prepare(compare.load_config(), tmp_path)
    assert plan["new_completion_calls_executed"] == 0
    assert plan["planned_new_completion_calls"] == 42
    assert plan["proxy_prompt_tokens"] == 111768
    assert plan["proxy_completion_tokens"] == 20378
    assert plan["configured_completion_token_cap"] == 688128
    baseline = rows[0]
    assert baseline["observed_trials"] == 21
    assert baseline["structure_validity_rate"] == 18/21
    assert baseline["uri_validity_rate"] == 1
    assert baseline["micro_f1"] == pytest.approx(198/207)
    assert baseline["macro_f1"] == 18/21
    assert baseline["unmapped_correct"] == baseline["uncertain_correct"] == 0
    assert baseline["unmapped_expected"] == 6
    assert baseline["uncertain_expected"] == 3
    assert baseline["inverse_correct"] == baseline["inverse_expected"] == 6
    assert baseline["inverse_f1"] == 1
    assert baseline["total_llm_seconds"] == pytest.approx(88.28)
    assert all(r["observed_trials"] == 0 and r["micro_f1"] is None for r in rows[1:])
    assert "pending" in (tmp_path / "REPORT.md").read_text()
    assert lock["llm"]["temperature"] == 0


def test_configuration_change_disallows_baseline_reuse(tmp_path):
    cfg = compare.load_config()
    cfg["llm"]["temperature"] = 0.7
    with pytest.raises(ValueError, match="settings differ"):
        compare.prepare(cfg, tmp_path)
    assert not list(tmp_path.iterdir())


def test_prompt_change_disallows_reuse(tmp_path, monkeypatch):
    monkeypatch.setattr(compare.mg, "SYSTEM_PROMPT", compare.mg.SYSTEM_PROMPT + " changed")
    with pytest.raises(ValueError, match="prompt differs"):
        compare.prepare(compare.load_config(), tmp_path)


def test_changed_protocol_stops_before_api_access(tmp_path, monkeypatch):
    import openai

    cfg = compare.load_config()
    lock = compare.protocol_lock(cfg)
    lock["models"] = ["different-model", "another-model"]
    (tmp_path / "protocol_lock.json").write_text(json.dumps(lock))
    monkeypatch.setattr(openai, "OpenAI", lambda **kwargs: pytest.fail("Must stop before SDK access"))
    with pytest.raises(ValueError, match="protocol changed"):
        compare.execute(cfg, tmp_path / "live", tmp_path)


def test_cannot_write_into_original_qwen_run():
    cfg = compare.load_config()
    with pytest.raises(ValueError, match="original Qwen experiment"):
        compare.prepare(cfg, cfg["baseline_run"] / "must-not-be-created")
    assert not (cfg["baseline_run"] / "must-not-be-created").exists()


def test_wrong_inverse_direction_is_not_correct(tmp_path):
    cfg = compare.load_config()
    _, cases, rows = compare.audit_run(cfg["baseline_run"], cfg, cfg["llm"], baseline=True)
    clone = tmp_path / "responses"
    shutil.copytree(cfg["baseline_run"], clone)
    target = clone / "inverse_property/run_001/llm_response.txt"
    mapping = json.loads(target.read_text())
    inverse = next(p for p in mapping["property_mappings"] if p["direction"] == "inverse")
    inverse["direction"] = "same"
    target.write_text(json.dumps(mapping))
    row = compare.model_row("fake-model", planned=21, status="offline_test",
                            rows=rows, directory=clone, cases=cases)
    assert row["inverse_correct"] == row["inverse_generated"] == 5
    assert row["inverse_expected"] == 6
    assert row["inverse_recall"] == 5/6
    assert row["inverse_f1"] == pytest.approx(10/11)


def test_baseline_statistics_mismatch_is_rejected(tmp_path):
    cfg = compare.load_config()
    clone = tmp_path / "baseline"
    shutil.copytree(cfg["baseline_run"], clone)
    target = clone / "identity/run_001/stats.json"
    stats = json.loads(target.read_text())
    stats["total_tokens"] += 1
    target.write_text(json.dumps(stats))
    with pytest.raises(ValueError, match="statistics disagree"):
        compare.audit_run(clone, cfg, cfg["llm"], baseline=True)


def test_approved_execution_wiring_with_offline_fixtures_only(tmp_path, monkeypatch):
    """Simulate both candidate suites in temporary files, never publish fake scores."""
    import openai
    from types import SimpleNamespace

    cfg = compare.load_config()
    approved = tmp_path / "approved"
    compare.prepare(cfg, approved)
    calls = []

    class CatalogClient:
        def __init__(self, **kwargs):
            self.models = SimpleNamespace(list=lambda: SimpleNamespace(
                data=[SimpleNamespace(id=model) for model in cfg["models"]]))

        def __enter__(self):
            return self

        def __exit__(self, *args):
            return False

    def fake_suite(manifest, directory, *, repeats, llm):
        calls.append((llm["model"], repeats))
        shutil.copytree(cfg["baseline_run"], directory)
        metadata_path = directory / "run.json"
        metadata = json.loads(metadata_path.read_text())
        metadata["llm"] = llm
        metadata["offline_test_fixture"] = True
        metadata_path.write_text(json.dumps(metadata))
        for path in directory.glob("*/run_*/assessment.json"):
            assessment = json.loads(path.read_text())
            assessment["model"] = llm["model"]
            path.write_text(json.dumps(assessment))

    monkeypatch.setenv("MAKI_API_KEY", "fake-offline-key")
    monkeypatch.setattr(openai, "OpenAI", CatalogClient)
    monkeypatch.setattr(compare.rel, "run_suite", fake_suite)
    compare.execute(cfg, tmp_path / "simulated", approved)
    assert calls == [(model, 3) for model in cfg["models"]]
    plan = json.loads((tmp_path / "simulated/comparison_plan.json").read_text())
    assert plan["status"] == "completed"
    assert plan["new_completion_calls_executed"] == 42
    assert set(plan["candidate_wall_seconds"]) == set(cfg["models"])
