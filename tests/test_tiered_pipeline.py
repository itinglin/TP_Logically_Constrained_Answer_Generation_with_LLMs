"""Tests for the tiered rules, solver, generator, converter and batch runner.

Run from the repository root:   python -m pytest -q tests/test_tiered_pipeline.py
(No API key needed.)
"""
import itertools
import random
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
for path in (ROOT, ROOT / "loop_pipeline"):
    sys.path.insert(0, str(path))

from Problem_instance_generator import generate_instances as gen  # noqa: E402
from Problem_instance_generator.solver import check_assignment, passes_precheck, solve  # noqa: E402
import json  # noqa: E402
from types import SimpleNamespace  # noqa: E402

from loop_pipeline.answer_generation import (DEFAULT_CONFIG, build_system_prompt, final_stats, load_config,  # noqa: E402
                                             parse_problem, parse_topics, problem_from_text, round_stats,
                                             run_loop, violation_keys)
from loop_pipeline.instances import instance_to_problem_text, solution_to_turtle  # noqa: E402
from loop_pipeline.loop_checker import check  # noqa: E402
from loop_pipeline.summarize import group_runs, summarize, write_summary  # noqa: E402

INPUT = ROOT / "loop_pipeline" / "pipeline_input"
SHACL = ROOT / "loop_pipeline" / "shacl.ttl"
ONTOLOGY = INPUT / "Ontology.ttl"
RULES = {d: (INPUT / f"rules_{d.lower()}.txt").read_text(encoding="utf-8") for d in gen.DIFFICULTIES}


def instances(difficulty, n, seed=0):
    rng = random.Random(seed)
    return [gen.label(gen.generate_instance(difficulty, rng.randint(0, 10**6))) for _ in range(n)]


def problem_of(instance):
    text = instance_to_problem_text(instance)
    return text, problem_from_text(text, RULES[instance["difficulty"]])


# ---------------------------------------------------------------- rules files

def test_rule9_matches_generator_hierarchy():
    topics = parse_topics(RULES["Hard"])
    assert {c: p[0] for c, p in topics.items() if p} == gen.TOPIC_HIERARCHY
    assert {t for t, p in topics.items() if not p} == set(gen.PARENT_TOPICS)


@pytest.mark.parametrize("difficulty, rules", [
    ("Easy", {"1", "2", "3", "4", "8"}),
    ("Medium", {"1", "2", "3", "4", "5", "6", "7", "8"}),
    ("Hard", {"1", "2", "3", "4", "5", "6", "7", "8", "9"}),
])
def test_rules_per_difficulty(difficulty, rules):
    numbers = {line.split()[1].rstrip(".") for line in RULES[difficulty].splitlines() if line.startswith("### ")
               and line.split()[1].rstrip(".").isdigit()}
    assert numbers == rules


def test_removed_series_lines_are_gone():
    for text in RULES.values():
        assert "Only exception" not in text and "may contain books with different" not in text
        assert "configuration is invalid" not in text


# ---------------------------------------------------------------- solver

def random_small_problem(rng):
    topics = {"Biology": [], "Physics": [], "Chemistry": [], "Genetics": ["Biology"], "Optics": ["Physics"]}
    books = {}
    for i in range(rng.randint(2, 6)):
        b = {"topic": rng.choice(list(topics))}
        if rng.random() < .4: b["size"] = rng.choice(["Normal", "Large"])
        if rng.random() < .4: b["rare"] = rng.random() < .5
        if rng.random() < .35: b["series"] = rng.choice(["SA", "SB"])
        books[f"B{i + 1}"] = b
    shelves = {}
    for j in range(rng.randint(1, 4)):
        s = {"capacity": rng.randint(0, 4)}
        if rng.random() < .6: s["size"] = rng.choice(["Normal", "Oversized"])
        if rng.random() < .6: s["collection"] = rng.choice(["General", "Special"])
        shelves[f"S{j + 1}"] = s
    return {"books": books, "shelves": shelves, "topics": topics}


def test_solver_agrees_with_brute_force():
    rng = random.Random(7)
    for _ in range(1500):
        p = random_small_problem(rng)
        brute = any(not check_assignment(p, dict(zip(p["books"], combo)))
                    for combo in itertools.product(p["shelves"], repeat=len(p["books"])))
        solution = solve(p)
        assert brute == (solution is not None)
        if solution is not None:
            assert check_assignment(p, solution) == []


def test_precheck_is_a_necessary_condition():
    rng = random.Random(3)
    for _ in range(500):
        p = random_small_problem(rng)
        if solve(p) is not None:
            assert passes_precheck(p)


def test_series_follow_the_topic_rule():
    """No series exception any more: a series across top-level topics can never be placed."""
    p = {"books": {"B1": {"topic": "Genetics", "series": "S"}, "B2": {"topic": "Optics", "series": "S"}},
         "shelves": {"S1": {"capacity": 5}},
         "topics": {"Biology": [], "Physics": [], "Genetics": ["Biology"], "Optics": ["Physics"]}}
    assert solve(p) is None
    p["books"]["B2"]["topic"] = "Biology"   # same top-level topic -> fine
    assert solve(p) == {"B1": "S1", "B2": "S1"}


