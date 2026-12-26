"""Run the test battery against a SHACL file and report, per rule, whether the
SHACL is missing it, implements it incompletely, or is too strict.

Trial run with your own SHACL written in the rules' vocabulary (like reference.ttl):
  python run_gate.py --shacl shacl/reference.ttl --shacl-vocab rules --variant v2

Later, with a SHACL an LLM generated for a given ontology (already in its vocabulary):
  python run_gate.py --shacl generated.ttl --variant v2

Only generate and write the test files (no pySHACL needed):
  python run_gate.py --dry-run --variant v2

From Python (used by shape_loop.py):
  from run_gate import gate
  report = gate(ontology_path, shacl_text, variant, difficulty="Hard")

Steps:
  1. ontology check (check_ontology.py): nothing missing, invented or mismatched
  2. SHACL terms check: the shapes only use terms the ontology defines
  3. static coverage: does the SHACL mention the terms each rule needs at all?
     (a hint only, it never fails the gate)
     optional meta-SHACL check (--meta-shacl): are the shapes well-formed SHACL?
  4. behaviour: random worlds (one per seed), valid edge cases + targeted mutations,
     expected verdicts from the independent checker, validated with pySHACL

How a verdict is reached (step 4):
  - Each seed has a valid base world. A mutation is DETECTED when the SHACL reports
    a result for it that it does not report for the base world. This keeps detection
    measurable even when the SHACL is too strict and already rejects the base.
  - Only isolated mutations (the checker says they break exactly their target rule)
    count for a rule's verdict:  all detected -> OK, none -> MISSING, some -> INCOMPLETE.
  - A valid edge case that gets new results compared to its base -> TOO STRICT for
    that edge case's rule.
  - A rejected base world is shrunk to a minimal valid world the SHACL still rejects,
    and that example is reported with the SHACL's messages.
"""
import argparse
import json
import os
import re
import sys
from collections import defaultdict

from checker import ALL_RULES, check
from mutations import active_rules, build_battery
from render import PROBLEM_NS, Variant, render_data, render_shacl
from scenario import Lit
from scenario import to_triples

HERE = os.path.dirname(os.path.abspath(__file__))

# terms a SHACL must mention for a rule to be implemented at all (static hint only)
RULE_TERMS = {
    "R1": ["bookTopic"], "R2": ["storedOn"], "R3": ["bookTopic", "storedOn", "ParentTopic"],
    "R4": ["capacity"], "R5": ["bookSize", "shelfSize", "Large", "Oversized"],
    "R6": ["isRare", "collection", "Special"], "R7": ["series", "Series"], "R9": ["ParentTopic"],
    "F-presence": ["problem:ExpectedBook", "problem:ExpectedShelf"],
    "F-book": ["problem:expectedTopic", "problem:expectedSize", "problem:expectedRare", "problem:expectedSeries"],
    "F-shelf": ["problem:expectedCapacity", "problem:expectedShelfSize", "problem:expectedCollection"],
    "F-hierarchy": ["problem:expectedParent", "problem:allowedAncestor"],
}
RULE_TITLES = {
    "R1": "every book has exactly one topic", "R2": "every book is on exactly one shelf",
    "R3": "compatible topics per shelf", "R4": "shelf capacity", "R5": "large books on oversized shelves",
    "R6": "rare books in the special collection", "R7": "series shelved together",
    "R9": "topic hierarchy (in Rule 3 shapes)", "F-presence": "no missing or invented books/shelves",
    "F-book": "given book facts kept", "F-shelf": "given shelf facts kept", "F-hierarchy": "given parent links kept",
}


# ------------------------------------------------------------------ static coverage

MEDIUM_FACT_TERMS = {"problem:expectedSize", "problem:expectedRare", "problem:expectedSeries",
                     "problem:expectedShelfSize", "problem:expectedCollection"}


def static_coverage(shacl_text, variant, rules=None, difficulty="Hard"):
    """{rule: [terms no shape mentions]} for the given rules (a hint, not a verdict)."""
    missing = {}
    for rule in rules or RULE_TERMS:
        absent = []
        for t in RULE_TERMS[rule]:
            if difficulty == "Easy" and t in MEDIUM_FACT_TERMS:
                continue
            if t.startswith("problem:"):
                local, ns = t.split(":", 1)[1], PROBLEM_NS
            elif t in variant.terms:
                local, ns = variant.terms[t], variant.ns
            else:
                continue   # the concept does not exist at this difficulty (e.g. ParentTopic in Easy)
            pat = rf"(?<![\w\-])[\w\-]*:{re.escape(local)}(?![\w\-])|<{re.escape(ns + local)}>"
            if not re.search(pat, shacl_text):
                absent.append(t)
        if absent:
            missing[rule] = absent
    return missing


# ------------------------------------------------------------------ SHACL terms check

_PREFIX_DECL = re.compile(r"PREFIX\s+([\w\-]*):\s*<([^>]*)>", re.IGNORECASE)
_PREFIXED = re.compile(r"(?<![\w\-?$<])([A-Za-z][\w\-]*|):([A-Za-z_][\w\-]*)")
_FULL_IRI = re.compile(r"<([^>\s]+)>")


def sparql_terms(text, graph_prefixes, ns):
    """Local names of the namespace ns used in a SPARQL query (prefixed names and full IRIs)."""
    prefixes = dict(graph_prefixes)
    prefixes.update({p: iri for p, iri in _PREFIX_DECL.findall(text)})
    body = _PREFIX_DECL.sub("", text)
    body = re.sub(r'"[^"\n]*"', '""', body)   # skip string literals in the query
    found = {local for p, local in _PREFIXED.findall(body) if prefixes.get(p) == ns}
    found |= {iri[len(ns):] for iri in _FULL_IRI.findall(body) if iri.startswith(ns) and iri != ns}
    return found


_COMMENT = re.compile(r"(?m)(^|\s)#[^\n]*")


def direction_problems(query, prefixes, target_classes, domain, range_, ns):
    """Patterns '$this p x' / 'x p $this' that cannot match because of p's domain / range.

    target_classes, domain and range_ hold full IRIs (strings). Returns readable sentences.
    """
    def short(iri):
        return ":" + iri[len(ns):] if iri.startswith(ns) else f"<{iri}>"

    body = _PREFIX_DECL.sub("", query)
    body = re.sub(r'"[^"\n]*"', '""', body)
    body = _COMMENT.sub(" ", body)
    term = r"([A-Za-z][\w\-]*|):([A-Za-z_][\w\-]*)|<([^>\s]+)>"
    out = []
    for m in re.finditer(r"\$this\s+(?:" + term + r")\s+(\S+)", body):
        p = prefixes.get(m.group(1), "") + m.group(2) if m.group(2) else m.group(3)
        d = domain.get(p)
        if d and target_classes and d not in target_classes:
            obj = m.group(4).rstrip(".;,")
            out.append(f"the query uses `$this {short(p)} {obj}`, but {short(p)} goes from a {short(d)} to a "
                       f"{short(range_.get(p, '?'))}, so $this (a {', '.join(short(c) for c in target_classes)}) "
                       f"is never its subject. Did you mean `{obj} {short(p)} $this`?")
    for m in re.finditer(r"(\S+)\s+(?:" + term + r")\s+\$this\b", body):
        p = prefixes.get(m.group(2), "") + m.group(3) if m.group(3) else m.group(4)
        r = range_.get(p)
        if r and target_classes and r not in target_classes and not r.startswith("http://www.w3.org/2001/XMLSchema#"):
            subj = m.group(1)
            out.append(f"the query uses `{subj} {short(p)} $this`, but {short(p)} goes from a "
                       f"{short(domain.get(p, '?'))} to a {short(r)}, so $this (a "
                       f"{', '.join(short(c) for c in target_classes)}) is never its object. "
                       f"Did you mean `$this {short(p)} {subj}`?")
    return out


