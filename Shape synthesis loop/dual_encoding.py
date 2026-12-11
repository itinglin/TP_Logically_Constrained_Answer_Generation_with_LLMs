"""Method 7: two encodings of the rules that vote ([gate] dual_encoding = true).

After a candidate passed the other checks of its gate (level 2 of the gold-gate path, or the self
gate), ONE extra LLM call (prompts.PROMPT_DUAL) sees only the rules text and the LLM's own
ontology - not its SHACL - and writes the rules again as SPARQL violation queries, one per rule
clause. Both encodings then judge the same test worlds:

  - the LLM's own valid and invalid examples,
  - generic one-triple mutations of its accepted valid examples (self_gate.ontology_mutations),
  - random well-typed worlds of its own ontology (own_worlds.py, fixed seed).

For each world and rule, the SHACL verdict (violations whose sh:description / sh:message names
"Rule N") is compared with the second encoding's verdict (any of the rule's queries finds
something). Where they differ, both encodings cannot be right: per rule, the smallest such world
(own examples, mutations and clean random worlds before noisy ones), reduced triple by triple while
the disagreement stays, goes back to call A, which decides against the rules text which side is wrong.

Choices:
  - The second encoding is regenerated every round that reaches this stage (one call per such
    round): the ontology may change between rounds, and a wrong second encoding is not kept.
  - A rule whose queries do not parse or fail on a world is not checked (call A cannot fix them).
  - "Attribution only": the side that says "no violation of Rule N" reports one of the other side's
    offending nodes under another rule M, for which the other side does not report that node. Such a
    world is counted (attribution_only) but not sent back: it is a question of where a constraint is
    filed (Rule N or Rule M), not of what is allowed.
  - Data for both sides: the world + the ontology + rdf:type from rdfs:domain / rdfs:range (the
    gate's light inference), so both see exactly the same graph.

No gold knowledge: nothing here reads concepts_*.json, checker.py, mutations.py, scenario.py or
reference.ttl.
"""
import re

from rdflib import BNode, Graph, URIRef
from rdflib.namespace import RDF, SH

from own_worlds import random_worlds

_QUERY_HEAD = re.compile(r"^#{2,5}\s*Rule\s*(\d+)\b([^\n]*)$", re.IGNORECASE | re.MULTILINE)
_FENCE = re.compile(r"```[A-Za-z]*\s*\n(.*?)```", re.DOTALL)
_THINK = re.compile(r"<think>.*?</think>", re.DOTALL | re.IGNORECASE)
STANDARD = {"rdf": "http://www.w3.org/1999/02/22-rdf-syntax-ns#", "rdfs": "http://www.w3.org/2000/01/rdf-schema#",
            "owl": "http://www.w3.org/2002/07/owl#", "xsd": "http://www.w3.org/2001/XMLSchema#"}


def _local(term):
    return ":" + str(term).rsplit("#", 1)[-1].rsplit("/", 1)[-1] if not isinstance(term, BNode) else "a blank node"


# ------------------------------------------------------------------ reading the second encoding

def parse_queries(text):
    """{rule number: [{"clause": "clause 2", "query": "..."}]} from a ### QUERIES reply."""
    text = _THINK.sub("", text or "")
    heads = list(_QUERY_HEAD.finditer(text))
    out = {}
    for i, h in enumerate(heads):
        end = heads[i + 1].start() if i + 1 < len(heads) else len(text)
        fence = _FENCE.search(text[h.end():end])
        if fence and fence.group(1).strip():
            label = h.group(2).strip(" ,:-()") or f"query {len(out.get(int(h.group(1)), [])) + 1}"
            out.setdefault(int(h.group(1)), []).append({"clause": label, "query": fence.group(1).strip()})
    return out


def run_query(query, data, init_ns):
    """-> (hit, {focus nodes}). Raises on a query that does not parse or run."""
    result = data.query(query, initNs=init_ns)
    if result.type == "ASK":
        return bool(result.askAnswer), set()
    rows = list(result)
    variables = [str(v) for v in (result.vars or [])]
    col = variables.index("this") if "this" in variables else 0
    focus = {row[col] for row in rows if len(row) > col and row[col] is not None}
    return bool(rows), focus


# ------------------------------------------------------------------ the SHACL side

