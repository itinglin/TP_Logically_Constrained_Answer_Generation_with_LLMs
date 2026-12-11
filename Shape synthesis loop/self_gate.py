"""Self-test gate for Loop 1: accept LLM-written shapes without any gold knowledge.

The gold-judge gate (run_gate.py) decides with our own random worlds, our mutations and
our independent Python judge whether the SHACL is right. That knowledge is not available
in a real deployment. This gate only uses what the LLM wrote itself:

  1. ontology    valid Turtle; every property has rdfs:domain and rdfs:range
  2. SHACL       valid Turtle; only terms of the LLM's own ontology; valid SPARQL with
                 declared prefixes; well-formed SHACL (meta-SHACL)
  3. coverage    every rule has at least one shape whose sh:description names it ("Rule 3")
  4. self-tests  for every rule the LLM writes one VALID and one INVALID example answer;
                 its SHACL must accept every valid example and reject every invalid one
                 with a shape of the rule the example is about

With syntax_only=True (gate = "syntax", check 1) only steps 1 and 2 run.

With shacl_from="owl" (owl2shacl.py) the ontology is the single source of truth: before step 2
the OWL axioms of the ontology are converted to SHACL, the SHACL section of the reply may only
hold SPARQL constraints (what OWL cannot express), and steps 2-4 run on both parts merged.
The merged SHACL is returned as report["shacl"].

Nothing here reads concepts_*.json, checker.py, mutations.py or the gold SHACL. The
gold-judge gate is still useful afterwards as an evaluation of the result
(evaluate_shapes.py), but it never sends feedback in this mode.

Idea: model-written tests that check model-written solutions, as in CodeT (Chen et al. 2023,
arXiv 2207.10397).
"""
import re
from pathlib import Path

import owl2shacl

from rdflib import BNode, Graph, URIRef
from rdflib.namespace import OWL, RDF, RDFS, SH

from run_gate import ShaclValidator, shacl_terms_check, sparql_syntax_problems
from turtle_errors import explain

RULE_NUMBERS = {"Easy": [1, 2, 3, 4], "Medium": [1, 2, 3, 4, 5, 6, 7], "Hard": [1, 2, 3, 4, 5, 6, 7, 9]}

_TEST_HEAD = re.compile(r"^#{2,5}\s*Rule\s*(\d+)\s*[-:]?\s*(valid|invalid)\b[^\n]*$", re.IGNORECASE | re.MULTILINE)
_FENCE = re.compile(r"```[A-Za-z]*\s*\n(.*?)```", re.DOTALL)
_RULE_REF = re.compile(r"Rule\s*(\d+)", re.IGNORECASE)
_PREFIX_LINE = re.compile(r"^\s*@prefix\s+[^\n]*\.\s*$", re.IGNORECASE | re.MULTILINE)


# ------------------------------------------------------------------ prompt

def instructions(difficulty):
    """Text added to the call A prompt in self-test mode."""
    rules = ", ".join(str(n) for n in RULE_NUMBERS[difficulty])
    return f"""
## Self-tests (write these too)
Your files are accepted only if your SHACL classifies your own example answers correctly.
For every rule ({rules}) write two small example answers in your own vocabulary:
- a VALID example that follows every rule, and
- an INVALID example that breaks exactly this rule and no other rule.
Each example is a complete answer graph: its books, shelves, topics (with parent-topic
links when a rule needs them) and the placements. Use 1 to 4 books. Each example must be
self-contained Turtle that declares every prefix it uses.
"""


def output_format(difficulty):
    """Output section for self-test mode: ontology, SHACL and the self-tests, no mapping."""
    first = RULE_NUMBERS[difficulty][0]
    return f"""Reply with exactly these three sections and nothing else:
### ONTOLOGY
```turtle
...
```
### SHACL
```turtle
...
```
### TESTS
#### Rule {first} valid
```turtle
...
```
#### Rule {first} invalid
```turtle
...
```
(one "valid" and one "invalid" block for every rule: {", ".join(str(n) for n in RULE_NUMBERS[difficulty])})"""


# ------------------------------------------------------------------ reading the reply

