"""Tests for the hard-only E4 follow-up (E4-H): new Hard instances, hard-only case draw, one detailed block,
and the Q1-Q3 analysis (e4_gain_sources.py). A fake LLM is used, so no API key and no network are needed:
    python -m pytest -q tests/test_e4_hard_holdout.py
"""
import json
import sys
import time
from pathlib import Path
from types import SimpleNamespace

import pytest

ROOT = Path(__file__).resolve().parents[1]
for path in (ROOT, ROOT / "loop_pipeline", ROOT / "Problem_instance_generator"):
    sys.path.insert(0, str(path))

from loop_pipeline import run_batch  # noqa: E402
from loop_pipeline.answer_generation import problem_from_text  # noqa: E402
from loop_pipeline.experiments import e4_analysis, e4_gain_sources as gs, e4_time_budget as e4  # noqa: E402
from loop_pipeline.instances import instance_to_problem_text, solution_to_turtle  # noqa: E402
import generate_hard_holdout as holdout  # noqa: E402

CONFIG = ROOT / "loop_pipeline" / "configs" / "e4_hard_holdout.toml"
CSV = ROOT / "Problem_instance_generator" / "generated_data" / holdout.OUTPUT_NAME
RULES = (ROOT / "loop_pipeline" / "pipeline_input" / "rules_hard.txt").read_text(encoding="utf-8")


def holdout_instances():
    return e4.all_instances(run_batch.load_batch_config(CONFIG))


def test_holdout_csv_is_balanced_hard_and_new():
    rows = holdout.load_csv(CSV)
    assert len(rows) == 30 and sum(r["solvable"] for r in rows) == 15
    assert all(r["difficulty"] == "Hard" and r["passes_precheck"] for r in rows)
    assert all(r["case_id"].startswith(holdout.CASE_PREFIX + "_") for r in rows)
    seeds, contents = holdout.known_instances(output=CSV)
    assert not ({r["seed"] for r in rows} & seeds)
    assert not ({holdout.content_key(r) for r in rows} & contents)


def test_generator_is_reproducible_and_skips_known_instances():
    known = holdout.known_instances(output=CSV)
    a = holdout.generate_holdout(4, seed=7, known=known)
    b = holdout.generate_holdout(4, seed=7, known=known)
    assert [i["seed"] for i in a] == [i["seed"] for i in b]
    blocked = ({i["seed"] for i in a}, known[1])
    assert not ({i["seed"] for i in holdout.generate_holdout(4, seed=7, known=blocked)} & blocked[0])


def test_config_uses_shacl_consistency_and_only_the_holdout_file():
    cfg = run_batch.load_batch_config(CONFIG)
    assert cfg["input"]["consistency"] == "shacl" and cfg["llm"]["max_tokens"] == 32768
    assert [p.name for p in cfg["input"]["instances_files"]] == [holdout.OUTPUT_NAME]


def test_hard_only_draw_takes_all_30_in_case_order():
    cases = e4.select_cases(holdout_instances(), set(e4.baseline_case_ids()), 15, e4.CASE_SEED, ["Hard"])
    assert cases == sorted(f"{holdout.CASE_PREFIX}_{i:03d}" for i in range(1, 31))


