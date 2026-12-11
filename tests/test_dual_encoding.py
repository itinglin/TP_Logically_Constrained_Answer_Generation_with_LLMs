"""Offline tests for method 7 (two encodings that vote) and own mutations at verifier level 2.

No LLM: the second encoding and call A are scripted (FakeLLM)."""

import json
import sys
from pathlib import Path

from rdflib import Graph, Literal, URIRef
from rdflib.namespace import RDF, RDFS, XSD

ROOT = Path(__file__).resolve().parents[1]
SHAPES = ROOT / "Shape synthesis loop"
sys.path.insert(0, str(SHAPES))

import dual_encoding  # noqa: E402
import own_worlds  # noqa: E402
import shape_loop  # noqa: E402
from prompts import build_dual_prompt  # noqa: E402
from render import Variant  # noqa: E402
from run_gate import gate  # noqa: E402
from test_component_ablation import FakeLLM  # noqa: E402

NS = "http://example.org/bookshelf#"
EASY_ONTOLOGY = SHAPES / "Loop1_output" / "maki-chat" / "Easy" / "Ontology.ttl"
RULES_EASY = (SHAPES / "rules" / "rules_easy.txt").read_text(encoding="utf-8")

SMALL_ONTOLOGY = """@prefix : <http://example.org/bookshelf#> .
@prefix owl: <http://www.w3.org/2002/07/owl#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
:Book a owl:Class . :Shelf a owl:Class . :Topic a owl:Class . :BookSize a owl:Class .
:bookTopic a owl:ObjectProperty ; rdfs:domain :Book ; rdfs:range :Topic .
:storedOn a owl:ObjectProperty ; rdfs:domain :Book ; rdfs:range :Shelf .
:parentTopic a owl:ObjectProperty ; rdfs:domain :Topic ; rdfs:range :Topic .
:bookSize a owl:ObjectProperty ; rdfs:domain :Book ; rdfs:range :BookSize .
:capacity a owl:DatatypeProperty ; rdfs:domain :Shelf ; rdfs:range xsd:integer .
:isRare a owl:DatatypeProperty ; rdfs:domain :Book ; rdfs:range xsd:boolean .
:Normal a owl:NamedIndividual, :BookSize . :Large a owl:NamedIndividual, :BookSize .
"""

PREFIXES = """@prefix : <http://example.org/bookshelf#> .
@prefix sh: <http://www.w3.org/ns/shacl#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
"""
SHAPES_123 = """:R1 a sh:NodeShape ; sh:targetClass :Book ; sh:description "Rule 1" ;
    sh:property [ sh:path :bookTopic ; sh:minCount 1 ; sh:maxCount 1 ; sh:class :Topic ; sh:description "Rule 1" ] .
:R2 a sh:NodeShape ; sh:targetClass :Book ; sh:description "Rule 2" ;
    sh:property [ sh:path :storedOn ; sh:minCount 1 ; sh:maxCount 1 ; sh:class :Shelf ; sh:description "Rule 2" ] .
:R3 a sh:NodeShape ; sh:targetClass :Shelf ; sh:description "Rule 3" ;
    sh:sparql [ a sh:SPARQLConstraint ; sh:description "Rule 3" ; sh:message "books of different topics" ;
        sh:select \"\"\"PREFIX : <http://example.org/bookshelf#>
            SELECT $this WHERE { ?b1 :storedOn $this . ?b2 :storedOn $this . ?b1 :bookTopic ?t1 . ?b2 :bookTopic ?t2 .
                                 FILTER(?t1 != ?t2) }\"\"\" ] .
"""
RULE4_COUNT = """    sh:sparql [ a sh:SPARQLConstraint ; sh:description "Rule 4" ; sh:message "over capacity" ;
        sh:select \"\"\"PREFIX : <http://example.org/bookshelf#>
            SELECT $this WHERE { $this :capacity ?c . ?b :storedOn $this }
            GROUP BY $this ?c HAVING (COUNT(?b) > ?c)\"\"\" ] ."""
