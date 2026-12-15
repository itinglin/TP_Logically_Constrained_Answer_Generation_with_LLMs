"""Offline tests for the problem-text consistency check of Loop 2 in the model's own vocabulary."""

import re
from dataclasses import replace

import pytest
from rdflib import Graph, Namespace

from Problem_instance_generator.solver import solve
from loop_pipeline.answer_loop.checking import AnswerChecker, gold_bundle
from loop_pipeline.answer_loop.consistency import consistency_violations
from loop_pipeline.answer_loop.problems import PIPELINE, VARIANTS, ProblemCase
from loop_pipeline.answer_loop.vocabulary import Vocabulary
from loop_pipeline.instances import solution_to_turtle

OWN = "http://example.org/library#"
# A free-naming vocabulary that shares no property or class name with the gold schema
RENAME = {"storedOn": "placedOn", "capacity": "maxBooks", "bookTopic": "about", "isRare": "rareFlag",
          "bookSize": "format", "shelfSize": "shelfFormat", "collection": "belongsTo", "series": "partOf",
          "Book": "Volume", "Shelf": "Rack"}
RULES = (PIPELINE / "pipeline_input" / "rules_hard.txt").read_text(encoding="utf-8")


def case_for(variant="pv1", case_id="hard_001"):
    case, = ProblemCase.load("Hard", [case_id], (variant,), RULES)
    return case


def own_turtle(case):
    """A correct solution, written in the own vocabulary (PV2c: invented book IDs)."""
    turtle = solution_to_turtle(case.facts, solve(case.facts)).replace("http://example.org/bookshelf#", OWN)
    for gold, own in RENAME.items():
        turtle = re.sub(rf":{gold}\b", f":{own}", turtle)
    return turtle.replace(":anonymous_", ":Copy_")


def issues_for(case, turtle):
    graph = Graph().parse(data=turtle, format="turtle")
    return [v["message"] for v in consistency_violations(graph, case.facts, case.variant == "pv2c")]


@pytest.mark.parametrize("variant", VARIANTS)
@pytest.mark.parametrize("case_id", ["hard_001", "hard_003", "hard_005"])
def test_a_correct_answer_in_own_names_passes(variant, case_id):
    case = case_for(variant, case_id)
    if not case.expected_solvable:
        pytest.skip("unsolvable case")
    assert issues_for(case, own_turtle(case)) == []


def test_placement_in_the_other_direction_is_found():
    case = case_for()
    turtle = re.sub(r":(B\d+) (.*?):placedOn :(S\d+) \.", r":\1 \2:about :Dummy__ .\n:\3 :holds :\1 .",
                    own_turtle(case), flags=re.S)
    turtle = turtle.replace(" ;\n    :about :Dummy__ .", " .")
    assert issues_for(case, turtle) == []


def test_invented_ids_are_reported():
    case = case_for()
    turtle = re.sub(r":B(\d+)\b", r":Book\1", own_turtle(case))
    turtle = re.sub(r":S(\d+)\b", r":Shelf\1", turtle)
    issues = issues_for(case, turtle)
    assert "Book B1 of the problem is missing from your answer." in issues
    assert "Shelf S1 of the problem is missing from your answer." in issues
    assert any(m.startswith("Book1 is not a book of this problem") for m in issues)
    assert any(m.startswith("Shelf1 is not a shelf of this problem") for m in issues)


def test_missing_book_and_unplaced_book_are_reported():
    case = case_for()
    turtle = own_turtle(case)
    without_b12 = re.sub(r":B12 a :Volume ;.*?\.\n", "", turtle, flags=re.S)
    assert "Book B12 of the problem is missing from your answer." in issues_for(case, without_b12)
    unplaced = re.sub(r"(:B12 a :Volume ;.*?) ;\n    :placedOn :S\d+ \.", r"\1 .", turtle, flags=re.S)
    assert "B12 is not assigned to any shelf of the problem. Assign every book to a shelf." in issues_for(case, unplaced)


def test_empty_graph_is_reported():
    case = case_for()
    assert issues_for(case, f"@prefix : <{OWN}> .")[0].startswith("Your answer graph is empty.")


def test_miscopied_values_are_reported():
    case = case_for()   # hard_001: S1 capacity 5, B1 topic Physics, rare false
    turtle = own_turtle(case).replace(":S1 a :Rack ;\n    :maxBooks 5", ":S1 a :Rack ;\n    :maxBooks 9")
    assert "S1: your answer states 9, but the problem gives 5." in issues_for(case, turtle)
    turtle = own_turtle(case).replace(":about :Physics ;\n    :rareFlag false", ":about :Optics ;\n    :rareFlag true")
    issues = issues_for(case, turtle)
    assert "B1: the problem gives Physics, which your answer does not state for B1." in issues
    assert "B1: your answer states a true value, but the problem states rare false." in issues
    dropped = re.sub(r"(:S1 a :Rack ;)\n    :maxBooks 5 ;", r"\1", own_turtle(case))
    assert "S1: the problem gives 5, which your answer does not state." in issues_for(case, dropped)


def test_unstated_size_or_collection_is_reported_but_restated_defaults_pass():
    case = case_for()   # hard_001: B1 has no stated size
    assert "size" not in case.facts["books"]["B1"]
    shelf = next(s for s, attrs in case.facts["shelves"].items() if "collection" not in attrs)
    large = own_turtle(case) + ":B1 :format :Large .\n"
    assert "B1: your answer states Large, which the problem does not give for B1." in issues_for(case, large)
    special = own_turtle(case) + f":{shelf} :belongsTo :Special .\n"
    assert f"{shelf}: your answer states Special, which the problem does not give for {shelf}." in issues_for(case, special)
    defaults = own_turtle(case) + f":B1 :format :Normal .\n:{shelf} :belongsTo :General .\n"
    assert issues_for(case, defaults) == []
    # A class name of the model's own ontology is no stated value
    typed = own_turtle(case) + f":{shelf} a :SpecialShelf .\n"
    assert not any("Special, which the problem" in m for m in issues_for(case, typed))


def test_pv2c_books_are_matched_by_profile():
    case = case_for("pv2c")
    turtle = own_turtle(case)
    copies = re.findall(r":Copy_\d+ a :Volume ;.*?\.\n", turtle, flags=re.S)
    fewer = turtle.replace(copies[0], "")
    assert any(m.startswith("Missing 1 book(s) of the problem") for m in issues_for(case, fewer))
    extra = turtle + copies[0].replace(":Copy_", ":Extra_")
    assert any("does not match any remaining book" in m for m in issues_for(case, extra))


def own_checker(case, consistency_check):
    bundle = replace(gold_bundle("Hard"), mapping_source="own", vocabulary=Vocabulary(Namespace(OWN), {}),
                     consistency_check=consistency_check)
    return AnswerChecker(bundle, case)


def test_answer_checker_reports_consistency_like_shacl_and_can_be_turned_off():
    case = case_for()
    invented = re.sub(r":B1\b", ":Book1", own_turtle(case))
    answer = f"```turtle\n{invented}```"
    with_check = own_checker(case, True).generated(answer)
    assert not with_check["conforms"]
    assert with_check["n_consistency_violations"] > 0
    assert {v["rule"] for v in with_check["violations"]} >= {"Problem IDs"}
    without = own_checker(case, False).generated(answer)
    assert "n_consistency_violations" not in without
    assert not any(v["source"] == "consistency" for v in without["violations"])
