"""Random test worlds read off the LLM's OWN ontology (no gold knowledge).

Used by the dual-encoding check (dual_encoding.py): the worlds only need to be well-typed
instances of the ontology the LLM wrote; which of them follow the rules is NOT known here.
Two encodings of the rules (the LLM's SHACL and an independent SPARQL encoding) judge them,
and a world they disagree on shows that one of the two is wrong.

What is generated, per world (fixed seed, small sizes):
  - 1-5 fresh subjects for every class of the ontology's namespace that has no named
    individuals (an enumeration class such as a size keeps its named individuals as values)
  - for every property with rdfs:domain D and rdfs:range R, on each subject of D:
      object property, R an enumeration     one of R's named individuals
      object property, R a generated class  one of the world's subjects of R
      object property with D == R           a two-level forest (roots without a value,
                                            others point to a root): no cycles, no chains
      xsd:integer (and other numeric)       a small integer 0..4
      xsd:boolean                           true / false
      xsd:string (or other)                 a short string
    "clean" worlds (even index) give a property 0 or 1 value; "noisy" worlds (odd index) may
    give 2 values and use -1 for integers.

Nothing here reads concepts_*.json, checker.py, mutations.py, scenario.py or reference.ttl.
"""
import random

from rdflib import Graph, Literal, URIRef
from rdflib.namespace import OWL, RDF, RDFS, XSD

NUMERIC = {XSD.integer, XSD.int, XSD.long, XSD.short, XSD.nonNegativeInteger, XSD.positiveInteger,
           XSD.decimal, XSD.double, XSD.float}


def _local(term):
    return str(term).rsplit("#", 1)[-1].rsplit("/", 1)[-1]


def ontology_signature(ontology, ns):
    """-> (classes to instantiate, {enumeration class: [individuals]}, [(property, domain, range, is_object)])."""
    classes = sorted({c for c in ontology.subjects(RDF.type, OWL.Class) if isinstance(c, URIRef) and str(c).startswith(ns)}
                     | {c for c in ontology.subjects(RDF.type, RDFS.Class) if isinstance(c, URIRef) and str(c).startswith(ns)},
                     key=str)
    members = {}
    for c in classes:
        found = sorted({s for s in ontology.subjects(RDF.type, c) if isinstance(s, URIRef)}, key=str)
        if found:
            members[c] = found
    props = []
    for kind, is_object in ((OWL.ObjectProperty, True), (OWL.DatatypeProperty, False), (RDF.Property, None)):
        for p in sorted(ontology.subjects(RDF.type, kind), key=str):
            if not isinstance(p, URIRef) or any(q == p for q, *_ in props):
                continue
            d, r = ontology.value(p, RDFS.domain), ontology.value(p, RDFS.range)
            if not isinstance(d, URIRef) or not isinstance(r, URIRef):
                continue
            obj = is_object if is_object is not None else not str(r).startswith(str(XSD))
            props.append((p, d, r, obj))
    generated = [c for c in classes if c not in members]
    return generated, members, props


def _literal(rng, rand, noisy):
    if rng in NUMERIC:   # typed with the ontology's own range; -1 only where the type allows it
        low = 1 if rng == XSD.positiveInteger else (-1 if noisy and rng == XSD.integer else 0)
        return Literal(str(rand.randint(low, 4)), datatype=rng)
    if rng == XSD.boolean:
        return Literal(rand.random() < 0.5)
    return Literal(rand.choice(["a", "b", "c"]))


def random_world(ontology, ns, seed, noisy=False, max_subjects=5):
    """One random, well-typed world in the ontology's vocabulary (fresh subjects under ns + 'w')."""
    rand = random.Random(seed)
    generated, members, props = ontology_signature(ontology, ns)
    g = Graph()
    g.bind("", ns)
    g.bind("xsd", str(XSD))
    subjects = {}
    for c in generated:
        subjects[c] = [URIRef(f"{ns}{_local(c)}{i}") for i in range(1, rand.randint(1, max_subjects) + 1)]
        for s in subjects[c]:
            g.add((s, RDF.type, c))
    for p, d, r, is_object in props:
        if d not in subjects:   # no fresh subjects for an enumeration or a foreign class
            continue
        if is_object and d == r:   # hierarchy-like: a two-level forest
            nodes = subjects[d]
            roots = nodes[:max(1, rand.randint(1, len(nodes)))]
            for s in nodes:
                if s not in roots and rand.random() < 0.85:
                    g.add((s, p, rand.choice(roots)))
            continue
        if is_object:
            values = members.get(r) or subjects.get(r)
            if not values:
                continue
        for s in subjects[d]:
            weights = [0.25, 0.65, 0.10] if noisy else [0.2, 0.8, 0.0]
            n = rand.choices([0, 1, 2], weights=weights)[0]
            for _ in range(n):
                g.add((s, p, rand.choice(values) if is_object else _literal(r, rand, noisy)))
    return g


def random_worlds(ontology, ns, n, seed):
    """n worlds; even ones clean, odd ones noisy. -> [(name, graph)]."""
    return [(f"random world {i + 1} (seed {seed + i}{', noisy' if i % 2 else ''})",
             random_world(ontology, ns, seed + i, noisy=bool(i % 2))) for i in range(n)]