def test_series_shelf_only_holds_series_books():
    p = {"books": {"B1": {"topic": "Biology", "series": "S"}, "B2": {"topic": "Biology"}},
         "shelves": {"S1": {"capacity": 5}}, "topics": {"Biology": []}}
    assert solve(p) is None
    p["shelves"]["S2"] = {"capacity": 1}
    assert solve(p) == {"B1": "S1", "B2": "S2"}


# ---------------------------------------------------------------- SHACL agrees with the solver's rules

@pytest.mark.parametrize("difficulty", gen.DIFFICULTIES)
def test_solver_solutions_pass_the_checker(difficulty):
    for instance in instances(difficulty, 25):
        if instance["solvable"]:
            _, problem = problem_of(instance)
            result = check(solution_to_turtle(problem, instance["solution"]), problem, SHACL, ONTOLOGY)
            assert result["conforms"], (instance["case_id"] if "case_id" in instance else instance["seed"],
                                        result["violations"])


@pytest.mark.parametrize("difficulty", gen.DIFFICULTIES)
def test_checker_and_solver_rules_agree_on_random_assignments(difficulty):
    """For random (mostly wrong) assignments, SHACL + compare and check_assignment give the same verdict
    and name the same rules."""
    rng = random.Random(11)
    for instance in instances(difficulty, 10, seed=5):
        _, problem = problem_of(instance)
        for _ in range(6):
            assignment = {b: rng.choice(list(problem["shelves"])) for b in problem["books"]}
            expected = {rule for rule, _ in check_assignment(problem, assignment)}
            result = check(solution_to_turtle(problem, assignment), problem, SHACL, ONTOLOGY)
            assert {v["rule"] for v in result["violations"]} == expected


# ---------------------------------------------------------------- generator and converter

@pytest.mark.parametrize("difficulty", gen.DIFFICULTIES)
def test_dataset_is_balanced_and_labelled(difficulty, tmp_path):
    data = gen.generate_dataset(difficulty, 10, seed=1)
    assert sum(i["solvable"] for i in data) == 5
    assert all(i["passes_precheck"] for i in data)            # no trivially unsolvable instances
    path = gen.save_to_csv(data, "x.csv", tmp_path)
    rows = gen.load_csv(path)
    for row in rows:
        problem = gen.to_problem(row)
        assert (solve(problem) is not None) == row["solvable"]
        if row["solvable"]:
            assert check_assignment(problem, row["solution"]) == []


@pytest.mark.parametrize("difficulty", gen.DIFFICULTIES)
def test_problem_text_round_trip(difficulty):
    for instance in instances(difficulty, 20, seed=2):
        text, problem = problem_of(instance)
        expected = gen.to_problem(instance)
        assert problem["books"] == expected["books"] and problem["shelves"] == expected["shelves"]
        assert parse_problem(text) == {"books": expected["books"], "shelves": expected["shelves"]}


def test_easy_instances_have_only_topic_and_capacity():
    for instance in instances("Easy", 20):
        text = instance_to_problem_text(instance)
        assert "size" not in text and "rare" not in text and "series" not in text and "collection" not in text


def test_system_prompt_contains_tier_rules():
    prompt = build_system_prompt(RULES["Easy"], ONTOLOGY.read_text(encoding="utf-8"))
    assert "### 4. Shelf capacity" in prompt and "### 5." not in prompt and "UNSOLVABLE" in prompt


# ---------------------------------------------------------------- evaluation statistics

def fake_result(*violations, unsolvable=False):
    return {"conforms": not violations and not unsolvable, "unsolvable": unsolvable, "raw_report": "",
            "violations": [{"source": src, "rule": rule, "focus": focus, "message": "", "values": []}
                           for src, rule, focus in violations]}


def test_round_stats_fixed_new_and_syntax():
    previous = fake_result(("shacl", "Rule 4", "S1"), ("compare", "Given facts", None))
    current = fake_result(("shacl", "Rule 4", "S1"), ("shacl", "Rule 3", "B2"))
    stats = round_stats(current, violation_keys(previous))
    assert stats["syntax_valid"] == 1 and stats["n_violations"] == 2
    assert (stats["fixed"], stats["persisting"], stats["new"]) == (1, 1, 1)
    assert stats["fixed_violations"] == ["Given facts @ -"] and stats["new_violations"] == ["Rule 3 @ B2"]

    first = round_stats(fake_result(("parse", "Turtle syntax", None)), None)
    assert first["syntax_valid"] == 0 and first["fixed_violations"] is None
    assert round_stats(fake_result(unsolvable=True), None)["syntax_valid"] == 1
    assert all(v is None for v in round_stats(None, None).values())


