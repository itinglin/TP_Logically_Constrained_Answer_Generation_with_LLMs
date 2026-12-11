"""Offline tests for method 4 ([run] generation = "owl2shacl"): structural shapes derived from OWL axioms."""

import json
import sys
from pathlib import Path

import pytest
from rdflib import Graph, Literal, Namespace
from rdflib.collection import Collection
from rdflib.namespace import RDF, SH, XSD

ROOT = Path(__file__).resolve().parents[1]
SHAPES = ROOT / "Shape synthesis loop"
sys.path.insert(0, str(SHAPES))

import owl2shacl_gen  # noqa: E402
import shape_loop  # noqa: E402
from prompts import build_prompt  # noqa: E402
from test_component_ablation import FakeLLM  # noqa: E402
from test_self_gate_and_mapping import INVALID, VALID  # noqa: E402

EX = Namespace("http://example.org/bookshelf#")
PREFIXES = """@prefix : <http://example.org/bookshelf#> .
@prefix owl: <http://www.w3.org/2002/07/owl#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
"""
# a hand-written ontology with the axiom kinds the prompt asks for (several ways of saying them)
HARD_ONTOLOGY = PREFIXES + """
:Book a owl:Class ;
    rdfs:subClassOf [ a owl:Restriction ; owl:onProperty :bookTopic ;
                      owl:qualifiedCardinality "1"^^xsd:nonNegativeInteger ; owl:onClass :Topic ] ,
                    [ a owl:Restriction ; owl:onProperty :storedOn ; owl:minCardinality "1"^^xsd:nonNegativeInteger ] .
:Shelf a owl:Class ;
    rdfs:subClassOf [ a owl:Restriction ; owl:onProperty :capacity ; owl:cardinality "1"^^xsd:nonNegativeInteger ] ,
        [ a owl:Restriction ; owl:onProperty :capacity ;
          owl:allValuesFrom [ a rdfs:Datatype ; owl:onDatatype xsd:integer ;
                              owl:withRestrictions ( [ xsd:minInclusive 0 ] ) ] ] .
:Topic a owl:Class .
:BookSize a owl:Class ; owl:equivalentClass [ a owl:Class ; owl:oneOf ( :Normal :Large ) ] .
:ShelfSize a owl:Class ; owl:oneOf ( :Normal :Oversized ) .
:Normal a :BookSize , :ShelfSize . :Large a :BookSize . :Oversized a :ShelfSize .
:bookTopic a owl:ObjectProperty ; rdfs:domain :Book ; rdfs:range :Topic ; rdfs:comment "Rule 1: the topic of a book" .
:storedOn a owl:ObjectProperty , owl:FunctionalProperty ; rdfs:domain :Book ; rdfs:range :Shelf ;
    rdfs:comment "Rule 2: the shelf a book is stored on" .
:capacity a owl:DatatypeProperty ; rdfs:domain :Shelf ; rdfs:range xsd:integer ; rdfs:comment "Rule 4: capacity" .
:bookSize a owl:ObjectProperty , owl:FunctionalProperty ; rdfs:domain :Book ; rdfs:range :BookSize .
:shelfSize a owl:ObjectProperty , owl:FunctionalProperty ; rdfs:domain :Shelf ; rdfs:range :ShelfSize ;
    rdfs:comment "Rule 5: size of a shelf" .
:isRare a owl:DatatypeProperty , owl:FunctionalProperty ; rdfs:domain :Book ; rdfs:range xsd:boolean ;
    rdfs:comment "Rule 6: whether the book is rare" .
"""


def constraints(shapes, cls, prop):
    """{(sh:predicate, value)} of every property shape for prop in a node shape that targets cls."""
    out = set()
    for ns in shapes.subjects(SH.targetClass, cls):
        for ps in shapes.objects(ns, SH.property):
            if shapes.value(ps, SH.path) != prop:
                continue
            for p, o in shapes.predicate_objects(ps):
                if p == SH["in"]:
                    o = tuple(Collection(shapes, o))
                elif isinstance(o, Literal):
                    o = o.toPython()
                out.add((p, o))
    return out


