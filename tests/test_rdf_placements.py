"""Check RDF conversion without choosing or repairing a placement."""

import sys
from pathlib import Path

import pytest
from rdflib import Graph, URIRef

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from evaluation.rdf_placements import STORED_ON, construct_placements


@pytest.mark.parametrize("direction", ["same", "inverse"])
def test_directions_keep_multiple_placements_and_do_not_fill_missing_books(direction):
    book, missing, s1, s2, predicate = map(URIRef, ("urn:b1", "urn:b2", "urn:s1", "urn:s2", "urn:placement"))
    target_book, target_missing, target_s1, target_s2 = map(URIRef, ("urn:gold:b1", "urn:gold:b2", "urn:gold:s1", "urn:gold:s2"))
    graph = Graph()
    for shelf in (s1, s2):
        graph.add((book, predicate, shelf) if direction == "same" else (shelf, predicate, book))
    mapping = {"property_mappings": [{"source_uri": str(predicate), "target_uri": str(STORED_ON),
                                      "status": "mapped", "direction": direction}]}
    books = {book: target_book, missing: target_missing}
    shelves = {s1: target_s1, s2: target_s2}
    converted = construct_placements(graph, mapping, books, shelves)
    assert set(converted) == {(target_book, STORED_ON, target_s1), (target_book, STORED_ON, target_s2)}
    with pytest.raises(ValueError, match="unknown"):
        construct_placements(graph, mapping, {}, shelves)


def test_uncertainty_is_not_an_identity_rename():
    mapping = {"property_mappings": [{"source_uri": "urn:placement", "target_uri": None,
                                      "status": "uncertain", "direction": None}]}
    with pytest.raises(ValueError, match="resolved"):
        construct_placements(Graph(), mapping, {}, {})