def sparql_syntax_problems(shapes, ns, require_prefixes=True):
    """Every SPARQL query that does not parse, or uses an undeclared prefix:
    [{"shape", "error", "line", "query", "missing_prefixes"?}].

    require_prefixes: True   = every prefix must be declared in the query (PREFIX or sh:prefixes);
                      "file" = a prefix bound by an @prefix line of the SHACL file is also accepted
                               (pySHACL resolves those); only prefixes declared nowhere are reported;
                      False  = no prefix check."""
    from rdflib import URIRef
    from rdflib.namespace import SH
    from rdflib.plugins.sparql.parser import parseQuery
    found = []
    for pred in (SH.select, SH.ask, SH.construct):
        for constraint, q in shapes.subject_objects(pred):
            text = str(q)
            shape = next(iter(shapes.subjects(SH.sparql, constraint)), constraint)
            name = str(shape)
            name = ":" + name[len(ns):] if isinstance(shape, URIRef) and name.startswith(ns) else "a shape"
            try:
                parseQuery(text)
            except Exception as e:
                line = getattr(e, "lineno", None)
                found.append({"shape": name, "error": " ".join(str(e).split())[:300], "line": line, "query": text})
                continue
            if require_prefixes:
                missing = undeclared_prefixes(text, declared_by_shacl(shapes, constraint))
                bound = {p: str(n) for p, n in shapes.namespaces()}
                if require_prefixes == "file":
                    missing = [p for p in missing if p not in bound]
                if missing:
                    found.append({"shape": name, "line": None, "query": text,
                                  "missing_prefixes": {p: bound.get(p) for p in missing},
                                  "error": "uses the prefix " + ", ".join(f"{p}:" for p in missing)
                                           + " without declaring it"})
    return found


def _subqueries(query):
    """(start, end, text) of every nested { SELECT ... } block, found by matching braces."""
    out = []
    for m in re.finditer(r"\{\s*SELECT\b", query, re.IGNORECASE):
        depth, i = 0, m.start()
        while i < len(query):
            depth += {"{": 1, "}": -1}.get(query[i], 0)
            if depth == 0:
                out.append((m.start(), i + 1, query[m.start() + 1:i]))
                break
            i += 1
    return out


def _variables(text):
    return set(re.findall(r"[?$](\w+)", text))


def sparql_focus_problems(shapes, ns):
    """SPARQL constraints that cannot report on the node being checked:
    - the query never uses $this (the focus node), so pySHACL reports nothing for it;
    - a subquery uses a variable of the outer query without returning it: a subquery is evaluated
      on its own, so that variable is a different one inside (e.g. a COUNT over all shelves).
    [{"shape", "rule", "problem", "kind", "query", "variables"?}]"""
    from rdflib import URIRef, Literal
    from rdflib.namespace import SH
    found = []
    for pred in (SH.select, SH.ask):
        for constraint, q in shapes.subject_objects(pred):
            # ignore comments; full IRIs first, so the '#' of <http://...#> does not start a "comment"
            text = re.sub(r"#[^\n]*", "", re.sub(r"<[^>\s]*>", "<>", str(q)))
            shape = next(iter(shapes.subjects(SH.sparql, constraint)), constraint)
            name = str(shape)
            name = ":" + name[len(ns):] if isinstance(shape, URIRef) and name.startswith(ns) else "a shape"
            desc = " ".join(str(o) for p in (SH.description, SH.message, SH.name)
                            for h in (constraint, shape) for o in shapes.objects(h, p) if isinstance(o, Literal))
            rule = (re.search(r"\bRule\s*(\d+)", desc, re.IGNORECASE) or [None, None])[1]
            base = {"shape": name, "rule": rule, "query": str(q)}
            if not re.search(r"[?$]this\b", text):   # ?this and $this are the same SPARQL variable
                found.append({**base, "kind": "no_this",
                              "problem": "the query never uses $this, the node being checked, so it reports nothing"})
                continue
            subs = _subqueries(text)
            for start, end, sub in subs:
                outer = text[:start] + text[end:]
                head = re.split(r"\bWHERE\b|\{", sub, maxsplit=1, flags=re.IGNORECASE)[0]
                projected = _variables(re.sub(r"\(.*?\bAS\s+[?$](\w+)\s*\)", r" ?\1 ", head, flags=re.IGNORECASE | re.S))
                inner_used = _variables(sub[len(head):])
                leaked = sorted((inner_used & _variables(outer)) - projected)
                if leaked:
                    vs = ", ".join(("$" if v == "this" else "?") + v for v in leaked)
                    found.append({**base, "kind": "subquery", "variables": leaked,
                                  "problem": f"the subquery uses {vs} but does not return it, so inside the subquery "
                                             f"{vs} is a different variable than outside (a subquery is evaluated "
                                             f"on its own, before the rest of the query)"})
    return found


def sparql_refused(shapes, ns):
    """The SPARQL constraints pySHACL refuses to run, found with pySHACL's own check:
    [{"shape", "rule", "error", "subqueries": [text of every subquery that does not return $this]}]."""
    from pyshacl.errors import ValidationFailure
    from pyshacl.helper.sparql_query_helper import SPARQLQueryHelper
    from rdflib import Literal, URIRef
    from rdflib.namespace import SH
    found = []
    for pred in (SH.select, SH.ask):
        for constraint, q in shapes.subject_objects(pred):
            try:
                SPARQLQueryHelper.check_invalid_sparql(SPARQLQueryHelper, str(q))
                continue
            except ValidationFailure as e:
                error = " ".join(str(getattr(e, "message", None) or e).split())
            shape = next(iter(shapes.subjects(SH.sparql, constraint)), constraint)
            name = ":" + str(shape)[len(ns):] if isinstance(shape, URIRef) and str(shape).startswith(ns) else "a shape"
            desc = " ".join(str(o) for p in (SH.description, SH.message) for h in (constraint, shape)
                            for o in shapes.objects(h, p) if isinstance(o, Literal))
            subs = []
            for _, _, sub in _subqueries(str(q)):
                head = re.split(r"\bWHERE\b|\{", sub, maxsplit=1, flags=re.IGNORECASE)[0]
                if not re.search(r"[?$]this\b", re.sub(r"\(.*?\bAS\b.*?\)", " ", head, flags=re.IGNORECASE | re.S)):
                    subs.append(" ".join(sub.split()))
            found.append({"shape": name, "rule": (re.search(r"\bRule\s*(\d+)", desc, re.IGNORECASE) or [None, None])[1],
                          "error": error, "subqueries": subs})
    return sorted(found, key=lambda f: (f["rule"] or "", f["shape"], f["error"]))


