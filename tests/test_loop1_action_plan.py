"""Offline tests for the Loop 1 action plan: prompt v2, own-ontology mutations, per-rule trust."""

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SHAPES = ROOT / "Shape synthesis loop"
sys.path.insert(0, str(SHAPES))
sys.path.insert(0, str(ROOT))

import self_gate  # noqa: E402
from prompts import build_prompt, parse_reply  # noqa: E402
import loop1_decision  # noqa: E402
from test_self_gate_and_mapping import EASY, example_section  # noqa: E402

RULES = (SHAPES / "rules" / "rules_hard.txt").read_text(encoding="utf-8")
CONCEPTS = json.loads((SHAPES / "concepts_hard.json").read_text(encoding="utf-8"))

ONTOLOGY = """@prefix : <http://example.org/bookshelf#> .
@prefix owl: <http://www.w3.org/2002/07/owl#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
:Book a owl:Class . :Shelf a owl:Class . :Topic a owl:Class . :BookSize a owl:Class . :Collection a owl:Class .
:bookTopic a owl:ObjectProperty ; rdfs:domain :Book ; rdfs:range :Topic .
:storedOn a owl:ObjectProperty ; rdfs:domain :Book ; rdfs:range :Shelf .
:bookSize a owl:ObjectProperty ; rdfs:domain :Book ; rdfs:range :BookSize .
:capacity a owl:DatatypeProperty ; rdfs:domain :Shelf ; rdfs:range xsd:integer .
:Normal a owl:NamedIndividual, :BookSize . :Large a owl:NamedIndividual, :BookSize .
:Special a owl:NamedIndividual, :Collection .
"""
STRICT = """@prefix : <http://example.org/bookshelf#> .
@prefix sh: <http://www.w3.org/ns/shacl#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
:BookShape a sh:NodeShape ; sh:targetClass :Book ; sh:description "Rule 1" ;
    sh:property [ sh:path :bookTopic ; sh:minCount 1 ; sh:maxCount 1 ; sh:class :Topic ; sh:nodeKind sh:IRI ] ;
    sh:property [ sh:path :storedOn ; sh:minCount 1 ; sh:maxCount 1 ; sh:class :Shelf ; sh:nodeKind sh:IRI ] ;
    sh:property [ sh:path :bookSize ; sh:maxCount 1 ; sh:in ( :Normal :Large ) ] .
:ShelfShape a sh:NodeShape ; sh:targetClass :Shelf ; sh:description "Rule 4" ;
    sh:property [ sh:path :capacity ; sh:minCount 1 ; sh:maxCount 1 ; sh:datatype xsd:integer ] .
"""
LENIENT = """@prefix : <http://example.org/bookshelf#> .
@prefix sh: <http://www.w3.org/ns/shacl#> .
:BookShape a sh:NodeShape ; sh:targetClass :Book ; sh:description "Rule 1" ;
    sh:property [ sh:path :bookTopic ; sh:minCount 1 ] .
:ShelfShape a sh:NodeShape ; sh:targetClass :Shelf ; sh:description "Rule 4" ;
    sh:property [ sh:path :capacity ; sh:minCount 1 ] .
"""
VALID = """:B1 a :Book ; :bookTopic :Physics ; :storedOn :S1 ; :bookSize :Large .
:S1 a :Shelf ; :capacity 2 .
:Physics a :Topic ."""


def mutations_for(shacl, tmp_path):
    onto = tmp_path / "Ontology.ttl"
    onto.write_text(ONTOLOGY, encoding="utf-8")
    from rdflib import Graph
    ontology = Graph().parse(data=ONTOLOGY, format="turtle")
    data = Graph().parse(data=ONTOLOGY.split(":Book a")[0] + VALID, format="turtle")
    mutants = self_gate.ontology_mutations(ontology, "http://example.org/bookshelf#", [data])
    validator = self_gate.ShaclValidator(shacl, str(onto), "light")
    shapes = Graph().parse(data=shacl, format="turtle")
    return {(m["property"], m["operator"]): self_gate.run_shapes(validator, shapes, m["graph"])[0] for m in mutants}


def test_prompt_v2_adds_checklist_plan_and_worked_example():
    v1, _ = build_prompt(RULES, CONCEPTS, "fixed", False, "Hard")
    v2, _ = build_prompt(RULES, CONCEPTS, "fixed", False, "Hard", prompt_version="v2")
    assert "### PLAN" not in v1 and "checklist" not in v1
    assert "### PLAN" in v2 and "sh:in" in v2 and "Rule 7, clause 2" in v2 and "ex:LoanLimitShape" in v2
    assert v2.index("### PLAN") < v2.rindex("### ONTOLOGY")


def test_prompt_v2_reply_with_a_plan_still_parses():
    reply = ("### PLAN\n| rule | class |\n|---|---|\n| Rule 4 | Shelf |\n"
             "### ONTOLOGY\n```turtle\nO\n```\n### SHACL\n```turtle\nS\n```\n")
    sections, problems = parse_reply(reply, "fixed", CONCEPTS)
    assert not problems and sections["shacl"] == "S" and sections["ontology"] == "O"


