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
from loop_pipeline.answer_loop.unsolvable_claim import series_topic_clash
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


def test_restated_facts_do_not_count_in_v1_or_in_the_score(tmp_path):
    case, rules = case_for()
    bundle = ShapeBundle.load(LOOP1 / "maki-chat" / "Hard", "Hard")
    answer = answer_for(case)
    changed = re.sub(r":capacity (\d+)", lambda m: f":capacity {int(m[1]) + 1}", answer, count=1)
    v1 = FakeLLM([changed])
    v2 = FakeLLM([changed, answer])

    # V1 and the final score read only the :storedOn decisions; the facts are trusted data.
    first = run_case(case, bundle, rules, config(tmp_path / "generated"), gold_in_loop=False, client=v1)
    assert first["rounds"] == 1
    assert first["loop_conforms"] and first["gold_conforms"]
    assert first["loop_vs_gold"] == "both_pass" and first["outcome"] == "solved"

    # V2 keeps the Sprint 1 check in the loop: the restated capacity must match.
    second = run_case(case, bundle, rules, config(tmp_path / "gold"), gold_in_loop=True, client=v2)
    assert second["rounds"] == 2
    assert second["outcome"] == "solved"
    assert "capacity" in v2.calls[1]["messages"][-1]["content"].lower()
    assert v1.calls[0]["messages"][1]["content"] == v2.calls[0]["messages"][1]["content"] == case.text
    # Both versions see the same prompt, including the Loop 1 SHACL.
    assert bundle.shacl.read_text(encoding="utf-8") in v1.calls[0]["messages"][0]["content"]
    assert v1.calls[0]["messages"][0]["content"] == v2.calls[0]["messages"][0]["content"]


def test_v1_uses_trusted_facts_for_missing_and_invented_books():
    case, _ = case_for()
    bundle = ShapeBundle.load(LOOP1 / "maki-chat" / "Hard", "Hard")
    checker = AnswerChecker(bundle, case)
    answer = answer_for(case)
    # Drop the whole description of one book: the trusted facts still contain it, unplaced.
    first_book = next(iter(case.facts["books"]))
    dropped = re.sub(rf"^:{first_book} a :Book[^.]+\.\n", "", answer, count=1, flags=re.MULTILINE)
    assert dropped != answer
    for check in (checker.generated, checker.score):
        result = check(dropped)
        assert not result["conforms"]
        assert any(first_book in (issue["focus"] or "") for issue in result["violations"])
    invented = answer.replace("```turtle\n", "```turtle\n:B99 :storedOn :S1 .\n", 1)
    for check in (checker.generated, checker.score):
        result = check(invented)
        assert not result["conforms"]
        assert any("B99" in issue["message"] for issue in result["violations"])


def test_v1_answer_is_scored_even_when_its_own_shacl_rejects_it(tmp_path):
    case, rules = case_for("Easy", "csv")
    bundle = ShapeBundle.load(LOOP1 / "maki-chat" / "Easy", "Easy")
    answer = answer_for(case)
    missing_placement = re.sub(r" ;\n    :storedOn :S\d+", "", answer, count=1)
    model = FakeLLM([missing_placement] * 3)
    result = run_case(case, bundle, rules, config(tmp_path), gold_in_loop=False, client=model)
    assert result["rounds"] == 3
    assert result["gold_result"] is not None
    assert result["loop_conforms"] is False and result["gold_conforms"] is False
    assert result["loop_vs_gold"] == "both_fail" and result["outcome"] == "failed"


def test_loop_vs_gold_table():
    from loop_pipeline.answer_loop.runner import loop_vs_gold
    passed = {"unsolvable": False, "conforms": True}
    failed = {"unsolvable": False, "conforms": False}
    assert loop_vs_gold(passed, failed) == "false_accept"
    assert loop_vs_gold(failed, passed) == "false_alarm"
    assert loop_vs_gold(passed, passed) == "both_pass"
    assert loop_vs_gold({"unsolvable": True, "conforms": False}, None) is None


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
    result = checker.score(answer)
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
    assert checker.score(translated)["conforms"]
    assert not checker.gold(answer_for(case))["conforms"]


def test_mapping_file_replaces_the_bundle_mapping(tmp_path):
    from loop_pipeline.answer_loop.runner import main
    source = LOOP1 / "maki-chat" / "free-mapping" / "Easy"
    bundle_dir = tmp_path / "bundle"
    bundle_dir.mkdir()
    for name in ("Ontology.ttl", "SHACL.ttl", "status.json"):
        (bundle_dir / name).write_text((source / name).read_text(encoding="utf-8"), encoding="utf-8")
    # Without a mapping file, call B writes the mapping (main pipeline default).
    assert ShapeBundle.load(bundle_dir, "Easy").mapping_source == "call_b"
    mapping = tmp_path / "mapping_callc.json"
    mapping.write_text((source / "mapping.json").read_text(encoding="utf-8"), encoding="utf-8")
    bundle = ShapeBundle.load(bundle_dir, "Easy", mapping=mapping)
    assert bundle.mapping_source == "file"
    assert bundle.mapping_file == mapping and bundle.vocabulary.terms["bookTopic"] == "hasTopic"
    case, _ = case_for("Easy", "csv")
    checker = AnswerChecker(bundle, case)
    assert checker.generated(answer_for(case, bundle.vocabulary))["conforms"]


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


def claim_case(*, solvable):
    """A Hard problem whose series have incompatible topics (unsolvable) or a solvable one."""
    rules = rules_for("Hard")
    cases = ProblemCase.load("Hard", None, ("pv1",), rules)
    return rules, next(case for case in cases if case.expected_solvable is solvable
                       and bool(series_topic_clash(case.facts)) is (not solvable))


