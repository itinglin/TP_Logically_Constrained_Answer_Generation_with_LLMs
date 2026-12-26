"""Translate tests and SHACL from rules vocabulary into one ontology version.

The mapping (term_mapping.json) is used here and nowhere else: generator,
mutations and checker only ever see the rules' own terms.
"""
import json
import os
import re

from scenario import Lit

PROBLEM_NS = "http://example.org/problem#"
XSD_NS = "http://www.w3.org/2001/XMLSchema#"
HERE = os.path.dirname(os.path.abspath(__file__))


class Variant:
    """One ontology vocabulary: its namespace and rules term -> ontology term."""

    def __init__(self, name, mapping_path=os.path.join(HERE, "term_mapping.json")):
        m = json.load(open(mapping_path))[name]
        self.name = name
        self.ns = m["namespace"]
        self.terms = m["rules_term_to_ontology_term"]
        self.ontology_file = os.path.join(HERE, m["file"]) if not os.path.isabs(m["file"]) else m["file"]

    @classmethod
    def from_mapping(cls, namespace, terms, ontology_file=None, name="llm"):
        """A vocabulary not listed in term_mapping.json, e.g. one an LLM produced."""
        v = cls.__new__(cls)
        v.name, v.ns, v.terms, v.ontology_file = name, namespace, dict(terms), ontology_file
        v.values = {}
        return v

    def value(self, prop, x):
        """The object x of property prop. values = {prop: {rules term: own term}} is for an ontology that uses
        different terms for one rules term, e.g. {"shelfSize": {"Normal": "NormalShelf"}}."""
        own = None if isinstance(x, Lit) else getattr(self, "values", {}).get(prop, {}).get(x)
        return ":" + own if own else self.term(x)

    def term(self, x):
        if isinstance(x, Lit):
            return _lit(x)
        if x == "a":
            return "a"
        if x.startswith("problem:"):
            return x
        return ":" + self.terms.get(x, x)   # rules vocabulary is mapped, instance names are kept


def _lit(l: Lit):
    if l.dtype == "xsd:boolean":
        return "true" if l.value else "false"
    if l.dtype == "xsd:integer" and isinstance(l.value, int) and not isinstance(l.value, bool):
        return str(l.value)
    return json.dumps(str(l.value))          # plain string literal (xsd:string)


def render_data(answer, problem, variant: Variant, header=""):
    lines = [f"@prefix : <{variant.ns}> .", f"@prefix problem: <{PROBLEM_NS}> .", f"@prefix xsd: <{XSD_NS}> .", ""]
    if header:
        lines += ["# " + h for h in header.splitlines()] + [""]
    for title, triples in (("given problem facts", problem), ("answer", answer)):
        lines.append(f"# ---------------- {title}")
        by_subject = {}
        for s, p, o in triples:
            by_subject.setdefault(s, []).append((p, o))
        for s, pos in by_subject.items():
            body = " ;\n    ".join(f"{variant.term(p)} {variant.value(p, o)}" for p, o in pos)
            lines.append(f"{variant.term(s)} {body} .")
        lines.append("")
    return "\n".join(lines)


def render_triples(triples, variant: Variant):
    """Turtle body lines (no prefixes) for a few triples, grouped by subject."""
    by_subject = {}
    for s, p, o in triples:
        by_subject.setdefault(s, []).append((p, o))
    return [f"{variant.term(s)} " + " ;\n    ".join(f"{variant.term(p)} {variant.value(p, o)}" for p, o in pos) + " ."
            for s, pos in by_subject.items()]


_TOKEN = re.compile(r"(?<![\w:/#.<\-])(:)([A-Za-z_][\w\-]*)")


def render_shacl(shacl_text, variant: Variant, source_ns="http://example.org/bookshelf#"):
    """Rewrite a SHACL file written in rules vocabulary to the variant's vocabulary.

    Renames every ':term' of the rules vocabulary (also inside sh:select queries and
    sh:message strings) and swaps the namespace of the empty prefix. Shape names and
    the problem: namespace are left alone.
    """
    out = shacl_text.replace(f"<{source_ns}>", f"<{variant.ns}>")
    return _TOKEN.sub(lambda m: ":" + variant.terms.get(m.group(2), m.group(2)), out)
