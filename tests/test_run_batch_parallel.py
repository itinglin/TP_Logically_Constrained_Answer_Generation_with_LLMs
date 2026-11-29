"""Tests for run_batch --parallel N (fake LLM client, no API key or network needed).

Run from the repository root:
    python -m pytest tests/test_run_batch_parallel.py -q
"""

import json
import subprocess
import sys
import threading
import time
from pathlib import Path
from types import SimpleNamespace

import pytest

ROOT = Path(__file__).resolve().parents[1]
for path in (ROOT, ROOT / "loop_pipeline"):
    if str(path) not in sys.path:
        sys.path.insert(0, str(path))

from loop_pipeline import run_batch  # noqa: E402
from loop_pipeline.instances import solution_to_turtle  # noqa: E402

CONFIG = ROOT / "tests" / "configs" / "batch_test.toml"   # frozen: experiment configs change
MODELS = ["fake-a", "fake-b", "fake-c"]


class SlowFakeLLM:
    """Answers the correct solution in a fenced block (UNSOLVABLE for unsolvable cases) after `delay` s.

    Records how many requests ran at the same time, and fails every call of the models in `fail`.
    """

    def __init__(self, solutions, delay=0.2, fail=()):
        self.solutions, self.delay, self.fail = solutions, delay, set(fail)
        self.lock, self.active, self.max_active, self.calls = threading.Lock(), 0, 0, []
        self.chat = SimpleNamespace(completions=SimpleNamespace(create=self.create))

    def create(self, model, messages, temperature, **kwargs):
        with self.lock:
            self.active += 1
            self.max_active = max(self.max_active, self.active)
            self.calls.append(model)
        try:
            time.sleep(self.delay)
            if model in self.fail:
                raise RuntimeError(f"fake failure of {model}")
            answer = self.solutions[messages[1]["content"]]
        finally:
            with self.lock:
                self.active -= 1
        usage = SimpleNamespace(prompt_tokens=10, completion_tokens=5, total_tokens=15)
        return SimpleNamespace(choices=[SimpleNamespace(message=SimpleNamespace(content=answer), finish_reason="stop")],
                               usage=usage)


def fake_client(monkeypatch, delay=0.2, fail=(), difficulty="Easy", limit=2):
    """A SlowFakeLLM that knows the right answer to every selected instance; replaces OpenAI in run_batch."""
    cfg, instances = run_batch.load_selection(CONFIG, limit=limit, difficulty=difficulty)
    solutions = {}
    for instance in instances:
        text, problem, _ = run_batch.prepare(instance, cfg)
        solutions[text] = (f"Reasoning ...\n```turtle\n{solution_to_turtle(problem, instance['solution'])}\n```"
                           if instance["solvable"] else "No assignment works.\nUNSOLVABLE")
    fake = SlowFakeLLM(solutions, delay, fail)
    monkeypatch.setenv("MAKI_API_KEY", "dummy")
    monkeypatch.setattr(run_batch, "OpenAI", lambda **kwargs: fake)
    return fake, len(instances)


def run(tmp_path, monkeypatch, parallel, models=MODELS, **fake_options):
    fake, n_instances = fake_client(monkeypatch, **fake_options)
    monkeypatch.setattr(run_batch, "RESULTS_DIR", tmp_path)
    monkeypatch.setattr(run_batch, "write_summary", lambda d: "")
    exp_dir = run_batch.run_experiment(CONFIG, tag=f"p{parallel}", difficulty="Easy", limit=2, models=models,
                                       parallel=parallel)
    rows = [json.loads(line) for line in (exp_dir / "stats.jsonl").read_text(encoding="utf-8").splitlines()]
    experiment = json.loads((exp_dir / "experiment.json").read_text(encoding="utf-8"))
    return fake, n_instances, rows, experiment


def outcomes(rows):
    return sorted((r["model"], r["case_id"], r["outcome"]) for r in rows if r["final"])


