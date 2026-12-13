"""Check anonymous identity/count matching without LLM calls."""

import copy
import sys
from pathlib import Path

import pytest
from rdflib import BNode, Graph, Literal, Namespace, RDF

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from evaluation.anonymous_books import construct_profile
from evaluation.rdf_placements import construct_placements
from loop_pipeline.answer_loop.checking import anonymous_book_facts, trusted_graph

EX = Namespace("http://example.org/bookshelf#")
SRC = Namespace("urn:generated:")
FACTS = {"books": {name: {"topic": "Physics", "size": "Normal", "rare": False} for name in ("original1", "original2")},
         "shelves": {"S1": {"capacity": 2}}, "topics": {"Physics": []}}


def mapping():
    properties = {"topicOf": "bookTopic", "sizeOf": "bookSize", "rareFlag": "isRare", "inSeries": "series", "contains": "storedOn"}
    return {"class_mappings": [{"source_uri": str(SRC.Tome), "target_uri": str(EX.Book), "status": "mapped"}],
            "property_mappings": [{"source_uri": str(SRC[p]), "target_uri": str(EX[q]), "status": "mapped",
                                   "direction": "inverse" if p == "contains" else "same"} for p, q in properties.items()],
            "individual_mappings": [{"source_uri": str(SRC.Standard), "target_uri": str(EX.Normal), "status": "mapped"}]}


def source_graph():
    graph = Graph()
    for book in (SRC.alpha, SRC.beta):
        graph.add((book, RDF.type, SRC.Tome))
        graph.add((book, SRC.topicOf, SRC.Physics))
        graph.add((book, SRC.sizeOf, SRC.Standard))
        graph.add((SRC.S1, SRC.contains, book))
    return graph


def test_free_profiles_and_inverse_placements_accept_a_permutation():
    graph = source_graph()
    graph.add((SRC.S1, SRC.capacity, Literal(999)))
    profile = construct_profile(graph, mapping(), SRC, FACTS)
    facts, issues = anonymous_book_facts(profile, FACTS)
    assert not issues
    assert set(facts["books"]) == {"alpha", "beta"}
    placements = construct_placements(graph, mapping(), {SRC[k]: EX[k] for k in facts["books"]}, {SRC.S1: EX.S1})
    assert set(placements) == {(EX.alpha, EX.storedOn, EX.S1), (EX.beta, EX.storedOn, EX.S1)}
    trusted = trusted_graph(facts, [("alpha", "S1"), ("beta", "S1")])
    assert (EX.S1, EX.capacity, Literal(2)) in trusted


def test_fixed_ids_need_not_equal_original_ids():
    graph = Graph()
    for book in (EX.other1, EX.other2):
        graph.add((book, RDF.type, EX.Book))
        graph.add((book, EX.bookTopic, EX.Physics))
    facts, issues = anonymous_book_facts(construct_profile(graph, None, EX, FACTS, fixed=True), FACTS)
    assert not issues
    assert set(facts["books"]) == {"other1", "other2"}


@pytest.mark.parametrize("problem", ["missing", "extra", "changed", "multiple", "blank"])
def test_bad_profiles_are_not_repaired(problem):
    graph = source_graph()
    if problem == "missing":
        graph.remove((SRC.beta, None, None))
        graph.remove((SRC.S1, SRC.contains, SRC.beta))
    elif problem == "extra":
        graph.add((SRC.gamma, SRC.topicOf, SRC.Physics))
    elif problem == "changed":
        graph.add((SRC.alpha, SRC.rareFlag, Literal(True)))
    elif problem == "multiple":
        graph.add((SRC.alpha, SRC.topicOf, SRC.UnknownTopic))
    else:
        graph.add((BNode(), SRC.topicOf, SRC.Physics))
    _, issues = anonymous_book_facts(construct_profile(graph, mapping(), SRC, FACTS), FACTS)
    assert issues


def test_unresolved_profile_mapping_cannot_silently_use_the_local_name():
    unresolved = copy.deepcopy(mapping())
    unresolved["property_mappings"][0].update(status="uncertain", target_uri=None, direction=None)
    with pytest.raises(ValueError, match="bookTopic"):
        construct_profile(source_graph(), unresolved, SRC, FACTS)
