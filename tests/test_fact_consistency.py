"""Offline tests for strict scoring without changing assignment-only Gold checks."""

import sys
from pathlib import Path

import pytest
from rdflib import Graph, Literal, Namespace, RDF

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from evaluation.fact_consistency import EX, check_restated_facts


@pytest.fixture
def facts():
    return {"books": {"B1": {"topic": "Physics", "size": "Large", "rare": True, "series": "Series1"},
                      "B2": {"topic": "Science"}},
            "shelves": {"S1": {"capacity": 2, "size": "Oversized", "collection": "Special"},
                        "S2": {"capacity": 3}},
            "topics": {"Physics": ["Science"], "Science": ["Knowledge"], "Knowledge": []}}


def check(graph, facts, **kwargs):
    return check_restated_facts(graph, facts, EX, {}, {}, fixed=True, **kwargs)[0]


@pytest.mark.parametrize("subject,predicate,value", [
    (EX.S1, EX.capacity, Literal(999)), (EX.S1, EX.shelfSize, EX.Normal),
    (EX.S1, EX.collection, EX.General), (EX.B1, EX.bookTopic, EX.Science),
    (EX.B1, EX.bookSize, EX.Normal), (EX.B1, EX.isRare, Literal(False)),
    (EX.B1, EX.series, EX.Series2),
])
def test_each_changed_fact_fails(facts, subject, predicate, value):
    graph = Graph().add((subject, predicate, value))
    audit = check(graph, facts)
    assert audit["status"] == "fail"
    assert "changed_fact" in {i["error_type"] for i in audit["issues"]}


def test_missing_restatements_and_valid_defaults_are_allowed(facts):
    assert check(Graph(), facts)["status"] == "pass"
    graph = Graph()
    for triple in [(EX.B2, EX.bookSize, EX.Normal), (EX.B2, EX.isRare, Literal(False)),
                   (EX.S2, EX.shelfSize, EX.Normal), (EX.S2, EX.collection, EX.General)]:
        graph.add(triple)
    assert check(graph, facts)["status"] == "pass"
    graph.add((EX.B2, EX.series, EX.Series1))
    assert check(graph, facts)["status"] == "fail"


def test_hierarchy_allows_omission_and_transitive_edges_but_not_new_links(facts):
    graph = Graph().add((EX.Physics, EX.ParentTopic, EX.Knowledge))
    assert check(graph, facts)["status"] == "pass"
    graph.add((EX.Science, EX.ParentTopic, EX.Physics))
    assert "changed_hierarchy" in {i["error_type"] for i in check(graph, facts)["issues"]}


@pytest.mark.parametrize("triple,error", [
    ((EX.B99, RDF.type, EX.Book), "invented_book"),
    ((EX.S99, RDF.type, EX.Shelf), "invented_shelf"),
    ((EX.NewTopic, RDF.type, EX.Topic), "invented_topic"),
    ((EX.B99, EX.isRare, Literal(False)), "invented_book"),
    ((EX.S99, EX.capacity, Literal(2)), "invented_shelf"),
    ((EX.NewTopic, EX.ParentTopic, EX.Science), "invented_topic"),
])
def test_invented_entities_need_no_placement(facts, triple, error):
    audit = check(Graph().add(triple), facts)
    assert error in {i["error_type"] for i in audit["issues"]}


def test_multiple_values_fail_but_duplicate_rdf_triples_do_not(facts):
    graph = Graph().add((EX.S1, EX.capacity, Literal(2)))
    graph.add((EX.S1, EX.capacity, Literal(2)))
    assert check(graph, facts)["status"] == "pass"
    graph.add((EX.S1, EX.capacity, Literal(3)))
    assert "multiple_values" in {i["error_type"] for i in check(graph, facts)["issues"]}


def test_free_mapping_inverse_and_enum_values(facts):
    source = Namespace("https://source.example/#")
    inventory = {"properties": [{"uri": str(source[n])} for n in ("holds", "slots", "dimension")],
                 "classes": [{"uri": str(source.Rack)}], "individuals": [{"uri": str(source.Big)}]}
    mapping = {"class_mappings": [{"source_uri": str(source.Rack), "target_uri": str(EX.Shelf), "status": "mapped"}],
               "property_mappings": [{"source_uri": str(source[n]), "target_uri": str(EX[t]), "status": "mapped", "direction": d}
                                     for n, t, d in (("holds", "storedOn", "inverse"), ("slots", "capacity", "same"), ("dimension", "shelfSize", "same"))],
               "individual_mappings": [{"source_uri": str(source.Big), "target_uri": str(EX.Oversized), "status": "mapped"}]}
    graph = Graph().add((source.S1, source.holds, source.B1)).add((source.S1, source.slots, Literal(2)))
    graph.add((source.S1, source.dimension, source.Big))
    audit, mapped = check_restated_facts(graph, facts, source, mapping, inventory)
    assert audit["status"] == "pass"
    assert (EX.B1, EX.storedOn, EX.S1) in mapped
    # An unused uncertain term does not block the restated-fact check.
    mapping["property_mappings"].append({"source_uri": str(source.unused), "status": "uncertain"})
    assert check_restated_facts(graph, facts, source, mapping, inventory)[0]["status"] == "pass"
    mapping["individual_mappings"] = []
    audit, _ = check_restated_facts(graph, facts, source, mapping, inventory)
    assert audit["status"] == "uncheckable" and not audit["issues"]
    graph.add((source.S1, source.slots, Literal(999)))
    assert check_restated_facts(graph, facts, source, mapping, inventory)[0]["status"] == "fail"


def test_unresolved_consumed_mapping_is_not_a_pass_or_answer_violation(facts):
    source = Namespace("https://source.example/#")
    graph = Graph().add((source.S1, source.slots, Literal(999)))
    audit, _ = check_restated_facts(graph, facts, source, {}, {"properties": [{"uri": str(source.slots)}]})
    assert audit["status"] == "uncheckable" and not audit["issues"]


def test_duplicate_decisions_do_not_select_a_mapping_silently(facts):
    source = Namespace("https://source.example/#")
    graph = Graph().add((source.S1, source.slots, Literal(999)))
    entry = {"source_uri": str(source.slots), "target_uri": str(EX.capacity), "status": "mapped", "direction": "same"}
    mapping = {"property_mappings": [entry, entry.copy()]}
    audit, _ = check_restated_facts(graph, facts, source, mapping, {"properties": [{"uri": str(source.slots)}]})
    assert audit["status"] == "uncheckable" and not audit["issues"]


def test_invalid_class_target_does_not_hide_an_unresolved_entity_type(facts):
    source = Namespace("https://source.example/#")
    graph = Graph().add((source.New, RDF.type, source.Volume))
    mapping = {"class_mappings": [{"source_uri": str(source.Volume), "target_uri": "urn:missing", "status": "mapped"}]}
    audit, _ = check_restated_facts(graph, facts, source, mapping, {"classes": [{"uri": str(source.Volume)}]})
    assert audit["status"] == "uncheckable"


def test_schema_and_enum_declarations_are_not_invented_books(facts):
    graph = Graph().parse(data='''@prefix : <http://example.org/bookshelf#> .
        @prefix owl: <http://www.w3.org/2002/07/owl#> .
        :Book a owl:Class . :Large a :BookSize . :Normal a :ShelfSize .''', format="turtle")
    assert check(graph, facts)["status"] == "pass"
