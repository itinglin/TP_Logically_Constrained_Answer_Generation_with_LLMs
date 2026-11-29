"""Offline tests for the Sprint 2 pipelines with real shapes and scripted answers."""

import json
import re
from dataclasses import replace

import pytest
from rdflib import Literal, Namespace

from Problem_instance_generator.solver import solve
from loop_pipeline.answer_loop.checking import AnswerChecker
from loop_pipeline.answer_loop.problems import PIPELINE, VARIANTS, ProblemCase
from loop_pipeline.answer_loop.runner import LOOP1, run_case
from loop_pipeline.answer_loop.vocabulary import Vocabulary, ShapeBundle
from loop_pipeline.instances import solution_to_turtle
from loop_pipeline.loop_checker import EX
from loop_pipeline.verbalizer import CONFIRMATION
from test_component_ablation import FakeLLM


def rules_for(level):
    return (PIPELINE / "pipeline_input" / f"rules_{level.lower()}.txt").read_text(encoding="utf-8")


def case_for(level="Hard", variant="pv1", case_id=None):
    rules = rules_for(level)
    case, = ProblemCase.load(level, [case_id or f"{level.lower()}_001"], (variant,), rules)
    return case, rules


def answer_for(case, vocabulary=None):
    turtle = solution_to_turtle(case.facts, solve(case.facts))
    if vocabulary:
        turtle = vocabulary.model_terms(turtle).replace(str(EX), str(vocabulary.namespace))
    if case.variant == "pv2c":
        turtle = turtle.replace(":anonymous_", ":Copy_")
    return f"```turtle\n{turtle}```"


def config(directory):
    return {
        "llm": {"model": "scripted", "temperature": 0.7},
        "run": {"check": True, "max_rounds": 3},
        "feedback": {"mode": "detailed"},
        "output": {"dir": directory, "log_file": directory / "stats.jsonl"},
    }


def test_gold_is_post_check_in_v1_and_round_feedback_in_v2(tmp_path):
    case, rules = case_for()
    bundle = ShapeBundle.load(LOOP1 / "maki-chat" / "Hard", "Hard")
    answer = answer_for(case)
    changed = re.sub(r":capacity (\d+)", lambda m: f":capacity {int(m[1]) + 1}", answer, count=1)
    v1 = FakeLLM([changed])
    v2 = FakeLLM([changed, answer])

    first = run_case(case, bundle, rules, config(tmp_path / "generated"), gold_in_loop=False, client=v1)
    assert first["rounds"] == 1
    assert first["round_validator_result"]["conforms"]
    assert not first["gold_result"]["conforms"]
    assert first["outcome"] == "gold_rejected"

    second = run_case(case, bundle, rules, config(tmp_path / "gold"), gold_in_loop=True, client=v2)
    assert second["rounds"] == 2
    assert second["outcome"] == "solved"
    assert "capacity" in v2.calls[1]["messages"][-1]["content"].lower()
    assert v1.calls[0]["messages"][1]["content"] == v2.calls[0]["messages"][1]["content"] == case.text
    # Both versions see the same prompt, including the Loop 1 SHACL.
    assert bundle.shacl.read_text(encoding="utf-8") in v1.calls[0]["messages"][0]["content"]
    assert v1.calls[0]["messages"][0]["content"] == v2.calls[0]["messages"][0]["content"]


def test_generated_shacl_sends_feedback_when_its_rule_fails(tmp_path):
    case, rules = case_for("Easy", "csv")
    bundle = ShapeBundle.load(LOOP1 / "maki-chat" / "Easy", "Easy")
    answer = answer_for(case)
    missing_placement = re.sub(r" ;\n    :storedOn :S\d+", "", answer, count=1)
    model = FakeLLM([missing_placement, answer])

    result = run_case(case, bundle, rules, config(tmp_path), gold_in_loop=False, client=model)
    assert result["outcome"] == "solved"
    assert result["rounds"] == 2
    rows = [json.loads(line) for line in (tmp_path / "stats.jsonl").read_text().splitlines()]
    assert not rows[0]["conforms"]
    assert rows[1]["feedback_received"] == model.calls[1]["messages"][-1]["content"]


@pytest.mark.parametrize("variant", VARIANTS)
def test_each_hard_prompt_accepts_a_correct_answer(variant):
    case, _ = case_for(variant=variant)
    bundle = ShapeBundle.load(LOOP1 / "maki-chat" / "Hard", "Hard")
    checker = AnswerChecker(bundle, case)
    answer = answer_for(case)
    assert checker.generated(answer)["conforms"]
    result = checker.gold(answer)
    assert result["conforms"], result["violations"]


