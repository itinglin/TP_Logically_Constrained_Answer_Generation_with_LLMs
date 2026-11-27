"""Check an ontology against the concept inventory of the rules.

Reports, for one ontology file:
  MISSING      a concept the rules need has no term in the ontology
  INVENTED     the ontology declares a term no concept maps to
  KIND         a term is the wrong kind (e.g. a class where a property is needed)
  SIGNATURE    domain, range, datatype or individual type differs from the rules
  DUPLICATE    two concepts map to the same ontology term
  UNDECLARED   a term in the ontology namespace is used but never declared

Usage:
  python check_ontology.py Ontology_hard_v2.ttl --concepts concepts_hard.json \
      --mapping term_mapping.json --variant v2

The mapping (rules term -> ontology term) is given by hand for the trial runs.
Later the LLM matching step produces it, and this same script checks that output.
Exit code is 1 if any problem is found, so it can gate the pipeline.
"""
import argparse
import json
import sys

from rdflib import Graph, URIRef
from rdflib.namespace import OWL, RDF, RDFS, XSD

CLASS_TYPES = {OWL.Class, RDFS.Class}
OBJ_PROP_TYPES = {OWL.ObjectProperty}
DT_PROP_TYPES = {OWL.DatatypeProperty}
GENERIC_PROP_TYPES = {RDF.Property}  # plain RDFS: kind is decided by the range
SCHEMA_TYPES = CLASS_TYPES | OBJ_PROP_TYPES | DT_PROP_TYPES | GENERIC_PROP_TYPES | {
    OWL.Ontology, OWL.FunctionalProperty, OWL.TransitiveProperty,
    OWL.InverseFunctionalProperty, OWL.SymmetricProperty, RDFS.Resource}


def ontology_namespace(g):
    """The namespace bound to the empty prefix, else the most common one among subjects."""
    for prefix, ns in g.namespaces():
        if prefix == "":
            return str(ns)
    counts = {}
    for s in set(g.subjects()):
        if isinstance(s, URIRef):
            ns = str(s).rsplit("#", 1)[0] + "#" if "#" in str(s) else str(s).rsplit("/", 1)[0] + "/"
            counts[ns] = counts.get(ns, 0) + 1
    return max(counts, key=counts.get)


def local(uri, ns):
    s = str(uri)
    if s.startswith(ns):
        return s[len(ns):]
    if s.startswith(str(XSD)):
        return "xsd:" + s[len(str(XSD)):]
    return s


def show(name):
    """':name' for a term of the ontology namespace; xsd:... and full IRIs as they are."""
    return name if name.startswith("xsd:") or "://" in name else ":" + name


def declared_terms(g, ns):
    """Map local name -> kind ('class', 'object_property', 'datatype_property', 'individual')."""
    terms = {}
    classes = set()
    for s, t in g.subject_objects(RDF.type):
        if not str(s).startswith(ns):
            continue
        if t in CLASS_TYPES:
            terms[local(s, ns)] = "class"
            classes.add(s)
        elif t in OBJ_PROP_TYPES:
            terms[local(s, ns)] = "object_property"
        elif t in DT_PROP_TYPES:
            terms[local(s, ns)] = "datatype_property"
        elif t in GENERIC_PROP_TYPES:
            rng = g.value(s, RDFS.range)
            is_dt = rng is not None and str(rng).startswith(str(XSD))
            terms.setdefault(local(s, ns), "datatype_property" if is_dt else "object_property")
    for s, t in g.subject_objects(RDF.type):
        if str(s).startswith(ns) and t in classes and local(s, ns) not in terms:
            terms[local(s, ns)] = "individual"
    # the ontology header is not a term
    for s in g.subjects(RDF.type, OWL.Ontology):
        terms.pop(local(s, ns), None)
    return terms


