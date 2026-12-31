"""Offline tests for the Loop 1 improvements of 28 December 2026 (six switches under [gate])."""

import json
import sys
from pathlib import Path

import pytest
from rdflib import Graph

ROOT = Path(__file__).resolve().parents[1]
SHAPES = ROOT / "Shape synthesis loop"
sys.path.insert(0, str(SHAPES))

import case_examples  # noqa: E402
import gate_hints  # noqa: E402
import owl2shacl_gen  # noqa: E402
import property_check  # noqa: E402
import self_gate  # noqa: E402
import shape_loop  # noqa: E402

from test_component_ablation import FakeLLM  # noqa: E402
from test_self_gate_and_mapping import EASY, INVALID, VALID, example_section, full_reply  # noqa: E402

HEAD = """@prefix : <http://example.org/lib#> .
@prefix owl: <http://www.w3.org/2002/07/owl#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
@prefix sh: <http://www.w3.org/ns/shacl#> .
"""
ONTOLOGY = HEAD + """
:Book a owl:Class . :Shelf a owl:Class .
:Size a owl:Class ; owl:oneOf ( :Normal :Large ) .
:Normal a :Size . :Large a :Size .
:storedOn a owl:ObjectProperty ; rdfs:domain :Book ; rdfs:range :Shelf .
:bookSize a owl:ObjectProperty ; rdfs:domain :Book ; rdfs:range :Size .
:capacity a owl:DatatypeProperty ; rdfs:domain :Shelf ; rdfs:range xsd:integer .
"""
EXAMPLE = HEAD + """
:B1 a :Book ; :storedOn :S1 ; :bookSize :Large . :B2 a :Book ; :storedOn :S1 .
:S1 a :Shelf ; :capacity 2 .
"""
LOOSE = HEAD + ":X a sh:NodeShape ; sh:targetClass :Book ; sh:property [ sh:path :storedOn ; sh:minCount 1 ; sh:maxCount 1 ] ."
STRICT = HEAD + """
:X a sh:NodeShape ; sh:targetClass :Book ;
  sh:property [ sh:path :storedOn ; sh:minCount 1 ; sh:maxCount 1 ] ;
  sh:property [ sh:path :bookSize ; sh:maxCount 1 ; sh:in ( :Normal :Large ) ] .
:Y a sh:NodeShape ; sh:targetClass :Shelf ;
  sh:property [ sh:path :capacity ; sh:minCount 1 ; sh:maxCount 1 ; sh:minInclusive 0 ] .
"""


def questions(shacl, tmp_path, example=EXAMPLE, ontology=ONTOLOGY):
    path = tmp_path / "o.ttl"
    path.write_text(ontology, encoding="utf-8")
    shapes = Graph().parse(data=shacl, format="turtle")
    validator = self_gate.ShaclValidator(shacl, str(path), "light")
    found = property_check.open_questions(Graph().parse(data=ontology, format="turtle"), "http://example.org/lib#",
                                          [Graph().parse(data=example, format="turtle")],
                                          lambda g: self_gate.violated_constraints(validator, shapes, g))
    return {q["key"] for q in found}


# ---- idea 1: the "Properties" part

def test_changed_examples_that_the_shacl_accepts_become_questions(tmp_path):
    assert questions(LOOSE, tmp_path) == {"bookSize:two_values", "bookSize:unknown_value", "capacity:two_values",
                                          "capacity:negative", "capacity:missing"}


def test_no_question_when_the_shacl_rejects_every_change(tmp_path):
    assert questions(STRICT, tmp_path) == set()


def test_two_values_in_a_valid_example_need_no_question(tmp_path):
    example = EXAMPLE + ":B3 a :Book ; :storedOn :S2 ; :bookSize :Large, :Normal . :S2 a :Shelf ; :capacity 1 ."
    assert "bookSize:two_values" not in questions(LOOSE, tmp_path, example)


# ---- ideas 3 and 4: hints

def test_direction_hint_names_the_shape_and_the_corrected_pattern():
    shacl = HEAD + """:R3 a sh:NodeShape ; sh:targetClass :Shelf ; sh:description "Rule 3" ;
      sh:sparql [ sh:select "SELECT $this WHERE { $this :storedOn ?b . }" ] ."""
    hints = gate_hints.direction_hints(ONTOLOGY, shacl)
    assert len(hints) == 1
    assert ":R3 (Rule 3)" in hints[0] and "`?b :storedOn $this`" in hints[0]