def test_pv2c_rejects_wrong_counts_and_attributes():
    case, _ = case_for(variant="pv2c")
    bundle = ShapeBundle.load(LOOP1 / "maki-chat" / "Hard", "Hard")
    checker = AnswerChecker(bundle, case)
    answer = answer_for(case)
    removed_book = re.sub(r"^:Copy_1 a :Book[^.]+\.\n", "", answer, count=1, flags=re.MULTILINE)
    changed_topic = re.sub(r":bookTopic :\w+", ":bookTopic :Wrong", answer, count=1)
    for wrong in (removed_book, changed_topic):
        assert wrong != answer
        result = checker.gold(wrong)
        assert not result["conforms"]
        assert any("Missing 1 book(s)" in issue["message"] for issue in result["violations"])


def test_free_naming_bundle_translates_before_gold_check():
    case, _ = case_for("Easy", "csv")
    bundle = ShapeBundle.load(LOOP1 / "maki-chat" / "free-mapping" / "Easy", "Easy")
    checker = AnswerChecker(bundle, case)
    translated = answer_for(case, bundle.vocabulary)
    assert ":hasTopic" in translated and ":bookTopic" not in translated
    assert checker.generated(translated)["conforms"]
    assert checker.gold(translated)["conforms"]
    assert not checker.gold(answer_for(case))["conforms"]


def test_other_namespace_round_trips_iris_without_changing_literals():
    vocabulary = Vocabulary(Namespace("https://example.org/custom/"), {"bookTopic": "theme"})
    native = vocabulary.parse(':B1 :theme :Physics ; :note "bookTopic" .')
    canonical = vocabulary.translate(native, to_gold=True)
    assert (EX.B1, EX.bookTopic, EX.Physics) in canonical
    assert (EX.B1, EX.note, Literal("bookTopic")) in canonical
    assert set(vocabulary.translate(canonical, to_gold=False)) == set(native)
    assert vocabulary.model_terms("Please fix :bookTopic.", feedback=True) == "Please fix :theme."


def test_gold_uses_model_names_in_its_feedback():
    case, _ = case_for("Easy", "csv")
    fixed = ShapeBundle.load(LOOP1 / "maki-chat" / "Easy", "Easy")
    first_topic = next(iter(case.facts["books"].values()))["topic"]
    vocabulary = Vocabulary(Namespace("https://example.org/library#"),
                            {"bookTopic": "theme", first_topic: "LocalTopic"})
    checker = AnswerChecker(replace(fixed, vocabulary=vocabulary), case)
    answer = answer_for(case, vocabulary)
    wrong = answer.replace(":theme :LocalTopic", ":theme :InventedTopic", 1)
    assert checker.gold(answer)["conforms"]
    result = checker.gold(wrong)
    assert not result["conforms"]
    assert any("LocalTopic" in issue["message"] for issue in result["violations"])


def test_gold_facts_cannot_be_supplied_by_the_model():
    case, _ = case_for("Easy", "csv")
    bundle = ShapeBundle.load(LOOP1 / "maki-chat" / "Easy", "Easy")
    checker = AnswerChecker(bundle, case)
    injected = answer_for(case).replace("```turtle\n", "```turtle\n"
        "@prefix problem: <http://example.org/problem#> .\n:S1 problem:expectedCapacity 5 .\n", 1)
    result = checker.gold(injected)
    assert not result["conforms"] and result["violations"][0]["rule"] == "Given facts"


@pytest.mark.parametrize("solvable", (True, False))
def test_unsolvable_is_confirmed_and_graded_against_solver(tmp_path, solvable):
    rules = rules_for("Hard")
    case = next(case for case in ProblemCase.load("Hard", None, ("pv1",), rules)
                if case.expected_solvable is solvable)
    bundle = ShapeBundle.load(LOOP1 / "maki-chat" / "Hard", "Hard")
    model = FakeLLM(["UNSOLVABLE", "UNSOLVABLE"])
    result = run_case(case, bundle, rules, config(tmp_path), gold_in_loop=True, client=model)
    assert result["rounds"] == 2
    assert model.calls[1]["messages"][-1]["content"] == CONFIRMATION
    assert result["outcome"] == ("unsolvable_wrong" if solvable else "unsolvable_correct")
