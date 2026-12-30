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

  5. own mutations (optional, [gate] own_mutations = true): each VALID example that the SHACL
                 accepts is changed in small, generic ways read off the LLM's own ontology (an IRI
                 object replaced by a literal, a typed literal replaced by a plain string, a value
                 replaced by an individual outside the property's range); the SHACL must reject each

With syntax_only=True (gate = "syntax", check 1) only steps 1 and 2 run.

Nothing here reads concepts_*.json, checker.py, mutations.py or the gold SHACL. The
gold-judge gate is still useful afterwards as an evaluation of the result
(evaluate_shapes.py), but it never sends feedback in this mode.

Idea: model-written tests that check model-written solutions, as in CodeT (Chen et al. 2023,
arXiv 2207.10397).
"""
import re
from pathlib import Path

from rdflib import BNode, Graph, Literal, URIRef
from rdflib.namespace import OWL, RDF, RDFS, SH

from run_gate import ShaclValidator, runtime_error_text, shacl_terms_check, sparql_focus_problems, sparql_syntax_problems
from prompts import CLAUSE_EXAMPLES, Examples, clause_example_problems
from prompts import RULE_NUMBERS as CLAUSE_RULES   # the rules level 2 asks clause examples for (no Rule 9)
from turtle_errors import describe, explain
import case_examples
import gate_hints
import property_check as properties_part

RULE_NUMBERS = {"Easy": [1, 2, 3, 4], "Medium": [1, 2, 3, 4, 5, 6, 7], "Hard": [1, 2, 3, 4, 5, 6, 7, 9]}

_TEST_HEAD = re.compile(r"^#{2,5}\s*Rule\s*(\d+)\s*[-:]?\s*(valid|invalid)\b([^\n]*)$", re.IGNORECASE | re.MULTILINE)
_FENCE = re.compile(r"```[A-Za-z]*\s*\n(.*?)```", re.DOTALL)
_LEFT_OUT = re.compile(r"left out|default|missing value|value missing|no value", re.IGNORECASE)   # as in clause_example_problems
_RULE_REF = re.compile(r"Rule\s*(\d+)", re.IGNORECASE)
_PREFIX_LINE = re.compile(r"^\s*@prefix\s+[^\n]*\.\s*$", re.IGNORECASE | re.MULTILINE)


# ------------------------------------------------------------------ prompt

INSTRUCTIONS_V2 = """For a rule with several bullet points, write one INVALID example per bullet point, each
under its own heading, e.g. "#### Rule 5 invalid (clause 3)". Make every invalid example a
small edit of the rule's valid example. Among the invalid examples, also break the
"Properties" part of the rules: a plain string where a number or a resource belongs, two
values for a property that allows one, or a value that is not in the allowed list.
"""


def rule_numbers(difficulty, rules=None):
    """The rules that need a shape and self-tests: RULE_NUMBERS[difficulty], or an explicit list (e.g. a
    verifier-level-2 bundle has no Rule 9 shape: Rule 3's shapes use the hierarchy)."""
    return list(rules) if rules is not None else RULE_NUMBERS[difficulty]


def instructions(difficulty, version="v1", rules=None, clause_examples=False, case_rules_text=None):
    """Text added to the call A prompt in self-test mode (version "v2": per-clause and property examples).

    clause_examples adds the same request as at verifier level 2 (prompts.CLAUSE_EXAMPLES): one invalid
    example per bullet point and the "value left out" examples, which clause_problems then requires.
    case_rules_text ([gate] case_examples): the rules text; also ask for an example per case (case_examples.py)."""
    numbers = rule_numbers(difficulty, rules)
    rules = ", ".join(str(n) for n in numbers)
    return (INSTRUCTIONS_V1.format(rules=rules) + (INSTRUCTIONS_V2 if version == "v2" else "")
            + (CLAUSE_EXAMPLES if clause_examples else "")
            + (case_examples.instructions(case_rules_text, numbers) if case_rules_text else ""))


INSTRUCTIONS_V1 = """
## Self-tests (write these too)
Your files are accepted only if your SHACL classifies your own example answers correctly.
For every rule ({rules}) write two small example answers in your own vocabulary:
- a VALID example that follows every rule, and
- an INVALID example that breaks exactly this rule and no other rule.
Each example is a complete answer graph: its books, shelves, topics (with parent-topic
links when a rule needs them) and the placements. Use 1 to 4 books. Each example must be
self-contained Turtle that declares every prefix it uses.
"""


def output_format(difficulty, rules=None, clause_examples=False):
    """Output section for self-test mode: ontology, SHACL and the self-tests, no mapping."""
    numbers = rule_numbers(difficulty, rules)
    first = numbers[0]
    more = ("; then the extra examples asked for above, each under its own heading such as "
            "\"#### Rule 5 invalid (clause 3)\"") if clause_examples else ""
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
(one "valid" and one "invalid" block for every rule: {", ".join(str(n) for n in numbers)}{more})"""


# ------------------------------------------------------------------ reading the reply

def parse_tests(text, difficulty, rules=None):
    """-> (tests, problems). tests: [{"rule": 3, "valid": True, "label": "clause 2", "turtle": "..."}];
    label is what the heading says after valid / invalid ("" for a plain heading)."""
    text = re.sub(r"<think>.*?</think>", "", text or "", flags=re.DOTALL | re.IGNORECASE)
    heads = list(_TEST_HEAD.finditer(text))
    tests = []
    for i, head in enumerate(heads):
        end = heads[i + 1].start() if i + 1 < len(heads) else len(text)
        fence = _FENCE.search(text[head.end():end])
        if fence and fence.group(1).strip():
            tests.append({"rule": int(head.group(1)), "valid": head.group(2).lower() == "valid",
                          "label": head.group(3).strip(" -:()"), "turtle": fence.group(1).strip()})
    problems = []
    for rule in rule_numbers(difficulty, rules):
        for valid in (True, False):
            if not any(t["rule"] == rule and t["valid"] is valid for t in tests):
                problems.append(f"The TESTS section has no {'valid' if valid else 'invalid'} example for Rule {rule} "
                                f"(heading \"#### Rule {rule} {'valid' if valid else 'invalid'}\" followed by a ```turtle block).")
    return tests, problems


def merge_tests(old, new):
    """The kept examples plus the new ones; a new example replaces the old one under the same heading."""
    key = lambda t: (t["rule"], t["valid"], t["label"].lower())   # noqa: E731
    replaced = {key(t) for t in new}
    return [t for t in old if key(t) not in replaced] + list(new)


def clause_problems(tests, rules_text, difficulty):
    """[gate] clause_examples: the clause and "value left out" examples that are missing, by the same rule as
    at verifier level 2 (prompts.clause_example_problems; read from the rules text, no gold knowledge)."""
    examples = Examples()
    left_out = lambda t: bool(_LEFT_OUT.search(t.get("label", "")))   # noqa: E731
    for t in sorted(tests, key=left_out):   # the first example of a rule loses its label: take a plain one if there is one
        key = (t["rule"], "valid" if t["valid"] else "invalid")
        first = key not in examples
        if first:
            examples[key] = t["turtle"]
        if not first or left_out(t):
            examples.extra.append((*key, t.get("label", ""), t["turtle"]))
    return clause_example_problems(examples, rules_text, CLAUSE_RULES[difficulty])


def gate_options(status):
    """The technical checks a self-gate bundle was accepted with (status.json), as self_gate() arguments, so
    that the decision and the revisions in Loop 2 check it the same way. Older bundles: the old checks."""
    return {"query_prefixes": status.get("query_prefixes") or "strict",
            "sparql_focus": bool(status.get("sparql_focus"))}


def bundle_rules(status):
    """The rules a self-gate bundle has shapes and examples for: None = all of its level (older bundles), or
    without Rule 9 when [gate] rule9_shape = false."""
    return None if status.get("rule9_shape", True) else [n for n in RULE_NUMBERS[status["difficulty"]] if n != 9]


# ------------------------------------------------------------------ the gate

STANDARD_PREFIXES = {"rdf": "http://www.w3.org/1999/02/22-rdf-syntax-ns#",
                     "rdfs": "http://www.w3.org/2000/01/rdf-schema#",
                     "owl": "http://www.w3.org/2002/07/owl#",
                     "xsd": "http://www.w3.org/2001/XMLSchema#",
                     "sh": "http://www.w3.org/ns/shacl#"}
_PREFIX_DECL = re.compile(r"@?prefix\s+([A-Za-z][\w\-]*)\s*:\s*<([^>]*)>", re.IGNORECASE)


def wrong_standard_prefixes(text, where):
    """Standard prefixes bound to a wrong IRI (e.g. rdf: <...1999-02-22-rdf-syntax-ns#>): every rdf:type
    and rdfs:domain written with them is silently a different term."""
    return [f"In the {where}, the prefix {p}: is bound to <{iri}>; it must be <{STANDARD_PREFIXES[p]}>."
            for p, iri in _PREFIX_DECL.findall(text or "")
            if p in STANDARD_PREFIXES and iri != STANDARD_PREFIXES[p]]


def undeclared_paths(shapes, ontology, ns):
    """Properties of the ontology's namespace used in sh:path that the ontology does not declare as a property."""
    declared = {s for t in (OWL.ObjectProperty, OWL.DatatypeProperty, RDF.Property)
                for s in ontology.subjects(RDF.type, t)}
    used = set()
    for path in shapes.objects(None, SH.path):
        stack = [path]
        while stack:   # simple, inverse and sequence paths
            node = stack.pop()
            if isinstance(node, URIRef):
                used.add(node)
            else:
                stack += [o for o in shapes.objects(node, None) if o != RDF.nil]
    return sorted(str(u)[len(ns):] for u in used if str(u).startswith(ns) and u not in declared)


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
              syntax_only=False, own_mutations=False, rules=None, dual=None, smoke_run=0, smoke_seed=0,
              query_prefixes="strict", sparql_focus=False, syntax_hints=False, direction_check=False,
              property_check=False, asked=None, missing_examples=()):
    """Run the self-test gate. Returns a report dict with "passed", "failed_stage", "verdicts"
    ({"R3": "OK" | "MISSING" | "TOO STRICT" | "OTHER RULE" | "ERROR"}), "details" and "feedback".

    syntax_only=True is check 1, the syntax gate (gate = "syntax"): only steps 1 and 2 run (ontology and
    SHACL syntax, terms, SPARQL, meta-SHACL); there is no rule coverage and there are no self-tests, so
    tests may be None.

    smoke_run=N (gate G1.5, [gate] smoke_run with gate = "syntax"): after the syntax checks, N small sample
    graphs are generated from the LLM's OWN ontology (own_worlds.random_world, no gold knowledge) and
    validated with the LLM's SHACL. The shapes only have to run without a pySHACL error; whether the
    samples conform is not looked at, so nothing is said about the rules.

    query_prefixes, sparql_focus ([gate], same technical checks as verifier level 2 when set to "file" and
    true): "file" also accepts query prefixes bound by the SHACL file's @prefix lines ("strict", the default,
    does not); sparql_focus rejects queries that never use $this or leak a variable into a subquery.

    syntax_hints, direction_check ([gate], gate_hints.py): more help in the feedback of a round that fails:
    corrected lines for common Turtle and SPARQL mistakes, and properties used against their own domain and
    range. They never decide whether a round passes.

    missing_examples ([gate] examples_separate): format problems of the TESTS section. Every other check runs
    first; they are added to its feedback, or fail the round as "examples_missing" when all else passed.

    property_check ([gate], property_check.py): changed valid examples that the SHACL still accepts become
    questions. asked = {question key: how often it was sent}, kept by the caller over the rounds.

    dual (method 7, [gate] dual_encoding): {"call": fn(system, user) -> reply, "rules_text", "worlds", "seed"};
    after every other step passed, a second encoding of the rules votes against the SHACL (dual_encoding.py).
    """
    report = {"passed": False, "failed_stage": None, "verdicts": {}, "details": [], "problems": [],
              "gate": "syntax" if syntax_only else "self"}

    def finish(stage=None, problems=()):
        report["failed_stage"] = stage
        report["passed"] = stage is None
        report["problems"] = list(problems)
        report["feedback"] = None if stage is None else build_feedback(report)
        if stage is not None and stage != "property_check":
            hints = gate_hints.direction_hints(ontology_text, shacl_text) if direction_check else []
            report["direction_hints"] = hints
            extra = (["Likely mistakes in your queries, compared with rdfs:domain and rdfs:range in your ontology:"]
                     + [f"- {h}" for h in hints]) if hints else []
            if missing_examples and stage != "examples_missing":
                extra += ([""] if extra else []) + ["The TESTS section is also incomplete:"] + [f"- {p}" for p in missing_examples]
            if extra:   # before the last paragraph, which says how to reply
                body, _, last = report["feedback"].rpartition("\n\n")
                report["feedback"] = "\n\n".join([body, "\n".join(extra), last])
        log(f"    {'SYNTAX' if syntax_only else 'SELF'} GATE: {'PASS' if stage is None else 'FAIL at ' + stage}")
        return report

    # 1. ontology
    ontology_text = Path(ontology_path).read_text(encoding="utf-8")
    bad_prefixes = wrong_standard_prefixes(ontology_text, "ontology") + wrong_standard_prefixes(shacl_text, "SHACL")
    if bad_prefixes:
        return finish("ontology", bad_prefixes)
    try:
        ontology = Graph().parse(data=ontology_text, format="turtle")
    except Exception as e:
        info = explain(ontology_text, e)
        if syntax_hints:
            return finish("ontology_syntax", [describe("The ontology", info)] + gate_hints.turtle_hints(ontology_text))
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

    # 2. SHACL
    try:
        shapes = Graph().parse(data=shacl_text, format="turtle")
    except Exception as e:
        info = explain(shacl_text, e)
        if syntax_hints:
            return finish("shacl_syntax", [describe("The SHACL", info)] + gate_hints.turtle_hints(shacl_text))
        return finish("shacl_syntax", [f"The SHACL is not valid Turtle (line {info['line']}): {info['reason']}. "
                                       + (info["hint"] or "")])
    undeclared = undeclared_paths(shapes, ontology, ns)
    if undeclared:
        return finish("shacl_terms", ["Your SHACL constrains these properties, but your ontology does not declare them as "
                                      "owl:ObjectProperty or owl:DatatypeProperty: "
                                      + ", ".join(":" + u for u in undeclared) + "."])
    unknown = shacl_terms_check(shapes, ontology, ns)
    if unknown:
        return finish("shacl_terms", ["The SHACL uses terms your ontology does not define: "
                                      + ", ".join(":" + u for u in unknown) + "."])
    bad_queries = sparql_syntax_problems(shapes, ns, "file" if query_prefixes == "file" else True)
    if bad_queries:
        return finish("sparql_syntax", [
            f"Invalid SPARQL in {b['shape']}: {b['error']}"
            + "".join(f"\n  {h}" for h in (gate_hints.sparql_hints(b["query"]) if syntax_hints else [])) for b in bad_queries])
    if sparql_focus:
        unfocused = sparql_focus_problems(shapes, ns)
        if unfocused:
            return finish("sparql_focus", [f"SPARQL in {b['shape']}{' (Rule ' + b['rule'] + ')' if b['rule'] else ''}: "
                                           f"{b['problem']}." for b in unfocused])
    if meta_shacl:
        from pyshacl import validate
        try:
            validate(Graph(), shacl_graph=shapes, meta_shacl=True)
        except Exception as e:
            return finish("meta_shacl", ["The shapes are not well-formed SHACL: " + " ".join(str(e).split())[:600]])

    if syntax_only and smoke_run:   # G1.5: the shapes must also run on sample data built from the own ontology
        from own_worlds import random_world
        validator = ShaclValidator(shacl_text, str(ontology_path), inference)
        for i in range(smoke_run):
            sample = random_world(ontology, ns, smoke_seed + i, noisy=False)
            conforms, results = run_shapes(validator, shapes, sample)
            report["smoke_samples"] = i + 1
            if conforms is None:
                return finish("shacl_runtime", [f"Your SHACL could not be run on a small sample graph built from "
                                                f"your own ontology ({len(sample)} triples): " + results[0]])

    if syntax_only:   # check 1: the files are well-formed; nothing is said about the rules
        return finish()

    # 3. every rule has a shape
    described = {int(n) for o in shapes.objects(None, SH.description) for n in _RULE_REF.findall(str(o))}
    uncovered = [n for n in rule_numbers(difficulty, rules) if n not in described]
    if uncovered:
        return finish("rule_coverage", ["No shape has sh:description \"Rule N\" for: "
                                        + ", ".join(f"Rule {n}" for n in uncovered) + "."])

    # 4. self-tests
    validator = ShaclValidator(shacl_text, str(ontology_path), inference)
    prefixes = "\n".join(_PREFIX_LINE.findall(ontology_text))
    for rule in rule_numbers(difficulty, rules):
        report["verdicts"][f"R{rule}"] = "OK"
    for test in tests:
        key = f"R{test['rule']}"
        if key not in report["verdicts"]:
            continue
        detail = {"rule": test["rule"], "valid": test["valid"], "label": test.get("label", ""),
                  "turtle": test["turtle"]}
        try:
            data = Graph().parse(data=prefixes + "\n" + test["turtle"], format="turtle")
        except Exception as e:
            detail.update(verdict="ERROR", messages=["The example is not valid Turtle: " + " ".join(str(e).split())[:300]])
            report["details"].append(detail)
            report["verdicts"][key] = "ERROR"
            continue
        conforms, results = run_shapes(validator, shapes, data)
        if conforms is None:   # the same for every example: report it once, not as a disagreement with each one
            report["runtime_error"] = results[0]
            report["verdicts"] = {k: "ERROR" for k in report["verdicts"]}
            return finish("shacl_runtime", [runtime_error_text(shapes, ns, results[0])])
        if test["valid"]:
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
    if missing_examples:   # everything that could be checked is fine
        return finish("examples_missing", missing_examples)

    # 5. own mutations: generic changes of the accepted valid examples, read off the LLM's own ontology
    if own_mutations:
        valid_graphs = [Graph().parse(data=prefixes + "\n" + d["turtle"], format="turtle")
                        for d in report["details"] if d["valid"] and d["verdict"] == "OK"]
        mutants = ontology_mutations(ontology, ns, valid_graphs)
        report["mutations"] = []
        for m in mutants:
            conforms, results = run_shapes(validator, shapes, m["graph"])
            verdict = "OK" if conforms is False else ("ERROR" if conforms is None else "MISSING")
            report["mutations"].append({k: v for k, v in m.items() if k != "graph"} | {"verdict": verdict})
        log(f"    own mutations: {sum(m['verdict'] == 'OK' for m in report['mutations'])}/{len(mutants)} rejected")
        if any(m["verdict"] != "OK" for m in report["mutations"]):
            return finish("own_mutations")

    # 6. the "Properties" part: changed valid examples that the SHACL still accepts become questions
    if property_check:
        valid_graphs = [Graph().parse(data=prefixes + "\n" + d["turtle"], format="turtle")
                        for d in report["details"] if d["valid"] and d["verdict"] == "OK"]
        asked = {} if asked is None else asked
        found = properties_part.open_questions(ontology, ns, valid_graphs, lambda g: violated_constraints(validator, shapes, g))
        report["property_questions"] = found
        new = [q for q in found if asked.get(q["key"], 0) < properties_part.MAX_ASKED]
        log(f"    property check: {len(found)} changed example(s) accepted, {len(new)} to ask about")
        if new:
            for q in new:
                asked[q["key"]] = asked.get(q["key"], 0) + 1
            report["_ask"] = new
            return finish("property_check")

    # 7. method 7: a second encoding of the rules (SPARQL from rules text + ontology) votes against the SHACL
    if dual:
        from dual_encoding import dual_check, report_fields
        parsed = [(t, Graph().parse(data=prefixes + "\n" + t["turtle"], format="turtle")) for t in tests
                  if f"R{t['rule']}" in report["verdicts"]]
        examples = [(f"your {'valid' if t['valid'] else 'invalid'} example for Rule {t['rule']}", g) for t, g in parsed]
        result = dual_check(ontology_path, shacl_text, rule_numbers(difficulty, rules), examples, inference,
                            {**dual, "valid_graphs": [g for t, g in parsed if t["valid"]]}, log=log)
        report["_dual"], report["_rules_text"] = result, dual.get("rules_text", "")
        report.update(report_fields(result))
        if result["disagreements"]:
            return finish("dual_encoding")
    return finish()


def _local(term):
    text = str(term)
    return text.rsplit("#", 1)[-1].rsplit("/", 1)[-1]


def ontology_mutations(ontology, ns, valid_graphs):
    """Generic one-triple changes of accepted valid examples that the LLM's own ontology forbids.

    For each property of the ontology (rdfs:range read from the ontology, nothing else), at most one
    mutation per operator, on the first valid example that uses the property:
      literal_for_resource  an object-property value replaced by a plain string literal
      string_for_typed      a typed literal (range xsd:integer, xsd:boolean, ...) replaced by a plain string
      outside_range         a value replaced by a named individual of the ontology that is not of the range class
    Returns [{"property", "operator", "description", "turtle", "graph"}].
    """
    individuals = {s for s in ontology.subjects(RDF.type, OWL.NamedIndividual)} | \
        {s for s, o in ontology.subject_objects(RDF.type)
         if isinstance(s, URIRef) and str(s).startswith(ns) and (o, RDF.type, OWL.Class) in ontology}
    object_props = {s for s in ontology.subjects(RDF.type, OWL.ObjectProperty)}
    datatype_props = {s for s in ontology.subjects(RDF.type, OWL.DatatypeProperty)}
    xsd = "http://www.w3.org/2001/XMLSchema#"
    done, out = set(), []

    def add(graph, old, new, prop, op, text):
        if (prop, op) in done:
            return
        done.add((prop, op))
        g = Graph()
        for prefix, namespace in graph.namespaces():
            g.bind(prefix, namespace)
        for triple in graph:
            g.add(triple)
        g.remove(old)
        g.add(new)
        out.append({"property": _local(prop), "operator": op, "description": text,
                    "turtle": g.serialize(format="turtle"), "graph": g})

    for graph in valid_graphs:
        for s, p, o in sorted(graph, key=lambda t: (str(t[1]), str(t[0]), str(t[2]))):
            rng = ontology.value(p, RDFS.range)
            if rng is None:
                continue
            if (p in object_props or (isinstance(o, URIRef) and p not in datatype_props)) and isinstance(o, URIRef) \
                    and not str(rng).startswith(xsd):
                add(graph, (s, p, o), (s, p, Literal(_local(o))), p, "literal_for_resource",
                    f"the value of :{_local(p)} is the string \"{_local(o)}\" instead of the resource :{_local(o)}")
                members = {i for i in individuals if (i, RDF.type, rng) in ontology}
                if members:   # an enumeration: try a named individual that is not one of its values
                    others = sorted((i for i in individuals if i not in members), key=str)
                    if others:
                        add(graph, (s, p, o), (s, p, others[0]), p, "outside_range",
                            f"the value of :{_local(p)} is :{_local(others[0])}, which is not a :{_local(rng)}")
            elif isinstance(o, Literal) and str(rng).startswith(xsd) and str(rng) != xsd + "string":
                add(graph, (s, p, o), (s, p, Literal(str(o))), p, "string_for_typed",
                    f"the value of :{_local(p)} is the plain string \"{o}\" instead of a {_local(rng)}")
    return out


def violated_constraints(validator, shapes, data):
    """The constraints of the SHACL that data violates, as a set (empty: it conforms); None: it could not be run."""
    conforms, report = _validate(validator, shapes, data)
    if conforms is None:
        return None
    return {tuple(report.value(r, p) for p in (SH.sourceShape, SH.sourceConstraint, SH.sourceConstraintComponent))
            for r in report.subjects(RDF.type, SH.ValidationResult)}


def _validate(validator, shapes, data):
    """(conforms, report graph) with the gate's light inference, or (None, error text)."""
    from pyshacl import validate
    data = validator._light_closure(data) if validator.inference == "light" else data
    if validator.inference == "light":
        for triple in validator.ont:
            data.add(triple)
    try:
        conforms, report, _ = validate(data, shacl_graph=shapes, inference=None, abort_on_first=False)
    except Exception as e:
        return None, "pySHACL could not run your shapes: " + " ".join(str(e).split())[:400]
    if not hasattr(report, "subjects"):
        return None, "pySHACL could not run your shapes: " + str(getattr(report, "message", report))[:400]
    return conforms, report


def run_shapes(validator, shapes, data):
    """Validate one example. -> (conforms, [(message, {rule numbers})]) or (None, [error])."""
    conforms, report = _validate(validator, shapes, data)
    if conforms is None:
        return None, [report]
    results = []
    for result in report.subjects(RDF.type, SH.ValidationResult):
        focus = report.value(result, SH.focusNode)
        message = str(report.value(result, SH.resultMessage) or "violation")
        name = str(focus).rsplit("#", 1)[-1].rsplit("/", 1)[-1] if not isinstance(focus, BNode) else "a node"
        results.append((f":{name}: {message}", rules_of_result(shapes, report, result)))
    return bool(conforms), sorted(results, key=lambda r: r[0])


# ------------------------------------------------------------------ feedback

def mutation_lines(mutations, limit=6):
    """Feedback lines for own-ontology mutations the SHACL accepted (self gate and verifier level 2)."""
    lines = ["Your SHACL accepts answers that your own ontology does not allow. Each one below is one of "
             "your valid examples with one value changed. Add the constraints that reject them (sh:class, "
             "sh:nodeKind sh:IRI, sh:datatype, sh:in), under the rule that uses the property."]
    for n, m in enumerate([m for m in mutations if m["verdict"] != "OK"][:limit], start=1):
        lines.append(f"{n}. {m['description']} (accepted).")
    return lines


def build_feedback(report):
    """Feedback for the LLM. It only repeats the LLM's own examples and the SHACL's own messages."""
    if report["failed_stage"] == "property_check":
        return "\n".join(properties_part.feedback_lines(report["_ask"])
                         + ["", "Reply with all three sections (### ONTOLOGY, ### SHACL, ### TESTS)."])
    if report["failed_stage"] == "examples_missing":
        return "\n".join(["Your ontology and SHACL passed every check so far. Only some examples are missing:",
                          *(f"- {p}" for p in report["problems"]), "",
                          "Reply with one section, ### TESTS, that contains only the missing examples. Your ontology, SHACL and "
                          "other examples are kept as they are."])
    lines = ["Your files did not pass the check."]
    if report["failed_stage"] not in ("self_tests", "own_mutations", "dual_encoding"):
        lines += [""] + [f"- {p}" for p in report["problems"]]
        sections = ("both sections (### ONTOLOGY, ### SHACL)" if report.get("gate") == "syntax"
                    else "all three sections (### ONTOLOGY, ### SHACL, ### TESTS)")
        lines += ["", f"Fix this and reply again with {sections}."]
        return "\n".join(lines)
    if report["failed_stage"] == "own_mutations":
        lines += mutation_lines(report["mutations"])
        lines += ["", "Reply again with all three sections (### ONTOLOGY, ### SHACL, ### TESTS)."]
        return "\n".join(lines)
    if report["failed_stage"] == "dual_encoding":
        from dual_encoding import feedback_body
        lines += [feedback_body(report["_dual"], report.get("_rules_text", "")), "",
                  "Reply again with all three sections (### ONTOLOGY, ### SHACL, ### TESTS)."]
        return "\n".join(lines)
    ok = [r for r, v in report["verdicts"].items() if v == "OK"]
    lines.append("Your SHACL and your own examples disagree for these rules. For each one, decide which of the two "
                 "is wrong compared with the rules text, and fix that one.")
    for n, d in enumerate([d for d in report["details"] if d["verdict"] != "OK"], start=1):
        kind = "valid" if d["valid"] else "invalid"
        label = f" ({d['label']})" if d.get("label") else ""
        lines += ["", f"{n}. Rule {d['rule']}, your {kind} example{label}: {d['verdict']}."]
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
