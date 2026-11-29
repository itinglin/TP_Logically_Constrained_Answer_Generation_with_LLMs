"""Tests for the --model option of run_batch.py (no LLM call, no API key needed).

Run from the repository root:
    python -m pytest tests/test_run_batch_model.py -q
"""

import json
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
for path in (ROOT, ROOT / "loop_pipeline"):
    if str(path) not in sys.path:
        sys.path.insert(0, str(path))

from loop_pipeline import run_batch  # noqa: E402

CONFIG = ROOT / "tests" / "configs" / "batch_test.toml"   # frozen: experiment configs change


def test_without_model_the_config_models_are_used():
    cfg, _ = run_batch.load_selection(CONFIG)
    assert len(run_batch.model_list(cfg["llm"])) > 1


def test_model_replaces_the_config_models():
    cfg, instances = run_batch.load_selection(CONFIG, models=["qwen3.8-27b"])
    assert run_batch.model_list(cfg["llm"]) == ["qwen3.8-27b"]
    # everything else of the config is unchanged
    full, full_instances = run_batch.load_selection(CONFIG)
    assert [i["case_id"] for i in instances] == [i["case_id"] for i in full_instances]
    assert cfg["run"] == full["run"]
    assert cfg["llm"]["temperature"] == full["llm"]["temperature"]


def test_several_models_keep_order_and_drop_duplicates():
    cfg, _ = run_batch.load_selection(CONFIG, models=["b-model", "a-model", "b-model"])
    assert run_batch.model_list(cfg["llm"]) == ["b-model", "a-model"]


def test_empty_model_name_is_rejected():
    with pytest.raises(ValueError):
        run_batch.load_selection(CONFIG, models=[" "])


def test_experiment_records_the_model_override(tmp_path, monkeypatch):
    """run_experiment passes the models to main() and writes them to experiment.json."""
    monkeypatch.setenv("MAKI_API_KEY", "dummy")
    monkeypatch.setattr(run_batch, "RESULTS_DIR", tmp_path)
    monkeypatch.setattr(run_batch, "write_summary", lambda d: "")
    seen = {}

    def fake_main(config_path, models=None, **kwargs):
        seen["models"] = models

    monkeypatch.setattr(run_batch, "main", fake_main)
    exp_dir = run_batch.run_experiment(CONFIG, tag="t", difficulty="Easy", models=["ministral-3-14b"])
    experiment = json.loads((exp_dir / "experiment.json").read_text(encoding="utf-8"))
    assert seen["models"] == ["ministral-3-14b"]
    assert experiment["models"] == ["ministral-3-14b"]
    assert experiment["models_from"] == "--model"
    assert experiment["prompt_version"] == run_batch.PROMPT_VERSION


def test_command_line_help_lists_model():
    out = subprocess.run([sys.executable, str(run_batch.BASE_DIR / "run_batch.py"), "--help"],
                         capture_output=True, text=True, check=True).stdout
    assert "--model NAME" in out
