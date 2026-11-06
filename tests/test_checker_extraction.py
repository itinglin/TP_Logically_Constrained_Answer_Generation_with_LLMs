"""Tests for the Turtle extraction (extract_graph) and the consistency switch of loop_checker.check.

Run from the repository root:
    python -m pytest tests/test_checker_extraction.py -q
"""

import random
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
for path in (ROOT, ROOT / "loop_pipeline"):
    if str(path) not in sys.path:
        sys.path.insert(0, str(path))

from Problem_instance_generator import generate_instances as gen  # noqa: E402
from loop_pipeline.answer_generation import problem_from_text  # noqa: E402
from loop_pipeline.instances import instance_to_problem_text, solution_to_turtle  # noqa: E402
from loop_pipeline.loop_checker import PROBLEM, check, extract_graph, rule_shapes  # noqa: E402

INPUT = ROOT / "loop_pipeline" / "pipeline_input"
SHACL = ROOT / "loop_pipeline" / "shacl.ttl"
ONTOLOGY = INPUT / "Ontology.ttl"
RULES = {d: (INPUT / f"rules_{d.lower()}.txt").read_text(encoding="utf-8") for d in gen.DIFFICULTIES}


def solvable_instance(difficulty, seed=1):
    """First generated instance of the difficulty that has a solution."""
    rng = random.Random(seed)
    while True:
        instance = gen.label(gen.generate_instance(difficulty, rng.randint(0, 10**6)))
        if instance["solution"]:
            return instance


def problem_and_answer(difficulty):
    instance = solvable_instance(difficulty)
    problem = problem_from_text(instance_to_problem_text(instance), RULES[difficulty])
    return problem, solution_to_turtle(problem, instance["solution"])


# ---------------------------------------------------------------- extraction

@pytest.mark.parametrize("difficulty", gen.DIFFICULTIES)
def test_snippet_before_the_full_graph_is_ignored(difficulty):
    """A small quoted snippet in the first fenced block must not hide the full graph after it."""
    problem, answer = problem_and_answer(difficulty)
    book = next(iter(problem["books"]))
    text = (f"Let me look at {book} first:\n```turtle\n:{book} a :Book .\n```\n"
            f"Here is the complete solution:\n```turtle\n{answer}```\n")
    result = check(text, problem, SHACL, ONTOLOGY)
    assert result["conforms"], result["violations"]


def test_later_draft_wins_a_tie():
    """Two complete graphs: the later one (the model's final version) is checked."""
    problem, answer = problem_and_answer("Easy")
    first_book = next(iter(problem["books"]))
    draft = answer.replace(f":{first_book} a :Book", f":{first_book} a :Book ;\n    :isRare true", 1)
    text = f"Draft:\n```turtle\n{draft}```\nCorrected:\n```turtle\n{answer}```\n"
    assert check(text, problem, SHACL, ONTOLOGY)["conforms"]


def test_answer_without_fence_still_works():
    problem, answer = problem_and_answer("Medium")
    assert check(answer, problem, SHACL, ONTOLOGY)["conforms"]


def test_unparsable_answer_is_a_parse_violation():
    problem, _ = problem_and_answer("Easy")
    result = check("```turtle\nthis is not turtle :(\n```", problem, SHACL, ONTOLOGY)
    assert [v["source"] for v in result["violations"]] == ["parse"]


def test_extract_graph_prefers_block_with_more_problem_ids():
    problem, answer = problem_and_answer("Hard")
    text = f"```turtle\n{answer}```\nOne more note:\n```turtle\n:Biology a :Topic .\n```"
    graph = extract_graph(text, problem)
    assert len(graph) > 5


@pytest.mark.parametrize("tag", ["", "turtle", "TTL", "text", "rdf", "n3", "turtle-rdf"])
def test_any_language_tag_is_dropped(tag):
    problem, answer = problem_and_answer("Easy")
    result = check(f"Solution:\n```{tag}\n{answer}```\n", problem, SHACL, ONTOLOGY)
    assert result["conforms"], result["violations"]


def test_turtle_on_the_fence_line_still_works():
    problem, answer = problem_and_answer("Easy")
    result = check(f"```turtle {answer}```", problem, SHACL, ONTOLOGY)
    assert result["conforms"], result["violations"]


def parse_errors(result):
    return [v for v in result["violations"] if v["source"] == "parse"]


def test_inline_mention_before_broken_block_reports_the_syntax_error():
    """The empty block of an inline ```turtle``` mention must not hide the parse error."""
    problem, _ = problem_and_answer("Easy")
    text = "I answer in ```turtle``` format:\n```turtle\n:B1 a :Book\n:B2 a :Book .\n```"
    result = check(text, problem, SHACL, ONTOLOGY)
    assert len(parse_errors(result)) == 1, result["violations"]


