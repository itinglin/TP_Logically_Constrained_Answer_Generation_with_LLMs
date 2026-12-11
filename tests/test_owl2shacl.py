"""Offline tests for owl2shacl (shacl_from = "owl") and the single Loop 1 round cap."""

import json
import sys
from pathlib import Path

import pytest
from rdflib import Graph

ROOT = Path(__file__).resolve().parents[1]
SHAPES = ROOT / "Shape synthesis loop"
sys.path.insert(0, str(SHAPES))

import owl2shacl  # noqa: E402
import self_gate  # noqa: E402
import shape_loop  # noqa: E402
from prompts import build_prompt  # noqa: E402
from test_self_gate_and_mapping import example_section  # noqa: E402

# Rules 1 and 2 (Easy) are OWL axioms; Rules 3 and 4 need a join or counting: SPARQL.
ONTOLOGY = """@prefix : <http://example.org/bookshelf#> .
@prefix owl: <http://www.w3.org/2002/07/owl#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
:Book a owl:Class ; rdfs:label "Book" ; rdfs:comment "A book." ;
    rdfs:subClassOf [ a owl:Restriction ; owl:onProperty :bookTopic ;
                      owl:qualifiedCardinality "1"^^xsd:nonNegativeInteger ; owl:onClass :Topic ;
                      rdfs:comment "Rule 1" ] ,
                    [ a owl:Restriction ; owl:onProperty :storedOn ;
                      owl:cardinality "1"^^xsd:nonNegativeInteger ; rdfs:comment "Rule 2" ] .
:Shelf a owl:Class ; rdfs:label "Shelf" ; rdfs:comment "A shelf." .
:Topic a owl:Class ; rdfs:label "Topic" ; rdfs:comment "A topic." .
:bookTopic a owl:ObjectProperty ; rdfs:label "book topic" ; rdfs:comment "Topic of a book." ;
    rdfs:domain :Book ; rdfs:range :Topic .
:storedOn a owl:ObjectProperty ; rdfs:label "stored on" ; rdfs:comment "Shelf of a book." ;
    rdfs:domain :Book ; rdfs:range :Shelf .
:capacity a owl:DatatypeProperty , owl:FunctionalProperty ; rdfs:label "capacity" ;
    rdfs:comment "Most books a shelf holds." ; rdfs:domain :Shelf ; rdfs:range xsd:integer .
"""

SPARQL = '''@prefix : <http://example.org/bookshelf#> .
@prefix sh: <http://www.w3.org/ns/shacl#> .
:Rule3Shape a sh:NodeShape ; sh:targetClass :Shelf ; sh:description "Rule 3" ;
    sh:sparql [ sh:message "Rule 3: books of different topics on one shelf" ; sh:description "Rule 3" ;
        sh:select """PREFIX : <http://example.org/bookshelf#>
SELECT ?this WHERE { ?this a :Shelf . ?b1 :storedOn ?this ; :bookTopic ?t1 .
  ?b2 :storedOn ?this ; :bookTopic ?t2 . FILTER(?t1 != ?t2) }""" ] .
:Rule4Shape a sh:NodeShape ; sh:targetClass :Shelf ; sh:description "Rule 4" ;
    sh:sparql [ sh:message "Rule 4: capacity exceeded" ; sh:description "Rule 4" ;
        sh:select """PREFIX : <http://example.org/bookshelf#>
SELECT ?this WHERE { ?this a :Shelf ; :capacity ?cap .
  { SELECT ?this (COUNT(?b) AS ?n) WHERE { ?b :storedOn ?this } GROUP BY ?this } FILTER(?n > ?cap) }""" ] .
'''


def write_ontology(tmp_path, text=ONTOLOGY):
    path = tmp_path / "Ontology.ttl"
    path.write_text(text, encoding="utf-8")
    return path


def test_convert_turns_restrictions_into_rule_shapes():
    shapes, problems = owl2shacl.convert(Graph().parse(data=ONTOLOGY, format="turtle"))
    assert problems == []
    text = shapes.serialize(format="turtle")
    for term in ("sh:qualifiedMinCount", "sh:qualifiedMaxCount", "sh:minCount", "sh:maxCount", "sh:datatype"):
        assert term in text
    described = {str(o) for o in shapes.objects(None, owl2shacl.SH.description)}
    assert {"Rule 1", "Rule 2", "Ontology axiom"} <= described


def test_convert_reports_what_owl2shacl_cannot_convert():
    union = ONTOLOGY + ":Shelf rdfs:subClassOf [ owl:unionOf ( :Book :Topic ) ] .\n"
    _, problems = owl2shacl.convert(Graph().parse(data=union, format="turtle"))
    assert len(problems) == 1 and "SPARQL constraint" in problems[0]


def test_owl_mode_gate_passes_and_returns_the_merged_shacl(tmp_path):
    tests, _ = self_gate.parse_tests(example_section(), "Easy")
    report = self_gate.self_gate(write_ontology(tmp_path), SPARQL, tests, "Easy", log=lambda *_: None,
                                 shacl_from="owl")
    assert report["passed"], report.get("feedback")
    assert "Generated: owl2shacl" in report["shacl"] and "Rule 3" in report["shacl"]
    assert "qualifiedMaxCount" in report["shacl"]