def test_parallel_runs_models_at_the_same_time_with_the_same_results(tmp_path, monkeypatch):
    fake, n, rows, experiment = run(tmp_path / "par", monkeypatch, parallel=3)
    assert fake.max_active == 3                      # all three models had a request open at once
    assert experiment["parallel"] == 3 and sorted(experiment["model_times"]) == sorted(MODELS)
    assert experiment["errors"] == {} and experiment["finished"]
    assert {r["model"] for r in rows} == set(MODELS) and len({(r["model"], r["case_id"]) for r in rows}) == 3 * n
    assert all(r["outcome"] in ("solved", "unsolvable_correct") for r in rows if r["final"])

    _, _, sequential_rows, sequential = run(tmp_path / "seq", monkeypatch, parallel=1)
    assert sequential["parallel"] == 1
    assert outcomes(rows) == outcomes(sequential_rows)


def test_parallel_is_faster_than_sequential(tmp_path, monkeypatch):
    """LLM waits overlap; checks run one at a time, so the fake delay must dominate as real LLM calls do."""
    _, _, _, parallel = run(tmp_path / "par", monkeypatch, parallel=3, delay=1.0)
    _, _, _, sequential = run(tmp_path / "seq", monkeypatch, parallel=1, delay=1.0)
    assert parallel["seconds"] < 0.6 * sequential["seconds"]


def test_more_workers_than_models_and_limited_workers(tmp_path, monkeypatch):
    fake, _, rows, _ = run(tmp_path / "many", monkeypatch, parallel=8)
    assert fake.max_active == len(MODELS) and {r["model"] for r in rows} == set(MODELS)
    fake, _, rows, _ = run(tmp_path / "two", monkeypatch, parallel=2)
    assert fake.max_active == 2 and {r["model"] for r in rows} == set(MODELS)


def test_stats_lines_stay_whole_under_parallel_writes(tmp_path, monkeypatch):
    _, n, rows, _ = run(tmp_path, monkeypatch, parallel=3, delay=0.01)
    assert all({"model", "case_id", "round", "final"} <= r.keys() for r in rows)   # every line parsed
    assert sum(r["final"] for r in rows) == 3 * n


def test_a_failing_model_stops_new_models_and_is_recorded(tmp_path, monkeypatch):
    models = ["fake-bad", "fake-a", "fake-b", "fake-c"]
    with pytest.raises(RuntimeError, match="fake failure of fake-bad"):
        run(tmp_path, monkeypatch, parallel=2, models=models, fail={"fake-bad"})
    exp_dir = next(tmp_path.iterdir())
    experiment = json.loads((exp_dir / "experiment.json").read_text(encoding="utf-8"))
    assert "fake failure of fake-bad" in experiment["errors"]["run"] and experiment["finished"]
    # the model that was already running finished; the two waiting models were never started
    assert set(experiment["model_times"]) == {"fake-bad", "fake-a"}


def test_console_lines_are_prefixed_per_model(tmp_path, monkeypatch, capsys):
    run(tmp_path, monkeypatch, parallel=3, delay=0.01)
    lines = [line for line in capsys.readouterr().out.splitlines() if "MODEL:" in line]
    assert sorted(lines) == sorted(f"[{m}] ==================================== MODEL: {m}" for m in MODELS)


def test_sequential_output_has_no_prefix(tmp_path, monkeypatch, capsys):
    run(tmp_path, monkeypatch, parallel=1, delay=0.01)
    out = capsys.readouterr().out
    assert "==================================== MODEL: fake-a" in out and "[fake-a]" not in out


def test_parallel_below_one_is_rejected(tmp_path, monkeypatch):
    with pytest.raises(ValueError):
        run_batch.main(CONFIG, difficulty="Easy", limit=1, experiment_dir=tmp_path, parallel=0)
    result = subprocess.run([sys.executable, str(run_batch.BASE_DIR / "run_batch.py"), "--parallel", "0"],
                            capture_output=True, text=True)
    assert result.returncode != 0 and "--parallel must be at least 1" in result.stderr