def parse_tests(text, difficulty):
    """-> (tests, problems). tests: [{"rule": 3, "valid": True, "turtle": "..."}]."""
    text = re.sub(r"<think>.*?</think>", "", text or "", flags=re.DOTALL | re.IGNORECASE)
    heads = list(_TEST_HEAD.finditer(text))
    tests = []
    for i, head in enumerate(heads):
        end = heads[i + 1].start() if i + 1 < len(heads) else len(text)
        fence = _FENCE.search(text[head.end():end])
        if fence and fence.group(1).strip():
            tests.append({"rule": int(head.group(1)), "valid": head.group(2).lower() == "valid",
                          "turtle": fence.group(1).strip()})
    problems = []
    for rule in RULE_NUMBERS[difficulty]:
        for valid in (True, False):
            if not any(t["rule"] == rule and t["valid"] is valid for t in tests):
                problems.append(f"The TESTS section has no {'valid' if valid else 'invalid'} example for Rule {rule} "
                                f"(heading \"#### Rule {rule} {'valid' if valid else 'invalid'}\" followed by a ```turtle block).")
    return tests, problems


# ------------------------------------------------------------------ the gate

def ontology_namespace(graph):
    for prefix, namespace in graph.namespaces():
        if prefix == "":
            return str(namespace)
    counts = {}
    for subject in set(graph.subjects()):
        if isinstance(subject, URIRef):
            text = str(subject)
            ns = text.rsplit("#", 1)[0] + "#" if "#" in text else text.rsplit("/", 1)[0] + "/"
            counts[ns] = counts.get(ns, 0) + 1
    return max(counts, key=counts.get) if counts else ""


def rules_of_result(shapes, report, result):
    """Rule numbers a validation result belongs to, read from sh:description / sh:message of
    its SPARQL constraint, its source shape or the node shape holding it, or from the result
    message."""
    texts = [str(report.value(result, SH.resultMessage) or "")]
    labels = (SH.description, SH.message, RDFS.comment, RDFS.label)
    constraint = report.value(result, SH.sourceConstraint)
    if constraint is not None:   # a SPARQL constraint carries its own label
        texts += [str(o) for p in labels for o in shapes.objects(constraint, p)]
    source = report.value(result, SH.sourceShape)
    holders = [source] + list(shapes.subjects(SH.property, source)) if source is not None else []
    for shape in holders:
        texts += [str(o) for p in labels for o in shapes.objects(shape, p)]
    return {int(n) for text in texts for n in _RULE_REF.findall(text)}


