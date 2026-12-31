"""Questions about the "Properties" part of the rules ([gate] property_check, self gate only).

The model's own examples rarely break the "Properties" part, so a missing sh:maxCount or sh:in goes unnoticed. This
check changes one value in the model's own accepted VALID examples and looks at which changes its SHACL still accepts.
It cannot know whether the rules forbid the change (a topic may have several parents), so it asks and does not
reject. It reads the model's ontology and examples only: no gold knowledge.

Changes, per property of the model's ontology:
    two_values      a second value                     (not asked if a valid example already has two)
    missing         the value removed                  (not asked if a valid example already leaves it out)
    unknown_value   a value outside a fixed list       (range with owl:oneOf or named individuals)
    value_X         the listed value X that no valid example uses for this property, e.g. a book with the shelf size
                    :Oversized               (two properties share one list of values)
    negative        a negative number                  (numeric range)
"""
from rdflib import BNode, Graph, Literal, URIRef
from rdflib.collection import Collection
from rdflib.namespace import OWL, RDF, RDFS, XSD

MAX_ASKED = 2        # a question is sent at most this often
MAX_TRIES = 6        # changed examples tested per question; the first accepted one is enough
NUMERIC = {XSD.integer, XSD.nonNegativeInteger, XSD.positiveInteger, XSD.int, XSD.long, XSD.decimal, XSD.double, XSD.float}


def _name(term):
    text = str(term)
    return text.rsplit("#", 1)[-1].rsplit("/", 1)[-1]


def _show(value):
    return f'"{value}"' if isinstance(value, Literal) and value.datatype in (None, XSD.string) else \
        str(value) if isinstance(value, Literal) else f":{_name(value)}"


def _copy(graph):
    out = Graph()
    for prefix, namespace in graph.namespaces():
        out.bind(prefix, namespace)
    for triple in graph:
        out.add(triple)
    return out


def _fixed_values(ontology, ns, cls):
    """The values of an enumerated class: owl:oneOf (also inside owl:equivalentClass) or its named individuals."""
    values = set()
    for node in [cls, *ontology.objects(cls, OWL.equivalentClass)]:
        for lst in ontology.objects(node, OWL.oneOf):
            values |= set(Collection(ontology, lst))
    return sorted(values | {s for s in ontology.subjects(RDF.type, cls) if str(s).startswith(ns)}, key=str)


def _is_standard(term):
    """A term of RDF, RDFS, OWL or XSD: a range of owl:Class would make every class of the ontology a listed value."""
    return str(term).startswith((str(RDF), str(RDFS), str(OWL), str(XSD)))


def _with_listed_value(graphs, ontology, prop, cls, value):
    """The valid examples with the property filled in, for a property that none of them uses."""
    out = []
    for g in graphs:
        for node in sorted(_instances(g, ontology, cls), key=str):
            new = _copy(g)
            new.add((node, prop, value))
            out.append(new)
    return out


def _unused_shared_values(ontology, valid_graphs, prop, rng, values):
    """Listed values that no valid example uses for prop. Only when prop shares the list with another property, and the
    values are plain values: a topic has properties itself, so any topic can be a parent."""
    if rng is None or not values or (None, RDFS.domain, rng) in ontology:
        return []
    if not any(p != prop for p in ontology.subjects(RDFS.range, rng)):
        return []
    used = {o for g in valid_graphs for o in g.objects(None, prop)}
    return [v for v in values if v not in used]


def _with_clone(graph, node, ns):
    """(graph, clone): a copy of node with the same outgoing triples and nothing pointing to it."""
    out, clone = _copy(graph), URIRef(f"{ns}{_name(node)}_copy")
    for p, o in graph.predicate_objects(node):
        out.add((clone, p, o))
    return out, clone


def _second_value(graph, prop, value, values, ns):
    """(graph, a value of the same kind that is different from value)"""
    if isinstance(value, Literal):
        if value.datatype == XSD.boolean:
            return _copy(graph), Literal(not value.toPython())
        if value.datatype in NUMERIC:
            return _copy(graph), Literal(int(value) + 1, datatype=value.datatype)
        return _copy(graph), Literal(f"{value} 2", datatype=value.datatype)
    others = [v for v in values if v != value]
    if others:
        return _copy(graph), others[0]
    return _with_clone(graph, value, ns)