# capacity: integer, exactly one, but a negative capacity is accepted
LENIENT = PREFIXES + SHAPES_123 + """:R4 a sh:NodeShape ; sh:targetClass :Shelf ; sh:description "Rule 4" ;
    sh:property [ sh:path :capacity ; sh:minCount 1 ; sh:maxCount 1 ; sh:datatype xsd:integer ; sh:description "Rule 4" ] ;
""" + RULE4_COUNT
STRICT = LENIENT.replace("sh:datatype xsd:integer ;", "sh:datatype xsd:integer ; sh:minInclusive 0 ;")
NO_DATATYPE = LENIENT.replace("sh:datatype xsd:integer ;", "")

Q = "PREFIX : <http://example.org/bookshelf#>\nPREFIX xsd: <http://www.w3.org/2001/XMLSchema#>\n"
DUAL_QUERIES = [
    (1, 1, "SELECT DISTINCT ?this WHERE { ?this a :Book . FILTER NOT EXISTS { ?this :bookTopic ?t } }"),
    (1, 2, "SELECT DISTINCT ?this WHERE { ?this :bookTopic ?a, ?b . FILTER(?a != ?b) }"),
    (1, 3, "SELECT DISTINCT ?this WHERE { ?this :bookTopic ?a . FILTER NOT EXISTS { ?a a :Topic } }"),
    (2, 1, "SELECT DISTINCT ?this WHERE { ?this a :Book . FILTER NOT EXISTS { ?this :storedOn ?s } }"),
    (2, 2, "SELECT DISTINCT ?this WHERE { ?this :storedOn ?a, ?b . FILTER(?a != ?b) }"),
    (2, 3, "SELECT DISTINCT ?this WHERE { ?this :storedOn ?a . FILTER NOT EXISTS { ?a a :Shelf } }"),
    (3, 1, "SELECT DISTINCT ?this WHERE { ?b1 :storedOn ?this . ?b2 :storedOn ?this . ?b1 :bookTopic ?t1 . "
           "?b2 :bookTopic ?t2 . FILTER(?t1 != ?t2) }"),
    (4, 1, "SELECT DISTINCT ?this WHERE { ?this :capacity ?c . { SELECT ?this (COUNT(?b) AS ?n) "
           "WHERE { ?b :storedOn ?this } GROUP BY ?this } FILTER(?n > ?c) }"),
    (4, 2, "SELECT DISTINCT ?this WHERE { ?this a :Shelf . FILTER NOT EXISTS { ?this :capacity ?c } }"),
    (4, 3, "SELECT DISTINCT ?this WHERE { ?this :capacity ?a, ?b . FILTER(?a != ?b) }"),
    (4, 4, "ASK { ?s :capacity ?c . FILTER(datatype(?c) != xsd:integer || ?c < 0) }"),
]
DUAL_REPLY = "### QUERIES\n" + "\n".join(f"#### Rule {r}, clause {c}\n```sparql\n{Q}{q}\n```" for r, c, q in DUAL_QUERIES)

EXAMPLE_PREFIX = "@prefix : <http://example.org/bookshelf#> .\n"
VALID = EXAMPLE_PREFIX + """:B1 a :Book ; :bookTopic :Physics ; :storedOn :S1 .
:B2 a :Book ; :bookTopic :Physics ; :storedOn :S1 .
:S1 a :Shelf ; :capacity 2 .
:Physics a :Topic ."""
INVALID = {
    1: ":B1 a :Book ; :storedOn :S1 .\n:S1 a :Shelf ; :capacity 2 .",
    2: ":B1 a :Book ; :bookTopic :Physics .\n:S1 a :Shelf ; :capacity 2 .\n:Physics a :Topic .",
    3: (":B1 a :Book ; :bookTopic :Physics ; :storedOn :S1 .\n:B2 a :Book ; :bookTopic :Biology ; :storedOn :S1 .\n"
        ":S1 a :Shelf ; :capacity 2 .\n:Physics a :Topic . :Biology a :Topic ."),
    4: (":B1 a :Book ; :bookTopic :Physics ; :storedOn :S1 .\n:B2 a :Book ; :bookTopic :Physics ; :storedOn :S1 .\n"
        ":S1 a :Shelf ; :capacity 1 .\n:Physics a :Topic ."),
}
EXAMPLES = {(r, kind): (VALID if kind == "valid" else EXAMPLE_PREFIX + INVALID[r])
            for r in (1, 2, 3, 4) for kind in ("valid", "invalid")}