def test_owl_mode_sends_core_constraints_back_to_the_ontology(tmp_path):
    hand = SPARQL + ":Extra a sh:NodeShape ; sh:targetClass :Book ; sh:property [ sh:path :storedOn ; sh:minCount 1 ] .\n"
    tests, _ = self_gate.parse_tests(example_section(), "Easy")
    report = self_gate.self_gate(write_ontology(tmp_path), hand, tests, "Easy", log=lambda *_: None,
                                 shacl_from="owl")
    assert report["failed_stage"] == "shacl_sparql_only"
    assert "sh:minCount" in report["feedback"] and "OWL axioms" in report["feedback"]


def test_owl_mode_rule_without_axiom_or_sparql_fails_coverage(tmp_path):
    no_rule2 = ONTOLOGY.replace('rdfs:comment "Rule 2"', 'rdfs:comment "storage"')
    tests, _ = self_gate.parse_tests(example_section(), "Easy")
    report = self_gate.self_gate(write_ontology(tmp_path, no_rule2), SPARQL, tests, "Easy", log=lambda *_: None,
                                 shacl_from="owl")
    assert report["failed_stage"] == "rule_coverage" and "Rule 2" in report["problems"][0]
    assert "OWL restriction" in report["problems"][0]


def test_owl_prompt_asks_for_axioms_and_sparql_only():
    rules = (SHAPES / "rules" / "rules_hard.txt").read_text(encoding="utf-8")
    concepts = json.loads((SHAPES / "concepts_hard.json").read_text(encoding="utf-8"))
    owl, _ = build_prompt(rules, concepts, "free", False, "Hard", with_mapping=False, shacl_from="owl")
    llm, _ = build_prompt(rules, concepts, "free", False, "Hard", with_mapping=False)
    assert "owl2shacl" in owl and "No owl:Restriction" not in owl and "only what OWL cannot express" in owl
    assert "No owl:Restriction" in llm and "owl2shacl" not in llm


def test_shape_loop_owl_mode_publishes_merged_and_sparql_shacl(tmp_path):
    from test_component_ablation import FakeLLM
    reply = (f"### ONTOLOGY\n```turtle\n{ONTOLOGY}\n```\n### SHACL\n```turtle\n{SPARQL}\n```\n"
             + example_section())
    cfg = {
        "llm": {"model": ["scripted"], "temperature": 0.2},
        "input": {"rules_files": {"Easy": SHAPES / "rules" / "rules_easy.txt"}},
        "run": {"difficulties": ["Easy"], "max_rounds": 2, "naming": "fixed", "fact_rules": False,
                "gate": "self", "shacl_from": "owl", "repeats": 1, "history": "last", "unstick_temperature": 0},
        "gate": {"seeds": 1, "inference": "light", "jobs": 1, "meta_shacl": True, "keep_test_files": False,
                 "seed_base": 1000},
        "output": {"results_dir": tmp_path / "results", "loop1_dir": tmp_path / "gold",
                   "loop1_self_dir": tmp_path / "self", "loop1_syntax_dir": tmp_path / "syntax"},
    }
    result = shape_loop.run_shape_loop(cfg, FakeLLM([reply]), "scripted", "Easy", tmp_path / "run",
                                       tmp_path / "log.jsonl", {"experiment_id": "x", "repeat": 1})
    published = Path(result["published_dir"])
    assert result["verified"] and (published / "SHACL_sparql.ttl").read_text(encoding="utf-8").strip() == SPARQL.strip()
    assert "Generated: owl2shacl" in (published / "SHACL.ttl").read_text(encoding="utf-8")
    status = json.loads((published / "status.json").read_text(encoding="utf-8"))
    assert status["shacl_from"] == "owl" and status["max_rounds"] == 2


def test_loop1_round_cap_is_the_same_for_every_run(tmp_path):
    config = SHAPES / "configs" / "self_gate_hard_4models.toml"
    cfg = shape_loop.load_config(config)
    assert cfg["run"]["max_rounds"] == shape_loop.LOOP1_MAX_ROUNDS and cfg["run"]["shacl_from"] == "owl"
    other = tmp_path / "other.toml"
    other.write_text(config.read_text(encoding="utf-8").replace("[run]\n", "[run]\nmax_rounds = 8\n"),
                     encoding="utf-8")
    with pytest.raises(ValueError, match="one round cap"):
        shape_loop.load_config(other)


def test_integer_subtype_range_becomes_integer_with_bounds():
    # A plain Turtle number is xsd:integer, so the range xsd:nonNegativeInteger must not become
    # sh:datatype xsd:nonNegativeInteger alone (it would reject 5): it becomes
    # sh:or (xsd:integer, xsd:nonNegativeInteger) plus sh:minInclusive 0.
    import pyshacl
    ontology = ONTOLOGY.replace("rdfs:range xsd:integer", "rdfs:range xsd:nonNegativeInteger")
    shapes, problems = owl2shacl.convert(Graph().parse(data=ontology, format="turtle"))
    assert problems == []
    shape = next(shapes.subjects(owl2shacl.SH.minInclusive, None))
    assert (shape, owl2shacl.SH.datatype, None) not in shapes   # only inside sh:or, never alone
    assert (shape, owl2shacl.SH["or"], None) in shapes
    prefix = "@prefix : <http://example.org/bookshelf#> .\n"
    prefix += "@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .\n"
    for value, expected in (("5", True), ("0", True), ('"5"^^xsd:nonNegativeInteger', True),
                            ("-1", False), ('"5"', False)):
        data = Graph().parse(data=prefix + f":S1 :capacity {value} .", format="turtle")
        conforms, _, _ = pyshacl.validate(data, shacl_graph=shapes)
        assert conforms is expected, value