def test_direction_hint_is_silent_for_the_right_direction_and_broken_turtle():
    shacl = HEAD + """:R3 a sh:NodeShape ; sh:targetClass :Shelf ;
      sh:sparql [ sh:select "SELECT $this WHERE { ?b :storedOn $this . }" ] ."""
    assert gate_hints.direction_hints(ONTOLOGY, shacl) == []
    assert gate_hints.direction_hints(ONTOLOGY, "this is not turtle") == []


def test_missing_a_before_functional_property_gets_the_corrected_line():
    text = HEAD + ":p a owl:ObjectProperty ;\n    rdfs:range :Shelf ;\n    owl:FunctionalProperty .\n"
    hint = "\n".join(gate_hints.turtle_hints(text))
    assert "line 8" in hint and "a owl:FunctionalProperty ." in hint


def test_correct_functional_property_gets_no_hint():
    text = HEAD + ":p a owl:ObjectProperty ,\n   owl:FunctionalProperty ;\n   rdfs:range :Shelf .\n:q a owl:FunctionalProperty ."
    assert gate_hints.turtle_hints(text) == []


def test_undeclared_standard_prefix_gets_the_line_to_add():
    hint = "\n".join(gate_hints.turtle_hints("@prefix : <http://e.org/#> .\n:p a owl:ObjectProperty ."))
    assert "@prefix owl: <http://www.w3.org/2002/07/owl#> ." in hint


@pytest.mark.parametrize("query, expected", [
    ("SELECT $this WHERE { $this :t ?a . FILTER NOT EXISTS { { ?a = ?b } UNION { ?a :p ?b } } }", "FILTER (?a != ?b)"),
    ("SELECT $this WHERE { ?a :p ?b . { ?a = ?b } }", "FILTER (?a = ?b)"),
    ("SELECT (?x) WHERE { ?x :p $this }", "SELECT ?x"),
    ("SELECT $this WHERE { FILTER (?a :p ?b) }", "FILTER EXISTS { ?a :p ?b }"),
    ("SELECT $this WHERE { FILTER (?a = ?b) UNION { ?a :p ?b } }", "own { ... }"),
])
def test_sparql_hint_names_the_mistake(query, expected):
    assert expected in "\n".join(gate_hints.sparql_hints(query))


def test_no_sparql_hint_for_a_correct_query():
    query = """SELECT $this (COUNT(?b) AS ?n) WHERE { ?b :storedOn $this . $this :capacity ?c .
      FILTER (?c = 3) { ?b :p ?d } UNION { ?d :p ?b } FILTER NOT EXISTS { ?b :q ?c } } GROUP BY $this"""
    assert gate_hints.sparql_hints(query) == []


def gate(tmp_path, ontology, shacl, **options):
    path = tmp_path / "o.ttl"
    path.write_text(ontology, encoding="utf-8")
    tests, _ = self_gate.parse_tests(example_section(), "Easy")
    return self_gate.self_gate(path, shacl, tests, "Easy", log=lambda *_: None, **options)


def test_turtle_feedback_has_the_lines_around_the_error_only_with_the_switch(tmp_path):
    broken = HEAD + ":p a owl:ObjectProperty ;\n    owl:FunctionalProperty .\n"
    old = gate(tmp_path, broken, LOOSE)
    new = gate(tmp_path, broken, LOOSE, syntax_hints=True)
    assert old["failed_stage"] == new["failed_stage"] == "ontology_syntax"
    assert "| " not in old["feedback"] and "corrected" not in old["feedback"]
    assert "7 |     owl:FunctionalProperty ." in new["feedback"] and "a owl:FunctionalProperty ." in new["feedback"]


def test_the_direction_hint_is_added_to_the_feedback_but_blocks_nothing(tmp_path):
    ontology, shacl = (EASY / "Ontology.ttl").read_text(encoding="utf-8"), (EASY / "SHACL.ttl").read_text(encoding="utf-8")
    assert gate(tmp_path, ontology, shacl, direction_check=True)["passed"]
    ns = self_gate.ontology_namespace(Graph().parse(data=ontology, format="turtle"))
    wrong = shacl + f"""
<{ns}Extra> a sh:NodeShape ; sh:targetClass <{ns}Shelf> ; sh:description "Rule 3" ;
  sh:sparql [ sh:select "SELECT (?x) WHERE {{ $this <{ns}storedOn> ?b . }}" ] ."""
    old, new = gate(tmp_path, ontology, wrong), gate(tmp_path, ontology, wrong, direction_check=True)
    assert old["failed_stage"] == new["failed_stage"] == "sparql_syntax"
    assert "Did you mean" in new["feedback"] and "Did you mean" not in old["feedback"]


