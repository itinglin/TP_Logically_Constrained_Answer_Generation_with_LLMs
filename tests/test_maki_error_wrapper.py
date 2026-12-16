"""Offline tests for the MAKI / connection / timeout error-skip wrapper across all experiment runners."""

import json
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest

ROOT = Path(__file__).resolve().parents[1]
for p in (ROOT, ROOT / "loop_pipeline", ROOT / "Shape synthesis loop"):
    if str(p) not in sys.path:
        sys.path.insert(0, str(p))

from loop_pipeline import run_batch  # noqa: E402
from loop_pipeline.answer_loop import runner as al_runner  # noqa: E402
from loop_pipeline.answer_loop.checking import gold_bundle  # noqa: E402
from loop_pipeline.instances import solution_to_turtle  # noqa: E402
from loop_pipeline.maki_errors import format_maki_error, is_maki_error  # noqa: E402
import run_pipeline  # noqa: E402
import shape_loop  # noqa: E402


class _FakeInternalServerError(Exception):
    __module__ = "openai"


class _FakeReadTimeout(Exception):
    __module__ = "httpx"


def _maki_504():
    return _FakeInternalServerError(
        "Error code: 504 - {'error': {'message': 'Timed out waiting for capacity.', 'code': 'queue_timeout'}}"
    )


# ---------------------------------------------------------------- classifier

def test_is_maki_error_classifier():
    assert is_maki_error(_maki_504()) is True
    assert is_maki_error(TimeoutError("read timed out")) is True
    assert is_maki_error(ConnectionResetError("connection reset by peer")) is True
    assert is_maki_error(_FakeReadTimeout("timed out")) is True

    # Chained cause is also recognized
    wrapper = RuntimeError("request failed")
    wrapper.__cause__ = _maki_504()
    assert is_maki_error(wrapper) is True

    # Local bugs and SystemExit are NOT treated as MAKI errors
    assert is_maki_error(ValueError("bad value")) is False
    assert is_maki_error(KeyError("missing")) is False
    assert is_maki_error(RuntimeError("local logic error")) is False
    assert is_maki_error(SystemExit("Set MAKI_API_KEY")) is False
    assert "504" in format_maki_error(_maki_504())


# ---------------------------------------------------------------- Loop 1 (shape_loop.py)

def test_shape_loop_skips_model_on_maki_error_and_continues(tmp_path, monkeypatch):
    cfg = shape_loop.load_config(ROOT / "Shape synthesis loop" / "configs" / "shape_loop.toml")
    cfg["llm"]["model"] = ["model-504", "model-ok"]
    cfg["run"]["difficulties"] = ["Easy", "Medium"]
    cfg["run"]["repeats"] = 1
    cfg["output"]["results_dir"] = tmp_path

    calls = []

    def fake_run_shape_loop(run_cfg, client, model, difficulty, out_dir, log_file, run_info):
        calls.append((model, difficulty))
        if model == "model-504":
            raise _maki_504()
        return {"model": model, "difficulty": difficulty, "outcome": "verified",
                "rounds": 1, "verified": True, "published_dir": str(out_dir / "final")}

    monkeypatch.setattr(shape_loop, "run_shape_loop", fake_run_shape_loop)
    exp = shape_loop.run_experiment(cfg, tag="l1_maki", client=object())

    # model-504 fails on Easy and is skipped on Medium; model-ok runs both
    assert calls == [("model-504", "Easy"), ("model-ok", "Easy"), ("model-ok", "Medium")]
    assert len(exp["skipped_models"]) == 1
    assert exp["skipped_models"][0]["model"] == "model-504"
    assert "504" in exp["skipped_models"][0]["reason"]

    exp_dir = tmp_path / exp["experiment_id"]
    summary = (exp_dir / "summary.md").read_text(encoding="utf-8")
    assert "## Skipped models (MAKI / connection errors)" in summary
    assert "model-504" in summary


def test_shape_loop_still_raises_non_maki_errors(tmp_path, monkeypatch):
    cfg = shape_loop.load_config(ROOT / "Shape synthesis loop" / "configs" / "shape_loop.toml")
    cfg["llm"]["model"] = ["model-bug"]
    cfg["run"]["difficulties"] = ["Easy"]
    cfg["run"]["repeats"] = 1
    cfg["output"]["results_dir"] = tmp_path

    monkeypatch.setattr(shape_loop, "run_shape_loop", lambda *a, **k: (_ for _ in ()).throw(ValueError("local bug")))
    with pytest.raises(ValueError, match="local bug"):
        shape_loop.run_experiment(cfg, tag="l1_bug", client=object())


# ---------------------------------------------------------------- Loop 2 (answer_loop/runner.py)