class FakeLLM:
    """Reference: always correct (8 s per problem). gemma4-12b: correct in round 1.
    qwen3.6-36b: solvable -> round 1 moves one book of the solution to another shelf (a local rule
    violation), round 2 (after detailed feedback) is the solution: a logical correction with a local edit;
    unsolvable -> UNSOLVABLE."""

    def __init__(self):
        self.by_text = {instance_to_problem_text(i): i for i in holdout_instances()}
        self.max_tokens = []   # max_tokens of every request
        self.chat = SimpleNamespace(completions=SimpleNamespace(create=self.create))
        self.models = SimpleNamespace(list=lambda: SimpleNamespace(
            data=[SimpleNamespace(id=m) for m in [e4.REFERENCE_MODEL, *e4.CHALLENGER_MODELS]]))

    @staticmethod
    def broken(problem, solution):
        """Move books onto the smallest shelf until it is over capacity (breaks Rule 4 at least)."""
        target = min(problem["shelves"], key=lambda s: problem["shelves"][s]["capacity"])
        wrong, moved = dict(solution), 0
        for book in sorted(solution):
            if sum(1 for s in wrong.values() if s == target) > problem["shelves"][target]["capacity"]:
                break
            if wrong[book] != target:
                wrong[book] = target
                moved += 1
        return wrong

    def create(self, model, messages, temperature, **kwargs):
        self.max_tokens.append(kwargs.get("max_tokens"))
        text = messages[1]["content"]
        instance = self.by_text[text]
        problem = problem_from_text(text, RULES)
        if model == e4.REFERENCE_MODEL:
            time.sleep(8.0)   # the reference's time is the challengers' budget: leave room for two rounds
        if not instance["solvable"]:
            content = "No assignment satisfies every rule.\nUNSOLVABLE"
        elif model == "qwen3.6-36b" and len(messages) == 2:
            content = solution_to_turtle(problem, self.broken(problem, instance["solution"]))
        else:
            content = solution_to_turtle(problem, instance["solution"])
        usage = SimpleNamespace(prompt_tokens=100, completion_tokens=50, total_tokens=150)
        return SimpleNamespace(choices=[SimpleNamespace(message=SimpleNamespace(content=content),
                                                        finish_reason="stop")], usage=usage)


CASES = ["hardh_001", "hardh_002", "hardh_005", "hardh_006"]   # 1 unsolvable, 3 solvable


@pytest.fixture(scope="module")
def run(tmp_path_factory):
    results, analysis = tmp_path_factory.mktemp("results"), tmp_path_factory.mktemp("analysis")
    fake = FakeLLM()
    folders = e4.main(["--config", str(CONFIG), "--modes", "detailed", "--blocks", "1", "--difficulties", "Hard",
                       "--cases", *CASES, "--models", "gemma4-12b", "qwen3.6-36b", "--skip-model-check",
                       "--results-dir", str(results)], client_factory=lambda *a: fake)
    group = json.loads((folders[0] / "experiment.json").read_text(encoding="utf-8"))["e4"]["group_id"]
    e4_analysis.analyse(results, group, analysis, plots=False)   # the general E4 analysis copes with one mode
    out = gs.analyse(results, group, None, analysis, resamples=200)
    return {"folders": folders, "group": group, "out": out, "fake": fake}


def test_one_block_detailed_only_with_shacl(run):
    names = sorted(f.name.split("_e4_")[1] for f in run["folders"])
    assert names == ["b1_detailed", "b1_reference"]
    for folder in run["folders"]:
        e4_meta = json.loads((folder / "experiment.json").read_text(encoding="utf-8"))["e4"]
        assert e4_meta["consistency"] == "shacl" and e4_meta["difficulties"] == ["Hard"]
        assert e4_meta["max_tokens"] == 32768


def test_max_tokens_is_sent_with_every_request_and_logged(run):
    assert run["fake"].max_tokens and set(run["fake"].max_tokens) == {32768}
    rows = [json.loads(line) for f in run["folders"]
            for line in (f / "stats.jsonl").read_text(encoding="utf-8").splitlines()]
    assert rows and all(r["max_tokens"] == 32768 for r in rows)


def test_invalid_max_tokens_is_refused(tmp_path):
    bad = tmp_path / "bad.toml"
    text = CONFIG.read_text(encoding="utf-8").replace("max_tokens  = 32768", "max_tokens  = 0")
    bad.write_text(text, encoding="utf-8")   # paths in a config are relative to loop_pipeline/, not to the file
    with pytest.raises(ValueError, match="max_tokens"):
        run_batch.load_batch_config(bad)


