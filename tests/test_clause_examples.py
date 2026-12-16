"""Verifier level 2 with [gate] clause_examples: per-bullet and "value left out" examples, no gold knowledge."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SHAPES = ROOT / "Shape synthesis loop"
sys.path.insert(0, str(SHAPES))
sys.path.insert(0, str(ROOT / "tests"))

from prompts import Examples, RULE_NUMBERS, build_prompt, clause_example_problems, parse_examples, rule_clauses  # noqa: E402
from test_dual_encoding import EXAMPLES, EXAMPLE_PREFIX, LENIENT, RULES_EASY, STRICT, level2  # noqa: E402
import json  # noqa: E402

RULES_HARD = (SHAPES / "rules" / "rules_hard.txt").read_text(encoding="utf-8")
CONCEPTS = json.loads((SHAPES / "concepts_hard.json").read_text(encoding="utf-8"))
NEGATIVE = EXAMPLE_PREFIX + """:S1 a :Shelf ; :capacity -1 ."""


def with_extra(*extra):
    ex = Examples(EXAMPLES)
    ex.extra = list(extra)
    return ex


def test_parser_keeps_the_first_example_and_collects_the_rest():
    text = ("### EXAMPLES\n#### Rule 5 valid\n```turtle\nA\n```\n#### Rule 5 invalid\n```turtle\nB\n```\n"
            "#### Rule 5 invalid (clause 3)\n```turtle\nC\n```\n#### Rule 5 valid (value left out)\n```turtle\nD\n```\n")
    ex = parse_examples(text)
    assert ex[(5, "valid")] == "A" and ex[(5, "invalid")] == "B"
    assert ex.extra == [(5, "invalid", "clause 3", "C"), (5, "valid", "value left out", "D")]


def test_rule_clauses_and_required_examples_come_from_the_rules_text():
    assert {n: len(b) for n, b in rule_clauses(RULES_HARD).items()}[5] == 3
    base = Examples({(n, k): "X" for n in RULE_NUMBERS["Hard"] for k in ("valid", "invalid")})
    problems = " ".join(clause_example_problems(base, RULES_HARD, RULE_NUMBERS["Hard"]))
    assert "Rule 7 has 2 bullet points" in problems and "Rule 4 has" not in problems
    assert "Rule 5 says what a missing value means" in problems and "Rule 6 says" in problems
    full = Examples(base)
    full.extra = ([(n, "invalid", "clause 2", "X") for n in (1, 2, 7)]
                  + [(n, k, "value left out", "X") for n in (5, 6) for k in ("valid", "invalid")])
    assert clause_example_problems(full, RULES_HARD, RULE_NUMBERS["Hard"]) == []


def test_prompt_asks_for_clause_examples_only_when_switched_on():
    plain, _ = build_prompt(RULES_HARD, CONCEPTS, "fixed", False, "Hard", 2, prompt_version="v2")
    more, _ = build_prompt(RULES_HARD, CONCEPTS, "fixed", False, "Hard", 2, prompt_version="v2", clause_examples=True)
    assert "value left out" not in plain and "value left out" in more and "(clause 2)" in more


def test_an_extra_invalid_example_the_shacl_accepts_fails_its_rule(tmp_path):
    assert level2(LENIENT, tmp_path)["passed"]
    report = level2(LENIENT, tmp_path / "x", examples=with_extra((4, "invalid", "clause 1", NEGATIVE)))
    assert report["failed_stage"] == "examples" and report["verdicts"]["R4"]["verdict"] == "MISSING"
    from feedback import build_feedback
    text = build_feedback(report, None, RULES_EASY)
    assert "invalid example (clause 1)" in text and "-1" in text
    assert level2(STRICT, tmp_path / "y", examples=with_extra((4, "invalid", "clause 1", NEGATIVE)))["passed"]


# ---------------------------------------------------------------- audit fixes (12 Dec 2026)

def test_a_clause_label_with_missing_is_still_a_clause_example():
    base = Examples({(n, k): "X" for n in RULE_NUMBERS["Hard"] for k in ("valid", "invalid")})
    base.extra = [(1, "invalid", "missing topic", "X")]
    assert not [p for p in clause_example_problems(base, RULES_HARD, RULE_NUMBERS["Hard"]) if p.startswith("Rule 1 ")]


def test_headings_inside_code_blocks_are_not_sections():
    from prompts import parse_reply
    reply = ("### ONTOLOGY\n```turtle\n# Ontology\n@prefix : <http://example.org/bookshelf#> .\n```\n"
             "### SHACL\n```turtle\n# SHACL shapes\n@prefix sh: <http://www.w3.org/ns/shacl#> .\n```\n")
    sections, _ = parse_reply(reply, "fixed", CONCEPTS, 3)
    assert sections["ontology"].endswith("bookshelf#> .") and sections["shacl"].startswith("# SHACL shapes")


def test_an_extra_example_that_is_not_turtle_does_not_end_the_run(tmp_path):
    report = level2(STRICT, tmp_path, examples=with_extra((4, "invalid", "clause 1", ":S1 a :Shelf ; :capacity")))
    assert report["passed"]


def test_the_held_out_scorer_reads_query_prefixes_like_loop_1():
    text = (SHAPES / "evaluate_shapes.py").read_text(encoding="utf-8")
    assert 'require_query_prefixes="file"' in text