@pytest.fixture(scope="module")
def derived():
    text = owl2shacl_gen.derive_shapes(HARD_ONTOLOGY)
    return text, Graph().parse(data=text, format="turtle")


def test_derivation_gives_the_structural_shapes(derived):
    _, g = derived
    topic = constraints(g, EX.Book, EX.bookTopic)
    assert {(SH.minCount, 1), (SH.maxCount, 1), (SH["class"], EX.Topic), (SH.nodeKind, SH.IRI)} <= topic
    stored = constraints(g, EX.Book, EX.storedOn)
    assert {(SH.minCount, 1), (SH.maxCount, 1), (SH["class"], EX.Shelf)} <= stored
    capacity = constraints(g, EX.Shelf, EX.capacity)
    assert {(SH.minCount, 1), (SH.maxCount, 1), (SH.datatype, XSD.integer), (SH.minInclusive, 0)} <= capacity
    size = constraints(g, EX.Book, EX.bookSize)   # owl:equivalentClass [ owl:oneOf ]: owl2shacl_extra
    assert (SH["in"], (EX.Normal, EX.Large)) in size and (SH.maxCount, 1) in size
    assert not any(p == SH.minCount for p, _ in size)   # optional
    shelf_size = constraints(g, EX.Shelf, EX.shelfSize)   # owl:oneOf on the range IRI: owl2shacl itself
    assert (SH["in"], (EX.Normal, EX.Oversized)) in shelf_size
    rare = constraints(g, EX.Book, EX.isRare)
    assert {(SH.datatype, XSD.boolean), (SH.maxCount, 1)} <= rare and not any(p == SH.minCount for p, _ in rare)


def test_derived_shapes_name_their_rule_and_say_they_are_derived(derived):
    text, g = derived
    assert ("Rule 4" in {str(d) for d in g.objects(None, SH.description)}
            and {(SH.description, "Rule 4")} <= constraints(g, EX.Shelf, EX.capacity))
    assert (SH.description, "Properties") in constraints(g, EX.Book, EX.bookSize)   # its comment names no rule
    messages = [str(m) for m in g.objects(None, SH.message)]
    assert messages and all(owl2shacl_gen.DERIVED_MARK in m for m in messages)
    assert text.count("# derived from the ontology (owl2shacl)") == len(set(g.subjects(SH.targetClass, None)))


def test_derived_shapes_accept_a_valid_answer_and_reject_structural_errors(derived):
    from pyshacl import validate
    _, shapes = derived

    def conforms(answer):
        data = Graph().parse(data=HARD_ONTOLOGY, format="turtle")
        data.parse(data=PREFIXES + answer, format="turtle")
        return validate(data, shacl_graph=shapes)[0]

    ok = ":B1 a :Book ; :bookTopic :Physics ; :storedOn :S1 ; :bookSize :Large .\n:S1 a :Shelf ; :capacity 0 .\n:Physics a :Topic .\n"
    assert conforms(ok)
    assert not conforms(ok.replace(":capacity 0", ":capacity -1"))
    assert not conforms(ok.replace(":capacity 0", ':capacity "3"'))
    assert not conforms(ok.replace(":bookSize :Large", ":bookSize :Oversized"))
    assert not conforms(ok.replace(":bookTopic :Physics", ':bookTopic "Physics"'))
    assert not conforms(ok.replace(":bookTopic :Physics ; ", ""))
    assert not conforms(ok.replace(":storedOn :S1", ":storedOn :S1 , :S2 . :S2 a :Shelf ; :capacity 1"))