def runtime_error_text(shapes, ns, error):
    """Feedback for a SHACL file pySHACL could not run: the error once, the shapes that cause it and the fix.
    The same text in the self gate and at the verifier levels; no gold knowledge."""
    refused = sparql_refused(shapes, ns)
    lines = ["pySHACL could not run your SHACL, so nothing was tested with it. The example answers are not the problem."]
    if not refused:
        return "\n".join(lines + [f"The error: {error}", "Check your SPARQL queries and shapes."])
    lines.append("These SPARQL constraints cause it:")
    for f in refused:
        lines.append(f"- {f['shape']}{' (Rule ' + f['rule'] + ')' if f['rule'] else ''}: "
                     + ("this subquery does not return $this:" if f["subqueries"] else f["error"]))
        lines += [f"      {{ {sub[:400]} }}" for sub in f["subqueries"]]
    if any(f["subqueries"] for f in refused):
        lines += ["pySHACL only runs a query when every subquery returns $this. For a count per node, use $this inside "
                  "the subquery and group by it:",
                  "      { SELECT $this (COUNT(?x) AS ?n) WHERE { ?x :someProperty $this } GROUP BY $this }",
                  "and not a variable of its own that is compared with $this afterwards:",
                  "      { SELECT ?y (COUNT(?x) AS ?n) WHERE { ?x :someProperty ?y } GROUP BY ?y } FILTER (?y = $this)"]
    return "\n".join(lines)


def declared_by_shacl(shapes, constraint):
    """Prefixes a SPARQL constraint declares the SHACL way: sh:prefixes -> sh:declare [sh:prefix; sh:namespace]."""
    from rdflib.namespace import SH
    out = set()
    for holder in shapes.objects(constraint, SH.prefixes):
        for decl in shapes.objects(holder, SH.declare):
            p = shapes.value(decl, SH.prefix)
            if p is not None:
                out.add(str(p))
    return out


def undeclared_prefixes(query, shacl_declared=()):
    """Prefixes used in a query that neither its PREFIX lines nor sh:declare define.

    Without a declaration rdflib falls back to the prefixes of the DATA graph, so the query
    only works by accident (and fails with answers that bind other prefixes).
    """
    declared = {p for p, _ in _PREFIX_DECL.findall(query)} | set(shacl_declared)
    body = _PREFIX_DECL.sub("", query)
    body = re.sub(r'"[^"\n]*"', '""', body)
    body = _COMMENT.sub(" ", body)
    body = re.sub(r"<[^>\s]*>", "<>", body)   # full IRIs (http://...) are not prefixed names
    used = {p for p, _ in _PREFIXED.findall(body)}
    return sorted(used - declared)


def sparql_direction_lint(shapes, ontology, ns):
    """For every SPARQL constraint: properties used with $this in the wrong direction.

    Returns [{"shape": ..., "description": ..., "problem": ...}].
    """
    from rdflib import URIRef
    from rdflib.namespace import RDFS, SH
    domain = {str(p): str(o) for p, o in ontology.subject_objects(RDFS.domain)}
    range_ = {str(p): str(o) for p, o in ontology.subject_objects(RDFS.range)}
    prefixes = {p: str(n) for p, n in shapes.namespaces()}
    found = []
    for shape, constraint in shapes.subject_objects(SH.sparql):
        targets = {str(c) for c in shapes.objects(shape, SH.targetClass)}
        for q in shapes.objects(constraint, SH.select):
            local = dict(prefixes)
            local.update({p: iri for p, iri in _PREFIX_DECL.findall(str(q))})
            for problem in direction_problems(str(q), local, targets, domain, range_, ns):
                name = str(shape)
                name = ":" + name[len(ns):] if isinstance(shape, URIRef) and name.startswith(ns) else "a shape"
                found.append({"shape": name, "description": str(shapes.value(shape, SH.description) or ""),
                              "problem": problem})
    return found


def shacl_terms_check(shapes, ontology, ns):
    """Terms of the ontology namespace that the shapes use but the ontology does not define.

    Looks at the shapes graph itself and inside SPARQL queries. Shape names
    (subjects that carry sh: properties) are not vocabulary and are ignored.
    """
    from rdflib import URIRef
    from rdflib.namespace import SH
    defined = {s for s in ontology.subjects() if isinstance(s, URIRef) and str(s).startswith(ns)}
    shape_names = {s for s, p in shapes.subject_predicates() if isinstance(s, URIRef) and str(p).startswith(str(SH))}
    shape_names |= {o for o in shapes.objects(None, SH.node) if isinstance(o, URIRef)}
    shape_names |= {o for o in shapes.objects(None, SH.property) if isinstance(o, URIRef)}
    used = {x for tr in shapes for x in tr if isinstance(x, URIRef) and str(x).startswith(ns) and str(x) != ns}
    graph_prefixes = {p: str(n) for p, n in shapes.namespaces()}
    for pred in (SH.select, SH.ask, SH.construct):
        for q in shapes.objects(None, pred):
            used |= {URIRef(ns + local) for local in sparql_terms(str(q), graph_prefixes, ns)}
    return sorted(str(u)[len(ns):] for u in used - defined - shape_names)


# ------------------------------------------------------------------ pySHACL wrapper

class ShaclValidator:
    """validate(ttl) -> (conforms, set of result signatures, list of readable messages)

    If pySHACL raises, conforms is None and the only signature is "ERROR|<message>".

    inference:
      "light"  (default) add rdf:type from rdfs:domain / rdfs:range (and named
               rdfs:subClassOf) ourselves, merge the ontology, then run pySHACL
               without inference. This is the part of RDFS the shapes rely on and
               exactly what the checker models; it is much faster.
      "rdfs"   pySHACL's own full RDFS closure (slow: seconds per test)
      "none"   no inference
    """

    def __init__(self, shacl_text, ontology_path, inference):
        from rdflib import Graph, URIRef
        from rdflib.namespace import RDFS
        self.Graph = Graph
        self.shapes = Graph().parse(data=shacl_text, format="turtle")
        self.ont = Graph().parse(ontology_path, format="turtle")
        self.inference = inference
        self.domain = {p: o for p, o in self.ont.subject_objects(RDFS.domain)}
        self.range = {p: o for p, o in self.ont.subject_objects(RDFS.range)}
        self.supers = {}
        for c, d in self.ont.subject_objects(RDFS.subClassOf):
            if isinstance(c, URIRef) and isinstance(d, URIRef):   # skip OWL restriction blank nodes
                self.supers.setdefault(c, set()).add(d)

    def _light_closure(self, g):
        from rdflib import BNode, URIRef
        from rdflib.namespace import RDF
        added = []
        for s, p, o in g:
            if p in self.domain:
                added.append((s, RDF.type, self.domain[p]))
            if p in self.range and isinstance(o, (URIRef, BNode)):
                added.append((o, RDF.type, self.range[p]))
        for tr in added:
            g.add(tr)
        if self.supers:  # named subclass closure
            changed = True
            while changed:
                changed = False
                for s, c in list(g.subject_objects(RDF.type)):
                    for d in self.supers.get(c, ()):
                        if (s, RDF.type, d) not in g:
                            g.add((s, RDF.type, d))
                            changed = True
        return g

    def __call__(self, ttl):
        from pyshacl import validate
        from rdflib.namespace import RDF, SH
        data = self.Graph().parse(data=ttl, format="turtle")
        try:
            if self.inference == "light":
                data = self._light_closure(data)
                for tr in self.ont:
                    data.add(tr)
                conforms, rg, _ = validate(data, shacl_graph=self.shapes, inference=None, abort_on_first=False)
            else:
                conforms, rg, _ = validate(data, shacl_graph=self.shapes, ont_graph=self.ont,
                                           inference=None if self.inference == "none" else "rdfs", abort_on_first=False)
        except Exception as e:  # the shapes make pySHACL fail (e.g. a query it cannot run)
            return None, {"ERROR|" + " ".join(str(e).split())[:500]}, []
        if not hasattr(rg, "subjects"):  # pySHACL returns a ValidationFailure instead of raising
            msg = getattr(rg, "message", None) or str(rg)
            return None, {"ERROR|" + " ".join(str(msg).split())[:500]}, []
        sigs, msgs = set(), []
        for r in rg.subjects(RDF.type, SH.ValidationResult):
            focus, path = rg.value(r, SH.focusNode), rg.value(r, SH.resultPath)
            comp, msg = rg.value(r, SH.sourceConstraintComponent), rg.value(r, SH.resultMessage)
            sigs.add(f"{focus}|{path}|{comp}|{msg}")
            if msg is None:   # a shape without sh:message: name the shape that reported it
                src = rg.value(r, SH.sourceShape)
                from rdflib import URIRef
                msg = (f"violation reported by {_short(src)} (it has no sh:message)" if isinstance(src, URIRef)
                       else "violation reported by a shape without sh:message")
            msgs.append(f"{_short(focus)}: {msg}")
        return bool(conforms), sigs, sorted(msgs)


