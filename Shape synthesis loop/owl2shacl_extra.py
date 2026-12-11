"""Supplement to the vendored owl2shacl rules (third_party/owl2shacl/owl2sh-open.ttl).

This is OUR code, not part of owl2shacl. owl2shacl (sparna-git/owl2shacl, LGPL-3.0) turns most OWL
axioms into SHACL, but some axioms that the "Properties" part of the rules needs are not covered.
This module adds them, after owl2shacl has run, and is kept apart so that it is clear which
constraints come from owl2shacl and which from here:

  preprocess(g)   restrictions written as  C owl:equivalentClass [ a owl:Restriction ... ]  are
                  copied to  C rdfs:subClassOf [ ... ]  (owl2shacl only reads rdfs:subClassOf
                  restrictions; it follows owl:equivalentClass only for owl:intersectionOf)
  supplement(..)  adds to the derived property shapes:
    - sh:in ( ... )      when the range (rdfs:range, owl:allValuesFrom or a qualified owl:onClass) is
                         a class defined as  owl:equivalentClass [ owl:oneOf ( ... ) ]  or is an
                         anonymous  [ owl:oneOf ( ... ) ]  (owl2shacl only reads owl:oneOf written
                         on the range IRI itself or on an equivalent rdfs:Datatype)
    - sh:datatype D + facets (sh:minInclusive, sh:maxInclusive, sh:minExclusive, sh:maxExclusive,
                         sh:minLength, sh:maxLength, sh:pattern)  when the range or owl:allValuesFrom
                         is a datatype restriction  [ a rdfs:Datatype ; owl:onDatatype D ;
                         owl:withRestrictions ( [ xsd:minInclusive 0 ] ) ]  (owl2shacl skips every
                         range that is not an IRI)
    - sh:minCount / sh:maxCount  for a qualified cardinality whose owl:onDataRange / owl:onClass is
                         such an anonymous range over the property's own range (owl2shacl only
                         handles an IRI there); the facets / sh:in are added as above
    - sh:nodeKind sh:IRI for every owl:ObjectProperty (owl2shacl writes no sh:nodeKind for object
                         properties; sh:class alone would also accept a typed blank node)

The shapes are represented as {(class, property): [(sh:predicate, value), ...]} where value is an
rdflib term, ("list", [terms]) for an RDF list, or ("node", [(predicate, value), ...]) for a nested
blank-node shape (see owl2shacl_gen.collect_shapes).
"""
from rdflib import BNode, Literal, URIRef
from rdflib.collection import Collection
from rdflib.namespace import OWL, RDF, RDFS, SH, XSD

FACETS = {XSD.minInclusive: SH.minInclusive, XSD.maxInclusive: SH.maxInclusive,
          XSD.minExclusive: SH.minExclusive, XSD.maxExclusive: SH.maxExclusive,
          XSD.minLength: SH.minLength, XSD.maxLength: SH.maxLength, XSD.pattern: SH.pattern}


def preprocess(g):
    """Copy owl:equivalentClass restrictions to rdfs:subClassOf (in place); returns g."""
    for c, r in list(g.subject_objects(OWL.equivalentClass)):
        if isinstance(r, BNode) and (r, RDF.type, OWL.Restriction) in g:
            g.add((c, RDFS.subClassOf, r))
    return g


def _items(g, head):
    try:
        return list(Collection(g, head))
    except Exception:
        return []


def enumeration(g, cls):
    """The individuals of a class given by owl:oneOf (on the class, or on an anonymous equivalent class)."""
    if cls is None:
        return None
    for head in g.objects(cls, OWL.oneOf):
        return _items(g, head)
    for eq in g.objects(cls, OWL.equivalentClass):
        if isinstance(eq, BNode):
            for head in g.objects(eq, OWL.oneOf):
                return _items(g, head)
    return None