def test_merge_keeps_the_llm_shacl_first_and_resolves_prefix_clashes(derived):
    text, _ = derived
    llm = ("@prefix : <http://other.example/ns#> .\n@prefix sh: <http://www.w3.org/ns/shacl#> .\n"
           ":Own a sh:NodeShape ; sh:targetClass :Thing ; sh:description \"Rule 3\" .\n")
    merged = owl2shacl_gen.merge(text, llm)
    assert merged.startswith(llm.rstrip()) and owl2shacl_gen.HEADER in merged
    g = Graph().parse(data=merged, format="turtle")
    other = Namespace("http://other.example/ns#")
    assert (other.Own, SH.targetClass, other.Thing) in g
    assert constraints(g, EX.Book, EX.bookTopic) == constraints(Graph().parse(data=text, format="turtle"),
                                                                EX.Book, EX.bookTopic)   # messages included
    assert owl2shacl_gen.merge("", llm) == llm


def test_merge_with_the_same_prefixes_adds_no_prefix_lines(derived):
    text, _ = derived
    llm = PREFIXES + "@prefix sh: <http://www.w3.org/ns/shacl#> .\n:X a sh:NodeShape ; sh:targetClass :Book .\n"
    merged = owl2shacl_gen.merge(text, llm)
    assert merged.count("@prefix : ") == 1 and merged.count("@prefix sh:") == 1
    Graph().parse(data=merged, format="turtle")


def test_feedback_note_only_when_a_derived_shape_is_shown():
    assert owl2shacl_gen.feedback_note("Rule 3 is MISSING.") == "Rule 3 is MISSING."
    note = owl2shacl_gen.feedback_note(f":B1: :Book :bookTopic: needs at least 1 value(s) ({owl2shacl_gen.DERIVED_MARK}'s OWL axioms)")
    assert "fix the OWL axiom in the ### ONTOLOGY section" in note


def test_prompt_asks_for_owl_axioms_instead_of_forbidding_them():
    rules = (SHAPES / "rules" / "rules_hard.txt").read_text(encoding="utf-8")
    concepts = json.loads((SHAPES / "concepts_hard.json").read_text(encoding="utf-8"))
    full, _ = build_prompt(rules, concepts, "fixed", False, "Hard", 2, prompt_version="v2")
    owl, _ = build_prompt(rules, concepts, "fixed", False, "Hard", 2, prompt_version="v2", generation="owl2shacl")
    assert "No owl:Restriction and no cardinalities" in full and "Properties as OWL axioms" not in full
    assert "No owl:Restriction and no cardinalities" not in owl
    assert "Properties as OWL axioms" in owl and "owl:FunctionalProperty" in owl and "owl:oneOf" in owl
    assert "### PLAN" in owl and "### EXAMPLES" in owl and "ex:LoanLimitShape" in owl
    assert "sh:property [ sh:path ex:loanLimit" not in owl   # the worked example has no structural SHACL
    v1, _ = build_prompt(rules, concepts, "free", False, "Hard", 3, generation="owl2shacl")
    assert "Properties as OWL axioms" in v1 and "### PLAN" not in v1


def test_load_config_validates_generation(tmp_path):
    cfg = shape_loop.load_config(SHAPES / "configs" / "plan_E_owl2shacl.toml")
    assert cfg["run"]["generation"] == "owl2shacl" and cfg["gate"]["level"] == 2
    assert shape_loop.load_config(SHAPES / "configs" / "plan_D_level2_v2.toml")["run"]["generation"] == "full"
    bad = tmp_path / "bad.toml"
    bad.write_text((SHAPES / "configs" / "plan_E_owl2shacl.toml").read_text(encoding="utf-8")
                   .replace('generation = "owl2shacl"', 'generation = "owl"'), encoding="utf-8")
    with pytest.raises(ValueError, match="generation"):
        shape_loop.load_config(bad)


# ---------------------------------------------------------------- a scripted Loop 1 run (Easy, gold gate level 2)