# ------------------------------------------------------------------ parallel workers
# module-level so they work with Windows' "spawn" start method

_WORKER = None


def _worker_init(shacl_text, ontology_path, inference):
    global _WORKER
    _WORKER = ShaclValidator(shacl_text, ontology_path, inference)


def _worker_run(job):
    i, ttl = job
    return i, _WORKER(ttl)


def validate_all(ttls, shacl_text, ontology_path, inference, jobs):
    """Validate many data graphs, in parallel when jobs > 1, with a progress line."""
    import time
    results, start, n = [None] * len(ttls), time.time(), len(ttls)

    def progress(done):
        el = time.time() - start
        eta = el / done * (n - done) if done else 0
        print(f"\r    validating {done}/{n}  ({el:.0f}s elapsed, ~{eta:.0f}s left)   ", end="", flush=True)

    if jobs <= 1:
        v = ShaclValidator(shacl_text, ontology_path, inference)
        for i, ttl in enumerate(ttls):
            results[i] = v(ttl)
            progress(i + 1)
    else:
        from concurrent.futures import ProcessPoolExecutor
        with ProcessPoolExecutor(max_workers=jobs, initializer=_worker_init,
                                 initargs=(shacl_text, ontology_path, inference)) as ex:
            for done, (i, res) in enumerate(ex.map(_worker_run, enumerate(ttls), chunksize=4), start=1):
                results[i] = res
                progress(done)
    print()
    return results


def _short(x):
    s = str(x)
    return s.rsplit("#", 1)[-1].rsplit("/", 1)[-1]


# ------------------------------------------------------------------ shrinking a rejected valid world

def shrink(world, validate_fn, variant, rdfs, budget=80):
    """Smallest valid world (per the checker) that the SHACL still rejects."""
    calls = 0

    def still_rejected(w):
        nonlocal calls
        a, p = to_triples(w)
        if check(a, p, rdfs):          # must stay valid
            return False
        calls += 1
        return not validate_fn(render_data(a, p, variant))[0]

    w = world.copy()
    changed = True
    while changed and calls < budget:
        changed = False
        steps = []
        for bid in list(w.books):
            steps.append(("remove book " + bid, lambda x, bid=bid: x.books.pop(bid)))
        for sid in list(w.shelves):
            if not w.books_on(sid):
                steps.append(("remove empty shelf " + sid, lambda x, sid=sid: x.shelves.pop(sid)))
        for b in w.books.values():
            for attr in ("size", "rare", "series"):
                if getattr(b, attr) is not None:
                    steps.append((f"drop {b.id}.{attr}", lambda x, b=b.id, attr=attr: setattr(x.books[b], attr, None)))
        for s in w.shelves.values():
            for attr in ("size", "collection"):
                if getattr(s, attr) is not None:
                    steps.append((f"drop {s.id}.{attr}", lambda x, s=s.id, attr=attr: setattr(x.shelves[s], attr, None)))
        for _, step in steps:
            if calls >= budget:
                break
            x = w.copy()
            step(x)
            if still_rejected(x):
                w, changed = x, True
                break
    return w


def describe(w):
    out = []
    for s in w.shelves.values():
        extra = ", ".join(f"{k} {v}" for k, v in (("size", s.size), ("collection", s.collection)) if v)
        books = [b for b in w.books.values() if b.shelf == s.id]
        bdesc = "; ".join(f"{b.id} {b.topic}" + "".join(f", {k} {v}" for k, v in (("size", b.size), ("rare", b.rare), ("series", b.series)) if v is not None)
                          for b in books) or "no books"
        out.append(f"shelf {s.id} (capacity {s.capacity}{', ' + extra if extra else ''}): {bdesc}")
    return out


# ------------------------------------------------------------------ verdicts

def compute_verdicts(rows, out=print, static_missing=None, rules=ALL_RULES):
    """rows need: seed, name, target, valid, isolated, expected, results (set of signatures)."""
    static_missing = static_missing or {}
    base = {r["seed"]: r["results"] for r in rows if r["name"] == "valid_base"}
    for r in rows:
        r["new_results"] = sorted(set(r["results"]) - set(base.get(r["seed"], set())))
    verdicts = {}
    out(f"    {'rule':<12} {'verdict':<18} {'detected':>9}   details")
    for rule in rules:
        iso = [r for r in rows if r["target"] == rule and not r["valid"] and r["isolated"]]
        detected = [r for r in iso if r["new_results"]]
        missed = sorted({r["name"] for r in iso if not r["new_results"]})
        false_alarms = sorted({r["name"] for r in rows if r["valid"] and r["target"] == rule and r["new_results"]})
        verdict = "NOT TESTED" if not iso else "MISSING" if not detected else "INCOMPLETE" if missed else "OK"
        if false_alarms:
            verdict = "TOO STRICT" if verdict == "OK" else verdict + " + STRICT"
        details = []
        if missed:
            details.append("accepts: " + ", ".join(missed))
        if false_alarms:
            details.append("rejects valid: " + ", ".join(false_alarms))
        if rule in static_missing:
            details.append("no shape mentions " + ", ".join(static_missing[rule]))
        verdicts[rule] = {"verdict": verdict, "isolated_tests": len(iso), "detected": len(detected),
                          "missed": missed, "false_alarms": false_alarms}
        out(f"    {rule:<12} {verdict:<18} {len(detected):>4}/{len(iso):<4}   {RULE_TITLES[rule]}"
            + "".join("\n" + " " * 41 + d for d in details))
    non_iso_missed = sorted({r["name"] for r in rows if not r["valid"] and not r["isolated"] and not r["new_results"]})
    if non_iso_missed:
        out(f"    also accepted (tests that break several rules at once): {', '.join(non_iso_missed)}")
    return verdicts