# ---- idea 5: plain integers

def test_non_negative_integer_range_accepts_a_plain_integer_only_with_the_switch():
    from pyshacl import validate
    ontology = ONTOLOGY.replace("rdfs:range xsd:integer", "rdfs:range xsd:nonNegativeInteger")

    def ok(value, plain):
        data = Graph().parse(data=HEAD + f":S a :Shelf ; :capacity {value} .", format="turtle")
        shapes = Graph().parse(data=owl2shacl_gen.derive_shapes(ontology, plain_integers=plain), format="turtle")
        return validate(data, shacl_graph=shapes)[0]

    assert not ok("5", False)
    assert ok("5", True) and ok('"5"^^xsd:nonNegativeInteger', True)
    assert not ok("-5", True) and not ok('"five"', True)


# ---- idea 6: the best round

def test_an_unfocused_query_ranks_above_broken_turtle_and_below_a_shape_that_runs():
    def rank(stage):
        return shape_loop.round_rank({"passed": False, "failed_stage": stage}, 1)
    assert rank("ontology_syntax") < rank("sparql_syntax") < rank("sparql_focus") < rank("shacl_runtime")
    assert rank("self_tests") < rank("examples_missing") < rank("property_check")


# ---- ideas 1 and 2 in the loop

def loop_cfg(tmp_path, max_rounds=3, **gate_options):
    text = (SHAPES / "configs" / "self_gate.toml").read_text(encoding="utf-8")
    path = tmp_path / "c.toml"
    path.write_text(text, encoding="utf-8")
    cfg = shape_loop.load_config(path)
    cfg["input"]["rules_files"] = {d: SHAPES / "rules" / f"rules_{d.lower()}.txt" for d in ("Easy", "Medium", "Hard")}
    cfg["output"]["loop1_self_dir"] = tmp_path / "published"
    cfg["run"].update(naming="fixed", max_rounds=max_rounds, gate="self", fact_rules=False)
    cfg["gate"].update(own_mutations=False, **gate_options)
    return cfg


def run(tmp_path, replies, **options):
    client = FakeLLM(replies)
    out = tmp_path / "run"
    result = shape_loop.run_shape_loop(loop_cfg(tmp_path, **options), client, "scripted", "Easy", out,
                                       tmp_path / "stats.jsonl", {"experiment_id": "x", "naming": "fixed", "gate": "self"})
    rows = [json.loads(l) for l in (tmp_path / "stats.jsonl").read_text(encoding="utf-8").splitlines()]
    return result, client, rows, out


def without_rule_4_invalid():
    return full_reply().replace(f"#### Rule 4 invalid\n```turtle\n{INVALID[4]}\n```", "")


MISSING_ONLY = f"### TESTS\n#### Rule 4 invalid\n```turtle\n{INVALID[4]}\n```"


def test_missing_examples_are_asked_for_alone_and_added_to_the_kept_files(tmp_path):
    result, client, rows, out = run(tmp_path, [without_rule_4_invalid(), MISSING_ONLY], examples_separate=True)
    assert result["verified"] and result["rounds"] == 2
    assert [r["failed_stage"] for r in rows] == ["examples_missing", None]
    feedback = client.calls[1]["messages"][-1]["content"]
    assert "only the missing examples" in feedback and "Rule 4" in feedback
    tests = (out / "final" / "Tests.md").read_text(encoding="utf-8")
    assert tests.count("#### Rule 4 invalid") == 1 and tests.count("#### Rule 1 valid") == 1


def test_without_the_switch_a_missing_example_stops_the_round_as_before(tmp_path):
    result, _, rows, _ = run(tmp_path, [without_rule_4_invalid(), full_reply()])
    assert result["verified"] and rows[0]["failed_stage"] == "format"


def test_other_errors_are_reported_in_the_round_with_the_missing_example(tmp_path):
    reply = without_rule_4_invalid().replace(INVALID[3], VALID)
    _, client, rows, _ = run(tmp_path, [reply, full_reply()], examples_separate=True)
    assert rows[0]["failed_stage"] == "self_tests"
    feedback = client.calls[1]["messages"][-1]["content"]
    assert "Rule 3, your invalid example" in feedback and "no invalid example for Rule 4" in feedback