def shacl_by_rule(validator, shapes, data):
    """Validate a (closed) data graph. -> ({rule: {focus}}, {rule: [messages]}) or (None, error)."""
    from pyshacl import validate
    from self_gate import rules_of_result
    try:
        _, report, _ = validate(data, shacl_graph=shapes, inference=None, abort_on_first=False)
    except Exception as e:
        return None, " ".join(str(e).split())[:300]
    if not hasattr(report, "subjects"):
        return None, str(getattr(report, "message", report))[:300]
    focus, messages = {}, {}
    for result in report.subjects(RDF.type, SH.ValidationResult):
        node = report.value(result, SH.focusNode)
        message = str(report.value(result, SH.resultMessage) or "violation")
        for rule in rules_of_result(shapes, report, result):
            focus.setdefault(rule, set()).add(node)
            messages.setdefault(rule, []).append(f"{_local(node)}: {message}")
    return focus, {r: sorted(set(m)) for r, m in messages.items()}


def closed(validator, world):
    """The world as both sides see it: world + rdf:type from domain/range + the ontology."""
    data = validator._light_closure(_copy(world))
    for triple in validator.ont:
        data.add(triple)
    return data


# ------------------------------------------------------------------ test worlds (no gold knowledge)

def test_worlds(ontology, ns, examples, mutants, n_random, seed):
    """[(name, graph)]: own examples, their own-ontology mutations, then random worlds; duplicates dropped."""
    worlds, seen = [], set()
    candidates = [(name, g) for name, g in examples] + [(f"your valid example with one change: {m['description']}",
                                                         m["graph"]) for m in mutants]
    candidates += random_worlds(ontology, ns, n_random, seed)
    for name, g in candidates:
        key = frozenset((s, p, o) for s, p, o in g if not any(isinstance(x, BNode) for x in (s, o)))
        if key in seen:
            continue
        seen.add(key)
        worlds.append((name, g))
    return worlds


# ------------------------------------------------------------------ the vote

def _copy(graph):
    out = Graph()
    for prefix, namespace in graph.namespaces():
        out.bind(prefix, namespace)
    for triple in graph:
        out.add(triple)
    return out