# ------------------------------------------------------------------ verifier levels 1 and 2

# Rules that need no shape (and no examples) of their own: Rule 9 only lists the topic hierarchy,
# which Rule 3 uses ("same top-level topic, see Rule 9"); Rule 3's shapes check it.
NO_OWN_SHAPE = {"R9"}


def rule_coverage(shacl_text, static_missing, rules):
    """Rules without any shape (level 1).

    A placement rule R<n> is covered when the SHACL mentions "Rule <n>" (sh:description, a message
    or a comment), as the prompt asks. A SHACL that never mentions rule numbers at all (e.g. a
    hand-written one) falls back to the static coverage: the rule's terms must appear.
    The given-fact rules (F-*) always use the static coverage.
    """
    numbered = re.search(r"\bRule\s*\d", shacl_text, re.IGNORECASE) is not None
    out = []
    for rule in rules:
        if rule in NO_OWN_SHAPE:
            continue
        if rule.startswith("R") and numbered:
            if not re.search(rf"\bRule\s*{rule[1:]}\b", shacl_text, re.IGNORECASE):
                out.append(rule)
        elif rule in static_missing:
            out.append(rule)
    return out


def rule_shape_texts(shacl_text, rule_no, max_lines=40):
    """The parts of the SHACL text that mention "Rule <n>": the LLM's own shape(s) for that rule.

    Paragraphs are separated by blank lines; a blank line inside a triple-quoted query does not split.
    """
    paras, cur, in_q = [], [], False
    for line in shacl_text.splitlines():
        if not line.strip() and not in_q:
            if cur:
                paras.append("\n".join(cur))
            cur = []
            continue
        cur.append(line)
        if line.count('"' * 3) % 2:
            in_q = not in_q
    if cur:
        paras.append("\n".join(cur))
    out = []
    for p in paras:
        if re.search(rf"\bRule\s*{rule_no}\b", p, re.IGNORECASE) and not p.lstrip().startswith("@prefix"):
            lines = p.splitlines()
            out.append("\n".join(lines[:max_lines] + (["    ..."] if len(lines) > max_lines else [])))
    return out


def example_rules(rules):
    """The rules that get self-examples at level 2: the placement rules (not the given-fact checks)."""
    return [r for r in rules if r.startswith("R") and r not in NO_OWN_SHAPE]


def triples_from_turtle(graph, variant):
    """An example answer graph as triples in the rules' vocabulary, for the independent checker."""
    from rdflib import Literal, URIRef
    from rdflib.namespace import RDF, XSD
    back = {v: k for k, v in variant.terms.items()}

    def name(x):
        if isinstance(x, Literal):
            dt = x.datatype
            dtype = "xsd:" + str(dt)[len(str(XSD)):] if dt is not None and str(dt).startswith(str(XSD)) else "xsd:string"
            value = x.toPython()
            return Lit(value if not isinstance(value, Literal) else str(value), dtype)
        s = str(x)
        if x == RDF.type:
            return "a"
        if s.startswith(PROBLEM_NS):
            return "problem:" + s[len(PROBLEM_NS):]
        if s.startswith(variant.ns):
            local = s[len(variant.ns):]
            return back.get(local, local)
        return s

    return [(name(s), name(p), name(o)) for s, p, o in graph]


def examples_check(report, finish, log, shacl_text, ontology_path, variant, rules, inference, examples):
    """Level 2: the SHACL must accept each valid self-example and reject each invalid one.

    Whether the LLM labelled its own examples correctly is also checked with the independent
    checker and logged (report["example_labels"]); it does not change the verdict.
    """
    from rdflib import Graph
    from turtle_errors import explain
    targets = example_rules(rules)
    examples = examples or {}
    missing = [f"Rule {r[1:]} {kind}" for r in targets for kind in ("valid", "invalid")
               if not (examples.get((int(r[1:]), kind)) or "").strip()]
    if missing:
        report["examples_missing"] = missing
        log(f"[4] examples missing: {', '.join(missing)}")
        return finish("examples_format")

    graphs, syntax = {}, []
    for r in targets:
        for kind in ("valid", "invalid"):
            text = examples[(int(r[1:]), kind)]
            try:
                graphs[(r, kind)] = Graph().parse(data=text, format="turtle")
            except Exception as e:
                syntax.append({"rule": r, "kind": kind, **explain(text, e)})
    if syntax:
        report["examples_syntax"] = syntax
        for s in syntax:
            log(f"[4] example {s['rule']} {s['kind']} is not valid Turtle (line {s['line']}: {s['reason']})")
        return finish("examples_syntax")

    validator = ShaclValidator(shacl_text, ontology_path, inference)
    verdicts, labels, results = {}, {}, {}
    for r in targets:
        res = {}
        for kind in ("valid", "invalid"):
            conforms, sigs, msgs = validator(examples[(int(r[1:]), kind)])
            if conforms is None:
                report["runtime_error"] = next(iter(sigs))[6:]
                report["runtime_feedback"] = runtime_error_text(validator.shapes, variant.ns, report["runtime_error"])
                log(f"    pySHACL failed while validating with these shapes: {report['runtime_error']}")
                return finish("shacl_runtime")
            res[kind] = {"conforms": conforms, "messages": msgs}
        results[r] = res
        valid_ok, invalid_ok = res["valid"]["conforms"], not res["invalid"]["conforms"]
        verdict = "OK" if valid_ok and invalid_ok else "TOO STRICT" if invalid_ok else \
            "MISSING" if valid_ok else "MISSING + STRICT"
        verdicts[r] = {"verdict": verdict, "valid_accepted": valid_ok, "invalid_rejected": invalid_ok}
        # were the LLM's labels right? (logged only)
        found = {k for k, v in check(triples_from_turtle(graphs[(r, "valid")], variant), []).items()
                 if k in targets}
        broken = {k for k, v in check(triples_from_turtle(graphs[(r, "invalid")], variant), []).items()
                  if k in targets}
        labels[r] = {"valid_example_really_valid": not found, "valid_example_breaks": sorted(found),
                     "invalid_example_breaks_rule": r in broken, "invalid_example_breaks": sorted(broken)}

    # clause and "value left out" examples ([gate] clause_examples): the same rule, more cases. A failing
    # one takes the place of the rule's base example in the verdict and in the feedback.
    shown = dict(examples)
    extra_checked = []
    for n, kind, label, text in getattr(examples, "extra", []):
        r = f"R{n}"
        if r not in verdicts:
            continue
        try:
            conforms, sigs, msgs = validator(text)
        except Exception:   # not valid Turtle: ShaclValidator parses outside its try, so this used to end the run
            conforms = None
        if conforms is None:
            continue   # not valid Turtle or pySHACL failed: the base examples already decide
        good = conforms if kind == "valid" else not conforms
        extra_checked.append({"rule": r, "kind": kind, "label": label, "ok": good})
        if good:
            continue
        v = verdicts[r]
        flag = "valid_accepted" if kind == "valid" else "invalid_rejected"
        if v[flag]:
            v[flag] = False
            shown[(n, kind)] = text
            results[r][kind] = {"conforms": conforms, "messages": msgs}
            v["failed_example"] = f"{kind} ({label})" if label else kind
        v["verdict"] = ("OK" if v["valid_accepted"] and v["invalid_rejected"] else
                        "TOO STRICT" if v["invalid_rejected"] else "MISSING" if v["valid_accepted"] else "MISSING + STRICT")
    report["extra_examples"] = extra_checked
    report["verdicts"], report["example_results"], report["example_labels"] = verdicts, results, labels
    report["_examples"] = shown
    report["_rule_shapes"] = {r: rule_shape_texts(shacl_text, int(r[1:])) for r, v in verdicts.items()
                              if v["verdict"] != "OK"}
    log(f"[4] own examples: {len(targets)} rules x (valid + invalid)")
    log(f"    {'rule':<6} {'verdict':<18} valid accepted  invalid rejected  labels right (checker)")
    for r, v in verdicts.items():
        lab = labels[r]
        right = ("yes" if lab["valid_example_really_valid"] else "valid one breaks " + ",".join(lab["valid_example_breaks"])) + \
                " / " + ("yes" if lab["invalid_example_breaks_rule"] else "invalid one does not break " + r)
        log(f"    {r:<6} {v['verdict']:<18} {str(v['valid_accepted']):<15} {str(v['invalid_rejected']):<17} {right}")
    report["example_labels_right"] = sum(l["valid_example_really_valid"] + l["invalid_example_breaks_rule"]
                                         for l in labels.values())
    ok = all(v["verdict"] == "OK" for v in verdicts.values())
    return finish(None if ok else "examples")


