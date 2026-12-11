"""owl2shacl: SHACL shapes from the OWL axioms of a Loop 1 ontology.

With shacl_from = "owl" the ontology is the single source of truth. Every rule that OWL can
express is an OWL axiom in the ontology, and this module converts those axioms to SHACL
without an LLM. What OWL cannot express (two paths that meet at one node, counting,
comparisons, "no other ..." = a join plus negation) the LLM writes by hand as
sh:SPARQLConstraint in the SHACL section. The SHACL that Loop 2 uses is both parts merged.

Converted (C is a named class, p a property, X a named class or an XSD datatype):

  C rdfs:subClassOf [ owl:onProperty p ; owl:cardinality n ]           sh:minCount n ; sh:maxCount n
                     owl:minCardinality n / owl:maxCardinality n        sh:minCount n / sh:maxCount n
                     owl:qualifiedCardinality n ; owl:onClass X         sh:qualifiedValueShape [ sh:class X ] ;
                       (also min / max, and owl:onDataRange)              sh:qualifiedMinCount n ; sh:qualifiedMaxCount n
                     owl:someValuesFrom X                               sh:qualifiedValueShape [ sh:class X ] ;
                                                                          sh:qualifiedMinCount 1
                     owl:allValuesFrom X                                sh:class X  (sh:datatype for XSD)
                     owl:hasValue v                                     sh:hasValue v
  p a owl:FunctionalProperty                                            sh:maxCount 1 on the subjects of p
  p rdfs:range xsd:...  (datatype property)                             sh:datatype on the subjects of p

XSD types derived from xsd:integer (xsd:nonNegativeInteger, xsd:positiveInteger, xsd:int, ...) become
sh:or ( [ sh:datatype xsd:integer ] [ sh:datatype <the subtype> ] ) plus the subtype's bounds
(sh:minInclusive / sh:maxInclusive). sh:datatype compares the datatype IRI exactly: a plain Turtle
number such as 5 is always xsd:integer, so sh:datatype xsd:nonNegativeInteger alone rejects 5, and
sh:datatype xsd:integer alone rejects "5"^^xsd:nonNegativeInteger. Both are valid values in OWL.

Each shape from a restriction gets the rule numbers of the restriction's rdfs:comment or
rdfs:label ("Rule 2") as sh:description, so the self-test gate can match it to a rule.
Shapes from property axioms are labelled "Ontology axiom" and belong to no rule.
Any other class axiom (a complex class expression, a restriction kind not listed above)
cannot be converted and is reported back, so the LLM can write it as a SPARQL constraint.
"""
import re

from rdflib import BNode, Graph, Literal, URIRef
from rdflib.collection import Collection
from rdflib.namespace import OWL, RDF, RDFS, SH, XSD

_RULE_REF = re.compile(r"Rule\s*(\d+)", re.IGNORECASE)

CARDINALITY = {   # OWL cardinality term -> (SHACL min, SHACL max), qualified or not
    OWL.cardinality: (SH.minCount, SH.maxCount),
    OWL.minCardinality: (SH.minCount, None),
    OWL.maxCardinality: (None, SH.maxCount),
    OWL.qualifiedCardinality: (SH.qualifiedMinCount, SH.qualifiedMaxCount),
    OWL.minQualifiedCardinality: (SH.qualifiedMinCount, None),
    OWL.maxQualifiedCardinality: (None, SH.qualifiedMaxCount),
}
QUALIFIED = {OWL.qualifiedCardinality, OWL.minQualifiedCardinality, OWL.maxQualifiedCardinality}

# What the hand-written SHACL section may contain: targets, SPARQL constraints, prefixes, labels.
ALLOWED_SH = {SH.targetClass, SH.targetNode, SH.targetSubjectsOf, SH.targetObjectsOf, SH.sparql, SH.select,
              SH.ask, SH.prefixes, SH.declare, SH.prefix, SH.namespace, SH.message, SH.description, SH.name,
              SH.severity, SH.deactivated}


def short(term, graph):
    """A readable name for messages, e.g. :Book."""
    if isinstance(term, URIRef):
        try:
            prefix, _, name = graph.compute_qname(term, generate=False)
            return f"{prefix}:{name}" if prefix else f":{name}"
        except Exception:
            return f"<{term}>"
    return str(term)