def dual_check(ontology_path, shacl_text, rule_numbers, examples, inference, dual, log=print, mutants=None,
               max_shrink_rules=3, shrink_budget=60):
    """Run the second encoding and compare it with the SHACL.

    examples  [(name, rdflib graph)] of the LLM's own examples (valid and invalid)
    dual      {"call": fn(system, user) -> reply text, "rules_text": str, "worlds": int, "seed": int,
               "valid_graphs": [graphs] (for mutations, optional)}
    mutants   own-ontology mutations already computed by the gate (else computed here from valid_graphs)
    Returns a result dict; result["disagreements"] > 0 means the gate fails at "dual_encoding".
    """
    from prompts import build_dual_prompt
    from run_gate import ShaclValidator
    from self_gate import ontology_mutations, ontology_namespace

    result = {"rules_checked": [], "unusable": {}, "worlds": 0, "worlds_judged": 0, "disagreements": 0, "attribution_only": 0,
              "by_rule": {}, "shown": [], "error": None, "reply": "", "queries": {}}
    ontology_text = open(ontology_path, encoding="utf-8").read()
    system, user = build_dual_prompt(dual["rules_text"], ontology_text, rule_numbers)
    try:
        reply = dual["call"](system, user)
    except Exception as e:   # no second encoding this round: the stage cannot judge, so it does not fail
        result["error"] = f"second encoding call failed: {type(e).__name__}: {e}"
        log(f"[5] dual encoding: {result['error']}")
        return result
    result["reply"] = reply
    queries = {r: q for r, q in parse_queries(reply).items() if r in rule_numbers}
    result["queries"] = queries
    missing = [r for r in rule_numbers if r not in queries]
    for r in missing:
        result["unusable"][r] = "no query"

    validator = ShaclValidator(shacl_text, str(ontology_path), inference)
    shapes = validator.shapes
    ontology = validator.ont
    ns = ontology_namespace(ontology)
    init_ns = {**STANDARD, "": ns, **{p: str(n) for p, n in ontology.namespaces() if p}}
    if mutants is None:
        mutants = ontology_mutations(ontology, ns, dual.get("valid_graphs") or [])
    worlds = test_worlds(ontology, ns, examples, mutants, dual.get("worlds", 30), dual.get("seed", 0))

    usable = {r: True for r in queries}

    def judge(world):
        """Both verdicts on one world: (shacl focus, shacl messages, dual focus, dual hits, clause hits) or None."""
        data = closed(validator, world)
        focus, messages = shacl_by_rule(validator, shapes, data)
        if focus is None:
            return None, messages
        dual_focus, dual_hits, clause_hits = {}, {}, {}
        for r, qs in queries.items():
            if not usable[r]:
                continue
            for q in qs:
                try:
                    hit, nodes = run_query(q["query"], data, init_ns)
                except Exception as e:   # the second encoding is broken for this rule: do not judge it
                    usable[r] = False
                    result["unusable"][r] = f"{q['clause']}: {' '.join(str(e).split())[:200]}"
                    break
                dual_hits[r] = dual_hits.get(r, False) or hit
                dual_focus.setdefault(r, set()).update(nodes)
                if hit:
                    clause_hits.setdefault(r, []).append(q["clause"])
        return (focus, messages, dual_focus, dual_hits, clause_hits), None

    def disagreement(verdicts, r):
        """None (agree), "attribution" (misfiled under another rule) or "shacl" / "dual" (the side that reports it)."""
        focus, _, dual_focus, dual_hits, _ = verdicts
        s_hit, d_hit = bool(focus.get(r)), bool(dual_hits.get(r))
        if s_hit == d_hit:
            return None
        # misfiled? the silent side reports the same node under another rule that the loud side does not use for it
        loud_side, silent_side = (focus, dual_focus) if s_hit else (dual_focus, focus)
        elsewhere = {x for k, nodes in silent_side.items() if k != r for x in nodes if x not in loud_side.get(k, set())}
        if loud_side.get(r, set()) & elsewhere:
            return "attribution"
        return "shacl" if s_hit else "dual"

    rows = []
    for wi, (name, world) in enumerate(worlds):
        verdicts, error = judge(world)
        if verdicts is None:
            log(f"    dual: SHACL could not run on {name}: {error}")
            continue
        rows.append((wi, verdicts))
    result["worlds"], result["worlds_judged"] = len(worlds), len(rows)
    checked = [r for r in rule_numbers if usable.get(r)]
    result["rules_checked"] = checked

    best = {}
    for wi, verdicts in rows:
        for r in checked:
            kind = disagreement(verdicts, r)
            if kind is None:
                continue
            name, world = worlds[wi]
            if kind == "attribution":
                result["attribution_only"] += 1
                log(f"    attribution only: Rule {r} on {name} (reported by one side under Rule {r}, "
                    f"by the other under another rule)")
                continue
            result["disagreements"] += 1
            result["by_rule"][r] = result["by_rule"].get(r, 0) + 1
            key = (name.endswith("noisy)"), len(world))   # shown: a clean world before a noisy one, then the smallest
            if r not in best or key < best[r][0]:
                best[r] = (key, wi, kind)

    def shrink(world, r, kind, budget):
        """Drop whole subjects, then single triples, while the same side still reports Rule r alone."""
        world = _copy(world)
        steps = [("subject", x) for x in sorted({s for s in world.subjects()}, key=str)]
        steps += [("triple", t) for t in sorted(world, key=lambda t: (t[1] == RDF.type, str(t)))]
        for what, item in steps:
            if budget <= 0:
                break
            smaller = _copy(world)
            if what == "subject":
                smaller.remove((item, None, None))
            elif item in smaller:
                smaller.remove(item)
            if len(smaller) == len(world):
                continue
            budget -= 1
            verdicts, _ = judge(smaller)
            if verdicts is not None and usable.get(r) and disagreement(verdicts, r) == kind:
                world = smaller
        return world

    shown = []
    for n, r in enumerate(sorted(best)):
        _, wi, kind = best[r]
        name, world = worlds[wi]
        if n < max_shrink_rules:
            world = shrink(world, r, kind, shrink_budget)
        verdicts, _ = judge(world)
        if verdicts is None or not usable.get(r):
            continue
        focus, messages, dual_focus, _, clause_hits = verdicts
        s_hit = kind == "shacl"
        shown.append({"rule": r, "world": name + (", reduced" if len(world) < len(worlds[wi][1]) else ""),
                      "size": len(world), "turtle": world.serialize(format="turtle"),
                      "shacl_says_violated": s_hit, "shacl_messages": messages.get(r, [])[:6],
                      "dual_focus": sorted(_local(x) for x in dual_focus.get(r, set()))[:6],
                      "dual_clauses": clause_hits.get(r, []),
                      "queries": [q["query"] for q in queries[r] if s_hit or q["clause"] in clause_hits.get(r, [])][:3]})
    result["shown"] = shown
    log(f"[5] dual encoding: {len(rows)}/{len(worlds)} worlds judged, rules checked {', '.join(f'Rule {r}' for r in checked) or '-'}"
        + (f"; not checked {', '.join(f'Rule {r} ({why})' for r, why in sorted(result['unusable'].items()))}"
           if result["unusable"] else ""))
    log(f"    disagreements: {result['disagreements']}"
        + (f" ({', '.join(f'Rule {r}: {n}' for r, n in sorted(result['by_rule'].items()))})" if result["by_rule"] else "")
        + f"; attribution only: {result['attribution_only']}")
    return result