def test_claim_check_ends_the_run_when_the_reason_is_true(tmp_path):
    rules, case = claim_case(solvable=False)
    series, first, second = series_topic_clash(case.facts)[0]
    reason = f"Series {series} has {first} and {second}, whose topics are not compatible (Rule 3 and Rule 7).\n\nUNSOLVABLE"
    bundle = ShapeBundle.load(LOOP1 / "maki-chat" / "Hard", "Hard")
    cfg = config(tmp_path)
    cfg["feedback"]["claim_check"] = "fallback"
    model = FakeLLM([reason, reason])
    result = run_case(case, bundle, rules, cfg, gold_in_loop=True, client=model)
    assert result["rounds"] == 1 and len(model.calls) == 1
    assert result["outcome"] == "unsolvable_correct"


def test_claim_check_off_still_asks_for_a_confirmation(tmp_path):
    rules, case = claim_case(solvable=False)
    bundle = ShapeBundle.load(LOOP1 / "maki-chat" / "Hard", "Hard")
    model = FakeLLM(["Rule 3 and Rule 7 make it impossible.\nUNSOLVABLE"] * 2)
    result = run_case(case, bundle, rules, config(tmp_path), gold_in_loop=True, client=model)
    assert result["rounds"] == 2 and model.calls[1]["messages"][-1]["content"] == CONFIRMATION


def test_claim_check_names_the_numbers_when_the_reason_is_not_shown(tmp_path):
    rules = rules_for("Hard")
    case = next(case for case in ProblemCase.load("Hard", None, ("pv1",), rules) if case.expected_solvable)
    bundle = ShapeBundle.load(LOOP1 / "maki-chat" / "Hard", "Hard")
    cfg = config(tmp_path)
    cfg["feedback"]["claim_check"] = "fallback"
    model = FakeLLM(["Rule 4: there are too many books for the shelves.\nUNSOLVABLE", answer_for(case)])
    result = run_case(case, bundle, rules, cfg, gold_in_loop=True, client=model)
    feedback = model.calls[1]["messages"][-1]["content"]
    assert "do not show the conflict" in feedback and feedback.endswith(CONFIRMATION)
    assert result["rounds"] == 2 and result["outcome"] == "solved"


def test_facts_option_lists_a_wrong_fact_before_the_confirmation(tmp_path):
    rules = rules_for("Hard")
    case = next(case for case in ProblemCase.load("Hard", None, ("pv1",), rules) if case.expected_solvable)
    book = next(b for b, v in case.facts["books"].items() if not v.get("rare"))
    bundle = ShapeBundle.load(LOOP1 / "maki-chat" / "Hard", "Hard")
    cfg = config(tmp_path)
    cfg["feedback"]["claim_check"] = "facts"
    model = FakeLLM([f"{book} is Rare, so the problem cannot be solved.\nUNSOLVABLE", answer_for(case)])
    result = run_case(case, bundle, rules, cfg, gold_in_loop=True, client=model)
    feedback = model.calls[1]["messages"][-1]["content"]
    assert f"{book} is not Rare" in feedback and feedback.endswith(CONFIRMATION)
    assert result["outcome"] == "solved"


def test_prompt_table_and_assumption_retry_are_opt_in(tmp_path):
    from loop_pipeline.answer_loop import runner
    rules = rules_for("Hard")
    case = next(case for case in ProblemCase.load("Hard", None, ("pv1",), rules) if case.expected_solvable)
    bundle = ShapeBundle.load(LOOP1 / "maki-chat" / "Hard", "Hard")
    plain = runner.make_prompt(rules, "ontology", bundle, case)
    table = runner.make_prompt(rules, "ontology", bundle, case, table=True)
    assert runner.TABLE_STEP not in plain and runner.TABLE_STEP in table
    assert table.replace(runner.TABLE_STEP, "") == plain
    cfg = config(tmp_path)
    cfg["feedback"]["confirmation"] = runner.LOOP2_CONFIRMATION_ASSUMPTIONS
    cfg["prompt"] = {"table": True}
    model = FakeLLM(["no solution\nUNSOLVABLE", answer_for(case)])
    result = run_case(case, bundle, rules, cfg, gold_in_loop=True, client=model)
    assert model.calls[1]["messages"][-1]["content"] == runner.LOOP2_CONFIRMATION_ASSUMPTIONS
    assert runner.TABLE_STEP in model.calls[0]["messages"][0]["content"]
    assert result["prompt_version"].endswith("_table") and result["outcome"] == "solved"


def second_opinion_cfg(tmp_path):
    cfg = config(tmp_path)
    cfg["feedback"]["second_opinion"] = {"model": "reviewer"}
    return cfg


def test_second_opinion_that_finds_a_solution_goes_back_as_a_notice_only(tmp_path):
    from loop_pipeline.answer_loop.second_opinion import SOLVABLE_NOTICE
    rules = rules_for("Hard")
    case = next(case for case in ProblemCase.load("Hard", None, ("pv1",), rules) if case.expected_solvable)
    bundle = ShapeBundle.load(LOOP1 / "maki-chat" / "Hard", "Hard")
    model = FakeLLM(["no solution\nUNSOLVABLE", answer_for(case), answer_for(case)])
    result = run_case(case, bundle, rules, second_opinion_cfg(tmp_path), gold_in_loop=True, client=model)
    assert model.calls[1]["model"] == "reviewer"
    assert model.calls[2]["messages"][-1]["content"] == SOLVABLE_NOTICE
    assert "B1" not in SOLVABLE_NOTICE and ":storedOn" not in SOLVABLE_NOTICE   # no assignment is leaked
    assert result["rounds"] == 2 and result["outcome"] == "solved"