def test_self_gate_v2_instructions_ask_for_clause_and_property_examples():
    assert "clause" not in self_gate.instructions("Hard")
    assert "(clause 3)" in self_gate.instructions("Hard", "v2")


def test_own_mutations_are_rejected_by_strict_shapes(tmp_path):
    verdicts = mutations_for(STRICT, tmp_path)
    assert set(verdicts) == {("bookTopic", "literal_for_resource"), ("storedOn", "literal_for_resource"),
                             ("bookSize", "literal_for_resource"), ("bookSize", "outside_range"),
                             ("capacity", "string_for_typed")}
    assert all(conforms is False for conforms in verdicts.values())


def test_own_mutations_catch_lenient_shapes(tmp_path):
    verdicts = mutations_for(LENIENT, tmp_path)
    assert verdicts[("capacity", "string_for_typed")] is True       # accepted: the gap is found
    assert verdicts[("bookSize", "outside_range")] is True


def test_self_gate_with_own_mutations_still_passes_good_easy_shapes():
    tests, _ = self_gate.parse_tests(example_section(), "Easy")
    report = self_gate.self_gate(EASY / "Ontology.ttl", (EASY / "SHACL.ttl").read_text(encoding="utf-8"),
                                 tests, "Easy", log=lambda *_: None, own_mutations=True)
    assert report["passed"] and report["mutations"] and all(m["verdict"] == "OK" for m in report["mutations"])


def test_trusted_shacl_drops_only_the_failed_rules_shapes():
    text = loop1_decision.trusted_shacl(STRICT, {4})
    assert "ShelfShape" not in text and "BookShape" in text and "capacity" not in text


def test_focus_check_accepts_one_line_queries_with_a_hash_iri():
    """A one-line query whose PREFIX IRI ends in '#' uses $this; the '#' is not a comment."""
    import run_gate
    from rdflib import Graph
    shacl = '''@prefix : <http://example.org/bookshelf#> .
@prefix sh: <http://www.w3.org/ns/shacl#> .
:S a sh:NodeShape ; sh:targetClass :Shelf ; sh:description "Rule 4" ;
    sh:sparql [ a sh:SPARQLConstraint ; sh:select "PREFIX : <http://example.org/bookshelf#> SELECT $this WHERE { $this :capacity ?c . FILTER(?c < 0) }" ] .
'''
    g = Graph().parse(data=shacl, format="turtle")
    assert run_gate.sparql_focus_problems(g, "http://example.org/bookshelf#") == []
    no_this = shacl.replace("$this :capacity", "?s :capacity").replace("SELECT $this", "SELECT ?s")
    problems = run_gate.sparql_focus_problems(Graph().parse(data=no_this, format="turtle"), "http://example.org/bookshelf#")
    assert [p["kind"] for p in problems] == ["no_this"]


def test_self_gate_rejects_a_misspelled_standard_prefix():
    assert self_gate.wrong_standard_prefixes("@prefix rdf: <http://www.w3.org/1999-02-22-rdf-syntax-ns#> .", "ontology")
    assert not self_gate.wrong_standard_prefixes("@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .", "x")


def test_self_gate_finds_sh_paths_the_ontology_does_not_declare():
    from rdflib import Graph
    ontology = Graph().parse(data=ONTOLOGY.replace(":storedOn a owl:ObjectProperty ;", ":storedOn"), format="turtle")
    shapes = Graph().parse(data=STRICT, format="turtle")
    assert self_gate.undeclared_paths(shapes, ontology, "http://example.org/bookshelf#") == ["storedOn"]


def test_level2_examples_without_rule_9_parse_with_an_explicit_rule_list():
    text = "\n".join(f"#### Rule {n} {k}\n```turtle\n:B a :Book .\n```" for n in range(1, 8) for k in ("valid", "invalid"))
    assert self_gate.parse_tests(text, "Hard")[1]                       # Rule 9 is missing
    tests, problems = self_gate.parse_tests(text, "Hard", rules=[1, 2, 3, 4, 5, 6, 7])
    assert not problems and len(tests) == 14
    assert "Rule 9" not in self_gate.output_format("Hard", rules=[1, 2, 3, 4, 5, 6, 7])


def test_focus_check_accepts_question_mark_this():
    """?this and $this are the same SPARQL variable; pySHACL binds it either way."""
    import run_gate
    from rdflib import Graph
    shacl = '''@prefix : <http://example.org/bookshelf#> .
@prefix sh: <http://www.w3.org/ns/shacl#> .
:S a sh:NodeShape ; sh:targetClass :Shelf ; sh:description "Rule 4" ;
    sh:sparql [ a sh:SPARQLConstraint ; sh:select "PREFIX : <http://example.org/bookshelf#> SELECT ?this WHERE { ?this :capacity ?c . FILTER(?c < 0) }" ] .
'''
    assert run_gate.sparql_focus_problems(Graph().parse(data=shacl, format="turtle"), "http://example.org/bookshelf#") == []
