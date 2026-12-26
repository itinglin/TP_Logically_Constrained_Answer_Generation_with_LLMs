#!/usr/bin/env python3
"""Complete a call C mapping for scoring a free-naming ontology that is modelled differently from our concept list.

    python align_mapping.py --bundle <final folder> [--mapping mapping_qwen3.5-122b.json]   -> mapping_checked.json

Call C maps each concept to one term and uses each term once. That cannot express two harmless choices: one class
for book and shelf sizes, and separate "normal" values for books and shelves. Generic, read off the model's own files:
  - a concept without a term gets the ontology term of the same name, if that is declared;
  - a size class without a term gets the rdfs:range of the property that uses it;
  - "values": {"shelfSize": {"Normal": X}} when shelf sizes have their own normal value X (same for books), by the
    individuals of the range class or the sh:in list; a value without any term gets its term the same way.
Every change is listed under "changes", for review. For scoring only; never used in a loop.
"""
import argparse
import json
from pathlib import Path

from rdflib import Graph, Namespace, URIRef
from rdflib.collection import Collection
from rdflib.namespace import RDF, RDFS

SH = Namespace("http://www.w3.org/ns/shacl#")
VALUES_OF = {"bookSize": ("Normal", "Large"), "shelfSize": ("Normal", "Oversized"), "collection": ("General", "Special")}
RANGE_OF = {"BookSize": "bookSize", "ShelfSize": "shelfSize", "Collection": "collection"}


def align(mapping, ontology, shapes=None):
    ns, terms, changes = mapping["namespace"], dict(mapping["terms"]), []
    declared = {str(s)[len(ns):] for s in ontology.subjects(RDF.type, None) if str(s).startswith(ns)}
    missing = [k for k in mapping.get("missing", []) if k not in terms]
    for key in [k for k in missing if k in declared]:
        terms[key] = key
        changes.append(f"{key} = {key} (declared in the ontology, call C answered null)")

    def range_of(prop):
        rng = ontology.value(URIRef(ns + terms[prop]), RDFS.range) if prop in terms else None
        return str(rng)[len(ns):] if rng is not None and str(rng).startswith(ns) else None
    for key in [k for k in missing if k not in terms]:
        if range_of(RANGE_OF.get(key, "")):
            terms[key] = range_of(RANGE_OF[key])
            changes.append(f"{key} = {terms[key]} (range of {RANGE_OF[key]})")
    # The values a property allows: the individuals of its range class, or the sh:in list of the model's own SHACL.
    def allowed(prop):
        path, found = URIRef(ns + terms[prop]) if prop in terms else None, set()
        if range_of(prop):
            found |= set(ontology.subjects(RDF.type, URIRef(ns + range_of(prop))))
        for shape in shapes.subjects(SH.path, path) if shapes is not None and path is not None else ():
            for items in shapes.objects(shape, SH["in"]):
                found |= set(Collection(shapes, items))
        return {str(x)[len(ns):] for x in found if str(x).startswith(ns)}
    values = {}
    for prop, keys in VALUES_OF.items():
        members = allowed(prop)
        for key in keys:
            if not members or terms.get(key) in members:
                continue
            free = members - {terms.get(k) for k in keys if k != key}
            own = [x for x in sorted(free) if key.lower() in x.lower()] or sorted(free)
            if len(own) != 1:
                continue
            if key in terms:
                values.setdefault(prop, {})[key] = own[0]
            else:
                terms[key] = own[0]
            changes.append(f"{key} of {prop} = {own[0]}")
    return {**mapping, "terms": terms, "values": values, "changes": changes,
            "missing": [k for k in missing if k not in terms]}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--bundle", type=Path, required=True)
    ap.add_argument("--mapping", default="mapping_qwen3.5-122b.json", help="file name in the bundle")
    a = ap.parse_args()
    result = align(json.loads((a.bundle / a.mapping).read_text(encoding="utf-8")),
                   Graph().parse(a.bundle / "Ontology.ttl", format="turtle"),
                   Graph().parse(a.bundle / "SHACL.ttl", format="turtle"))
    (a.bundle / "mapping_checked.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print("; ".join(result["changes"]) or "no change", "| still missing:", result["missing"] or "none")


if __name__ == "__main__":
    main()