def test_second_opinion_that_agrees_confirms_at_once(tmp_path):
    rules = rules_for("Hard")
    case = next(case for case in ProblemCase.load("Hard", None, ("pv1",), rules) if not case.expected_solvable)
    bundle = ShapeBundle.load(LOOP1 / "maki-chat" / "Hard", "Hard")
    model = FakeLLM(["no solution\nUNSOLVABLE", "also none\nUNSOLVABLE"])
    result = run_case(case, bundle, rules, second_opinion_cfg(tmp_path), gold_in_loop=True, client=model)
    assert result["rounds"] == 1 and len(model.calls) == 2
    assert result["outcome"] == "unsolvable_correct"


def test_second_opinion_that_is_inconclusive_keeps_the_confirmation(tmp_path):
    rules = rules_for("Hard")
    case = next(case for case in ProblemCase.load("Hard", None, ("pv1",), rules) if case.expected_solvable)
    bundle = ShapeBundle.load(LOOP1 / "maki-chat" / "Hard", "Hard")
    model = FakeLLM(["no solution\nUNSOLVABLE", "I could not decide.", answer_for(case)])
    result = run_case(case, bundle, rules, second_opinion_cfg(tmp_path), gold_in_loop=True, client=model)
    assert model.calls[2]["messages"][-1]["content"] == CONFIRMATION
    assert result["outcome"] == "solved"


def test_more_confirmations_need_more_unsolvable_answers_and_any_valid_answer_wins(tmp_path):
    rules = rules_for("Hard")
    cases = ProblemCase.load("Hard", None, ("pv1",), rules)
    unsolvable = next(c for c in cases if not c.expected_solvable)
    solvable = next(c for c in cases if c.expected_solvable)
    bundle = ShapeBundle.load(LOOP1 / "maki-chat" / "Hard", "Hard")
    cfg = config(tmp_path / "a")
    cfg["feedback"]["unsolvable_confirmations"] = 3
    model = FakeLLM(["no\nUNSOLVABLE"] * 3)
    result = run_case(unsolvable, bundle, rules, cfg, gold_in_loop=True, client=model)
    assert result["rounds"] == 3 and result["outcome"] == "unsolvable_correct"
    assert model.calls[2]["messages"][-1]["content"] == CONFIRMATION
    cfg = config(tmp_path / "b")
    cfg["feedback"]["unsolvable_confirmations"] = 3
    model = FakeLLM(["no\nUNSOLVABLE", "no\nUNSOLVABLE", answer_for(solvable)])
    result = run_case(solvable, bundle, rules, cfg, gold_in_loop=True, client=model)
    assert result["rounds"] == 3 and result["outcome"] == "solved"
    assert result["unsolvable_confirmations"] == 3


def test_best_attempt_asks_once_for_an_assignment_to_check(tmp_path):
    from loop_pipeline.answer_loop import runner
    rules = rules_for("Hard")
    cases = ProblemCase.load("Hard", None, ("pv1",), rules)
    solvable = next(c for c in cases if c.expected_solvable)
    unsolvable = next(c for c in cases if not c.expected_solvable)
    bundle = ShapeBundle.load(LOOP1 / "maki-chat" / "Hard", "Hard")
    cfg = config(tmp_path / "a")
    cfg["feedback"]["best_attempt"] = runner.LOOP2_BEST_ATTEMPT
    model = FakeLLM(["no\nUNSOLVABLE", answer_for(solvable)])
    result = run_case(solvable, bundle, rules, cfg, gold_in_loop=True, client=model)
    assert model.calls[1]["messages"][-1]["content"] == runner.LOOP2_BEST_ATTEMPT
    assert result["outcome"] == "solved" and result["confirmation_style"] == "best_attempt"
    cfg = config(tmp_path / "b")
    cfg["feedback"]["best_attempt"] = runner.LOOP2_BEST_ATTEMPT
    model = FakeLLM(["no\nUNSOLVABLE", "still none\nUNSOLVABLE"])
    result = run_case(unsolvable, bundle, rules, cfg, gold_in_loop=True, client=model)
    assert result["rounds"] == 2 and result["outcome"] == "unsolvable_correct"


def test_digest_is_added_after_the_problem_and_only_when_asked(tmp_path):
    from loop_pipeline.answer_loop.digest import digest_text
    rules = rules_for("Hard")
    case = next(c for c in ProblemCase.load("Hard", None, ("pv1",), rules) if c.expected_solvable)
    bundle = ShapeBundle.load(LOOP1 / "maki-chat" / "Hard", "Hard")
    text = digest_text(case.facts)
    assert "not a solution" in text and f"{len(case.facts['books'])} books" in text
    assert "solvable" not in text.lower().replace("unsolvable", "")
    cfg = config(tmp_path / "a")
    model = FakeLLM([answer_for(case)])
    run_case(case, bundle, rules, cfg, gold_in_loop=True, client=model)
    assert "Totals of this problem" not in model.calls[0]["messages"][1]["content"]
    cfg = config(tmp_path / "b")
    cfg["prompt"] = {"digest": True}
    model = FakeLLM([answer_for(case)])
    result = run_case(case, bundle, rules, cfg, gold_in_loop=True, client=model)
    assert model.calls[0]["messages"][1]["content"].startswith(case.text.rstrip())
    assert text in model.calls[0]["messages"][1]["content"]
    assert result["prompt_version"].endswith("_digest") and result["outcome"] == "solved"


# ------------------------------------------------------------ main pipeline: call B writes the mapping