def _changes(graph, prop, kind, values, ns):
    """Changed copies of one valid example: [(description, graph)]"""
    for s, o in sorted(graph.subject_objects(prop), key=str):
        for g, node in ((_copy(graph), s), _with_clone(graph, s, ns)):   # the clone: e.g. a shelf without books
            if kind == "two_values":
                g, second = _second_value(g, prop, o, values, ns)
                g.add((node, prop, second))
                control = _copy(g)   # the second value alone: what is wrong here is not wrong because of two values
                control.remove((node, prop, o))
                text = f"two values of :{_name(prop)}: {_show(o)} and {_show(second)}"
            else:
                g.remove((node, prop, o))
                if kind == "missing":
                    text = f"no :{_name(prop)}"
                else:
                    new = Literal(-1) if kind == "negative" else URIRef(ns + "SomethingElse")
                    if kind.startswith("value_"):
                        new = next(v for v in values if _name(v) == kind[len("value_"):])
                    if isinstance(o, Literal) and kind == "unknown_value":
                        new = Literal("something else")
                    g.add((node, prop, new))
                    text = f"the value {_show(new)} for :{_name(prop)}"
            yield node, text, g, control if kind == "two_values" else None


def _instances(graph, ontology, cls):
    """Nodes of a class: typed in the example, or using a property whose rdfs:domain is the class."""
    return set(graph.subjects(RDF.type, cls)) | {s for p in ontology.subjects(RDFS.domain, cls) for s in graph.subjects(p, None)}


def _allowed_by_examples(graphs, ontology, prop, kind, cls):
    """The model's own valid examples already show that two values, or no value, are fine."""
    for g in graphs:
        holders = set(g.subjects(prop, None))
        if kind == "two_values" and any(len(set(g.objects(s, prop))) > 1 for s in holders):
            return True
        if kind == "missing" and cls is not None and _instances(g, ontology, cls) - holders:
            return True
    return False


def _accepted(violations, graph, control):
    """True when no constraint rejects the change itself. A second value counts as rejected only by a constraint that
    accepts the second value alone; e.g. "large books need an oversized shelf" says nothing about two sizes."""
    found = violations(graph)
    if not found or control is None:
        return found is not None and not found
    alone = violations(control)
    return alone is not None and found <= alone


def open_questions(ontology, ns, valid_graphs, violations):
    """Changes that the SHACL accepts. violations(graph) -> set of violated constraints | None (could not be run).
    Returns [{"key": "bookSize:two_values", "text", "turtle"}], one per property and kind of change."""
    out = []
    properties = {p for t in (OWL.ObjectProperty, OWL.DatatypeProperty, RDF.Property)
                  for p in ontology.subjects(RDF.type, t) if not isinstance(p, BNode) and str(p).startswith(ns)}
    for prop in sorted(properties, key=str):
        cls, rng = ontology.value(prop, RDFS.domain), ontology.value(prop, RDFS.range)
        values = _fixed_values(ontology, ns, rng) if rng is not None and not _is_standard(rng) else []
        if not values:   # no list in the ontology: values that the examples use without describing them
            objects = {o for g in valid_graphs for o in g.objects(None, prop) if isinstance(o, URIRef)}
            if objects and not any((o, None, None) in g for g in valid_graphs for o in objects):
                values = sorted(objects, key=str)
        kinds = ["two_values", "missing"] + (["unknown_value"] if values else []) \
            + [f"value_{_name(v)}" for v in _unused_shared_values(ontology, valid_graphs, prop, rng, values)] \
            + (["negative"] if rng in NUMERIC else [])
        examples = valid_graphs
        if values and cls is not None and not any((None, prop, None) in g for g in valid_graphs):
            examples = _with_listed_value(valid_graphs, ontology, prop, cls, values[0])
        for kind in kinds:
            if _allowed_by_examples(valid_graphs, ontology, prop, kind, cls):
                continue
            tried = 0
            for node, text, graph, control in (c for g in examples for c in _changes(g, prop, kind, values, ns)):
                if tried == MAX_TRIES:
                    break
                tried += 1
                turtle = graph.serialize(format="turtle")   # before violations(), which may add the ontology
                if _accepted(violations, graph, control):
                    owner = f"a :{_name(cls)}" if isinstance(cls, URIRef) else f":{_name(node)}"
                    out.append({"key": f"{_name(prop)}:{kind}", "text": f"{owner} with {text}", "turtle": turtle})
                    break
    return out


def feedback_lines(questions):
    lines = ["Your SHACL agrees with all your own examples. Before it is accepted, check the changes below. Each one is one "
             "of your valid examples with one value changed, and your SHACL accepts all of them. Read the rules text "
             "again for each one, also the \"Properties\" part, and decide whether the rules allow it:",
             "- If the rules do not allow it, add the constraint that rejects it.",
             "- If the rules allow it, change nothing for it.", ""]
    lines += [f"{n}. {q['text']}" for n, q in enumerate(questions, start=1)]
    return lines + ["", "If the rules allow all of them, send the same files again."]