def test_loop2_run_bundle_skips_remaining_cases_on_maki_error(tmp_path, monkeypatch):
    bundle = gold_bundle("Easy")
    cases = [
        SimpleNamespace(case_id="easy_001", variant="csv", label="easy_001_csv", text="p1"),
        SimpleNamespace(case_id="easy_002", variant="csv", label="easy_002_csv", text="p2"),
        SimpleNamespace(case_id="easy_003", variant="csv", label="easy_003_csv", text="p3"),
    ]
    seen = []

    def fake_run_case(case, *a, **k):
        seen.append(case.case_id)
        if case.case_id == "easy_002":
            raise _maki_504()
        return {"case_id": case.case_id, "outcome": "solved", "loop_outcome": "solved",
                "gold_pending": False, "rounds": 1}

    monkeypatch.setattr(al_runner, "run_case", fake_run_case)
    llm = {"model": "qwen3.6-36b-thinking", "file_label": "qwen3.6-36b-thinking",
           "base_url": "https://maki.uni-mannheim.de/v1", "temperature": 0.7, "max_tokens": None}

    err = al_runner.run_bundle(bundle, cases, "rules", llm, rounds=3, answer_file=None, output=tmp_path, check="gold")

    assert seen == ["easy_001", "easy_002"]   # easy_003 skipped
    assert err is not None and err["model"] == "qwen3.6-36b-thinking" and err["cases_completed"] == 1
    assert (tmp_path / "easy_001_csv" / "result.json").is_file()
    assert (tmp_path / "maki_error.json").is_file()
    saved = json.loads((tmp_path / "maki_error.json").read_text(encoding="utf-8"))
    assert saved["case_id"] == "easy_002" and "504" in saved["reason"]


# ---------------------------------------------------------------- Sprint 1 batch (run_batch.py)

def test_run_batch_skips_maki_failing_model_and_keeps_others(tmp_path, monkeypatch):
    config = run_batch.DEFAULT_CONFIG
    cfg, instances = run_batch.load_selection(config, limit=2, difficulty="Easy")
    solutions = {}
    for inst in instances:
        text, problem, _ = run_batch.prepare(inst, cfg)
        solutions[text] = (
            f"Reasoning\n```turtle\n{solution_to_turtle(problem, inst['solution'])}\n```"
            if inst["solvable"] else "No solution.\nUNSOLVABLE"
        )

    class MakiFlakyLLM:
        def __init__(self):
            self.calls = []
            self.chat = SimpleNamespace(completions=SimpleNamespace(create=self.create))

        def create(self, model, messages, temperature, **kwargs):
            self.calls.append(model)
            if model == "fake-504":
                raise _maki_504()
            answer = solutions[messages[1]["content"]]
            usage = SimpleNamespace(prompt_tokens=10, completion_tokens=5, total_tokens=15)
            return SimpleNamespace(
                choices=[SimpleNamespace(message=SimpleNamespace(content=answer), finish_reason="stop")],
                usage=usage,
            )

    fake = MakiFlakyLLM()
    monkeypatch.setenv("MAKI_API_KEY", "dummy")
    monkeypatch.setattr(run_batch, "OpenAI", lambda **kwargs: fake)
    monkeypatch.setattr(run_batch, "RESULTS_DIR", tmp_path)
    monkeypatch.setattr(run_batch, "write_summary", lambda d: "# Summary\n")

    exp_dir = run_batch.run_experiment(
        config, tag="maki_skip", difficulty="Easy", limit=2,
        models=["fake-504", "fake-ok"], parallel=2,
    )
    experiment = json.loads((exp_dir / "experiment.json").read_text(encoding="utf-8"))
    assert experiment["errors"] == {}
    assert len(experiment["skipped_models"]) == 1
    assert experiment["skipped_models"][0]["model"] == "fake-504"
    # fake-504 was called only once (remaining cases skipped); fake-ok completed all cases
    assert fake.calls.count("fake-504") == 1
    rows = [json.loads(line) for line in (exp_dir / "stats.jsonl").read_text(encoding="utf-8").splitlines()]
    assert sum(1 for r in rows if r["model"] == "fake-ok" and r["final"]) == len(instances)
    assert "## Skipped models (MAKI / connection errors)" in (exp_dir / "summary.md").read_text(encoding="utf-8")


# ---------------------------------------------------------------- End-to-end (run_pipeline.py)

def test_run_pipeline_stops_remaining_wordings_on_maki_error(tmp_path, monkeypatch):
    calls = []

    def fake_run(args, prepared, check, revisable):
        calls.append(args.variant)
        out = tmp_path / f"out_{args.variant}"
        out.mkdir()
        if args.variant == "pv1":
            (out / "maki_error.json").write_text(json.dumps({
                "model": "m", "case_id": "hard_001", "variant": "pv1", "reason": "504 queue_timeout",
            }), encoding="utf-8")
        return out

    monkeypatch.setenv("MAKI_API_KEY", "test")
    monkeypatch.setattr(al_runner, "run", fake_run)
    toml_file = tmp_path / "pipe.toml"
    toml_file.write_text(
        '[pipeline]\nrun = "loop2"\nlog_dir = "' + str(tmp_path / "logs") + '"\n'
        '[loop2]\nmodel = "m"\ncases = ["hard_001"]\ncheck = "python"\nvariants = ["pv1", "pv2a", "pv3b"]\n',
        encoding="utf-8",
    )
    cfg = run_pipeline.load(toml_file)
    record = run_pipeline.run_pipeline(cfg)

    assert calls == ["pv1"]   # pv2a and pv3b skipped after pv1 hit MAKI error
    assert len(record["skipped_models"]) == 1
    assert record["skipped_models"][0]["reason"] == "504 queue_timeout"