def free_bundle(tmp_path, name="run_r1"):
    """A free-naming Loop 1 result without mapping.json (as the self gate writes it)."""
    source = LOOP1 / "maki-chat" / "free-mapping" / "Easy"
    bundle_dir = tmp_path / name
    bundle_dir.mkdir(parents=True)
    for file in ("Ontology.ttl", "SHACL.ttl", "status.json"):
        (bundle_dir / file).write_text((source / file).read_text(encoding="utf-8"), encoding="utf-8")
    reference = json.loads((source / "mapping.json").read_text(encoding="utf-8"))
    return bundle_dir, reference


def with_mapping(answer, reference, **changes):
    mapping = {"namespace": reference["namespace"], **reference["terms"], **changes}
    return "### MAPPING\n```json\n" + json.dumps(mapping) + "\n```\n\n" + answer


def test_call_b_writes_the_mapping_by_default(tmp_path):
    bundle_dir, reference = free_bundle(tmp_path)
    bundle = ShapeBundle.load(bundle_dir, "Easy")
    assert bundle.mapping_source == "call_b" and not bundle.vocabulary.terms
    case, rules = case_for("Easy", "csv")
    native = answer_for(case, Vocabulary(Namespace(reference["namespace"]), reference["terms"]))
    model = FakeLLM([native, with_mapping(native, reference)])

    result = run_case(case, bundle, rules, config(tmp_path / "out"), gold_in_loop=False, client=model)
    prompt = model.calls[0]["messages"][0]["content"]
    assert "### MAPPING" in prompt and "bookTopic: object property" in prompt
    assert "Generated SHACL for this ontology" in prompt
    assert "[Mapping]" in model.calls[1]["messages"][-1]["content"]
    assert result["rounds"] == 2 and result["outcome"] == "solved"
    assert result["mapping_source"] == "call_b" and result["shape_run"] == "run_r1"
    assert result["answer_mapping"]["terms"]["bookTopic"] == "hasTopic"
    assert result["loop_vs_gold"] == "both_pass"


def placements_answer(case, reference, shelves=None):
    """A mapping-first answer: only the :storedOn triples, in the ontology's own names."""
    stored = reference["terms"]["storedOn"]
    plan = shelves or solve(case.facts)
    lines = "".join(f":{book} :{stored} :{shelf} .\n" for book, shelf in sorted(plan.items()))
    return f"```turtle\n@prefix : <{reference['namespace']}> .\n{lines}```"


def test_mapping_first_prompt_asks_for_placements_only(tmp_path):
    bundle_dir, reference = free_bundle(tmp_path)
    bundle = ShapeBundle.load(bundle_dir, "Easy")
    case, rules = case_for("Easy", "csv")
    model = FakeLLM([with_mapping(placements_answer(case, reference), reference)])
    result = run_case(case, bundle, rules, config(tmp_path / "out"), gold_in_loop=False, client=model)
    prompt = model.calls[0]["messages"][0]["content"]
    assert "Give only your placements" in prompt and "### MAPPING" in prompt
    assert "Include every book and every shelf of the problem" not in prompt
    assert result["answer_content"] == "placements_only"
    assert result["prompt_version"].endswith("_mapping_first")
    assert result["rounds"] == 1 and result["outcome"] == "solved" and result["loop_vs_gold"] == "both_pass"


def test_mapping_first_checks_placements_against_the_problem_facts(tmp_path):
    bundle_dir, reference = free_bundle(tmp_path)
    checker = AnswerChecker(ShapeBundle.load(bundle_dir, "Easy"), case_for("Easy", "csv")[0])
    case = checker.case
    one_shelf = {book: sorted(case.facts["shelves"])[0] for book in case.facts["books"]}
    crowded = with_mapping(placements_answer(case, reference, one_shelf), reference)
    assert not checker.generated(crowded)["conforms"]   # the trusted capacities come from the problem
    unmapped = placements_answer(case, reference)
    result = checker.generated(unmapped)
    assert not result["conforms"] and {v["rule"] for v in result["violations"]} == {"Mapping"}


def test_mapping_first_feedback_asks_for_mapping_and_placements(tmp_path):
    from loop_pipeline.answer_loop.runner import LOOP2_FOOTER
    bundle_dir, reference = free_bundle(tmp_path)
    bundle = ShapeBundle.load(bundle_dir, "Easy")
    case, rules = case_for("Easy", "csv")
    one_shelf = {book: sorted(case.facts["shelves"])[0] for book in case.facts["books"]}
    model = FakeLLM([with_mapping(placements_answer(case, reference, one_shelf), reference),
                     with_mapping(placements_answer(case, reference), reference)])
    cfg = config(tmp_path / "out")
    cfg["feedback"]["footer"] = LOOP2_FOOTER
    result = run_case(case, bundle, rules, cfg, gold_in_loop=False, client=model)
    feedback = model.calls[1]["messages"][-1]["content"]
    assert "### MAPPING section and your corrected placements" in feedback
    assert result["rounds"] == 2 and result["outcome"] == "solved"


def test_pv2c_keeps_the_full_graph_with_a_mapping_in_the_loop(tmp_path):
    from loop_pipeline.answer_loop.runner import is_mapping_first, make_prompt
    bundle_dir, _ = free_bundle(tmp_path)
    bundle = ShapeBundle.load(bundle_dir, "Easy")
    case = replace(case_for("Easy", "csv")[0], variant="pv2c")
    assert not is_mapping_first(bundle, case)


def test_call_b_mapping_is_checked_against_the_ontology(tmp_path):
    bundle_dir, reference = free_bundle(tmp_path)
    checker = AnswerChecker(ShapeBundle.load(bundle_dir, "Easy"), case_for("Easy", "csv")[0])
    case = checker.case
    native = answer_for(case, Vocabulary(Namespace(reference["namespace"]), reference["terms"]))
    wrong = with_mapping(native, reference, storedOn=reference["terms"]["bookTopic"])
    for check in (checker.generated, checker.score, checker.gold):
        result = check(wrong)
        assert not result["conforms"] and result["mapping_valid"] is False
        assert all(issue["rule"] == "Mapping" for issue in result["violations"])
    good = with_mapping(native, reference)
    for check in (checker.generated, checker.score, checker.gold):
        assert check(good)["conforms"]