def test_after_a_partial_reply_the_model_sees_its_complete_files_again(tmp_path):
    still_wrong = MISSING_ONLY.replace(INVALID[4], VALID)
    _, client, _, _ = run(tmp_path, [without_rule_4_invalid(), still_wrong, full_reply()], examples_separate=True)
    shown = client.calls[2]["messages"][-2]["content"]
    assert "### ONTOLOGY" in shown and "### SHACL" in shown and shown.count("#### Rule 4 invalid") == 1


def test_a_reply_without_any_section_is_still_a_format_error(tmp_path):
    _, _, rows, _ = run(tmp_path, ["sorry", full_reply()], examples_separate=True)
    assert rows[0]["failed_stage"] == "format"


@pytest.fixture
def one_question(monkeypatch):
    """The property check always has the same open question."""
    question = {"key": "bookSize:two_values", "text": "a :Book with two values of :bookSize", "turtle": ":B a :Book ."}
    monkeypatch.setattr(property_check, "open_questions", lambda *a, **k: [question])


def test_unchanged_files_answer_the_property_question_with_allowed(tmp_path, one_question):
    result, client, rows, _ = run(tmp_path, [full_reply(), full_reply()], property_check=True)
    assert result["verified"] and [r["failed_stage"] for r in rows] == ["property_check", None]
    assert "two values of :bookSize" in client.calls[1]["messages"][-1]["content"]


def test_changed_files_that_still_accept_it_are_asked_a_second_time_and_no_more(tmp_path, one_question):
    replies = [full_reply(), full_reply().replace("### SHACL\n```turtle\n", "### SHACL\n```turtle\n# 1\n"),
               full_reply().replace("### SHACL\n```turtle\n", "### SHACL\n```turtle\n# 2\n")]
    result, _, rows, _ = run(tmp_path, replies, property_check=True)
    assert result["verified"] and [r["failed_stage"] for r in rows] == ["property_check", "property_check", None]


def test_open_property_questions_do_not_reject_a_run_when_the_rounds_are_used_up(tmp_path, one_question):
    result, _, _, out = run(tmp_path, [full_reply(), "sorry"], max_rounds=2, property_check=True)
    status = json.loads((out / "final" / "status.json").read_text(encoding="utf-8"))
    assert result["verified"] and status["verified"]
    assert status["open_property_questions"] == ["bookSize:two_values"]


def test_the_new_config_differs_from_the_old_one_only_in_the_six_switches():
    old, new = (shape_loop.load_config(SHAPES / "configs" / f"plan_{n}.toml")
                for n in ("JS_self_owl2shacl_clauses", "JS3_self_case_examples"))
    switches = {k: new["gate"].pop(k) for k in shape_loop.LOOP1_IDEAS}
    assert all(switches.values()) and not any(old["gate"].pop(k) for k in shape_loop.LOOP1_IDEAS)
    old["output"].pop("loop1_self_dir"), new["output"].pop("loop1_self_dir")
    assert old == new


# ---- a "value left out" example counts wherever it stands

def test_a_value_left_out_example_counts_when_it_is_the_only_or_the_first_one():
    rules = "### 5. Sizes\n- Every large book must be on an oversized shelf.\n- A shelf without a size is not oversized.\n"

    def problems(*labels):
        tests = [{"rule": 5, "valid": valid, "label": label, "turtle": ":a :b :c ."} for valid, label in labels]
        return self_gate.clause_problems(tests, rules, "Hard")

    assert problems((True, ""), (True, "value left out"), (False, "value left out")) == []
    assert problems((True, "value left out"), (True, ""), (False, "value left out"), (False, "")) == []
    assert len(problems((True, ""), (True, "value left out"), (False, ""))) == 1


# ---- an example per case of a rule ([gate] case_examples)

HARD = (SHAPES / "rules" / "rules_hard.txt").read_text(encoding="utf-8")
SAME = ":B1 :bookTopic :Bio . :B2 :bookTopic :Bio ."
CHILD = ":B1 :bookTopic :Bio . :B2 :bookTopic :Gen . :Gen :parent :Bio ."
SIBLINGS = ":B1 :bookTopic :Mol . :B2 :bookTopic :Gen . :Gen :parent :Bio . :Mol :parent :Bio ."
COUSINS = ":B1 :bookTopic :Opt . :B2 :bookTopic :Gen . :Gen :parent :Bio . :Opt :parent :Phy ."
NO_PARENTS = ":B1 :bookTopic :Bio . :B2 :bookTopic :Phy ."