def level2_extras(report, log, shacl_text, ontology_path, variant, rules, inference, examples, own_mutations, dual):
    """Level 2, after the own examples agree: own-ontology mutations and the dual encoding (method 7).

    Both use only the LLM's own ontology, examples and (dual) a second LLM encoding of the rules text.
    Returns the failed stage or None.
    """
    from rdflib import Graph
    from self_gate import ontology_mutations, run_shapes
    targets = example_rules(rules)

    def graph(rule, kind):
        return Graph().parse(data=examples[(int(rule[1:]), kind)], format="turtle")

    if own_mutations:
        validator = ShaclValidator(shacl_text, ontology_path, inference)
        mutants = ontology_mutations(validator.ont, variant.ns, [graph(r, "valid") for r in targets])
        report["mutations"] = []
        for m in mutants:
            copy = Graph()
            for triple in m["graph"]:
                copy.add(triple)
            conforms, _ = run_shapes(validator, validator.shapes, copy)
            verdict = "OK" if conforms is False else ("ERROR" if conforms is None else "MISSING")
            report["mutations"].append({k: v for k, v in m.items() if k != "graph"} | {"verdict": verdict})
        log(f"[5] own mutations: {sum(m['verdict'] == 'OK' for m in report['mutations'])}/{len(mutants)} rejected")
        for m in report["mutations"]:
            if m["verdict"] != "OK":
                log(f"      {m['verdict']:<8} {m['description']}")
        if any(m["verdict"] != "OK" for m in report["mutations"]):
            return "own_mutations"
    if dual:
        from dual_encoding import dual_check, report_fields
        examples_g = [(f"your {kind} example for Rule {r[1:]}", graph(r, kind)) for r in targets
                      for kind in ("valid", "invalid")]
        result = dual_check(ontology_path, shacl_text, [int(r[1:]) for r in targets], examples_g, inference,
                            {**dual, "valid_graphs": [graph(r, "valid") for r in targets]}, log=log)
        report["_dual"] = result
        report.update(report_fields(result))
        if result["disagreements"]:
            return "dual_encoding"
    return None


# ------------------------------------------------------------------ the gate as a function