def test_every_verified_loop1_run_is_used(tmp_path):
    from loop_pipeline.answer_loop.vocabulary import find_bundles
    level = tmp_path / "Easy"
    first, _ = free_bundle(level, "exp_r1")
    second, _ = free_bundle(level, "exp_r2")
    status = json.loads((second / "status.json").read_text(encoding="utf-8"))
    (second / "status.json").write_text(json.dumps({**status, "verified": False}), encoding="utf-8")
    third, _ = free_bundle(level, "exp_r3")
    assert find_bundles(level) == [first, third]


def test_cli_defaults_to_the_main_pipeline(tmp_path, monkeypatch):
    from loop_pipeline.answer_loop import runner
    monkeypatch.setattr(runner, "LOOP1_SELF", tmp_path / "missing")
    with pytest.raises(SystemExit):
        runner.main(gold_in_loop=False, argv=["--difficulty", "Easy", "--answer-file", __file__])

    bundle_dir, reference = free_bundle(tmp_path)
    case, _ = case_for("Easy", "csv")
    native = answer_for(case, Vocabulary(Namespace(reference["namespace"]), reference["terms"]))
    answer_file = tmp_path / "answer.txt"
    answer_file.write_text(with_mapping(native, reference), encoding="utf-8")
    runner.main(gold_in_loop=False, argv=["--difficulty", "Easy", "--bundle", str(bundle_dir),
                                          "--answer-file", str(answer_file), "--output-dir", str(tmp_path / "res")])
    result_file, = (tmp_path / "res").glob("*/easy_001_csv/result.json")
    result = json.loads(result_file.read_text(encoding="utf-8"))
    assert result["mapping_source"] == "call_b" and result["outcome"] == "solved"


# ---------------------------------------------------------------- Python check, gold prompt ontology

def answer_with(case, assignment):
    return f"```turtle\n{solution_to_turtle(case.facts, assignment)}```"


def test_python_check_accepts_a_solution_and_names_the_broken_rules():
    from loop_pipeline.answer_loop.checking import gold_bundle
    case, _ = case_for(case_id=next(f"hard_{n:03d}" for n in range(1, 21)
                                    if case_for(case_id=f"hard_{n:03d}")[0].expected_solvable))
    checker = AnswerChecker(gold_bundle("Hard"), case)
    assert checker.python(answer_for(case))["conforms"]

    solution = solve(case.facts)
    first_shelf = next(iter(case.facts["shelves"]))
    crowded = checker.python(answer_with(case, {book: first_shelf for book in solution}))
    assert not crowded["conforms"] and "Rule 4" in {v["rule"] for v in crowded["violations"]}
    assert {v["source"] for v in crowded["violations"]} == {"python"}

    missing_book = next(iter(solution))
    partial = checker.python(answer_with(case, {b: s for b, s in solution.items() if b != missing_book}))
    assert any(v["rule"] == "Rule 2" and missing_book in v["message"] for v in partial["violations"])


def test_gold_bundle_needs_no_loop1_folder_and_labels_its_shacl():
    from loop_pipeline.answer_loop.checking import gold_bundle
    from loop_pipeline.answer_loop.runner import make_prompt
    case, rules = case_for()
    bundle = gold_bundle("Hard")
    prompt = make_prompt(rules, bundle.ontology.read_text(encoding="utf-8"), bundle, case)
    assert "SHACL shapes for this ontology" in prompt and "Generated SHACL" not in prompt


def test_python_check_loop_gives_feedback_and_is_scored_with_gold(tmp_path):
    from loop_pipeline.answer_loop.checking import gold_bundle
    case, rules = case_for("Easy", "csv", "easy_001")
    if not case.expected_solvable:
        case, rules = case_for("Easy", "csv", "easy_002")
    solution = solve(case.facts)
    shelf = next(iter(case.facts["shelves"]))
    client = FakeLLM([answer_with(case, {book: shelf for book in solution}), answer_for(case)])
    result = run_case(case, gold_bundle("Easy"), rules, config(tmp_path), check="python", client=client)
    assert result["loop2_variant"] == "P" and result["validator"] == "python_check"
    assert result["check"] == "python" and result["prompt_ontology"] == "gold"
    assert result["rounds"] == 2 and result["outcome"] == "solved" and result["loop_vs_gold"] == "both_pass"
    assert "Rule" in client.calls[1]["messages"][-1]["content"]


def test_python_cli_runs_without_any_loop1_result(tmp_path, monkeypatch):
    from loop_pipeline.answer_loop import runner
    monkeypatch.setattr(runner, "LOOP1_SELF", tmp_path / "missing")
    monkeypatch.setattr(runner, "LOOP1", tmp_path / "missing")
    case, _ = case_for("Easy", "csv")
    answer_file = tmp_path / "answer.txt"
    answer_file.write_text(answer_for(case) if case.expected_solvable else "UNSOLVABLE", encoding="utf-8")
    output = runner.main(check="python", argv=["--difficulty", "Easy", "--answer-file", str(answer_file),
                                               "--output-dir", str(tmp_path / "res")])
    result = json.loads((output / "easy_001_csv" / "result.json").read_text(encoding="utf-8"))
    assert result["loop2_variant"] == "P" and result["shape_model"] == "gold"
    assert result["shape_run"] == "pipeline_input"   # the gold ontology's folder, no Loop 1 run
    assert result["prompt_ontology"] == "gold" and "_python_check_" in output.name