def rule_label(graph, node):
    """sh:description for a converted shape: "Rule 2" (rules named in the axiom), else "Ontology axiom"."""
    numbers = sorted({int(n) for p in (RDFS.comment, RDFS.label) for o in graph.objects(node, p)
                      for n in _RULE_REF.findall(str(o))})
    return ", ".join(f"Rule {n}" for n in numbers) if numbers else "Ontology axiom"


def is_datatype(term):
    return isinstance(term, URIRef) and str(term).startswith(str(XSD))


# XSD integer subtypes -> (lowest, highest) value; None means unbounded on that side.
INTEGER_SUBTYPES = {
    XSD.nonNegativeInteger: (0, None),
    XSD.positiveInteger: (1, None),
    XSD.nonPositiveInteger: (None, 0),
    XSD.negativeInteger: (None, -1),
    XSD.long: (-2**63, 2**63 - 1),
    XSD.int: (-2**31, 2**31 - 1),
    XSD.short: (-2**15, 2**15 - 1),
    XSD.byte: (-2**7, 2**7 - 1),
    XSD.unsignedLong: (0, 2**64 - 1),
    XSD.unsignedInt: (0, 2**32 - 1),
    XSD.unsignedShort: (0, 2**16 - 1),
    XSD.unsignedByte: (0, 2**8 - 1),
}


def datatype_constraints(datatype, shapes):
    """[(SHACL parameter, value)] for an XSD datatype.

    An integer subtype becomes sh:or (xsd:integer or the subtype) plus its bounds; the sh:or list is
    added to the shapes graph.
    """
    if datatype not in INTEGER_SUBTYPES:
        return [(SH.datatype, datatype)]
    low, high = INTEGER_SUBTYPES[datatype]
    alternatives = []
    for allowed in (XSD.integer, datatype):
        alternative = BNode()
        shapes.add((alternative, SH.datatype, allowed))
        alternatives.append(alternative)
    head = BNode()
    Collection(shapes, head, alternatives)
    constraints = [(SH["or"], head)]
    if low is not None:
        constraints.append((SH.minInclusive, Literal(low)))
    if high is not None:
        constraints.append((SH.maxInclusive, Literal(high)))
    return constraints


def filler_constraint(filler, shapes):
    """[(SHACL parameter, value)] for a named class or XSD datatype, else None (a complex expression)."""
    if isinstance(filler, URIRef):
        return datatype_constraints(filler, shapes) if is_datatype(filler) else [(SH["class"], filler)]
    return None