def reply(shacl):
    blocks = "\n".join(f"#### Rule {r} {kind}\n```turtle\n{EXAMPLES[(r, kind)]}\n```"
                       for r in (1, 2, 3, 4) for kind in ("valid", "invalid"))
    return ("### ONTOLOGY\n```turtle\n" + EASY_ONTOLOGY.read_text(encoding="utf-8") + "\n```\n"
            "### SHACL\n```turtle\n" + shacl + "\n```\n### EXAMPLES\n" + blocks)


def example_graphs():
    return [(f"your {kind} example for Rule {r}", Graph().parse(data=EXAMPLES[(r, kind)], format="turtle"))
            for r in (1, 2, 3, 4) for kind in ("valid", "invalid")]


def check(shacl, dual_reply=DUAL_REPLY, worlds=20):
    return dual_encoding.dual_check(EASY_ONTOLOGY, shacl, [1, 2, 3, 4], example_graphs(), "light",
                                    {"call": lambda system, user: dual_reply, "rules_text": RULES_EASY,
                                     "worlds": worlds, "seed": 7,
                                     "valid_graphs": [Graph().parse(data=VALID, format="turtle")]},
                                    log=lambda *_: None)


# ---------------------------------------------------------------- the world generator

def test_random_worlds_are_well_typed_instances_of_the_own_ontology():
    ontology = Graph().parse(data=SMALL_ONTOLOGY, format="turtle")
    worlds = own_worlds.random_worlds(ontology, NS, 12, seed=3)
    assert len(worlds) == 12
    sizes = {":BookSize"}
    seen_props = set()
    for name, g in worlds:
        typed = {s: o for s, o in g.subject_objects(RDF.type)}
        for cls in ("Book", "Shelf", "Topic"):
            assert 1 <= len([s for s, o in typed.items() if o == URIRef(NS + cls)]) <= 5, (name, cls)
        assert not any(o == URIRef(NS + "BookSize") for o in typed.values())   # an enumeration is not instantiated
        for s, p, o in g:
            if p == RDF.type:
                continue
            seen_props.add(str(p)[len(NS):])
            domain, rng = ontology.value(p, RDFS.domain), ontology.value(p, RDFS.range)
            assert typed[s] == domain, (name, s, p)
            if str(rng).startswith(str(XSD)):
                assert isinstance(o, Literal) and o.datatype == rng, (name, p, o)
            elif rng == URIRef(NS + "BookSize"):
                assert o in (URIRef(NS + "Normal"), URIRef(NS + "Large"))
            else:
                assert typed[o] == rng, (name, p, o)
        parent = URIRef(NS + "parentTopic")   # domain == range: a two-level forest, no cycles
        children = set(g.subjects(parent, None))
        assert not any(o in children for o in g.objects(None, parent))
        if "noisy" not in name:
            for s, p in {(s, p) for s, p, _ in g if p != RDF.type}:
                assert len(list(g.objects(s, p))) == 1
    assert {"bookTopic", "storedOn", "parentTopic", "bookSize", "capacity", "isRare"} <= seen_props
    assert sizes   # the class of :Normal / :Large stays an enumeration
    again = own_worlds.random_worlds(ontology, NS, 12, seed=3)
    assert all(set(a[1]) == set(b[1]) for a, b in zip(worlds, again))   # fixed seed: reproducible


def test_parse_queries_reads_rules_and_clauses():
    queries = dual_encoding.parse_queries("<think>x</think>\n" + DUAL_REPLY)
    assert sorted(queries) == [1, 2, 3, 4] and len(queries[4]) == 4 and queries[4][3]["clause"] == "clause 4"


def test_dual_prompt_sees_rules_and_ontology_only():
    system, _ = build_dual_prompt(RULES_EASY, EASY_ONTOLOGY.read_text(encoding="utf-8"), [1, 2, 3, 4])
    assert "Shelf capacity" in system and ":capacity" in system and "Rule 1, Rule 2, Rule 3, Rule 4" in system
    assert "sh:NodeShape" not in system and "#### Rule 1, clause 1" in system


# ---------------------------------------------------------------- the vote