def datatype_restriction(g, node):
    """(base datatype, [(sh:facet, value)]) of an anonymous  [ owl:onDatatype D ; owl:withRestrictions (...) ]."""
    if not isinstance(node, BNode):
        return None
    base = g.value(node, OWL.onDatatype)
    if base is None:
        for eq in g.objects(node, OWL.equivalentClass):   # [ owl:equivalentClass [ owl:onDatatype ... ] ]
            found = datatype_restriction(g, eq)
            if found:
                return found
        return None
    facets = []
    for head in g.objects(node, OWL.withRestrictions):
        for item in _items(g, head):
            for p, v in g.predicate_objects(item):
                if p in FACETS:
                    facets.append((FACETS[p], v))
    return base, facets


def _value_constraints(g, value_range):
    """The constraints an anonymous range or an enumerated class adds (empty if owl2shacl covers it)."""
    out = []
    dr = datatype_restriction(g, value_range)
    if dr:
        out.append((SH.datatype, dr[0]))
        out += dr[1]
        return out
    members = enumeration(g, value_range)
    if members is not None:
        out.append((SH["in"], ("list", members)))
    return out


def _has(constraints, pred):
    return any(p == pred for p, _ in constraints)


def _add(shapes, key, new):
    lst = shapes.setdefault(key, [])
    for p, v in new:
        if (p, v) in lst:
            continue
        if p in (SH.datatype, SH["in"], SH.nodeKind) and _has(lst, p):
            continue   # owl2shacl already wrote one (e.g. sh:in from owl:oneOf on the range IRI)
        if p == SH.datatype and _has(lst, SH["class"]):
            lst[:] = [(q, w) for q, w in lst if q != SH["class"]]   # a datatype restriction is no class
        lst.append((p, v))


def supplement(g, shapes):
    """Add the constraints listed in the module docstring to shapes (in place); returns shapes."""
    # 1. ranges of the properties of every derived shape
    for (cls, prop) in list(shapes):
        rng = g.value(prop, RDFS.range)
        if rng is not None:
            _add(shapes, (cls, prop), _value_constraints(g, rng))
        if (prop, RDF.type, OWL.ObjectProperty) in g:
            _add(shapes, (cls, prop), [(SH.nodeKind, SH.IRI)])
    # 2. restrictions on a class (rdfs:subClassOf after preprocess)
    for cls, r in g.subject_objects(RDFS.subClassOf):
        if not isinstance(cls, URIRef) or not isinstance(r, BNode) or (r, RDF.type, OWL.Restriction) not in g:
            continue
        prop = g.value(r, OWL.onProperty)
        if not isinstance(prop, URIRef):
            continue
        key = (cls, prop)
        avf = g.value(r, OWL.allValuesFrom)
        if avf is not None and not isinstance(avf, URIRef):
            _add(shapes, key, _value_constraints(g, avf))
        elif isinstance(avf, URIRef) and enumeration(g, avf) is not None:
            _add(shapes, key, _value_constraints(g, avf))
        qualifier = g.value(r, OWL.onDataRange) or g.value(r, OWL.onClass)
        if qualifier is None:
            continue
        rng = g.value(prop, RDFS.range)
        anonymous = not isinstance(qualifier, URIRef)
        if anonymous:
            dr = datatype_restriction(g, qualifier)
            if dr is not None and rng is not None and dr[0] != rng:
                continue   # a really qualified count (only some values): not expressed here
            for card, preds in ((OWL.qualifiedCardinality, (SH.minCount, SH.maxCount)),
                                (OWL.minQualifiedCardinality, (SH.minCount,)),
                                (OWL.maxQualifiedCardinality, (SH.maxCount,))):
                n = g.value(r, card)
                if n is not None:
                    _add(shapes, key, [(p, Literal(int(n))) for p in preds])
        _add(shapes, key, _value_constraints(g, qualifier))
        if anonymous or enumeration(g, qualifier) is not None:
            if (prop, RDF.type, OWL.ObjectProperty) in g:
                _add(shapes, key, [(SH.nodeKind, SH.IRI)])
    return shapes