EASY_ONTOLOGY = PREFIXES + """
:Book a owl:Class ; rdfs:label "Book" ; rdfs:comment "A book." ;
    rdfs:subClassOf [ a owl:Restriction ; owl:onProperty :bookTopic ; owl:minCardinality "1"^^xsd:nonNegativeInteger ] ,
                    [ a owl:Restriction ; owl:onProperty :storedOn ; owl:minCardinality "1"^^xsd:nonNegativeInteger ] .
:Shelf a owl:Class ; rdfs:label "Shelf" ; rdfs:comment "A shelf." ;
    rdfs:subClassOf [ a owl:Restriction ; owl:onProperty :capacity ; owl:minCardinality "1"^^xsd:nonNegativeInteger ] ,
        [ a owl:Restriction ; owl:onProperty :capacity ;
          owl:allValuesFrom [ a rdfs:Datatype ; owl:onDatatype xsd:integer ; owl:withRestrictions ( [ xsd:minInclusive 0 ] ) ] ] .
:Topic a owl:Class ; rdfs:label "Topic" ; rdfs:comment "A topic." .
:bookTopic a owl:ObjectProperty , owl:FunctionalProperty ; rdfs:domain :Book ; rdfs:range :Topic ;
    rdfs:label "book topic" ; rdfs:comment "Rule 1: the topic of a book." .
:storedOn a owl:ObjectProperty , owl:FunctionalProperty ; rdfs:domain :Book ; rdfs:range :Shelf ;
    rdfs:label "stored on" ; rdfs:comment "Rule 2: the shelf a book is stored on." .
:capacity a owl:DatatypeProperty , owl:FunctionalProperty ; rdfs:domain :Shelf ; rdfs:range xsd:integer ;
    rdfs:label "capacity" ; rdfs:comment "Rule 4: the most books the shelf can hold." .
"""
# the LLM's own SHACL: only the numbered rules' cross-entity logic (Rules 1 and 2 come from the axioms)
EASY_SHACL = PREFIXES + """@prefix sh: <http://www.w3.org/ns/shacl#> .
:OneTopicPerShelf a sh:NodeShape ; sh:targetClass :Shelf ; sh:description "Rule 3, clause 1" ;
    sh:sparql [ a sh:SPARQLConstraint ; sh:description "Rule 3, clause 1" ;
        sh:message "The shelf holds books of different topics." ;
        sh:select \"\"\"
            PREFIX : <http://example.org/bookshelf#>
            SELECT $this WHERE { ?b1 :storedOn $this ; :bookTopic ?t1 . ?b2 :storedOn $this ; :bookTopic ?t2 .
                                 FILTER (?t1 != ?t2) }
        \"\"\" ] .
:Capacity a sh:NodeShape ; sh:targetClass :Shelf ; sh:description "Rule 4, clause 1" ;
    sh:sparql [ a sh:SPARQLConstraint ; sh:description "Rule 4, clause 1" ;
        sh:message "The shelf holds more books than its capacity." ;
        sh:select \"\"\"
            PREFIX : <http://example.org/bookshelf#>
            SELECT $this WHERE {
                $this :capacity ?cap .
                { SELECT $this (COUNT(?b) AS ?n) WHERE { ?b :storedOn $this } GROUP BY $this }
                FILTER (?n > ?cap)
            }
        \"\"\" ] .
"""


def easy_reply(ontology=EASY_ONTOLOGY, shacl=EASY_SHACL, header="### EXAMPLES"):
    blocks = []
    for rule in (1, 2, 3, 4):
        blocks.append(f"#### Rule {rule} valid\n```turtle\n{PREFIXES}{VALID}\n```")
        blocks.append(f"#### Rule {rule} invalid\n```turtle\n{PREFIXES}{INVALID[rule]}\n```")
    return (f"### ONTOLOGY\n```turtle\n{ontology}\n```\n### SHACL\n```turtle\n{shacl}\n```\n"
            f"{header}\n" + "\n".join(blocks))