def report_fields(result):
    """The parts of a dual result that go into report.json / stats.jsonl (no reply text)."""
    if result is None:
        return {}
    return {"dual_disagreements": result["disagreements"], "dual_rules_checked": len(result["rules_checked"]),
            "dual_worlds": result["worlds"], "dual_worlds_judged": result["worlds_judged"],
            "dual_attribution_only": result["attribution_only"],
            "dual_unusable_rules": sorted(result["unusable"]), "dual_error": result["error"]}


# ------------------------------------------------------------------ feedback for call A

def rule_text(rules_text, number):
    """The rule's own section of the rules text ("### N. ..." up to the next heading), quoted."""
    m = re.search(rf"^#+\s*{number}\.\s*(.+?)$(.*?)(?=^#|\Z)", (rules_text or "") + "\n", re.MULTILINE | re.DOTALL)
    if not m:
        return f"   > Rule {number}"
    lines = [m.group(1).strip()] + [l.strip() for l in m.group(2).strip().splitlines() if l.strip()]
    terms = set(re.findall(r"`(:[\w-]+)`", m.group(0)))   # the "Properties" lines about the same terms
    head = re.split(r"^#+\s*The Rules\s*$", rules_text, maxsplit=1, flags=re.MULTILINE | re.IGNORECASE)[0]
    lines += [l.strip() for l in head.splitlines()
              if l.strip().startswith("-") and terms & set(re.findall(r"`(:[\w-]+)`", l))]
    return "\n".join("   > " + l for l in lines)


def _indent(text, limit=30):
    rows = [l for l in text.strip().splitlines()
            if l.strip() and not l.lstrip().lower().startswith(("@prefix", "prefix "))]
    return "\n".join("   " + r for r in rows[:limit]) + ("\n   ..." if len(rows) > limit else "")


def feedback_body(result, rules_text, max_rules=3):
    """Disagreements between the SHACL and the second encoding, smallest world per rule."""
    out = ["Your SHACL was compared with a second, independent encoding of the rules: SPARQL queries written "
           "from the rules text and your ontology only (they never saw your SHACL). On the answers below the "
           "two disagree, so one of them is wrong. The second encoding may be the wrong one. (Both read the answer with "
           "rdf:type added from rdfs:domain and rdfs:range, so the answers below may leave such types out.)"]
    for n, d in enumerate(result["shown"][:max_rules], start=1):
        out.append(f"\n{n}. Rule {d['rule']}:\n{rule_text(rules_text, d['rule'])}")
        out.append(f"   Answer ({d['world']}):\n   ```turtle\n{_indent(d['turtle'])}\n   ```")
        if d["shacl_says_violated"]:
            out.append(f"   Your SHACL says this answer BREAKS Rule {d['rule']}:")
            out += [f"   - {m}" for m in d["shacl_messages"]]
            out.append(f"   The second encoding says it does NOT break Rule {d['rule']}. Its queries:")
        else:
            out.append(f"   Your SHACL says this answer does NOT break Rule {d['rule']}.")
            who = (" (offending: " + ", ".join(d["dual_focus"]) + ")") if d["dual_focus"] else ""
            out.append(f"   The second encoding says it BREAKS Rule {d['rule']}{who}, "
                       f"with the query for {', '.join(d['dual_clauses']) or 'the rule'}:")
        out += ["   ```sparql\n" + _indent(q, 25) + "\n   ```" for q in d["queries"]]
    if len(result["shown"]) > max_rules:
        out.append("\nThey also disagree on: " + ", ".join(f"Rule {d['rule']}" for d in result["shown"][max_rules:]) + ".")
    out.append("\nFor each rule above, decide with the rules text which side is right for this answer. If your "
               "SHACL is wrong, fix its shapes for the rule. If your SHACL is right, keep it unchanged; the second "
               "encoding is written anew in the next round.")
    return "\n".join(out)