def test_lenient_shacl_disagrees_with_the_second_encoding():
    result = check(LENIENT)
    assert result["rules_checked"] == [1, 2, 3, 4] and result["disagreements"] > 0
    assert set(result["by_rule"]) == {4}
    shown = result["shown"][0]
    assert shown["rule"] == 4 and not shown["shacl_says_violated"] and "-1" in shown["turtle"]
    assert shown["size"] == 1   # reduced to the one triple that matters
    text = dual_encoding.feedback_body(result, RULES_EASY)
    assert "second encoding may be the wrong one" in text and "non-negative integer" in text
    assert "does NOT break Rule 4" in text and "?c < 0" in text


def test_strict_shacl_agrees_with_the_second_encoding():
    result = check(STRICT)
    assert result["rules_checked"] == [1, 2, 3, 4] and result["worlds_judged"] == result["worlds"] > 20
    assert result["disagreements"] == 0, result["shown"]


def test_broken_or_missing_queries_are_not_judged():
    broken = DUAL_REPLY.replace("FILTER(?a != ?b) }\n```\n#### Rule 2, clause 3", "FILTER(?a != ?b) \n```\n#### Rule 2, clause 3")
    broken = broken.split("#### Rule 4")[0]
    result = check(LENIENT, broken)
    assert 2 in result["unusable"] and result["unusable"][4] == "no query"
    assert result["rules_checked"] == [1, 3] and result["disagreements"] == 0


def test_a_failing_second_call_does_not_fail_the_stage():
    def boom(system, user):
        raise TimeoutError("slow")
    result = dual_encoding.dual_check(EASY_ONTOLOGY, LENIENT, [1, 2, 3, 4], [], "light",
                                      {"call": boom, "rules_text": RULES_EASY}, log=lambda *_: None)
    assert result["disagreements"] == 0 and "TimeoutError" in result["error"]


# ---------------------------------------------------------------- verifier level 2

def level2(shacl, tmp_path, **kw):
    variant = Variant.from_mapping(NS, {k: k for k in ("Book", "Shelf", "Topic", "bookTopic", "storedOn", "capacity")},
                                   str(EASY_ONTOLOGY))
    return gate(EASY_ONTOLOGY, shacl, variant, difficulty="Easy", fact_rules=False, out_dir=str(tmp_path / "g"),
                log=lambda *_: None, level=2, examples=kw.pop("examples", EXAMPLES), meta_shacl=True, **kw)


def test_own_mutations_at_level_2(tmp_path):
    assert level2(NO_DATATYPE, tmp_path)["passed"]   # the own examples alone do not see the gap
    report = level2(NO_DATATYPE, tmp_path, own_mutations=True)
    assert report["failed_stage"] == "own_mutations"
    assert any(m["verdict"] == "MISSING" and m["operator"] == "string_for_typed" for m in report["mutations"])
    from feedback import build_feedback
    text = build_feedback(report, None, RULES_EASY)
    assert "your own ontology does not allow" in text and ":capacity" in text
    assert level2(STRICT, tmp_path, own_mutations=True)["passed"]
    assert "own_mutations" in shape_loop.STAGE_ORDER and "dual_encoding" in shape_loop.STAGE_ORDER
    assert shape_loop.STAGE_ORDER.index("examples") < shape_loop.STAGE_ORDER.index("own_mutations") \
        < shape_loop.STAGE_ORDER.index("dual_encoding") < shape_loop.STAGE_ORDER.index("behaviour")


def test_dual_encoding_at_level_2(tmp_path):
    dual = {"call": lambda system, user: DUAL_REPLY, "rules_text": RULES_EASY, "worlds": 10, "seed": 5}
    report = level2(LENIENT, tmp_path, own_mutations=True, dual=dual)
    assert report["failed_stage"] == "dual_encoding" and report["dual_disagreements"] > 0
    assert report["dual_rules_checked"] == 4
    saved = json.loads((tmp_path / "g" / "report.json").read_text(encoding="utf-8"))
    assert saved["dual_disagreements"] == report["dual_disagreements"] and "_dual" not in saved
    assert level2(STRICT, tmp_path, own_mutations=True, dual=dual)["passed"]


# ---------------------------------------------------------------- Loop 1 with the dual stage