def check(onto_path, concepts, mapping):
    g = Graph().parse(onto_path, format="turtle")
    ns = ontology_namespace(g)
    terms = declared_terms(g, ns)
    problems = []

    kinds = {}
    for kind_key, kind in [("classes", "class"), ("object_properties", "object_property"),
                           ("datatype_properties", "datatype_property"), ("individuals", "individual")]:
        for c in concepts[kind_key]:
            kinds[c] = kind

    def m(c):  # rules term -> ontology local name (xsd:* stays as is)
        return c if c.startswith("xsd:") else mapping.get(c, None)

    # MISSING / KIND
    for c, kind in kinds.items():
        t = m(c)
        if t is None:
            problems.append(("MISSING", f"rules term :{c} has no entry in the mapping"))
        elif t not in terms:
            problems.append(("MISSING", f":{c} maps to :{t}, which the ontology does not declare"))
        elif terms[t] != kind:
            problems.append(("KIND", f":{c} should be a {kind}, but :{t} is a {terms[t]}"))

    # DUPLICATE
    seen = {}
    for c in kinds:
        t = m(c)
        if t is not None:
            if t in seen:
                problems.append(("DUPLICATE", f":{seen[t]} and :{c} both map to :{t}"))
            seen[t] = c

    # INVENTED
    image = {m(c) for c in kinds}
    for t in sorted(terms):
        if t not in image:
            problems.append(("INVENTED", f":{t} ({terms[t]}) is declared but no rule needs it"))

    # SIGNATURE: domain / range / individual types
    def uri(c):
        return URIRef(str(XSD) + c[4:]) if c.startswith("xsd:") else URIRef(ns + m(c))

    for kind_key in ("object_properties", "datatype_properties"):
        for c, sig in concepts[kind_key].items():
            if m(c) not in terms:
                continue
            for pred, name in ((RDFS.domain, "domain"), (RDFS.range, "range")):
                expected = uri(sig[name])
                actual = set(g.objects(uri(c), pred))
                if actual != {expected}:
                    got = ", ".join(sorted(show(local(a, ns)) for a in actual)) or "none"
                    want = sig[name] if sig[name].startswith("xsd:") else ":" + m(sig[name])
                    note = ""
                    if sig[name].startswith("xsd:"):
                        note = (f" (answers write this value as a plain literal of type {sig[name]}, e.g. "
                                f"{'3' if sig[name] == 'xsd:integer' else 'true'}; shapes that check another "
                                f"datatype would reject every correct answer)")
                    problems.append(("SIGNATURE", f":{m(c)} {name} should be {want}, found {got}{note}"))
    for c, sig in concepts["individuals"].items():
        if m(c) not in terms:
            continue
        expected = {uri(x) for x in sig["types"]}
        actual = set(g.objects(uri(c), RDF.type)) - SCHEMA_TYPES
        if actual != expected:
            exp = ", ".join(sorted(":" + m(x) for x in sig["types"]))
            got = ", ".join(sorted(show(local(a, ns)) for a in actual)) or "none"
            problems.append(("SIGNATURE", f":{m(c)} should have type {exp}, found {got}"))

    # UNDECLARED: namespace terms used anywhere but never declared
    used = {o for o in g.objects() if isinstance(o, URIRef) and str(o).startswith(ns)}
    used |= {p for p in g.predicates() if str(p).startswith(ns)}
    for u in sorted(used):
        if local(u, ns) not in terms:
            problems.append(("UNDECLARED", f":{local(u, ns)} is used but never declared"))

    return ns, terms, problems


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("ontology")
    ap.add_argument("--concepts", default="concepts_hard.json")
    ap.add_argument("--mapping", default="term_mapping.json")
    ap.add_argument("--variant", help="key in the mapping file, e.g. v2")
    a = ap.parse_args()

    concepts = json.load(open(a.concepts))
    mapping = json.load(open(a.mapping))
    if a.variant:
        mapping = mapping[a.variant]["rules_term_to_ontology_term"]

    ns, terms, problems = check(a.ontology, concepts, mapping)
    print(f"{a.ontology}: namespace {ns}, {len(terms)} terms declared")
    if not problems:
        print("  OK - nothing missing, invented or mismatched")
    for kind, msg in problems:
        print(f"  {kind:<10} {msg}")
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
