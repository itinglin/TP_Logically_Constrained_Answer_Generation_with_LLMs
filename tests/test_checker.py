"""Tests for checker.py, verbalizer.py and problems.py.   Run:  python -m pytest -q tests"""
import sys
from pathlib import Path

import pytest
from rdflib import Graph

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from checker import check, shacl_check  # noqa: E402
from problems import PROBLEMS, is_solvable  # noqa: E402
from loop_pipeline.verbalizer import verbalize  # noqa: E402

P1 = PROBLEMS["problem1"]
VALID_P1 = """@prefix : <http://example.org/bookshelf#> .
:B1 a :Book ; :bookTopic :Biology ; :storedOn :S1 .
:B2 a :Book ; :bookTopic :Biology ; :storedOn :S1 .
:B3 a :Book ; :bookTopic :Chemistry ; :storedOn :S2 .
:B4 a :Book ; :bookTopic :Chemistry ; :storedOn :S2 .
:B5 a :Book ; :bookTopic :Physics ; :storedOn :S3 .
:S1 a :Shelf ; :shelfTopic :Biology ; :capacity 2 .
:S2 a :Shelf ; :shelfTopic :Chemistry ; :capacity 2 .
:S3 a :Shelf ; :shelfTopic :Physics ; :capacity 2 .
:Biology a :Topic . :Chemistry a :Topic . :Physics a :Topic .
"""


def answer(old, new):
    """VALID_P1 with one change, wrapped in a Markdown fence like many model answers."""
    assert old in VALID_P1
    return "```turtle\n" + VALID_P1.replace(old, new) + "```"


def rules(result):
    return {v["rule"] for v in result["violations"]}


# ---------------------------------------------------------------- shacl.ttl on the existing test files

@pytest.mark.parametrize("file, expected", [
    ("Baseline_test.ttl", set()),
    ("Book_no_topic.ttl", {"Rule 1"}),
    ("Book_stored_twice.ttl", {"Rule 2"}),
    ("book_shelf_topic_mismatch.ttl", {"Rule 3"}),
    ("capacity_exceeded.ttl", {"Rule 4"}),
])
def test_shacl_on_existing_test_files(file, expected):
    violations, _ = shacl_check(Graph().parse(ROOT / "tests" / file))
    assert {v["rule"] for v in violations} == expected


def test_shacl_messages_name_the_values():
    violations, _ = shacl_check(Graph().parse(ROOT / "tests" / "capacity_exceeded.ttl"))
    assert violations[0]["message"].endswith("shelf shelf1 holds 3 books, but its capacity is 2.")


# ---------------------------------------------------------------- checker.check()

def test_valid_solution_passes():
    assert check(VALID_P1, P1)["conforms"]


def test_missing_prefix_is_repaired():
    no_prefix = VALID_P1.replace("@prefix : <http://example.org/bookshelf#> .\n", "")
    assert check(no_prefix, P1)["conforms"]


def test_parse_error():
    result = check(":B1 :storedOn", P1)
    assert rules(result) == {"Turtle syntax"} and result["raw_report"] == ""


def test_unsolvable_answer():
    assert check("**UNSOLVABLE**", P1)["unsolvable"]


def test_changed_capacity_is_caught():          # gemma4-26b on problem2: S5 capacity 3 -> 4
    result = check(answer(":S1 a :Shelf ; :shelfTopic :Biology ; :capacity 2",
                          ":S1 a :Shelf ; :shelfTopic :Biology ; :capacity 3"), P1)
    assert any(v["source"] == "compare" and v["focus"] == "S1" and "capacity 2" in v["message"]
               for v in result["violations"])


def test_changed_book_topic_is_caught():        # ministral-3-14b on problem2: B14 topic changed
    result = check(answer(":B5 a :Book ; :bookTopic :Physics",
                          ":B5 a :Book ; :bookTopic :Chemistry"), P1)
    assert any(v["source"] == "compare" and v["focus"] == "B5" for v in result["violations"])


def test_missing_book_is_caught():
    result = check(answer(":B5 a :Book ; :bookTopic :Physics ; :storedOn :S3 .", ""), P1)
    assert any("missing: B5." in v["message"] for v in result["violations"])


def test_invented_shelf_is_caught():
    result = check(answer(":storedOn :S3 .", ":storedOn :S9 ."), P1)
    assert any("not shelves of this problem: S9." in v["message"] for v in result["violations"])


def test_wrong_namespace_is_one_clear_violation():
    result = check(VALID_P1.replace("bookshelf#", "library#"), P1)
    assert len(result["violations"]) == 1 and "namespace" in result["violations"][0]["message"]


def test_string_capacity_rule4():               # llama-3.3-70b on problem3: :capacity "3"
    result = check(answer(":S1 a :Shelf ; :shelfTopic :Biology ; :capacity 2",
                          ':S1 a :Shelf ; :shelfTopic :Biology ; :capacity "2"'), P1)
    assert rules(result) == {"Rule 4"}


def test_capacity_exceeded_rule4():
    result = check(answer(":B3 a :Book ; :bookTopic :Chemistry ; :storedOn :S2",
                          ":B3 a :Book ; :bookTopic :Chemistry ; :storedOn :S1"), P1)
    assert any("holds 3 books, but its capacity is 2" in v["message"] for v in result["violations"])


def test_topic_mismatch_rule3():
    result = check(answer(":B5 a :Book ; :bookTopic :Physics ; :storedOn :S3",
                          ":B5 a :Book ; :bookTopic :Physics ; :storedOn :S2"), P1)
    assert "Rule 3" in rules(result)


# ---------------------------------------------------------------- verbalizer + problems

def test_verbalizer_modes():
    result = check(answer(":B3 a :Book ; :bookTopic :Chemistry ; :storedOn :S2",
                          ":B3 a :Book ; :bookTopic :Chemistry ; :storedOn :S1"), P1)
    detailed = verbalize(result, "detailed")
    assert "[Rule 4]" in detailed and "S1 holds 3 books" in detailed
    assert "Validation Report" in verbalize(result, "raw")
    assert verbalize(check(VALID_P1, P1)) == "Your solution satisfies all rules."


def test_is_solvable():
    assert [is_solvable(PROBLEMS[p]) for p in ("problem1", "problem2", "problem3")] == [True, False, True]