def test_gain_sources_add_up_to_the_btsr_gain(run):
    import csv
    rows = list(csv.DictReader(open(run["out"] / "q3_gain_sources.csv", encoding="utf-8")))
    qwen = next(r for r in rows if r["model"] == "qwen3.6-36b")
    assert int(qwen["logical_correction"]) == 3 and int(qwen["syntax_recovery"]) == 0
    # the fake breaks Rule 4 (shelf capacity), a placement rule -> all three are assignment corrections
    assert int(qwen["assignment_correction"]) == 3 and int(qwen["completeness_correction"]) == 0
    parts = sum(float(qwen[f"{k}_btsr"]) for k in gs.GAIN_TYPES) + float(qwen["lost_btsr"])
    assert parts == pytest.approx(float(qwen["btsr_gain"]))


def test_edit_locality_finds_the_targeted_edit(run):
    import csv
    rows = list(csv.DictReader(open(run["out"] / "q3_edit_transitions.csv", encoding="utf-8")))
    assert len(rows) == 3 and all(r["model"] == "qwen3.6-36b" and r["next_round_valid"] == "True" for r in rows)
    # every book that the fake moves back stands on the over-full shelf named by Rule 4 -> all flagged
    assert all(int(r["changed"]) > 0 and r["changed_flagged"] == r["changed"] for r in rows)
    assert all(r["violation_class"] == "assignment" for r in rows)
    report = (run["out"] / "report.md").read_text(encoding="utf-8")
    assert [line[:5] for line in report.splitlines() if line.startswith("## Q")] == ["## Q2", "## Q3"]   # no Q1 group


class InterruptingLLM(FakeLLM):
    """FakeLLM that stops the process (KeyboardInterrupt) at the n-th request, like a closed terminal."""

    def __init__(self, stop_at):
        super().__init__()
        self.stop_at, self.calls = stop_at, []

    def create(self, model, messages, temperature, **kwargs):
        self.calls.append((model, self.by_text[messages[1]["content"]]["case_id"], len(messages)))
        if len(self.calls) == self.stop_at:
            raise KeyboardInterrupt
        return super().create(model, messages, temperature, **kwargs)


def test_resume_continues_an_interrupted_block(tmp_path):
    from loop_pipeline.summarize import group_runs, load_rows
    common = ["--config", str(CONFIG), "--modes", "detailed", "--blocks", "1", "--difficulties", "Hard",
              "--cases", *CASES, "--models", "gemma4-12b", "qwen3.6-36b", "--skip-model-check",
              "--results-dir", str(tmp_path), "--group", "g_resume"]
    # request order per problem: reference, then the challengers; stop inside qwen3.6-36b's run on the 3rd problem
    first = InterruptingLLM(stop_at=12)
    with pytest.raises(KeyboardInterrupt):
        e4.main(common, client_factory=lambda *a: first)
    second = InterruptingLLM(stop_at=10_000)
    e4.main([*common, "--resume"], client_factory=lambda *a: second)

    folders = {json.loads((f.parent / "experiment.json").read_text(encoding="utf-8"))["e4"]["condition"]: f.parent
               for f in tmp_path.glob("*/experiment.json")}
    assert sorted(folders) == ["detailed", "reference"]   # no new folders
    for condition, folder in folders.items():
        experiment = json.loads((folder / "experiment.json").read_text(encoding="utf-8"))
        assert experiment["e4"]["status"] == "complete" and len(experiment["e4"]["resumed"]) == 1
        runs = group_runs(load_rows(folder / "stats.jsonl"))
        models = ["qwen3.5-122b-thinking"] if condition == "reference" else ["gemma4-12b", "qwen3.6-36b"]
        assert sorted(runs) == sorted((m, c) for m in models for c in CASES)
        assert all(rounds[-1].get("final") and [r["round"] for r in rounds] == list(range(1, len(rounds) + 1))
                   for rounds in runs.values())
    # finished reference runs are not repeated: the second session only calls the reference for unfinished problems
    finished_before = {c for m, c, _ in first.calls[:11] if m == e4.REFERENCE_MODEL}
    assert not {c for m, c, _ in second.calls if m == e4.REFERENCE_MODEL} & finished_before
