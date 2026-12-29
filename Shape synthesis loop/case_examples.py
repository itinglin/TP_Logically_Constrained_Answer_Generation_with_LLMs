"""One VALID example per case that a rule names ([gate] case_examples, self gate only).

The model's own examples usually show one way to follow a rule. A SHACL that gets the other ways wrong then passes.
The cases are read from the rules text, so no gold knowledge is needed:

    definition   "... if A, B, or C"         one valid example for each of A, B and C, and one invalid "near miss":
                                             none of the cases holds, but it uses the same properties as they do
    permission   "Normal books may ..."      one valid example ("may only" is an obligation, not a permission)
"""
import re
from collections import Counter

from rdflib import Graph
from rdflib.compare import isomorphic
from rdflib.namespace import OWL, RDF, RDFS

from prompts import rule_clauses

_CONDITIONS = re.compile(r"\bif\s+(.+?)\.?\s*$", re.IGNORECASE)
_SPLIT = re.compile(r",\s*(?:or\s+)?|\s+or\s+", re.IGNORECASE)
_PERMISSION = re.compile(r"\bmay\b(?!\s+(?:only|not)\b)", re.IGNORECASE)
_CASE = re.compile(r"\bcase\s*(\d+)\b", re.IGNORECASE)
_NEAR_MISS = re.compile(r"\bnear[\s-]*miss\b", re.IGNORECASE)


def rule_cases(rules_text, rule_numbers):
    """{rule: [{"number": 1, "kind": "definition" | "permission", "text"}]} for the rules that name cases."""
    out = {}
    for rule, bullets in rule_clauses(rules_text).items():
        cases = []
        for bullet in bullets if rule in rule_numbers else []:
            m = _CONDITIONS.search(bullet)
            parts = [p.strip() for p in _SPLIT.split(m.group(1)) if p.strip()] if m else []
            if len(parts) > 1:
                cases += [("definition", p) for p in parts]
            elif _PERMISSION.search(bullet):
                cases.append(("permission", bullet))
        if cases:
            out[rule] = [{"number": n, "kind": k, "text": t} for n, (k, t) in enumerate(cases, start=1)]
    return out


def near_miss_rules(cases):
    return [rule for rule, cs in cases.items() if any(c["kind"] == "definition" for c in cs)]


def _near_miss_request(rule):
    return (f"\"#### Rule {rule} invalid (near miss)\": none of these cases holds, but each of the things that are compared "
            "uses the same properties as in the cases, with values that do not match")


def instructions(rules_text, rule_numbers):
    """Prompt text: the examples to write, each with its heading."""
    cases = rule_cases(rules_text, rule_numbers)
    if not cases:
        return ""
    lines = ["", "Some rules name several cases. Write one more example for each of them, under exactly this heading:"]
    for rule, cs in cases.items():
        lines += [f"- \"#### Rule {rule} valid (case {c['number']})\": {c['text']}" for c in cs]
        if rule in near_miss_rules(cases):
            lines.append(f"- {_near_miss_request(rule)}")
    return "\n".join(lines) + "\n"


def _graph(prefixes, turtle):
    try:
        return Graph().parse(data=prefixes + "\n" + turtle, format="turtle")
    except Exception:   # the gate reports it as a broken example
        return None


def _properties(graph):
    standard = (str(RDF), str(RDFS), str(OWL))
    return Counter(p for p in graph.predicates() if not str(p).startswith(standard))


def problems(tests, rules_text, rule_numbers, ontology_text=""):
    """What is missing, or does not show its case, as sentences for the feedback."""
    prefixes = "\n".join(l for l in ontology_text.splitlines() if l.strip().lower().startswith("@prefix"))
    found, cases = [], rule_cases(rules_text, rule_numbers)
    for rule, cs in cases.items():
        graphs = {}
        for t in tests:
            m = _CASE.search(t.get("label", ""))
            if t["rule"] == rule and t["valid"] and m:
                graphs[int(m.group(1))] = _graph(prefixes, t["turtle"])
        for c in cs:
            heading = f"#### Rule {rule} valid (case {c['number']})"
            if c["number"] not in graphs:
                found.append(f"Rule {rule} has no example for this case: {c['text']} ({heading}).")
                continue
            twin = next((n for n in graphs if n < c["number"] and graphs[n] is not None
                         and graphs[c["number"]] is not None and isomorphic(graphs[n], graphs[c["number"]])), None)
            if twin:
                found.append(f"Rule {rule}, case {c['number']} has the same example as case {twin}. Write one that shows this "
                             f"case: {c['text']} ({heading}).")
        if rule not in near_miss_rules(cases):
            continue
        near = [t for t in tests if t["rule"] == rule and not t["valid"] and _NEAR_MISS.search(t.get("label", ""))]
        if not near:
            found.append(f"Rule {rule} has no near miss. Write {_near_miss_request(rule)}.")
            continue
        used = [_properties(graphs[c["number"]]) for c in cs if c["kind"] == "definition" and graphs.get(c["number"]) is not None]
        have = _graph(prefixes, near[-1]["turtle"])
        if have is None or len(used) < 2:
            continue
        have = _properties(have)
        # the properties that some cases use more often than others are the ones that tell the cases apart
        for p in sorted({p for u in used for p in u}, key=str):
            counts = [u[p] for u in used]
            if min(counts) == 0 and have[p] < max(counts):
                name = str(p).rsplit("#", 1)[-1].rsplit("/", 1)[-1]
                found.append(f"The near miss of Rule {rule} uses :{name} {have[p]} time(s), but a valid case uses it {max(counts)} "
                             f"time(s). Write {_near_miss_request(rule)}.")
                break
    return found