def test_hide_shacl_and_loop_mapping_none_are_refused_with_the_python_check(tmp_path):
    from loop_pipeline.answer_loop import runner
    answer_file = tmp_path / "answer.txt"
    answer_file.write_text("UNSOLVABLE", encoding="utf-8")
    base = ["--difficulty", "Easy", "--answer-file", str(answer_file), "--output-dir", str(tmp_path)]
    for extra in (["--hide-shacl"], ["--loop-mapping", "none"]):
        with pytest.raises(SystemExit):
            runner.main(check="python", argv=base + extra)


def test_v3_answer_prompt_asks_for_ids_fact_check_and_a_reason_for_unsolvable():
    """Loop 2 v3: every answer prompt names the IDs, adds the fact check step and asks for a reason."""
    from dataclasses import replace
    from loop_pipeline.answer_loop import runner
    from loop_pipeline.answer_loop.vocabulary import Vocabulary, ontology_namespace
    case, rules = case_for()
    bundle = ShapeBundle.load(LOOP1 / "maki-chat" / "Hard", "Hard")
    own = replace(bundle, mapping_source="own", vocabulary=Vocabulary(ontology_namespace(bundle.ontology), {}))
    for shapes in (bundle, own):
        prompt = runner.make_prompt(rules, shapes.ontology.read_text(encoding="utf-8"), shapes, case)
        assert runner.ID_NAMES.strip() in prompt and runner.UNSOLVABLE_V3 in prompt
        assert "4. Compare your graph with the problem text" in prompt
        assert runner.UNSOLVABLE_V2 not in prompt
    anonymous = replace(case, variant="pv2c")
    prompt = runner.make_prompt(rules, own.ontology.read_text(encoding="utf-8"), own, anonymous)
    assert runner.SHELF_NAMES.strip() in prompt and runner.ID_NAMES.strip() not in prompt


def test_v3_feedback_footer_and_confirmation_replace_the_defaults(tmp_path):
    from loop_pipeline.answer_loop import runner
    case, rules = case_for("Easy", "csv")
    bundle = ShapeBundle.load(LOOP1 / "maki-chat" / "Easy", "Easy")
    client = FakeLLM(["no answer\nUNSOLVABLE", "still none\nUNSOLVABLE"])
    cfg = config(tmp_path)
    cfg["feedback"].update(footer=runner.LOOP2_FOOTER, confirmation=runner.LOOP2_CONFIRMATION)
    run_case(case, bundle, rules, cfg, client=client)
    assert client.calls[1]["messages"][-1]["content"] == runner.LOOP2_CONFIRMATION


def test_mapping_first_ignores_a_loop1_mapping_in_the_folder(tmp_path):
    # Setting J bundles carry the Loop 1 model's own mapping.json; with --loop-mapping call_b call B maps instead.
    bundle_dir, reference = free_bundle(tmp_path)
    (bundle_dir / "mapping.json").write_text(json.dumps(reference), encoding="utf-8")
    assert ShapeBundle.load(bundle_dir, "Easy").mapping_source == "file"
    bundle = ShapeBundle.load(bundle_dir, "Easy", folder_mapping=False)
    assert bundle.mapping_source == "call_b" and bundle.mapping_file is None


def test_llm_verbalizer_rewrites_the_feedback_in_plain_english(tmp_path):
    from loop_pipeline.answer_loop.runner import LOOP2_FOOTER, MAPPING_FIRST_FOOTER
    bundle_dir, reference = free_bundle(tmp_path)
    bundle = ShapeBundle.load(bundle_dir, "Easy")
    case, rules = case_for("Easy", "csv")
    one_shelf = {book: sorted(case.facts["shelves"])[0] for book in case.facts["books"]}
    plain = "<think>long reasoning</think>\n- Shelf S1 holds too many books (Rule 2). Move some books."
    model = FakeLLM([with_mapping(placements_answer(case, reference, one_shelf), reference), plain,
                     with_mapping(placements_answer(case, reference), reference)])
    cfg = config(tmp_path / "out")
    cfg["feedback"].update(mode="raw", footer=LOOP2_FOOTER, verbalizer={"model": "thinking"})
    result = run_case(case, bundle, rules, cfg, gold_in_loop=False, client=model)
    verbalizer_call = model.calls[1]
    assert verbalizer_call["model"] == "thinking" and "sh:" in verbalizer_call["messages"][1]["content"]
    feedback = model.calls[2]["messages"][-1]["content"]
    assert feedback.startswith("- Shelf S1 holds too many books") and "<think>" not in feedback
    assert feedback.endswith(MAPPING_FIRST_FOOTER) and "sh:" not in feedback
    assert result["verbalizer_model"] == "thinking" and result["rounds"] == 2 and result["outcome"] == "solved"
    log = [json.loads(line) for line in (tmp_path / "out" / "stats_verbalizer.jsonl").read_text().splitlines()]
    assert len(log) == 1 and log[0]["fallback"] is False and log[0]["tokens"] == 15


def gold_placements_answer(case, shelves):
    """A gold placements-only answer: only the :storedOn triples, in the gold names."""
    lines = "".join(f":{book} :storedOn :{shelf} .\n" for book, shelf in sorted(shelves.items()))
    return f"```turtle\n@prefix : <{EX}> .\n{lines}```"