def test_comment_only_block_does_not_hide_the_syntax_error():
    """Regression (hard_001_qwen3.8-27b_round4): a comment-only block won over a broken block."""
    problem, _ = problem_and_answer("Hard")
    text = "Let me reason first.\n```\nUNSOLVABLE\n# reason...\n```\nSo:\n```\n# UNSOLVABLE: reason\n```"
    result = check(text, problem, SHACL, ONTOLOGY)
    assert len(parse_errors(result)) == 1, result["violations"]


def test_empty_block_does_not_beat_the_full_graph():
    problem, answer = problem_and_answer("Medium")
    text = f"```turtle\n{answer}```\nDone.\n```turtle\n# all rules satisfied\n```"
    assert check(text, problem, SHACL, ONTOLOGY)["conforms"]


def test_only_empty_blocks_give_the_namespace_violation():
    problem, _ = problem_and_answer("Easy")
    result = check("```turtle\n# nothing here\n```", problem, SHACL, ONTOLOGY)
    assert not parse_errors(result)
    assert any("namespace" in v["message"] for v in result["violations"])


# ---------------------------------------------------------------- consistency switch

@pytest.mark.parametrize("difficulty", gen.DIFFICULTIES)
@pytest.mark.parametrize("consistency", ["python", "shacl"])
def test_valid_solution_conforms_in_both_modes(difficulty, consistency):
    problem, answer = problem_and_answer(difficulty)
    result = check(answer, problem, SHACL, ONTOLOGY, consistency=consistency)
    assert result["conforms"], result["violations"]


def test_python_mode_never_runs_problem_shapes():
    """Regression: without the expected graph the problem: shapes reported every book as invented."""
    problem, answer = problem_and_answer("Hard")
    shelf = next(iter(problem["shelves"]))  # set its capacity to 0 so the answer breaks Rule 4
    bad = answer.replace(f":{shelf} a :Shelf ;\n    :capacity {problem['shelves'][shelf]['capacity']}",
                      f":{shelf} a :Shelf ;\n    :capacity 0", 1)
    result = check(bad, problem, SHACL, ONTOLOGY, consistency="python")
    assert not result["conforms"]
    assert "problem#" not in result["raw_report"]
    assert not any("not books of this problem" in v["message"] and v["source"] == "shacl"
                   for v in result["violations"])


def test_rule_shapes_keep_rules_and_drop_problem_shapes():
    shapes = rule_shapes(SHACL)
    assert not any(str(s).startswith(str(PROBLEM)) for s in shapes.subjects())
    assert len(shapes) > 50


def test_unknown_consistency_mode_is_rejected():
    problem, answer = problem_and_answer("Easy")
    with pytest.raises(ValueError):
        check(answer, problem, SHACL, ONTOLOGY, consistency="both")


def test_shacl_mode_needs_problem_shapes(tmp_path):
    rules_only = tmp_path / "rules_only.ttl"
    rule_shapes(SHACL).serialize(rules_only, format="turtle")
    problem, answer = problem_and_answer("Easy")
    with pytest.raises(ValueError):
        check(answer, problem, rules_only, ONTOLOGY, consistency="shacl")


# ---------------------------------------------------------------- UNSOLVABLE with a graph

def test_unsolvable_with_conforming_graph_is_graded_as_the_solution():
    """Regression (2026-11-07 smoke run, easy_001 round 2): UNSOLVABLE first, then a valid graph."""
    problem, answer = problem_and_answer("Easy")
    text = f"UNSOLVABLE\nThe capacity looks too small. Let's re-evaluate.\n```turtle\n{answer}```\n"
    result = check(text, problem, SHACL, ONTOLOGY)
    assert result["conforms"] and not result["unsolvable"] and result["unsolvable_claimed"]


def test_unsolvable_with_invalid_graph_stays_unsolvable():
    """A failed attempt shown as the reason must not turn an UNSOLVABLE answer into a wrong solution."""
    problem, answer = problem_and_answer("Easy")
    shelf = next(iter(problem["shelves"]))
    attempt = answer.replace(f":capacity {problem['shelves'][shelf]['capacity']}", ":capacity 0", 1)
    text = f"UNSOLVABLE\nEven this attempt breaks Rule 4:\n```turtle\n{attempt}```\n"
    result = check(text, problem, SHACL, ONTOLOGY)
    assert result["unsolvable"] and result["unsolvable_claimed"] and not result["conforms"]
    assert result["violations"] == []


def test_unsolvable_without_graph_stays_unsolvable():
    problem, _ = problem_and_answer("Hard")
    result = check("UNSOLVABLE\nB2 fits on no shelf.", problem, SHACL, ONTOLOGY)
    assert result["unsolvable"] and result["unsolvable_claimed"] and not result["conforms"]


def test_normal_answer_is_not_an_unsolvable_claim():
    problem, answer = problem_and_answer("Medium")
    result = check(answer, problem, SHACL, ONTOLOGY)
    assert result["conforms"] and result["unsolvable_claimed"] is False