def loop_cfg(tmp_path, gate="gold"):
    return {
        "llm": {"model": ["scripted"], "temperature": 0.2},
        "input": {"rules_files": {"Easy": SHAPES / "rules" / "rules_easy.txt"}},
        "run": {"difficulties": ["Easy"], "max_rounds": 2, "naming": "fixed", "fact_rules": False,
                "history": "last", "unstick_temperature": 0.8, "gate": gate, "prompt_version": "v2",
                "generation": "owl2shacl"},
        "gate": {"seeds": 1, "inference": "light", "jobs": 1, "meta_shacl": True, "keep_test_files": False,
                 "seed_base": 1000, "level": 2},
        "output": {"loop1_dir": tmp_path / "Loop1_output", "loop1_self_dir": tmp_path / "Loop1_output_self",
                   "loop1_syntax_dir": tmp_path / "Loop1_output_syntax"},
    }


def test_shape_loop_publishes_the_merged_shacl_and_points_feedback_to_the_ontology(tmp_path):
    no_min_topic = EASY_ONTOLOGY.replace(
        """[ a owl:Restriction ; owl:onProperty :bookTopic ; owl:minCardinality "1"^^xsd:nonNegativeInteger ] ,""", "")
    client = FakeLLM([easy_reply(no_min_topic), easy_reply()])
    out = tmp_path / "run"
    result = shape_loop.run_shape_loop(loop_cfg(tmp_path), client, "scripted", "Easy", out, tmp_path / "stats.jsonl",
                                       {"experiment_id": "test"})
    assert result["outcome"] == "verified" and result["rounds"] == 2
    prompt = client.calls[0]["messages"][0]["content"]
    assert "Properties as OWL axioms" in prompt and "No owl:Restriction" not in prompt
    # round 1: Rule 1's invalid example (a book without a topic) is accepted; the feedback shows the derived
    # Rule 1 shapes and tells the LLM to fix the OWL axiom
    feedback = client.calls[1]["messages"][-1]["content"]
    assert "Rule 1" in feedback and "fix the OWL axiom in the ### ONTOLOGY section" in feedback
    # the LLM's own SHACL is kept apart; the gated and published SHACL is the merged one
    llm_own = (out / "round2_llm_shacl.ttl").read_text(encoding="utf-8")
    assert llm_own.strip() == EASY_SHACL.strip() and owl2shacl_gen.HEADER not in llm_own
    merged = (out / "round2_shacl.ttl").read_text(encoding="utf-8")
    assert merged.startswith(llm_own.rstrip()) and owl2shacl_gen.HEADER in merged
    published = tmp_path / "Loop1_output" / "scripted" / "owl2shacl" / "verifier_level2" / "Easy"
    assert (published / "SHACL.ttl").read_text(encoding="utf-8") == merged
    g = Graph().parse(data=merged, format="turtle")
    assert {(SH.minCount, 1), (SH.maxCount, 1)} <= constraints(g, EX.Book, EX.bookTopic)
    status = json.loads((published / "status.json").read_text(encoding="utf-8"))
    assert status["generation"] == "owl2shacl" and status["verified"]
    # the final files, scored once with the full battery (never sent to the LLM), pass Easy at level 3
    assert status["level3_score"]["audit_passed"], status["level3_score"]


def test_shape_loop_self_gate_works_with_owl2shacl(tmp_path):
    client = FakeLLM([easy_reply(header="### TESTS")])
    result = shape_loop.run_shape_loop(loop_cfg(tmp_path, gate="self"), client, "scripted", "Easy",
                                       tmp_path / "run", tmp_path / "stats.jsonl", {"experiment_id": "t"})
    assert result["outcome"] == "verified", (tmp_path / "run" / "gate_round1" / "log.txt").read_text(encoding="utf-8")
    shacl = (Path(result["published_dir"]) / "SHACL.ttl").read_text(encoding="utf-8")
    assert owl2shacl_gen.HEADER in shacl
