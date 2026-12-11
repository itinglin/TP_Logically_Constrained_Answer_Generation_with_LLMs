"""Translate only the identity evidence required by the existing PV2c matcher."""

import hashlib
import json
from pathlib import Path

from rdflib import Graph, RDF, URIRef
from evaluation.text_provenance import hash_matches

EX = "http://example.org/bookshelf#"
REVIEW = Path(__file__).parent / "reviews/anonymous_profiles_2026-12-11.json"
PROFILE_PROPERTIES = ("bookTopic", "bookSize", "isRare", "series", "storedOn")


def reviewed_profile(mapping, ontology, reference):
    """The earlier placement review does not authorize extra profile mappings."""
    signature = {
        "mapping_sha256": hashlib.sha256((json.dumps(mapping, sort_keys=True)).encode()).hexdigest(),
    }
    reviews = json.loads(REVIEW.read_text()) if REVIEW.exists() else []
    return next((r for r in reviews if r["scope"] == "anonymous_book_profiles_only"
                 and all(r[k] == v for k, v in signature.items())
                 and hash_matches(r["source_ontology_sha256"], ontology)
                 and hash_matches(r["reference_ontology_sha256"], reference)), None)


def construct_profile(graph, mapping, namespace, facts, *, fixed=False):
    """Keep profile evidence and placements, without filling or repairing attributes.

    Topic/series IDs use the experiment's problem-identifier contract. Arbitrary
    book IDs are accepted only later by anonymous_book_facts and its count checks.
    Unknown values remain foreign values so the matcher rejects them explicitly.
    """
    namespace = str(namespace)
    if fixed:
        classes = [{"source_uri": EX + "Book", "target_uri": EX + "Book", "status": "mapped"}]
        properties = [{"source_uri": EX + p, "target_uri": EX + p, "status": "mapped", "direction": "same"}
                      for p in PROFILE_PROPERTIES]
        individuals = []
    else:
        classes, properties, individuals = (mapping[k] for k in
                                           ("class_mappings", "property_mappings", "individual_mappings"))

    def single(entries, target):
        matches = [e for e in entries if e["status"] == "mapped" and e["target_uri"] == EX + target]
        if len(matches) != 1:
            raise ValueError(f"Exactly one resolved {target} correspondence is required for anonymous profiles")
        return matches[0]

    book_class = URIRef(single(classes, "Book")["source_uri"])
    values = {URIRef(e["source_uri"]): URIRef(e["target_uri"]) for e in individuals if e["status"] == "mapped"}
    names = set(facts.get("topics", {}))
    names.update(a["topic"] for a in facts["books"].values() if "topic" in a)
    names.update(a["series"] for a in facts["books"].values() if "series" in a)
    values.update({URIRef(namespace + name): URIRef(EX + name) for name in names})

    def entity(node):
        if isinstance(node, URIRef) and str(node).startswith(namespace) and str(node) != namespace:
            return URIRef(EX + str(node)[len(namespace):])
        return node

    result = Graph()
    for book in graph.subjects(RDF.type, book_class):
        result.add((entity(book), RDF.type, URIRef(EX + "Book")))
    for target in PROFILE_PROPERTIES:
        entry = single(properties, target)
        if entry["direction"] not in ("same", "inverse"):
            raise ValueError("Profile property direction must be resolved")
        for subject, obj in graph.subject_objects(URIRef(entry["source_uri"])):
            if entry["direction"] == "inverse":
                subject, obj = obj, subject
            value = entity(obj) if target == "storedOn" else values.get(obj, obj)
            result.add((entity(subject), URIRef(EX + target), value))
    return result
