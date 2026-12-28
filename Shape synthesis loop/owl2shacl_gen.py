"""Method 4 ([run] generation = "owl2shacl"): structural SHACL shapes derived from the OWL axioms.

The LLM states every constraint of the "Properties" part of the rules as OWL axioms in its ontology
(cardinality restrictions or owl:FunctionalProperty, rdfs:range with xsd types, owl:oneOf for
enumerations, datatype restrictions for "non-negative"). This module derives the structural SHACL
shapes from these axioms deterministically, and the LLM writes SHACL only for the numbered rules
(cross-entity logic, SPARQL constraints). The pattern follows "Ontology-based Grounding and Feedback
for Reliable LLM-based AAS Generation", which uses owl2shacl.

    derive_shapes(ontology_text) -> shacl_text      the derived shapes as Turtle
    merge(derived_shacl, llm_shacl) -> shacl_text   the LLM's SHACL followed by the derived shapes
    derive_and_merge(...)                           both, as used by shape_loop.py
    feedback_note(feedback)                         tells the LLM to fix the ontology when a derived
                                                    shape failed

How the shapes are derived:
  1. owl2shacl (third_party/owl2shacl/owl2sh-open.ttl, https://github.com/sparna-git/owl2shacl,
     LGPL-3.0, SHACL-AF rules) is run with pySHACL (shacl_rules, advanced=True) on the ontology.
  2. owl2shacl_extra.py (our supplement) adds what owl2shacl does not express (sh:in for classes
     enumerated through owl:equivalentClass [ owl:oneOf ], datatype facets such as sh:minInclusive,
     sh:nodeKind sh:IRI for object properties, anonymous qualified ranges).
  3. The result is written as one sh:NodeShape per class and property, with sh:targetClass and one
     property shape per constraint. Each shape gets sh:description "Rule <n>" when the property's
     annotations (rdfs:comment, rdfs:label, ...) name the rule, else "Properties", and an sh:message
     that says it was derived from the ontology (DERIVED_MARK), so the gate's messages and the
     feedback show it. sh:node constraints of owl2shacl (from owl:equivalentClass/owl:hasValue
     classes) are left out: the class shapes they point to are not kept.
"""
import json
import re
from pathlib import Path

from rdflib import BNode, Graph, Literal, URIRef
from rdflib.collection import Collection
from rdflib.namespace import OWL, RDF, RDFS, SH, XSD

import owl2shacl_extra

RULES_FILE = Path(__file__).resolve().parent / "third_party" / "owl2shacl" / "owl2sh-open.ttl"
DERIVED_MARK = "derived from the ontology"
STANDARD_PREFIXES = {"sh": str(SH), "xsd": str(XSD), "rdf": str(RDF), "rdfs": str(RDFS), "owl": str(OWL)}
HEADER = ("# ==========================================================================\n"
          "# Shapes derived from the ontology's OWL axioms by owl2shacl (generation = owl2shacl).\n"
          "# They are added automatically: to change one, change the OWL axiom in the ontology.\n"
          "# ==========================================================================")
# order of the constraints in a property shape, and how each one is said in its sh:message
ORDER = [SH.minCount, SH.maxCount, SH.nodeKind, SH["class"], SH.datatype, SH["in"], SH.hasValue,
         SH.minInclusive, SH.minExclusive, SH.maxInclusive, SH.maxExclusive, SH.minLength, SH.maxLength,
         SH.pattern]
SAY = {SH.minCount: "needs at least {v} value(s)", SH.maxCount: "may have at most {v} value(s)",
       SH.nodeKind: "every value must be of node kind {v} (a resource, not a literal)", SH["class"]: "every value must be a {v}",
       SH.datatype: "every value must be a literal of type {v}", SH["in"]: "every value must be one of {v}",
       SH.hasValue: "must have the value {v}", SH.minInclusive: "every value must be >= {v}",
       SH.minExclusive: "every value must be > {v}", SH.maxInclusive: "every value must be <= {v}",
       SH.maxExclusive: "every value must be < {v}", SH.minLength: "every value needs at least {v} characters",
       SH.maxLength: "every value may have at most {v} characters", SH.pattern: "every value must match {v}"}