def test_gold_placements_prompt_has_no_mapping_and_asks_for_placements_only():
    from loop_pipeline.answer_loop.checking import gold_bundle
    from loop_pipeline.answer_loop.runner import GOLD_PLACEMENTS_ONLY, UNSOLVABLE_V3, make_prompt
    case, rules = case_for()
    bundle = replace(gold_bundle("Hard"), placements_only=True)
    prompt = make_prompt(rules, bundle.ontology.read_text(encoding="utf-8"), bundle, case)
    assert GOLD_PLACEMENTS_ONLY in prompt and UNSOLVABLE_V3 in prompt
    assert "### MAPPING" not in prompt and "Include every book and every shelf of the problem" not in prompt
    assert "SHACL shapes for this ontology" in prompt


def test_gold_placements_loop_checks_like_the_final_score(tmp_path):
    from loop_pipeline.answer_loop.checking import gold_bundle
    case, rules = case_for("Easy", "csv", "easy_001")
    if not case.expected_solvable:
        case, rules = case_for("Easy", "csv", "easy_002")
    solution = solve(case.facts)
    one_shelf = {book: sorted(case.facts["shelves"])[0] for book in solution}
    bundle = replace(gold_bundle("Easy"), placements_only=True)
    checker = AnswerChecker(bundle, case, defer_gold=True)
    # The loop check runs while the final score is deferred, and it rejects a crowded shelf and a missing book.
    assert not checker.gold_placements(gold_placements_answer(case, one_shelf))["conforms"]
    missing = dict(list(solution.items())[1:])
    assert not checker.gold_placements(gold_placements_answer(case, missing))["conforms"]
    assert checker.gold_placements(gold_placements_answer(case, solution))["conforms"]

    client = FakeLLM([gold_placements_answer(case, one_shelf), gold_placements_answer(case, solution)])
    cfg = config(tmp_path)
    from loop_pipeline.answer_loop.runner import LOOP2_FOOTER
    cfg["feedback"]["footer"] = LOOP2_FOOTER
    result = run_case(case, bundle, rules, cfg, check="gold", client=client)
    assert result["answer_content"] == "placements_only" and result["validator"] == "gold_shacl_placements"
    assert result["prompt_version"].endswith("_placements_only") and result["loop2_variant"] == "B"
    assert result["rounds"] == 2 and result["outcome"] == "solved" and result["loop_vs_gold"] == "both_pass"
    feedback = client.calls[1]["messages"][-1]["content"]
    assert "corrected placements" in feedback and "### MAPPING" not in feedback


def test_gold_answer_placements_needs_the_gold_check(tmp_path):
    from loop_pipeline.answer_loop import runner
    answer_file = tmp_path / "answer.txt"
    answer_file.write_text("UNSOLVABLE", encoding="utf-8")
    base = ["--difficulty", "Easy", "--answer-file", str(answer_file), "--output-dir", str(tmp_path),
            "--gold-answer", "placements"]
    with pytest.raises(SystemExit):
        runner.main(check="python", argv=base)
    output = runner.main(check="gold", argv=base + ["--prompt-ontology", "gold"])
    assert "_gold_shacl_placements_" in output.name


def restart_cfg(tmp_path, restarts, rounds=3):
    cfg = config(tmp_path)
    cfg["run"] = {"check": True, "max_rounds": rounds, "restarts": restarts}
    return cfg


def test_restart_starts_a_new_conversation_and_any_valid_answer_wins(tmp_path):
    rules = rules_for("Hard")
    case = next(c for c in ProblemCase.load("Hard", None, ("pv1",), rules) if c.expected_solvable)
    bundle = ShapeBundle.load(LOOP1 / "maki-chat" / "Hard", "Hard")
    model = FakeLLM(["no\nUNSOLVABLE", "no\nUNSOLVABLE", answer_for(case)])
    result = run_case(case, bundle, rules, restart_cfg(tmp_path, 2), gold_in_loop=True, client=model)
    assert result["outcome"] == "solved" and result["restarts"] == 2
    assert result["attempts"] == 2 and result["final_attempt"] == 2 and result["rounds_all_attempts"] == 3
    assert result["attempt_outcomes"] == ["unsolvable_wrong", "solved"]
    # the second attempt starts again from the problem: no earlier reply, no confirmation question
    assert [m["role"] for m in model.calls[2]["messages"]] == ["system", "user"]
    assert (tmp_path / "restart1_scripted_round1.txt").is_file()
    assert (tmp_path / "stats_restart1.jsonl").is_file()
    assert json.loads((tmp_path / "stats_restart1.jsonl").read_text().splitlines()[0])["restart_attempt"] == 1


def test_restarts_that_all_say_unsolvable_leave_unsolvable_and_stop_at_the_limit(tmp_path):
    rules = rules_for("Hard")
    case = next(c for c in ProblemCase.load("Hard", None, ("pv1",), rules) if not c.expected_solvable)
    bundle = ShapeBundle.load(LOOP1 / "maki-chat" / "Hard", "Hard")
    model = FakeLLM(["no\nUNSOLVABLE"] * 6)
    result = run_case(case, bundle, rules, restart_cfg(tmp_path, 2), gold_in_loop=True, client=model)
    assert result["outcome"] == "unsolvable_correct" and result["attempts"] == 3
    assert len(model.calls) == 6 and result["rounds_all_attempts"] == 6


def test_a_failed_restart_does_not_replace_a_settled_unsolvable(tmp_path):
    rules = rules_for("Hard")
    case = next(c for c in ProblemCase.load("Hard", None, ("pv1",), rules) if not c.expected_solvable)
    bundle = ShapeBundle.load(LOOP1 / "maki-chat" / "Hard", "Hard")
    wrong = "```turtle\n@prefix : <http://example.org/> .\n```"
    model = FakeLLM(["no\nUNSOLVABLE", "no\nUNSOLVABLE", wrong, wrong, wrong])
    result = run_case(case, bundle, rules, restart_cfg(tmp_path, 1), gold_in_loop=True, client=model)
    assert result["attempts"] == 2 and result["final_attempt"] == 1
    assert result["outcome"] == "unsolvable_correct"


