"""Construct placement triples from an answer using a validated Call C mapping."""

from rdflib import Graph, URIRef

STORED_ON = URIRef("http://example.org/bookshelf#storedOn")


def construct_placements(graph, mapping, book_ids, shelf_ids, target=STORED_ON):
    """Keep every observed placement; identity maps must come from the problem.

    This does not add facts, solve a problem, fill missing placements, or run Gold
    validation. Callers must validate the mapping against both ontologies first.
    """
    matches = [e for e in mapping["property_mappings"]
               if e["status"] == "mapped" and e["target_uri"] == str(target)]
    if len(matches) != 1:
        raise ValueError("Exactly one resolved placement-property mapping is required")
    entry, = matches
    patterns = {"same": "?book ?sourcePlacement ?shelf",
                "inverse": "?shelf ?sourcePlacement ?book"}
    if entry["direction"] not in patterns:
        raise ValueError("Placement direction must be same or inverse")
    query = ("CONSTRUCT { ?book ?referencePlacement ?shelf } WHERE { "
             + patterns[entry["direction"]] + " }")
    selected = graph.query(query, initBindings={
        "sourcePlacement": URIRef(entry["source_uri"]), "referencePlacement": target}).graph
    result = Graph()
    for book, _, shelf in selected:
        if book not in book_ids or shelf not in shelf_ids:
            raise ValueError("Placement uses an unknown book or shelf identity")
        gold_book, gold_shelf = book_ids[book], shelf_ids[shelf]
        if not isinstance(gold_book, URIRef) or not isinstance(gold_shelf, URIRef):
            raise ValueError("Problem identity maps must contain full reference URIRef values")
        result.add((gold_book, target, gold_shelf))
    return result