QUALIFIED = {SH.qualifiedValueShape, SH.qualifiedMinCount, SH.qualifiedMaxCount, SH.qualifiedValueShapesDisjoint}

_RULES = None


def _rules_graph():
    global _RULES
    if _RULES is None:
        _RULES = Graph().parse(str(RULES_FILE), format="turtle")
    return _RULES


# ---------------------------------------------------------------- prefixes

_TRIPLE_QUOTED = re.compile(r'"""(?:.|\n)*?"""|\'\'\'(?:.|\n)*?\'\'\'')
_PREFIX = re.compile(r"^\s*(?:@prefix|PREFIX)\s+([A-Za-z][\w.-]*)?:\s*<([^>]*)>", re.IGNORECASE | re.MULTILINE)


def declared_prefixes(turtle_text):
    """{prefix name: namespace} of the @prefix / PREFIX lines of a Turtle text (not those inside queries)."""
    text = _TRIPLE_QUOTED.sub("", turtle_text or "")
    return {(m.group(1) or ""): m.group(2) for m in _PREFIX.finditer(text)}


def _pname(term, prefixes):
    s = str(term)
    for name, ns in sorted(prefixes.items(), key=lambda kv: -len(kv[1])):
        if ns and s.startswith(ns) and re.fullmatch(r"[A-Za-z_][A-Za-z0-9_-]*", s[len(ns):]):
            return f"{name}:{s[len(ns):]}"
    return f"<{s}>"


def _literal(lit, prefixes):
    lex, dt = str(lit), lit.datatype
    if dt == XSD.integer and re.fullmatch(r"[+-]?\d+", lex):
        return lex
    if dt == XSD.boolean and lex in ("true", "false"):
        return lex
    if dt == XSD.decimal and re.fullmatch(r"[+-]?\d*\.\d+", lex):
        return lex
    out = json.dumps(lex, ensure_ascii=False)
    if lit.language:
        return f"{out}@{lit.language}"
    if dt is not None and dt != XSD.string:
        return f"{out}^^{_pname(dt, prefixes)}"
    return out


def _term(v, prefixes):
    if isinstance(v, tuple) and v[0] == "list":
        return "( " + " ".join(_term(x, prefixes) for x in v[1]) + " )"
    if isinstance(v, tuple) and v[0] == "node":
        return "[ " + " ; ".join(f"{_pname(p, prefixes)} {_term(x, prefixes)}" for p, x in v[1]) + " ]"
    if isinstance(v, Literal):
        return _literal(v, prefixes)
    if isinstance(v, BNode):
        return "[]"
    return _pname(v, prefixes)


# ---------------------------------------------------------------- deriving

def _convert(g, pred, o, depth=0):
    """An object of a derived constraint as a term, ("list", [...]) or ("node", [...])."""
    if pred == SH["in"] or (isinstance(o, BNode) and (o, RDF.first, None) in g):
        return ("list", list(Collection(g, o)))
    if isinstance(o, BNode) and depth < 3:
        return ("node", sorted(((p, _convert(g, p, x, depth + 1)) for p, x in g.predicate_objects(o)
                                if p != RDF.type), key=lambda px: str(px[0])))
    return o


def collect_shapes(ontology_graph):
    """Run owl2shacl + the supplement on a copy of the ontology -> {(class, property): [(pred, value)]}."""
    from pyshacl import shacl_rules
    work = Graph()
    for t in ontology_graph:
        work.add(t)
    owl2shacl_extra.preprocess(work)
    before = set(work)
    shacl_rules(work, shacl_graph=_rules_graph(), advanced=True, iterate_rules=False, inplace=True)   # one pass in sh:order is enough
    shapes = {}
    for node_shape, ps in work.subject_objects(SH.property):
        if (node_shape, SH.property, ps) in before or not isinstance(node_shape, URIRef):
            continue
        path = work.value(ps, SH.path)
        if not isinstance(path, URIRef):
            continue
        lst = shapes.setdefault((node_shape, path), [])
        for p, o in work.predicate_objects(ps):
            if p in (RDF.type, SH.path, SH.node) or (ps, p, o) in before:
                continue
            v = _convert(work, p, o)
            if (p, v) not in lst:
                lst.append((p, v))
    # the supplement reads the OWL axioms only (the ontology after preprocess, not the rule output)
    onto = owl2shacl_extra.preprocess(Graph() + ontology_graph)
    for prefix, ns in ontology_graph.namespaces():
        onto.bind(prefix, ns)
    owl2shacl_extra.supplement(onto, shapes)
    return {k: v for k, v in shapes.items() if v}