def test_restarts_are_off_by_default_and_refused_with_a_saved_answer(tmp_path):
    rules = rules_for("Hard")
    case = next(c for c in ProblemCase.load("Hard", None, ("pv1",), rules) if not c.expected_solvable)
    bundle = ShapeBundle.load(LOOP1 / "maki-chat" / "Hard", "Hard")
    model = FakeLLM(["no\nUNSOLVABLE"] * 2)
    result = run_case(case, bundle, rules, config(tmp_path / "a"), gold_in_loop=True, client=model)
    assert result["restarts"] == 0 and "attempts" not in result and len(model.calls) == 2
    cfg = restart_cfg(tmp_path / "b", 1)
    cfg["run"]["answer_file"] = tmp_path / "x.txt"
    with pytest.raises(ValueError, match="restarts"):
        run_case(case, bundle, rules, cfg, gold_in_loop=True, client=FakeLLM([]))


def test_a_claim_proved_by_its_counts_needs_no_restart(tmp_path):
    rules, case = claim_case(solvable=False)
    series, first, second = series_topic_clash(case.facts)[0]
    reason = f"Series {series} has {first} and {second}, whose topics are not compatible (Rule 3 and Rule 7).\n\nUNSOLVABLE"
    bundle = ShapeBundle.load(LOOP1 / "maki-chat" / "Hard", "Hard")
    cfg = restart_cfg(tmp_path, 3)
    cfg["feedback"]["claim_check"] = "fallback"
    model = FakeLLM([reason] * 4)
    result = run_case(case, bundle, rules, cfg, gold_in_loop=True, client=model)
    assert result["outcome"] == "unsolvable_correct" and result["attempts"] == 1 and len(model.calls) == 1


def test_restarts_work_with_the_generated_shacl_too(tmp_path):
    rules = rules_for("Hard")
    case = next(c for c in ProblemCase.load("Hard", None, ("pv1",), rules) if c.expected_solvable)
    bundle = ShapeBundle.load(LOOP1 / "maki-chat" / "Hard", "Hard")
    model = FakeLLM(["no\nUNSOLVABLE", "no\nUNSOLVABLE", answer_for(case)])
    result = run_case(case, bundle, rules, restart_cfg(tmp_path, 1), gold_in_loop=False, client=model)
    assert result["attempts"] == 2 and result["loop_outcome"] == "solved" and result["outcome"] == "solved"


def test_strategy_is_added_after_the_problem_only_when_asked_and_gives_no_placement(tmp_path):
    from loop_pipeline.answer_loop.strategy import STRATEGY_TEXT
    rules = rules_for("Hard")
    case = next(c for c in ProblemCase.load("Hard", None, ("pv1",), rules) if c.expected_solvable)
    bundle = ShapeBundle.load(LOOP1 / "maki-chat" / "Hard", "Hard")
    assert not any(book in STRATEGY_TEXT for book in case.facts["books"]) and "on S" not in STRATEGY_TEXT
    model = FakeLLM([answer_for(case)])
    run_case(case, bundle, rules, config(tmp_path / "a"), gold_in_loop=True, client=model)
    assert STRATEGY_TEXT not in model.calls[0]["messages"][1]["content"]
    cfg = config(tmp_path / "b")
    cfg["prompt"] = {"strategy": True, "digest": True}
    model = FakeLLM([answer_for(case)])
    result = run_case(case, bundle, rules, cfg, gold_in_loop=True, client=model)
    user = model.calls[0]["messages"][1]["content"]
    assert user.startswith(case.text.rstrip()) and user.rstrip().endswith(STRATEGY_TEXT)
    assert user.index("Totals of this problem") < user.index(STRATEGY_TEXT)
    assert result["prompt_strategy"] is True and result["prompt_version"].endswith("_digest_strategy")


def test_one_confirmation_accepts_the_first_unsolvable_and_restarts_then_start_anew(tmp_path):
    rules = rules_for("Hard")
    cases = ProblemCase.load("Hard", None, ("pv1",), rules)
    unsolvable = next(c for c in cases if not c.expected_solvable)
    solvable = next(c for c in cases if c.expected_solvable)
    bundle = ShapeBundle.load(LOOP1 / "maki-chat" / "Hard", "Hard")
    cfg = config(tmp_path / "a")
    cfg["feedback"]["unsolvable_confirmations"] = 1
    model = FakeLLM(["no\nUNSOLVABLE"])
    result = run_case(unsolvable, bundle, rules, cfg, gold_in_loop=True, client=model)
    assert result["rounds"] == 1 and len(model.calls) == 1 and result["outcome"] == "unsolvable_correct"
    assert json.loads((tmp_path / "a" / "stats.jsonl").read_text().splitlines()[0])["stop_reason"] == "unsolvable_accepted"
    cfg = restart_cfg(tmp_path / "b", 3)
    cfg["feedback"]["unsolvable_confirmations"] = 1
    model = FakeLLM(["no\nUNSOLVABLE", "no\nUNSOLVABLE", answer_for(solvable)])
    result = run_case(solvable, bundle, rules, cfg, gold_in_loop=True, client=model)
    assert result["outcome"] == "solved" and result["rounds_all_attempts"] == 3 and len(model.calls) == 3
    assert result["unsolvable_confirmations"] == 1
    cfg = config(tmp_path / "c")
    cfg["feedback"]["unsolvable_confirmations"] = 0
    with pytest.raises(ValueError, match="1 or more"):
        run_case(unsolvable, bundle, rules, cfg, gold_in_loop=True, client=FakeLoopNever())


class FakeLoopNever:
    def __getattr__(self, name):
        raise AssertionError("no call expected")