def convert(ontology):
    """OWL axioms of an ontology graph -> (shapes graph, [problems for axioms that cannot be converted])."""
    shapes, problems = Graph(), []
    for prefix, namespace in ontology.namespaces():
        shapes.bind(prefix, namespace, override=True)
    shapes.bind("sh", SH)

    def property_shape(target_kind, target, path, label, message):
        node, prop = BNode(), BNode()
        shapes.add((node, RDF.type, SH.NodeShape))
        shapes.add((node, target_kind, target))
        shapes.add((node, SH.description, Literal(label)))
        shapes.add((node, SH.property, prop))
        shapes.add((prop, SH.path, path))
        shapes.add((prop, SH.description, Literal(label)))
        shapes.add((prop, SH.message, Literal(f"{label}: {message}")))
        return prop

    # 1. restrictions on named classes
    for cls, restriction in ontology.subject_objects(RDFS.subClassOf):
        if not isinstance(restriction, BNode):
            continue   # C rdfs:subClassOf D between named classes: a hierarchy, nothing to check
        if (restriction, RDF.type, OWL.Restriction) not in ontology or not isinstance(cls, URIRef):
            problems.append(f"{short(cls, ontology)} rdfs:subClassOf a class expression that owl2shacl cannot "
                            "convert (only owl:Restriction on a named class). Write this rule as a SPARQL "
                            "constraint in the SHACL section instead.")
            continue
        path = ontology.value(restriction, OWL.onProperty)
        if not isinstance(path, URIRef):
            problems.append(f"A restriction on {short(cls, ontology)} has no owl:onProperty with a named property.")
            continue
        label = rule_label(ontology, restriction)
        what = f"{short(cls, ontology)}, property {short(path, ontology)}"
        converted = False
        for term, (low, high) in CARDINALITY.items():
            count = ontology.value(restriction, term)
            if count is None:
                continue
            prop = property_shape(SH.targetClass, cls, path, label, f"{what} needs "
                                  + ("exactly" if low and high else "at least" if low else "at most") + f" {count}")
            for parameter in (low, high):
                if parameter is not None:
                    shapes.add((prop, parameter, Literal(int(count))))
            if term in QUALIFIED:
                filler = ontology.value(restriction, OWL.onClass) or ontology.value(restriction, OWL.onDataRange)
                constraint = filler_constraint(filler, shapes)
                if constraint is None:
                    problems.append(f"The qualified cardinality on {what} needs owl:onClass or owl:onDataRange "
                                    "with a named class or an XSD datatype.")
                    continue
                inner = BNode()
                shapes.add((prop, SH.qualifiedValueShape, inner))
                for parameter, value in constraint:
                    shapes.add((inner, parameter, value))
            converted = True
        some = ontology.value(restriction, OWL.someValuesFrom)
        if some is not None:
            constraint = filler_constraint(some, shapes)
            if constraint is None:
                problems.append(f"owl:someValuesFrom on {what} is a class expression; owl2shacl needs a named "
                                "class or an XSD datatype. Use a SPARQL constraint instead.")
            else:
                prop = property_shape(SH.targetClass, cls, path, label, f"{what} needs a value of {short(some, ontology)}")
                inner = BNode()
                shapes.add((prop, SH.qualifiedValueShape, inner))
                for parameter, value in constraint:
                    shapes.add((inner, parameter, value))
                shapes.add((prop, SH.qualifiedMinCount, Literal(1)))
                converted = True
        every = ontology.value(restriction, OWL.allValuesFrom)
        if every is not None:
            constraint = filler_constraint(every, shapes)
            if constraint is None:
                problems.append(f"owl:allValuesFrom on {what} is a class expression; owl2shacl needs a named "
                                "class or an XSD datatype. Use a SPARQL constraint instead.")
            else:
                prop = property_shape(SH.targetClass, cls, path, label,
                                      f"{what}: every value must be {short(every, ontology)}")
                for parameter, value in constraint:
                    shapes.add((prop, parameter, value))
                converted = True
        value = ontology.value(restriction, OWL.hasValue)
        if value is not None:
            prop = property_shape(SH.targetClass, cls, path, label, f"{what} must have the value {short(value, ontology)}")
            shapes.add((prop, SH.hasValue, value))
            converted = True
        if not converted and not any(f"{what}" in p for p in problems):
            problems.append(f"The restriction on {what} uses no axiom owl2shacl can convert (cardinality, "
                            "someValuesFrom, allValuesFrom, hasValue). Use a SPARQL constraint instead.")

    # 2. property axioms (structure, no rule)
    for prop in ontology.subjects(RDF.type, OWL.FunctionalProperty):
        if isinstance(prop, URIRef):
            shape = property_shape(SH.targetSubjectsOf, prop, prop, "Ontology axiom",
                                   f"{short(prop, ontology)} is functional: at most one value")
            shapes.add((shape, SH.maxCount, Literal(1)))
    for prop in ontology.subjects(RDF.type, OWL.DatatypeProperty):
        datatype = ontology.value(prop, RDFS.range)
        if isinstance(prop, URIRef) and is_datatype(datatype):
            shape = property_shape(SH.targetSubjectsOf, prop, prop, "Ontology axiom",
                                   f"values of {short(prop, ontology)} must be {short(datatype, ontology)}")
            for parameter, value in datatype_constraints(datatype, shapes):
                shapes.add((shape, parameter, value))
    return shapes, problems


def not_sparql_only(hand):
    """SHACL terms in the hand-written part that are not targets / SPARQL / labels: they belong in the OWL."""
    return sorted({f"sh:{str(p)[len(str(SH)):]}" for p in hand.predicates()
                   if str(p).startswith(str(SH)) and p not in ALLOWED_SH})


def merge(converted, hand):
    """The SHACL that Loop 2 uses: converted shapes + hand-written SPARQL shapes, as one Turtle text."""
    merged = Graph()
    for graph in (converted, hand):
        for prefix, namespace in graph.namespaces():
            merged.bind(prefix, namespace, override=False)
        for triple in graph:
            merged.add(triple)
    return ("# Generated: owl2shacl (OWL axioms of Ontology.ttl) + the hand-written SPARQL constraints "
            "(SHACL_sparql.ttl).\n" + merged.serialize(format="turtle"))