def rule_of(g, prop):
    """"Rule <n>" when an annotation of the property names a rule, else "Properties"."""
    preferred = [RDFS.comment, RDFS.label, URIRef("http://www.w3.org/2004/02/skos/core#definition"),
                 URIRef("http://www.w3.org/2004/02/skos/core#note"), RDFS.isDefinedBy]
    literals = [o for p in preferred for o in g.objects(prop, p) if isinstance(o, Literal)]
    literals += sorted((o for p, o in g.predicate_objects(prop) if p not in preferred and isinstance(o, Literal)), key=str)
    for lit in literals:
        m = re.search(r"\bRule\s*(\d+)\b", str(lit), re.IGNORECASE)
        if m:
            return f"Rule {m.group(1)}"
    return "Properties"


def _atoms(constraints):
    """One group per constraint; a qualified count stays together with its value shape."""
    qualified = [(p, v) for p, v in constraints if p in QUALIFIED]
    rest = sorted(((p, v) for p, v in constraints if p not in QUALIFIED),
                  key=lambda pv: (ORDER.index(pv[0]) if pv[0] in ORDER else len(ORDER), str(pv[0]), str(pv[1])))
    return [[pv] for pv in rest] + ([qualified] if qualified else [])


def render(shapes, g, prefixes):
    """The derived shapes as Turtle (with @prefix lines)."""
    blocks = []
    for (cls, prop) in sorted(shapes, key=lambda k: (str(k[0]), str(k[1]))):
        rule = rule_of(g, prop)
        c, p = _pname(cls, prefixes), _pname(prop, prefixes)
        props = []
        for atom in _atoms(shapes[(cls, prop)]):
            said = "; ".join(SAY.get(q, "{q} {v}").format(q=_pname(q, prefixes), v=_term(v, prefixes)) for q, v in atom)
            msg = f"{c} {p}: {said} ({DERIVED_MARK}'s OWL axioms)"
            body = " ; ".join(f"{_pname(q, prefixes)} {_term(v, prefixes)}" for q, v in atom)
            props.append(f"[ sh:path {p} ; {body} ;\n                  sh:description {json.dumps(rule)} ;"
                         f" sh:message {json.dumps(msg, ensure_ascii=False)} ]")
        blocks.append(f"# {DERIVED_MARK} (owl2shacl): {c} {p}\n"
                      f"[] a sh:NodeShape ;\n    sh:targetClass {c} ;\n    sh:description {json.dumps(rule)} ;\n"
                      f"    sh:property " + " ,\n                ".join(props) + " .")
    used = "\n".join(blocks)
    lines = [f"@prefix {n}: <{ns}> ." for n, ns in prefixes.items()
             if n in STANDARD_PREFIXES and n in ("sh", "xsd") or re.search(rf"(?<![\w.-]){re.escape(n)}:", used)]
    return "\n".join(lines) + "\n\n" + "\n\n".join(blocks) + "\n" if blocks else ""


# xsd:nonNegativeInteger as sh:datatype rejects the plain 5 that the examples and answers use (an xsd:integer)
_WHOLE_NUMBERS = {"nonNegativeInteger": 0, "positiveInteger": 1}


def accept_plain_integers(turtle):
    """[gate] plain_integers: the same limits, but a plain integer is accepted as well."""
    for name, least in _WHOLE_NUMBERS.items():
        turtle = turtle.replace(f"sh:datatype xsd:{name} ;", f"sh:or ( [ sh:datatype xsd:integer ] [ sh:datatype xsd:{name} ] ) ; "
                                                             f"sh:minInclusive {least} ;")
    return turtle


