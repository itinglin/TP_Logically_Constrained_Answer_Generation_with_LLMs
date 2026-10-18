"""Tests for the tiered rules, solver, generator, converter and batch runner.

Run from the repository root:   python -m pytest -q tests/test_tiered_pipeline.py
(No API key needed: the batch test uses the mock LLM.)
"""
import itertools
import json
import random
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
for path in (ROOT, ROOT / "loop_pipeline"):
    sys.path.insert(0, str(path))

from Problem_instance_generator import generate_instances as gen  # noqa: E402
from Problem_instance_generator.solver import check_assignment, passes_precheck, solve  # noqa: E402
from loop_pipeline.answer_generation import build_system_prompt, parse_problem, parse_topics, problem_from_text  # noqa: E402
from loop_pipeline.instances import instance_to_problem_text, solution_to_turtle  # noqa: E402
from loop_pipeline.loop_checker import check  # noqa: E402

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


# ---------------------------------------------------------------- end to end with the mock LLM

def write_batch_config(tmp_path, data_dir, max_rounds=3):
    lp = ROOT / "loop_pipeline"
    cfg = f"""
[input]
instances_files = [{", ".join(json.dumps(str(data_dir / f"{d.lower()}.csv")) for d in gen.DIFFICULTIES)}]
ontology_file = {json.dumps(str(ONTOLOGY))}
shacl_file = {json.dumps(str(SHACL))}
[input.rules_files]
{chr(10).join(f'{d} = {json.dumps(str(INPUT / f"rules_{d.lower()}.txt"))}' for d in gen.DIFFICULTIES)}
[run]
difficulties = []
case_ids = []
limit = 0
check = true
max_rounds = {max_rounds}
precheck = false
[llm]
model = "unused"
temperature = 0.0
base_url = "http://localhost"
[feedback]
mode = "detailed"
[output]
dir = {json.dumps(str(tmp_path / "runs"))}
problem_dir = {json.dumps(str(tmp_path / "problems"))}
log_file = {json.dumps(str(tmp_path / "stats.jsonl"))}
"""
    path = tmp_path / "batch.toml"
    path.write_text(cfg, encoding="utf-8")
    assert lp.is_dir()
    return path


@pytest.mark.parametrize("behaviour, expected", [
    ("fix_on_feedback", {True: "solved", False: "unsolvable_correct"}),
    ("perfect", {True: "solved", False: "unsolvable_correct"}),
    ("always_unsolvable", {True: "unsolvable_wrong", False: "unsolvable_correct"}),
])
def test_batch_generator_to_llm_loop(tmp_path, behaviour, expected):
    import run_batch
    data_dir = tmp_path / "data"
    for d in gen.DIFFICULTIES:
        gen.save_to_csv(gen.generate_dataset(d, 4, seed=9), f"{d.lower()}.csv", data_dir)
    config = write_batch_config(tmp_path, data_dir)

    summaries = run_batch.main(config, mock=behaviour)
    rows = {r["case_id"]: r for d in gen.DIFFICULTIES for r in gen.load_csv(data_dir / f"{d.lower()}.csv")}
    assert len(summaries) == 12
    for s in summaries:
        assert s["outcome"] == expected[rows[s["case_id"]]["solvable"]]
        if behaviour == "fix_on_feedback" and rows[s["case_id"]]["solvable"]:
            assert s["rounds"] == 2   # wrong answer -> feedback -> corrected answer

    log = [json.loads(line) for line in (tmp_path / "stats.jsonl").read_text(encoding="utf-8").splitlines()]
    final = [r for r in log if r["final"]]
    assert len(final) == 12
    for r in final:
        assert r["expected_solvable"] == rows[r["case_id"]]["solvable"]
        assert r["difficulty"] == rows[r["case_id"]]["difficulty"]
        assert r["outcome"] is not None
    assert len(list((tmp_path / "problems").glob("*.txt"))) == 12