@pytest.mark.parametrize("run_outcome, solvable, identified, unsolved", [
    ("solved", True, None, 0),
    ("failed", True, None, 1),
    ("unsolvable_wrong", True, None, 1),
    ("unsolvable_correct", False, 1, None),
    ("failed", False, 0, None),
])
def test_final_stats(run_outcome, solvable, identified, unsolved):
    assert final_stats(run_outcome, solvable, 2, True) == {
        "total_rounds": 2, "unsolvable_identified": identified, "unsolved": unsolved}
    assert all(v is None for v in final_stats(None, solvable, 1, False).values())


def test_run_loop_logs_evaluation_statistics(tmp_path):
    """Fake LLM: invalid Turtle, then the solver's solution -> two log lines with all statistics."""
    instance = next(i for i in instances("Easy", 20) if i["solvable"])
    text, problem = problem_of(instance)
    answers = iter(["this is not turtle :(", solution_to_turtle(problem, instance["solution"])])

    def create(**kwargs):
        message = SimpleNamespace(content=next(answers))
        usage = SimpleNamespace(prompt_tokens=100, completion_tokens=50, total_tokens=150)
        return SimpleNamespace(choices=[SimpleNamespace(message=message, finish_reason="stop")], usage=usage)

    client = SimpleNamespace(chat=SimpleNamespace(completions=SimpleNamespace(create=create)))
    cfg = load_config(DEFAULT_CONFIG)
    cfg["run"].update(answer_file=None, check=True, max_rounds=3)
    cfg["output"].update(dir=tmp_path, log_file=tmp_path / "stats.jsonl")
    summary = run_loop(cfg, text, problem, RULES["Easy"], ONTOLOGY.read_text(encoding="utf-8"),
                       {"expected_solvable": True}, client=client)

    assert summary["outcome"] == "solved" and summary["rounds"] == 2
    r1, r2 = [json.loads(line) for line in (tmp_path / "stats.jsonl").read_text(encoding="utf-8").splitlines()]
    assert (r1["syntax_valid"], r1["total_rounds"], r1["unsolved"]) == (0, None, None)
    assert (r2["syntax_valid"], r2["n_violations"], r2["new_violations"]) == (1, 0, [])
    assert r2["fixed_violations"] == ["Turtle syntax @ -"]
    assert (r2["total_rounds"], r2["unsolved"], r2["unsolvable_identified"]) == (2, 0, None)
    assert r2["total_tokens"] == 150 and r2["seconds"] is not None
    assert r1["llm_seconds"] == r1["seconds"] and r2["llm_seconds"] == r2["seconds"]
    assert r1["problem_seconds"] is None and r2["problem_seconds"] is not None
    assert summary["llm_seconds"] == pytest.approx(r1["seconds"] + r2["seconds"])
    assert summary["problem_seconds"] >= r2["problem_seconds"]


def test_summarize_recovers_per_problem_llm_time_from_legacy_rows(tmp_path):
    """Old experiment rows have only `seconds`; their per-problem LLM time remains recoverable."""
    experiment = {
        "experiment_id": "legacy",
        "seconds": 4.0,
        "model_times": {"legacy-model": {"seconds": 4.0, "llm_seconds": 3.5}},
    }
    rows = []
    for round_no, seconds, final, outcome in [(1, 1.25, False, None), (2, 2.25, True, "solved")]:
        rows.append({
            "run_id": "legacy-run", "model": "legacy-model", "case_id": "easy_001",
            "difficulty": "Easy", "expected_solvable": True, "round": round_no,
            "syntax_valid": 1, "completion_tokens": 10, "total_tokens": 20,
            "seconds": seconds, "unsolvable": False, "n_violations": 0,
            "fixed": None, "by_rule": {}, "prompt_tokens": 10,
            "fixed_violations": None, "new_violations": None,
            "final": final, "outcome": outcome,
        })
    (tmp_path / "experiment.json").write_text(json.dumps(experiment), encoding="utf-8")
    (tmp_path / "stats.jsonl").write_text(
        "".join(json.dumps(row) + "\n" for row in rows), encoding="utf-8")

    report = summarize(tmp_path)

    assert "**wall-clock seconds**: 4.0" in report
    assert "model batch e2e s" in report and "avg problem LLM s" in report
    assert "## 5. Per problem timing" in report
    assert "| legacy-model | easy_001 | 2 | 3.5 | - |" in report

    derived = tmp_path / "analysis" / "summary_timing_fixed.md"
    assert write_summary(tmp_path, derived) == report
    assert derived.read_text(encoding="utf-8") == report + "\n"
    assert not (tmp_path / "summary.md").exists()


def test_group_runs_uses_log_order_across_daylight_saving_fallback():
    """The later appended run wins even when its local clock string is lexically smaller."""
    rows = [
        {"model": "m", "case_id": "c", "run_id": "2026-10-25T02:59:00+02:00", "round": 1,
         "outcome": "failed"},
        {"model": "m", "case_id": "c", "run_id": "2026-10-25T02:01:00+01:00", "round": 1,
         "outcome": "solved"},
    ]

    assert group_runs(rows)[("m", "c")][0]["outcome"] == "solved"