def derive_shapes(ontology_text, plain_integers=False):
    """Ontology Turtle -> Turtle of the derived shapes ("" if the axioms give none).

    Raises when the ontology is not valid Turtle.
    """
    g = Graph().parse(data=ontology_text, format="turtle")
    shapes = collect_shapes(g)
    prefixes = dict(STANDARD_PREFIXES)
    for name, ns in declared_prefixes(ontology_text).items():
        if ns not in prefixes.values():
            prefixes.setdefault(name, ns)
            if prefixes[name] != ns:   # e.g. the ontology binds owl: to something else
                prefixes[f"{name}_ont"] = ns
    turtle = render(shapes, g, prefixes)
    return accept_plain_integers(turtle) if plain_integers else turtle


# ---------------------------------------------------------------- merging

def merge(derived_shacl, llm_shacl):
    """The LLM's SHACL text, then the derived shapes. The LLM's text comes first and stays unchanged,
    so the gate's line numbers for it stay right. A prefix of the derived part that the LLM binds to
    another namespace is renamed in the derived part.
    """
    if not (derived_shacl or "").strip():
        return llm_shacl
    llm_prefixes = declared_prefixes(llm_shacl)
    head = [l for l in derived_shacl.splitlines() if l.startswith("@prefix ")]
    body = "\n".join(l for l in derived_shacl.splitlines() if not l.startswith("@prefix ")).strip("\n")
    taken = set(llm_prefixes) | set(declared_prefixes(derived_shacl))
    lines = []
    for name, ns in declared_prefixes(derived_shacl).items():
        if llm_prefixes.get(name) == ns:
            continue
        if name in llm_prefixes:   # same name, other namespace: rename it in the derived part
            new = f"{name or 'ns'}_o2s"
            while new in taken:
                new += "_"
            taken.add(new)
            # outside string literals only: the messages keep the names as the ontology writes them
            body = "".join(part if part.startswith('"') else
                           re.sub(rf"(?<![\w.:-]){re.escape(name)}:(?=[A-Za-z_])", f"{new}:", part)
                           for part in re.split(r'("(?:[^"\\]|\\.)*")', body))
            name = new
        lines.append(f"@prefix {name}: <{ns}> .")
    return llm_shacl.rstrip() + "\n\n" + HEADER + "\n" + "\n".join(lines) + "\n\n" + body + "\n"


def derive_and_merge(ontology_text, llm_shacl, llm_path=None, derived_path=None, log=print, plain_integers=False):
    """shape_loop.py: keep the LLM's own SHACL (llm_path), derive and keep the derived shapes
    (derived_path), and return the merged SHACL. When nothing can be derived (e.g. the ontology is not
    valid Turtle: the gate reports that) the LLM's SHACL is returned as it is."""
    if llm_path:
        Path(llm_path).write_text(llm_shacl, encoding="utf-8")
    try:
        derived = derive_shapes(ontology_text, plain_integers)
    except Exception as e:
        log(f"owl2shacl: no shapes derived ({type(e).__name__}: {' '.join(str(e).split())[:200]})")
        return llm_shacl
    if derived_path:
        Path(derived_path).write_text(derived, encoding="utf-8")
    log(f"owl2shacl: {derived.count('sh:path')} property shapes derived from the ontology's OWL axioms")
    return merge(derived, llm_shacl)


def feedback_note(feedback):
    """Add a note to the feedback when it shows a shape derived from the ontology."""
    if not feedback or DERIVED_MARK not in feedback:
        return feedback
    return (feedback.rstrip() + "\n\nNote: the messages or shapes above marked \"" + DERIVED_MARK + "\" come from "
            "the SHACL shapes that are derived automatically from the OWL axioms of your ontology. You cannot "
            "change them in your SHACL: fix the OWL axiom in the ### ONTOLOGY section instead (the cardinality "
            "restriction or owl:FunctionalProperty, rdfs:range, owl:oneOf, or the datatype restriction).\n")