def self_gate(ontology_path, shacl_text, tests, difficulty, meta_shacl=True, inference="light", log=print,
              syntax_only=False, shacl_from="llm"):
    """Run the self-test gate. Returns a report dict with "passed", "failed_stage", "verdicts"
    ({"R3": "OK" | "MISSING" | "TOO STRICT" | "OTHER RULE" | "ERROR"}), "details" and "feedback".

    syntax_only=True is check 1, the syntax gate (gate = "syntax"): only steps 1 and 2 run (ontology and
    SHACL syntax, terms, SPARQL, meta-SHACL); there is no rule coverage and there are no self-tests, so
    tests may be None.

    shacl_from="owl": shacl_text is the hand-written SPARQL part only; the rest comes from the ontology.
    """
    report = {"passed": False, "failed_stage": None, "verdicts": {}, "details": [], "problems": [],
              "gate": "syntax" if syntax_only else "self", "shacl_from": shacl_from, "shacl": shacl_text}

    def finish(stage=None, problems=()):
        report["failed_stage"] = stage
        report["passed"] = stage is None
        report["problems"] = list(problems)
        report["feedback"] = None if stage is None else build_feedback(report)
        log(f"    {'SYNTAX' if syntax_only else 'SELF'} GATE: {'PASS' if stage is None else 'FAIL at ' + stage}")
        return report

    # 1. ontology
    ontology_text = Path(ontology_path).read_text(encoding="utf-8")
    try:
        ontology = Graph().parse(data=ontology_text, format="turtle")
    except Exception as e:
        info = explain(ontology_text, e)
        return finish("ontology_syntax", [f"The ontology is not valid Turtle (line {info['line']}): {info['reason']}. "
                                          + (info["hint"] or "")])
    ns = ontology_namespace(ontology)
    report["namespace"] = ns
    properties = {s for t in (OWL.ObjectProperty, OWL.DatatypeProperty, RDF.Property)
                  for s in ontology.subjects(RDF.type, t) if str(s).startswith(ns)}
    no_signature = sorted(str(p)[len(ns):] for p in properties
                          if ontology.value(p, RDFS.domain) is None or ontology.value(p, RDFS.range) is None)
    if no_signature:
        return finish("ontology", ["These properties need rdfs:domain and rdfs:range: "
                                   + ", ".join(":" + n for n in no_signature) + "."])

    # 1b. owl2shacl: OWL axioms -> SHACL, merged with the hand-written SPARQL constraints
    if shacl_from == "owl":
        try:
            hand = Graph().parse(data=shacl_text, format="turtle")
        except Exception as e:
            info = explain(shacl_text, e)
            return finish("shacl_syntax", [f"The SHACL is not valid Turtle (line {info['line']}): {info['reason']}. "
                                           + (info["hint"] or "")])
        not_sparql = owl2shacl.not_sparql_only(hand)
        if not_sparql:
            return finish("shacl_sparql_only", [
                "The SHACL section may only hold SPARQL constraints (sh:sparql) with their targets. Write what "
                "these express as OWL axioms in the ontology instead: " + ", ".join(not_sparql) + "."])
        converted, problems = owl2shacl.convert(ontology)
        if problems:
            return finish("owl2shacl", problems)
        shacl_text = report["shacl"] = owl2shacl.merge(converted, hand)

    # 2. SHACL
    try:
        shapes = Graph().parse(data=shacl_text, format="turtle")
    except Exception as e:
        info = explain(shacl_text, e)
        return finish("shacl_syntax", [f"The SHACL is not valid Turtle (line {info['line']}): {info['reason']}. "
                                       + (info["hint"] or "")])
    unknown = shacl_terms_check(shapes, ontology, ns)
    if unknown:
        return finish("shacl_terms", ["The SHACL uses terms your ontology does not define: "
                                      + ", ".join(":" + u for u in unknown) + "."])
    bad_queries = sparql_syntax_problems(shapes, ns, True)
    if bad_queries:
        return finish("sparql_syntax", [f"Invalid SPARQL in {b['shape']}: {b['error']}" for b in bad_queries])
    if meta_shacl:
        from pyshacl import validate
        try:
            validate(Graph(), shacl_graph=shapes, meta_shacl=True)
        except Exception as e:
            return finish("meta_shacl", ["The shapes are not well-formed SHACL: " + " ".join(str(e).split())[:600]])

    if syntax_only:   # check 1: the files are well-formed; nothing is said about the rules
        return finish()

    # 3. every rule has a shape
    described = {int(n) for o in shapes.objects(None, SH.description) for n in _RULE_REF.findall(str(o))}
    uncovered = [n for n in RULE_NUMBERS[difficulty] if n not in described]
    if uncovered:
        where = ("No OWL restriction with rdfs:comment \"Rule N\" and no SPARQL constraint with "
                 "sh:description \"Rule N\" for: ") if shacl_from == "owl" else "No shape has sh:description \"Rule N\" for: "
        return finish("rule_coverage", [where + ", ".join(f"Rule {n}" for n in uncovered) + "."])

    # 4. self-tests
    validator = ShaclValidator(shacl_text, str(ontology_path), inference)
    prefixes = "\n".join(_PREFIX_LINE.findall(ontology_text))
    for rule in RULE_NUMBERS[difficulty]:
        report["verdicts"][f"R{rule}"] = "OK"
    for test in tests:
        key = f"R{test['rule']}"
        if key not in report["verdicts"]:
            continue
        detail = {"rule": test["rule"], "valid": test["valid"], "turtle": test["turtle"]}
        try:
            data = Graph().parse(data=prefixes + "\n" + test["turtle"], format="turtle")
        except Exception as e:
            detail.update(verdict="ERROR", messages=["The example is not valid Turtle: " + " ".join(str(e).split())[:300]])
            report["details"].append(detail)
            report["verdicts"][key] = "ERROR"
            continue
        conforms, results = run_shapes(validator, shapes, data)
        if conforms is None:
            detail.update(verdict="ERROR", messages=results)
        elif test["valid"]:
            detail.update(verdict="OK" if conforms else "TOO STRICT", messages=[m for m, _ in results])
        elif conforms:
            detail.update(verdict="MISSING", messages=[])
        else:
            hit = any(test["rule"] in rules for _, rules in results)
            detail.update(verdict="OK" if hit else "OTHER RULE", messages=[m for m, _ in results])
        report["details"].append(detail)
        if detail["verdict"] != "OK" and report["verdicts"][key] == "OK":
            report["verdicts"][key] = detail["verdict"]
    if any(v != "OK" for v in report["verdicts"].values()):
        return finish("self_tests")
    return finish()