def example(rule, valid, label, turtle):
    return {"rule": rule, "valid": valid, "label": label, "turtle": turtle}


def rule_3(near_miss=COUSINS, case_2=CHILD):
    return [example(3, True, "case 1", SAME), example(3, True, "case 2", case_2), example(3, True, "case 3", SIBLINGS),
            example(3, False, "near miss", near_miss)]


def test_the_cases_are_read_from_the_rules_text():
    cases = case_examples.rule_cases(HARD, [1, 2, 3, 4, 5, 6, 7])
    assert set(cases) == {3, 5, 6}
    assert [c["text"] for c in cases[3]] == ["they are the same topic", "one is the parent of the other", "they have the same parent"]
    assert [c["text"] for c in cases[5]] == ["Normal books may be stored on normal or oversized shelves."]
    assert case_examples.near_miss_rules(cases) == [3]


def test_the_prompt_lists_each_case_with_its_heading_only_with_the_switch():
    text = self_gate.instructions("Hard", "v2", rules=[1, 2, 3, 4, 5, 6, 7], clause_examples=True, case_rules_text=HARD)
    assert "#### Rule 3 valid (case 2)" in text and "one is the parent of the other" in text
    assert "#### Rule 3 invalid (near miss)" in text
    assert "case 2" not in self_gate.instructions("Hard", "v2", rules=[1, 2, 3, 4, 5, 6, 7], clause_examples=True)


def case_problems(tests):
    return case_examples.problems(tests, HARD, [3], HEAD)


def test_complete_case_examples_are_accepted():
    assert case_problems(rule_3()) == []


def test_a_missing_case_and_a_missing_near_miss_are_named():
    problems = "\n".join(case_problems(rule_3()[:2]))
    assert "case 3" in problems and "they have the same parent" in problems and "near miss" in problems
    assert "case 1" not in problems


def test_two_cases_with_the_same_example_are_sent_back():
    assert "same example" in "\n".join(case_problems(rule_3(case_2=SAME)))


def test_a_near_miss_must_use_the_properties_that_tell_the_cases_apart():
    problems = "\n".join(case_problems(rule_3(near_miss=NO_PARENTS)))
    assert "near miss" in problems and ":parent" in problems


def test_an_example_that_is_not_turtle_is_left_to_the_gate():
    assert case_problems(rule_3(near_miss="this is not turtle")) == []


# ---- property questions: instances without a type, values without a list

def test_an_untyped_instance_without_the_value_counts_as_allowed(tmp_path):
    example = HEAD + ":B1 :storedOn :S1 ; :bookSize :Large . :B2 :storedOn :S1 . :S1 :capacity 2 ."
    found = questions(LOOSE, tmp_path, example)
    assert "bookSize:missing" not in found and "capacity:missing" in found


def test_unknown_values_are_asked_about_when_the_ontology_has_no_list(tmp_path, monkeypatch):
    monkeypatch.setattr(sys.modules[__name__], "ONTOLOGY", ONTOLOGY.replace(" ; owl:oneOf ( :Normal :Large )", "")
                        .replace(":Normal a :Size . :Large a :Size .", ""))
    found = questions(LOOSE, tmp_path)
    assert "bookSize:unknown_value" in found and "storedOn:unknown_value" not in found


LARGE_NEEDS_OVERSIZED = HEAD + """
:X a sh:NodeShape ; sh:targetClass :Book ; sh:sparql [ sh:select "SELECT $this WHERE { $this <http://example.org/lib#bookSize> <http://example.org/lib#Large> }" ] .
"""
NORMAL_BOOK = HEAD + ":B1 a :Book ; :storedOn :S1 ; :bookSize :Normal . :S1 a :Shelf ; :capacity 2 ."


def test_a_second_value_rejected_for_another_reason_is_still_asked_about(tmp_path):
    assert "bookSize:two_values" in questions(LARGE_NEEDS_OVERSIZED, tmp_path, NORMAL_BOOK)


