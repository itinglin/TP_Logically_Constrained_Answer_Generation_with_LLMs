"""Extra hints for the self gate's feedback ([gate] syntax_hints and direction_check).

They name common mistakes that the parser messages do not name. Hints only add text to the feedback of a round that
failed anyway; they never decide whether a round passes. They read the model's own files only.
"""
import re

from rdflib import Graph

from run_gate import sparql_direction_lint
from turtle_errors import _strip_comment

PREFIXES = {"rdf": "http://www.w3.org/1999/02/22-rdf-syntax-ns#", "rdfs": "http://www.w3.org/2000/01/rdf-schema#",
            "owl": "http://www.w3.org/2002/07/owl#", "xsd": "http://www.w3.org/2001/XMLSchema#",
            "sh": "http://www.w3.org/ns/shacl#"}
_TYPE_ALONE = re.compile(r"^\s*(owl:(?:Inverse)?FunctionalProperty)\s*([.;,])")
_VAR = r"[?$]\w+"
_COMPARE = re.compile(rf"\{{\s*({_VAR})\s*(=|!=|<=|>=|<|>)\s*({_VAR}|\d+)\s*\.?\s*\}}")
_OPPOSITE = {"=": "!=", "!=": "=", "<": ">=", ">": "<=", "<=": ">", ">=": "<"}


def turtle_hints(text):
    """Corrected lines for an owl:FunctionalProperty without "a" and for undeclared standard prefixes."""
    hints, lines, before = [], text.splitlines(), ""
    for number, raw in enumerate(lines, start=1):
        line = _strip_comment(raw)
        for part in re.split(r"(?<=;)\s", line):   # also "... ; owl:FunctionalProperty ." on one line
            m = _TYPE_ALONE.match(part)
            if m and before.endswith(";"):
                hints.append(f"In line {number}, \"{m.group(1)}\" is a class, not a property, so it needs \"a\" in front of it. "
                             f"The corrected line is:  a {m.group(1)} {m.group(2)}")
            if part.strip():
                before = part.strip()
    body = "\n".join(_strip_comment(l) for l in lines)
    for prefix, iri in PREFIXES.items():
        if re.search(rf"(?<![\w.:<-]){prefix}:\w", body) and not re.search(rf"prefix\s+{prefix}\s*:", body, re.IGNORECASE):
            hints.append(f"The prefix {prefix}: is used but not declared. Add this line at the top:  @prefix {prefix}: <{iri}> .")
    return hints


def _in_not_exists(query, position):
    """True when position lies inside the braces of a FILTER NOT EXISTS { ... }."""
    for m in re.finditer(r"NOT\s+EXISTS\s*\{", query[:position], re.IGNORECASE):
        part = query[m.end():position]
        if part.count("{") >= part.count("}"):
            return True
    return False


def sparql_hints(query):
    """The likely mistakes in a query that does not parse, each with the corrected pattern."""
    hints = []
    for m in _COMPARE.finditer(query):
        a, op, b = m.groups()
        found = f"\"{m.group(0)}\" is not a valid pattern: a comparison must stand inside FILTER ( ... ). "
        if _in_not_exists(query, m.start()):   # a FILTER alone in a UNION branch would not see the outer variables
            hints.append(found + f"To leave out the case {a} {op} {b}, remove this part (and its UNION) and write "
                         f"FILTER ({a} {_OPPOSITE[op]} {b}) in front of FILTER NOT EXISTS {{ ... }}.")
        else:
            hints.append(found + f"Write FILTER ({a} {op} {b}) after the patterns that bind the variables.")
    for m in re.finditer(rf"(?:SELECT|DISTINCT|REDUCED|\)|{_VAR})\s*\(\s*({_VAR})\s*\)(?=[^{{}}]*\{{)", query, re.IGNORECASE):
        hints.append(f"In SELECT, brackets need AS, as in (COUNT(?x) AS ?n). For a plain variable write SELECT {m.group(1)} "
                     "without brackets.")
    for m in re.finditer(rf"FILTER\s*\(\s*({_VAR}\s+[^\s()=<>!&|+*/-]*:[\w-]+[*+?]?\s+(?:{_VAR}|[\w-]*:[\w-]+))\s*\.?\s*\)", query, re.IGNORECASE):
        hints.append(f"FILTER ( ... ) takes a condition, not a triple pattern. Write FILTER EXISTS {{ {m.group(1)} }}, or "
                     "FILTER NOT EXISTS { ... } for the opposite.")
    if re.search(r"FILTER\s*\([^{}]*\)\s*\.?\s*UNION\b", query, re.IGNORECASE):
        hints.append("Each side of UNION needs its own { ... }. A FILTER cannot stand directly in front of UNION.")
    return list(dict.fromkeys(hints))


def direction_hints(ontology_text, shacl_text):
    """Properties that a query uses backwards, compared with the model's own rdfs:domain and rdfs:range
    (run_gate.sparql_direction_lint). [] when a file cannot be parsed."""
    from self_gate import ontology_namespace
    try:
        ontology, shapes = (Graph().parse(data=t, format="turtle") for t in (ontology_text, shacl_text))
    except Exception:
        return []
    out = []
    for w in sparql_direction_lint(shapes, ontology, ontology_namespace(ontology)):
        rule = re.search(r"Rule\s*\d+", w["description"])
        out.append(f"In {w['shape']}{f' ({rule.group(0)})' if rule else ''}, {w['problem']}")
    return list(dict.fromkeys(out))