def run_shapes(validator, shapes, data):
    """Validate one example. -> (conforms, [(message, {rule numbers})]) or (None, [error])."""
    from pyshacl import validate
    data = validator._light_closure(data) if validator.inference == "light" else data
    if validator.inference == "light":
        for triple in validator.ont:
            data.add(triple)
    try:
        conforms, report, _ = validate(data, shacl_graph=shapes, inference=None, abort_on_first=False)
    except Exception as e:
        return None, ["pySHACL could not run your shapes: " + " ".join(str(e).split())[:400]]
    if not hasattr(report, "subjects"):
        return None, ["pySHACL could not run your shapes: " + str(getattr(report, "message", report))[:400]]
    results = []
    for result in report.subjects(RDF.type, SH.ValidationResult):
        focus = report.value(result, SH.focusNode)
        message = str(report.value(result, SH.resultMessage) or "violation")
        name = str(focus).rsplit("#", 1)[-1].rsplit("/", 1)[-1] if not isinstance(focus, BNode) else "a node"
        results.append((f":{name}: {message}", rules_of_result(shapes, report, result)))
    return bool(conforms), sorted(results, key=lambda r: r[0])


# ------------------------------------------------------------------ feedback

def build_feedback(report):
    """Feedback for the LLM. It only repeats the LLM's own examples and the SHACL's own messages."""
    lines = ["Your files did not pass the check."]
    if report["failed_stage"] != "self_tests":
        lines += [""] + [f"- {p}" for p in report["problems"]]
        sections = ("both sections (### ONTOLOGY, ### SHACL)" if report.get("gate") == "syntax"
                    else "all three sections (### ONTOLOGY, ### SHACL, ### TESTS)")
        lines += ["", f"Fix this and reply again with {sections}."]
        return "\n".join(lines)
    ok = [r for r, v in report["verdicts"].items() if v == "OK"]
    lines.append("Your SHACL and your own examples disagree for these rules. For each one, decide which of the two "
                 "is wrong compared with the rules text, and fix that one.")
    for n, d in enumerate([d for d in report["details"] if d["verdict"] != "OK"], start=1):
        kind = "valid" if d["valid"] else "invalid"
        lines += ["", f"{n}. Rule {d['rule']}, your {kind} example: {d['verdict']}."]
        if d["verdict"] == "TOO STRICT":
            lines.append("   Your SHACL rejects this example although you wrote that it follows every rule:")
        elif d["verdict"] == "MISSING":
            lines.append(f"   Your SHACL accepts this example although you wrote that it breaks Rule {d['rule']}.")
        elif d["verdict"] == "OTHER RULE":
            lines.append(f"   Your SHACL rejects this example, but not with a shape for Rule {d['rule']}:")
        for message in d.get("messages", [])[:6]:
            lines.append(f"   - {message}")
        lines += ["   Example:", "   ```turtle", *("   " + l for l in d["turtle"].splitlines()), "   ```"]
    if ok:
        lines += ["", "These rules passed; keep their shapes and examples: " + ", ".join(ok) + "."]
    lines += ["", "Reply again with all three sections (### ONTOLOGY, ### SHACL, ### TESTS)."]
    return "\n".join(lines)