def gate(ontology_path, shacl_text, variant, difficulty="Hard", concepts=None, seeds=5, seed0=0,
         inference="light", jobs=1, meta_shacl=False, fact_rules=True, out_dir="gate_out",
         keep_tests=True, log=print, require_query_prefixes=True, level=3, examples=None,
         own_mutations=False, dual=None,
         ontology_check=True):
    """Run the gate steps of the verifier level; stop at the first failing step.

    level 1  static: ontology, SHACL syntax and terms, SPARQL, and a shape for every rule
    level 2  level 1 + the LLM's own examples: per rule its valid example must be accepted and its
             invalid example rejected (examples = {(rule_number, "valid"|"invalid"): turtle})
    level 3  the full generated test battery (steps 1-4)

    Level 2 only, after the own examples agree (no gold knowledge in either):
    own_mutations  generic changes of the accepted valid examples read off the LLM's own ontology
                   (self_gate.ontology_mutations); the SHACL must reject each (stage "own_mutations")
    dual           method 7: {"call": fn(system, user) -> reply, "rules_text", "worlds", "seed"}; a second
                   encoding of the rules votes against the SHACL (dual_encoding.py, stage "dual_encoding")

    Returns a report dict:
      passed           True if every step passed and every rule is OK
      failed_stage     None, "ontology_syntax", "ontology", "shacl_syntax", "shacl_terms", "sparql_syntax", "sparql_focus",
                       "meta_shacl", "coverage", "examples_format", "examples_syntax", "shacl_runtime",
                       "examples", "own_mutations", "dual_encoding" or "behaviour"
      ontology_problems, unknown_shacl_terms, shacl_syntax_error, meta_shacl_error
      static_missing_terms, verdicts, too_strict_examples, tests, agree
      _tests, _worlds  in-memory test objects for building feedback (not written to report.json)
    """
    import shutil
    import time
    from rdflib import Graph
    from check_ontology import check as check_onto

    t_start = time.time()
    rules = active_rules(difficulty, fact_rules)
    concepts = concepts or json.load(open(os.path.join(HERE, f"concepts_{difficulty.lower()}.json")))
    tests_dir, fail_dir = os.path.join(out_dir, "tests"), os.path.join(out_dir, "failures")
    os.makedirs(tests_dir, exist_ok=True)
    os.makedirs(fail_dir, exist_ok=True)
    report = {"difficulty": difficulty, "rules": rules, "ontology": str(ontology_path), "namespace": variant.ns,
              "verifier_level": level, "seeds": list(range(seed0, seed0 + seeds)) if level == 3 else [],
              "passed": False, "failed_stage": None}

    def finish(stage=None):
        report["failed_stage"] = stage
        report["passed"] = stage is None
        report["seconds"] = round(time.time() - t_start, 1)
        json.dump({k: v for k, v in report.items() if not k.startswith("_")},
                  open(os.path.join(out_dir, "report.json"), "w"), indent=2, default=str)
        if not keep_tests:
            shutil.rmtree(tests_dir, ignore_errors=True)
        log(f"    GATE: {'PASS' if report['passed'] else 'FAIL at ' + stage}  ({report['seconds']}s)")
        return report

    # 1. ontology syntax + check
    from turtle_errors import explain
    onto_text = open(ontology_path, encoding="utf-8").read()
    try:
        Graph().parse(data=onto_text, format="turtle")
    except Exception as e:
        report["ontology_syntax"] = explain(onto_text, e)
        log(f"[1] the ontology is not valid Turtle (line {report['ontology_syntax']['line']}: "
            f"{report['ontology_syntax']['reason']})")
        if report["ontology_syntax"]["hint"]:
            log("    " + report["ontology_syntax"]["hint"])
        return finish("ontology_syntax")
    try:
        _, _, problems = check_onto(str(ontology_path), concepts, variant.terms)
    except Exception as e:
        problems = [("SYNTAX", f"the ontology is not valid Turtle: {' '.join(str(e).split())[:300]}")]
    from self_gate import wrong_standard_prefixes   # e.g. rdf: bound to a misspelled IRI
    problems = list(problems) + [("PREFIX", m) for m in wrong_standard_prefixes(onto_text, "ontology")
                                 + wrong_standard_prefixes(shacl_text, "SHACL")]
    report["ontology_problems"] = problems
    log(f"[1] ontology check: {'OK' if not problems else str(len(problems)) + ' problem(s)'}")
    for kind, msg in problems:
        log(f"      {kind:<10} {msg}")
    if problems and ontology_check:   # ontology_check=False (scoring only): report them, still test the SHACL
        return finish("ontology")

    # 2. SHACL syntax + terms
    try:
        shapes = Graph().parse(data=shacl_text, format="turtle")
    except Exception as e:
        report["shacl_syntax_error"] = " ".join(str(e).split())[:400]
        report["shacl_syntax"] = explain(shacl_text, e)
        log(f"[2] the SHACL is not valid Turtle (line {report['shacl_syntax']['line']}: {report['shacl_syntax']['reason']})")
        if report["shacl_syntax"]["hint"]:
            log("    " + report["shacl_syntax"]["hint"])
        return finish("shacl_syntax")
    unknown = shacl_terms_check(shapes, Graph().parse(str(ontology_path), format="turtle"), variant.ns)
    report["unknown_shacl_terms"] = unknown
    log(f"[2] SHACL terms: {'OK' if not unknown else 'not defined in the ontology: ' + ', '.join(unknown)}")
    if unknown:
        return finish("shacl_terms")

    # 2b. SPARQL syntax: a query pySHACL cannot parse would make every test fail
    bad_queries = sparql_syntax_problems(shapes, variant.ns, require_query_prefixes)
    if bad_queries:
        report["sparql_syntax"] = bad_queries
        for b in bad_queries:
            log(f"[2] invalid SPARQL in {b['shape']}: {b['error']}")
        return finish("sparql_syntax")

    # 2c. SPARQL focus: queries that cannot report on the node being checked
    unfocused = sparql_focus_problems(shapes, variant.ns)
    if unfocused:
        report["sparql_focus"] = unfocused
        for b in unfocused:
            log(f"[2] SPARQL in {b['shape']}{' (Rule ' + b['rule'] + ')' if b['rule'] else ''}: {b['problem']}")
        return finish("sparql_focus")
    log("[2] SPARQL: every query uses $this")

    # 3. static coverage and SPARQL direction check (hints) + optional meta-SHACL
    report["sparql_warnings"] = sparql_direction_lint(shapes, Graph().parse(str(ontology_path), format="turtle"), variant.ns)
    for w in report["sparql_warnings"]:
        log(f"[3] SPARQL warning in {w['shape']}: {w['problem']}")
    static = static_coverage(shacl_text, variant, rules, difficulty)
    report["static_missing_terms"] = static
    log(f"[3] static coverage: {'every rule mentions its terms' if not static else ''}")
    for rule, terms in static.items():
        log(f"      {rule:<12} no shape mentions {', '.join(terms)}  -> {rule} may be missing or incomplete")
    if meta_shacl:
        from pyshacl import validate
        try:
            validate(Graph(), shacl_graph=shapes, meta_shacl=True)
            log("    meta-SHACL: shapes are well-formed")
        except Exception as e:
            report["meta_shacl_error"] = " ".join(str(e).split())[:1500]
            log(f"    meta-SHACL: NOT well-formed: {report['meta_shacl_error'][:300]}")
            return finish("meta_shacl")

    # level-1 check, run at every level: every rule must have a shape
    uncovered = rule_coverage(shacl_text, static, rules)
    report["uncovered_rules"] = uncovered
    log(f"[3] shapes per rule: {'every rule has a shape' if not uncovered else 'no shape for ' + ', '.join(uncovered)}")
    if uncovered:
        return finish("coverage")
    if level == 1:
        log("    verifier level 1: no behaviour tests")
        return finish(None)
    if level == 2:
        if not (own_mutations or dual):
            return examples_check(report, finish, log, shacl_text, str(ontology_path), variant, rules, inference, examples)
        failed = examples_check(report, lambda stage=None: finish(stage) if stage else None, log, shacl_text,
                                str(ontology_path), variant, rules, inference, examples)
        if failed is not None:
            return failed
        return finish(level2_extras(report, log, shacl_text, str(ontology_path), variant, rules, inference, examples,
                                    own_mutations, dual))

    # 4. behaviour
    rdfs = inference != "none"
    rows, ttls, tests_by_key, worlds = [], [], {}, {}
    batteries, covered, seed = [], set(), seed0
    # the configured seeds, plus extra worlds until every rule has an isolated test (at most 20 extra)
    while seed < seed0 + seeds or (not set(rules) <= covered and seed < seed0 + seeds + 20):
        world, tests, _ = build_battery(seed, rdfs_inference=rdfs, difficulty=difficulty, fact_rules=fact_rules)
        batteries.append((seed, world, tests))
        covered |= {t.target for t in tests if t.isolated and not t.valid}
        seed += 1
    report["seeds"] = [s for s, _, _ in batteries]
    if len(batteries) > seeds:
        log(f"    {len(batteries) - seeds} extra world(s) generated so every rule has a test")
    for seed, world, tests in batteries:
        worlds[seed] = world
        for t in tests:
            header = (f"test {t.name} (seed {seed})\ntarget {t.target}  valid={t.valid}  isolated={t.isolated}\n"
                      f"expected violations (independent checker): {sorted(t.expected) or 'none'}")
            ttl = render_data(t.answer, t.problem, variant, header)
            path = os.path.join(tests_dir, f"seed{seed:03d}_{t.name}.ttl")
            open(path, "w", encoding="utf-8").write(ttl)
            rows.append({"seed": seed, "name": t.name, "target": t.target, "valid": t.valid,
                         "isolated": t.isolated, "expected": sorted(t.expected), "file": path})
            ttls.append(ttl)
            tests_by_key[(seed, t.name)] = t
    log(f"[4] behaviour: {len(rows)} tests from {len(batteries)} random world(s), inference {inference}, jobs {jobs}")
    results = validate_all(ttls, shacl_text, str(ontology_path), inference, jobs)
    errors = [next(iter(sigs))[6:] for conforms, sigs, _ in results if conforms is None]
    if errors:
        report["runtime_error"] = errors[0]
        report["runtime_feedback"] = runtime_error_text(shapes, variant.ns, errors[0])
        log(f"    pySHACL failed while validating with these shapes: {errors[0]}")
        return finish("shacl_runtime")
    for row, (conforms, sigs, msgs) in zip(rows, results):
        row.update(shacl_conforms=conforms, results=sorted(sigs), messages=msgs, agrees=conforms == (not row["expected"]))
    report["tests"], report["_tests"], report["_worlds"] = rows, tests_by_key, worlds

    for r in rows:
        if not r["agrees"]:
            msgs = "\n".join("#   " + m for m in r["messages"]) or "#   (none: the SHACL accepted it)"
            open(os.path.join(fail_dir, os.path.basename(r["file"])), "w", encoding="utf-8").write(
                f"# SHACL {'accepted' if r['shacl_conforms'] else 'rejected'} this; the checker expects "
                f"{'rejection' if r['expected'] else 'acceptance'}\n# SHACL messages:\n{msgs}\n"
                + open(r["file"], encoding="utf-8").read())

    rejected = [r for r in rows if r["name"] == "valid_base" and not r["shacl_conforms"]]
    report["too_strict_examples"] = []
    if rejected:
        validate_fn = ShaclValidator(shacl_text, str(ontology_path), inference)
        log(f"    TOO STRICT: the SHACL rejects {len(rejected)} of {len(batteries)} valid base worlds. Smallest example:")
        r = rejected[0]
        small = shrink(worlds[r["seed"]], validate_fn, variant, rdfs)
        sa, sp = to_triples(small)
        ttl = render_data(sa, sp, variant, "minimal valid world the SHACL rejects")
        _, _, msgs = validate_fn(ttl)
        p = os.path.join(fail_dir, f"seed{r['seed']:03d}_minimal_rejected_valid_world.ttl")
        open(p, "w", encoding="utf-8").write(ttl)
        for line in describe(small):
            log("      " + line)
        log("      SHACL says:")
        for m in msgs[:6]:
            log("        " + m)
        report["too_strict_examples"].append({"seed": r["seed"], "world": describe(small), "messages": msgs,
                                              "file": p, "_answer": sa, "_problem": sp})

    verdicts = compute_verdicts(rows, out=log, static_missing=static, rules=rules)
    report["verdicts"] = verdicts
    report["agree"] = [sum(r["agrees"] for r in rows), len(rows)]
    log(f"    {report['agree'][0]}/{len(rows)} verdicts agree with the independent checker")
    ok = all(v["verdict"] == "OK" for v in verdicts.values()) and not rejected
    return finish(None if ok else "behaviour")