def test_a_limit_to_one_value_is_recognised_next_to_another_reason(tmp_path):
    limit = " :X sh:property [ sh:path :bookSize ; sh:maxCount 1 ] ."
    assert "bookSize:two_values" not in questions(LARGE_NEEDS_OVERSIZED + limit, tmp_path, NORMAL_BOOK)
    query = """ :Z a sh:NodeShape ; sh:targetClass :Book ; sh:sparql [ sh:select "SELECT $this WHERE { $this <http://example.org/lib#bookSize> ?a, ?b FILTER (?a != ?b) }" ] ."""
    assert "bookSize:two_values" not in questions(LARGE_NEEDS_OVERSIZED + query, tmp_path, NORMAL_BOOK)


SHARED_SIZE = ONTOLOGY.replace("( :Normal :Large )", "( :Normal :Large :Oversized )") + """
:Oversized a :Size .
:shelfSize a owl:ObjectProperty ; rdfs:domain :Shelf ; rdfs:range :Size .
"""
TWO_SIZES = HEAD + """:B1 a :Book ; :storedOn :S1 ; :bookSize :Large . :S1 a :Shelf ; :capacity 2 ; :shelfSize :Oversized .
:B2 a :Book ; :storedOn :S2 ; :bookSize :Normal . :S2 a :Shelf ; :capacity 2 ; :shelfSize :Normal ."""
IN_LIST = HEAD + """
:P a sh:NodeShape ; sh:targetClass :Book ; sh:property [ sh:path :bookSize ; sh:in ( :Normal :Large :Oversized ) ] .
:Q a sh:NodeShape ; sh:targetClass :Shelf ; sh:property [ sh:path :shelfSize ; sh:in ( :Normal :Large :Oversized ) ] .
"""


def test_a_value_that_only_another_property_uses_is_asked_about(tmp_path):
    found = questions(IN_LIST, tmp_path, TWO_SIZES, SHARED_SIZE)
    assert "bookSize:value_Oversized" in found and "shelfSize:value_Large" in found
    assert not {"bookSize:value_Large", "bookSize:value_Normal", "shelfSize:value_Normal"} & found


def test_no_question_when_each_property_has_its_own_list_of_values(tmp_path):
    exact = IN_LIST.replace(":bookSize ; sh:in ( :Normal :Large :Oversized )", ":bookSize ; sh:in ( :Normal :Large )") \
                   .replace(":shelfSize ; sh:in ( :Normal :Large :Oversized )", ":shelfSize ; sh:in ( :Normal :Oversized )")
    assert not {q for q in questions(exact, tmp_path, TWO_SIZES, SHARED_SIZE) if ":value_" in q}


def test_no_question_about_an_unused_value_that_belongs_to_one_property_only(tmp_path):
    assert not {q for q in questions(LOOSE, tmp_path, NORMAL_BOOK) if ":value_" in q}


def test_no_question_about_shared_things_that_have_properties_themselves(tmp_path):
    topics = ONTOLOGY + """
:Topic a owl:Class . :T1 a :Topic . :T2 a :Topic .
:bookTopic a owl:ObjectProperty ; rdfs:domain :Book ; rdfs:range :Topic .
:parent a owl:ObjectProperty ; rdfs:domain :Topic ; rdfs:range :Topic ."""
    example = NORMAL_BOOK + " :B1 :bookTopic :T1 . :T1 :parent :T2 ."
    assert not {q for q in questions(LOOSE, tmp_path, example, topics) if ":value_" in q}


def test_a_shared_value_is_asked_about_even_if_no_valid_example_uses_it(tmp_path):
    example = NORMAL_BOOK + " :S1 :shelfSize :Normal ."
    assert {"bookSize:value_Oversized", "shelfSize:value_Large"} <= questions(IN_LIST, tmp_path, example, SHARED_SIZE)


def test_a_listed_property_that_no_valid_example_uses_is_checked_too(tmp_path):
    example = HEAD + ":B1 a :Book ; :storedOn :S1 . :S1 a :Shelf ; :capacity 2 ."
    found = questions(IN_LIST, tmp_path, example, SHARED_SIZE)
    assert {"bookSize:value_Oversized", "shelfSize:value_Large", "bookSize:two_values"} <= found
    assert "bookSize:unknown_value" not in found and "bookSize:unknown_value" in questions(LOOSE, tmp_path, example)


def test_a_range_outside_the_model_s_own_terms_gives_no_list_of_values(tmp_path):
    ontology = ONTOLOGY.replace("rdfs:range :Size", "rdfs:range owl:Class") + " :kind a owl:ObjectProperty ; rdfs:range owl:Class ."
    assert not {q for q in questions(LOOSE, tmp_path, NORMAL_BOOK, ontology) if ":value_" in q}