def test_shape_loop_fixes_a_lenient_shacl_after_dual_feedback(tmp_path):
    cfg = {
        "llm": {"model": ["scripted"], "temperature": 0.2},
        "input": {"rules_files": {"Easy": SHAPES / "rules" / "rules_easy.txt"}},
        "run": {"difficulties": ["Easy"], "max_rounds": 3, "naming": "fixed", "fact_rules": False,
                "history": "last", "unstick_temperature": 0.8, "gate": "gold", "prompt_version": "v2"},
        "gate": {"seeds": 1, "inference": "light", "jobs": 1, "meta_shacl": True, "keep_test_files": False,
                 "seed_base": 1000, "level": 2, "own_mutations": True, "dual_encoding": True, "dual_worlds": 10},
        "output": {"loop1_dir": tmp_path / "Loop1_output", "loop1_self_dir": tmp_path / "Loop1_output_self"},
    }
    client = FakeLLM([reply(LENIENT), DUAL_REPLY, reply(STRICT), DUAL_REPLY])
    out = tmp_path / "run"
    result = shape_loop.run_shape_loop(cfg, client, "scripted", "Easy", out, tmp_path / "stats.jsonl",
                                       {"experiment_id": "test"})
    assert result["outcome"] == "verified" and result["rounds"] == 2
    assert len(client.calls) == 4   # one extra call per round that reached the dual stage
    dual_prompt = client.calls[1]["messages"][0]["content"]
    assert "Shelf capacity" in dual_prompt and "sh:NodeShape" not in dual_prompt   # rules + ontology, never the SHACL
    feedback = client.calls[2]["messages"][-1]["content"]
    assert "second, independent encoding" in feedback and "Rule 4" in feedback and "-1" in feedback
    assert (out / "round1_dual.md").read_text(encoding="utf-8") == DUAL_REPLY and (out / "round2_dual.md").is_file()
    rows = [json.loads(l) for l in (tmp_path / "stats.jsonl").read_text(encoding="utf-8").splitlines()]
    rounds = [r for r in rows if r.get("type") != "audit"]
    assert rounds[0]["failed_stage"] == "dual_encoding" and rounds[0]["dual_disagreements"] > 0
    assert rounds[0]["dual_rules_checked"] == 4 and rounds[1]["dual_disagreements"] == 0 and rounds[1]["passed"]
    status = json.loads((out / "final" / "status.json").read_text(encoding="utf-8"))
    assert status["dual_encoding"] and status["own_mutations"] and status["from_round"] == 2


def test_plan_h_config_is_plan_d_plus_the_two_checks():
    d = shape_loop.load_config(SHAPES / "configs" / "plan_D_level2_v2.toml")
    h = shape_loop.load_config(SHAPES / "configs" / "plan_H_dual.toml")
    assert h["gate"]["own_mutations"] and h["gate"]["dual_encoding"] and h["gate"]["dual_worlds"] == 30
    assert {k: v for k, v in h["gate"].items() if k not in ("own_mutations", "dual_encoding")} == \
        {k: v for k, v in d["gate"].items() if k not in ("own_mutations", "dual_encoding")}
    assert h["run"] == d["run"] and h["llm"] == d["llm"]


def test_dual_encoding_in_the_self_gate():
    import self_gate
    from test_self_gate_and_mapping import EASY, example_section
    tests, _ = self_gate.parse_tests(example_section(), "Easy")
    dual = {"call": lambda system, user: DUAL_REPLY, "rules_text": RULES_EASY, "worlds": 10, "seed": 5}
    shacl = (EASY / "SHACL.ttl").read_text(encoding="utf-8")   # "sh:min 0" is no SHACL term: -1 is accepted
    report = self_gate.self_gate(EASY / "Ontology.ttl", shacl, tests, "Easy", log=lambda *_: None, dual=dual)
    assert report["failed_stage"] == "dual_encoding" and report["dual_rules_checked"] == 4
    assert "Rule 4" in report["feedback"] and "### TESTS" in report["feedback"]
    fixed = shacl.replace("sh:min 0", "sh:minInclusive 0")
    assert self_gate.self_gate(EASY / "Ontology.ttl", fixed, tests, "Easy", log=lambda *_: None, dual=dual)["passed"]