# ------------------------------------------------------------------ command line

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--shacl", help="SHACL file to test")
    ap.add_argument("--shacl-vocab", choices=["ontology", "rules"], default="ontology",
                    help="'rules' = the file uses the rules' term names and is rendered via the mapping first")
    ap.add_argument("--variant", default="v0", help="ontology version key in term_mapping.json")
    ap.add_argument("--mapping", default=os.path.join(HERE, "term_mapping.json"))
    ap.add_argument("--ontology", help="override the ontology file of the variant")
    ap.add_argument("--difficulty", default="Hard", choices=["Easy", "Medium", "Hard"])
    ap.add_argument("--no-fact-rules", action="store_true", help="the SHACL has no given-fact shapes; skip F-* tests")
    ap.add_argument("--seeds", type=int, default=5, help="number of random worlds")
    ap.add_argument("--seed0", type=int, default=0, help="first seed; change it to get new tests")
    ap.add_argument("--inference", default="light", choices=["light", "rdfs", "none"],
                    help="light (default): domain/range typing done by the gate, fast; "
                         "rdfs: pySHACL's full RDFS closure, slow; none: no inference")
    ap.add_argument("--jobs", type=int, default=max(1, (os.cpu_count() or 2) - 1),
                    help="parallel validation processes (default: CPU cores - 1)")
    ap.add_argument("--meta-shacl", action="store_true", help="also check the shapes against SHACL-SHACL")
    ap.add_argument("--allow-undeclared-query-prefixes", action="store_true",
                    help="accept SPARQL queries that rely on the data graph's prefixes (e.g. your reference SHACL)")
    ap.add_argument("--level", type=int, default=3, choices=[1, 2, 3],
                    help="verifier level: 1 static, 2 + the LLM's own examples (--examples), 3 full test battery")
    ap.add_argument("--examples", help="level 2: a file with an EXAMPLES section (#### Rule <n> valid / invalid + turtle)")
    ap.add_argument("--out", default="gate_out")
    ap.add_argument("--dry-run", action="store_true", help="only write the test files")
    a = ap.parse_args()
    if not a.shacl and not a.dry_run:  # noqa
        ap.error("--shacl is required unless --dry-run")

    variant = Variant(a.variant, a.mapping)
    onto_path = a.ontology or variant.ontology_file

    if a.dry_run:
        tests_dir = os.path.join(a.out, "tests")
        os.makedirs(tests_dir, exist_ok=True)
        by = defaultdict(int)
        n = 0
        for seed in range(a.seed0, a.seed0 + a.seeds):
            _, tests, _ = build_battery(seed, difficulty=a.difficulty, fact_rules=not a.no_fact_rules)
            for t in tests:
                open(os.path.join(tests_dir, f"seed{seed:03d}_{t.name}.ttl"), "w", encoding="utf-8").write(
                    render_data(t.answer, t.problem, variant, f"test {t.name}, expected {sorted(t.expected) or 'none'}"))
                by[(t.target, t.valid, t.isolated)] += 1
                n += 1
        print(f"{n} tests written to {tests_dir}")
        for rule in ["base"] + active_rules(a.difficulty, not a.no_fact_rules):
            v, iso, non = by[(rule, True, True)], by[(rule, False, True)], by[(rule, False, False)]
            print(f"  {rule:<12} valid edge cases {v:3}   isolated violations {iso:3}   non-isolated {non:3}")
        return

    shacl_text = open(a.shacl, encoding="utf-8").read()
    os.makedirs(a.out, exist_ok=True)
    if a.shacl_vocab == "rules":
        shacl_text = render_shacl(shacl_text, variant)
        rendered = os.path.join(a.out, f"shacl_{a.variant}.ttl")
        open(rendered, "w", encoding="utf-8").write(shacl_text)
        print(f"    SHACL rendered for {a.variant}: {rendered}")
    examples = None
    if a.level == 2:
        if not a.examples:
            ap.error("--level 2 needs --examples")
        from prompts import parse_examples
        examples = parse_examples(open(a.examples, encoding="utf-8").read())
    report = gate(onto_path, shacl_text, variant, difficulty=a.difficulty, seeds=a.seeds, seed0=a.seed0,
                  level=a.level, examples=examples,
                  inference=a.inference, jobs=a.jobs, meta_shacl=a.meta_shacl,
                  fact_rules=not a.no_fact_rules, out_dir=a.out,
                  require_query_prefixes=not a.allow_undeclared_query_prefixes)
    codes = {None: 0, "behaviour": 1, "examples": 1, "coverage": 1, "ontology_syntax": 2, "ontology": 2,
             "shacl_syntax": 3, "shacl_terms": 3, "sparql_syntax": 3, "sparql_focus": 3, "meta_shacl": 3, "shacl_runtime": 3,
             "examples_format": 4, "examples_syntax": 4}
    sys.exit(codes[report["failed_stage"]])


if __name__ == "__main__":
    main()
