"""Independent checker: evaluates the Hard rules directly on triples (rules vocabulary).

It does not use SHACL. It is a second, separate implementation of rules_hard.txt,
so its verdict can be used as the expected outcome of each test.

check(answer, problem, rdfs_inference=True) returns {rule_id: [messages]} for every
violated rule. Rule ids:
  R1 R2 R3 R4 R5 R6 R7 R9        the placement rules (Rule 8 is not checkable on RDF)
  F-presence F-book F-shelf F-hierarchy
                                 consistency of the answer with the given problem facts

rdfs_inference mirrors pySHACL's inference="rdfs" with the ontology attached: the
subject of a property gets its rdfs:domain as type, an IRI object gets its rdfs:range.
Literal comparisons follow SPARQL: comparing literals of incompatible datatypes is an
error, and an error in a FILTER means "no violation".
"""
import json
import os
from collections import defaultdict

from scenario import Lit

RDF_TYPE = "a"
_CONCEPTS = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "concepts_hard.json")))
OBJ_PROPS = _CONCEPTS["object_properties"]
DT_PROPS = _CONCEPTS["datatype_properties"]

_ERR = object()  # SPARQL type error


def _numeric(lit):
    return lit.dtype in ("xsd:integer", "xsd:decimal") and isinstance(lit.value, (int, float)) and not isinstance(lit.value, bool)


def sparql_ne(a, b):
    """a != b with SPARQL semantics. Returns True, False or _ERR."""
    a_lit, b_lit = isinstance(a, Lit), isinstance(b, Lit)
    if not a_lit and not b_lit:
        return a != b
    if a_lit != b_lit:
        return True                      # IRI vs literal: never equal
    if _numeric(a) and _numeric(b):
        return a.value != b.value
    if a.dtype == b.dtype:
        return a.value != b.value
    return _ERR                          # e.g. "3"^^xsd:string vs 3


def sparql_gt(a, b):
    """a > b; errors count as False (a FILTER error drops the row)."""
    if isinstance(a, Lit) and isinstance(b, Lit) and _numeric(a) and _numeric(b):
        return a.value > b.value
    return False


def holds(x):
    return x is True


class Index:
    def __init__(self, triples, rdfs_inference):
        self.po = defaultdict(list)      # (s, p) -> [o]
        self.sp = defaultdict(list)      # (p, o) -> [s]
        self.types = defaultdict(set)
        self.triples = list(triples)
        for s, p, o in self.triples:
            self.po[(s, p)].append(o)
            if not isinstance(o, Lit):
                self.sp[(p, o)].append(s)
            if p == RDF_TYPE:
                self.types[s].add(o)
        if rdfs_inference:
            for s, p, o in self.triples:
                if p in OBJ_PROPS:
                    self.types[s].add(OBJ_PROPS[p]["domain"])
                    if not isinstance(o, Lit):
                        self.types[o].add(OBJ_PROPS[p]["range"])
                elif p in DT_PROPS:
                    self.types[s].add(DT_PROPS[p]["domain"])

    def of_type(self, cls):
        return sorted(s for s, ts in self.types.items() if cls in ts)

    def vals(self, s, p):
        return self.po.get((s, p), [])

    def subjects(self, p, o):
        return self.sp.get((p, o), [])

    def subjects_with(self, p):
        return sorted({s for (s, pp) in self.po if pp == p})

    def reach(self, node, p):
        """node plus everything reachable via p* (reflexive, transitive)."""
        seen, todo = {node}, [node]
        while todo:
            n = todo.pop()
            for o in self.vals(n, p):
                if o not in seen:
                    seen.add(o)
                    todo.append(o)
        return seen


def check(answer, problem, rdfs_inference=True):
    g = Index(list(answer) + list(problem), rdfs_inference)
    v = defaultdict(list)
    books, shelves = g.of_type("Book"), g.of_type("Shelf")

    def is_inst(o, cls):
        return not isinstance(o, Lit) and cls in g.types.get(o, set())

    # R1 / R2: exactly one topic / shelf, of the right class
    for rule, prop, cls in (("R1", "bookTopic", "Topic"), ("R2", "storedOn", "Shelf")):
        for b in books:
            vals = g.vals(b, prop)
            if len(vals) != 1:
                v[rule].append(f"{b} has {len(vals)} :{prop} values")
            for o in vals:
                if not is_inst(o, cls):
                    v[rule].append(f"{b} :{prop} {o} is not a :{cls}")

    # R3: books on a shelf share a top-level topic (common ancestor via ParentTopic*)
    for s in shelves:
        on = sorted(set(g.subjects("storedOn", s)))
        for i, b1 in enumerate(on):
            for b2 in on[i + 1:]:
                for t1 in g.vals(b1, "bookTopic"):
                    for t2 in g.vals(b2, "bookTopic"):
                        if not (g.reach(t1, "ParentTopic") & g.reach(t2, "ParentTopic")):
                            v["R3"].append(f"{s}: {b1} ({t1}) and {b2} ({t2}) are incompatible")

    # R4: exactly one non-negative integer capacity; book count <= capacity
    for s in shelves:
        caps = g.vals(s, "capacity")
        if len(caps) != 1:
            v["R4"].append(f"{s} has {len(caps)} capacities")
        for c in caps:
            if not (isinstance(c, Lit) and c.dtype == "xsd:integer" and isinstance(c.value, int) and not isinstance(c.value, bool)):
                v["R4"].append(f"{s} capacity {c} is not an xsd:integer")
            elif c.value < 0:
                v["R4"].append(f"{s} capacity {c.value} is negative")
        n = len(g.subjects("storedOn", s))
        for c in caps:
            if n and sparql_gt(Lit(n, "xsd:integer"), c):
                v["R4"].append(f"{s} holds {n} books, capacity {c.value}")

    # R5: sizes; Large books on Oversized shelves (a missing size is Normal / not Oversized)
    for b in books:
        sizes = g.vals(b, "bookSize")
        if len(sizes) > 1 or any(x not in ("Normal", "Large") for x in sizes):
            v["R5"].append(f"{b} has book size(s) {sizes}")
        if "Large" in sizes:
            for s in g.vals(b, "storedOn"):
                if "Oversized" not in g.vals(s, "shelfSize"):
                    v["R5"].append(f"{b} is Large but {s} is not Oversized")
    for s in shelves:
        sizes = g.vals(s, "shelfSize")
        if len(sizes) > 1 or any(x not in ("Normal", "Oversized") for x in sizes):
            v["R5"].append(f"{s} has shelf size(s) {sizes}")

    # R6: rarity; rare books on Special shelves (missing isRare = not rare, missing collection = not Special)
    for b in books:
        rare = g.vals(b, "isRare")
        if len(rare) > 1 or any(not (isinstance(x, Lit) and x.dtype == "xsd:boolean") for x in rare):
            v["R6"].append(f"{b} has isRare value(s) {rare}")
        if Lit(True, "xsd:boolean") in rare:
            for s in g.vals(b, "storedOn"):
                if "Special" not in g.vals(s, "collection"):
                    v["R6"].append(f"{b} is rare but {s} is not Special")
    for s in shelves:
        cols = g.vals(s, "collection")
        if len(cols) > 1 or any(x not in ("General", "Special") for x in cols):
            v["R6"].append(f"{s} has collection(s) {cols}")

    # R7: at most one series, of class Series; a series on one shelf; series shelves only hold series books
    for b in books:
        ser = g.vals(b, "series")
        if len(ser) > 1 or any(not is_inst(x, "Series") for x in ser):
            v["R7"].append(f"{b} has series value(s) {ser}")
    for ser in g.of_type("Series"):
        shelves_of = {s for b in g.subjects("series", ser) for s in g.vals(b, "storedOn")}
        if len(shelves_of) > 1:
            v["R7"].append(f"series {ser} spread over {sorted(map(str, shelves_of))}")
    for s in shelves:
        on = sorted(set(g.subjects("storedOn", s)))
        with_series = [b for b in on if g.vals(b, "series")]
        if with_series:
            for b in on:
                if not g.vals(b, "series"):
                    v["R7"].append(f"{s} holds series book {with_series[0]} and non-series book {b}")

    # R9: parent topics are Topics
    for t in g.of_type("Topic"):
        for p in g.vals(t, "ParentTopic"):
            if not is_inst(p, "Topic"):
                v["R9"].append(f"{t} :ParentTopic {p} is not a :Topic")

    # ---- consistency with the given problem facts
    exp_books, exp_shelves = set(g.of_type("problem:ExpectedBook")), set(g.of_type("problem:ExpectedShelf"))
    if exp_books - set(books):
        v["F-presence"].append(f"missing books {sorted(exp_books - set(books))}")
    if set(books) - exp_books:
        v["F-presence"].append(f"invented books {sorted(set(books) - exp_books)}")
    if exp_shelves - set(shelves):
        v["F-presence"].append(f"missing shelves {sorted(exp_shelves - set(shelves))}")
    if set(shelves) - exp_shelves:
        v["F-presence"].append(f"invented shelves {sorted(set(shelves) - exp_shelves)}")

    def changed_omitted_invented(rule, nodes, ans_p, exp_p, omit_if, invent_unless):
        for x in nodes:
            actual, expected = g.vals(x, ans_p), g.vals(x, exp_p)
            for a in actual:
                for e in expected:
                    if holds(sparql_ne(a, e)):
                        v[rule].append(f"{x} :{ans_p} {a}, problem says {e}")
            if omit_if is not None and not actual:
                for e in expected:
                    if omit_if(e):
                        v[rule].append(f"{x} :{ans_p} omitted, problem says {e}")
            if invent_unless is not None and not expected:
                for a in actual:
                    if invent_unless(a):
                        v[rule].append(f"{x} :{ans_p} {a} invented")

    # the given-fact checks cover nodes that are both in the answer and in the problem
    exp_book_nodes = [b for b in books if "problem:ExpectedBook" in g.types[b]]
    changed_omitted_invented("F-book", exp_book_nodes, "bookTopic", "problem:expectedTopic", None, None)
    changed_omitted_invented("F-book", exp_book_nodes, "bookSize", "problem:expectedSize",
                             lambda e: holds(sparql_ne(e, "Normal")), lambda a: holds(sparql_ne(a, "Normal")))
    changed_omitted_invented("F-book", exp_book_nodes, "isRare", "problem:expectedRare",
                             lambda e: e == Lit(True, "xsd:boolean"), lambda a: holds(sparql_ne(a, Lit(False, "xsd:boolean"))))
    changed_omitted_invented("F-book", exp_book_nodes, "series", "problem:expectedSeries", lambda e: True, lambda a: True)
    exp_shelf_nodes = [s for s in shelves if "problem:ExpectedShelf" in g.types[s]]
    changed_omitted_invented("F-shelf", exp_shelf_nodes, "capacity", "problem:expectedCapacity", None, None)
    changed_omitted_invented("F-shelf", exp_shelf_nodes, "shelfSize", "problem:expectedShelfSize",
                             lambda e: e == "Oversized", lambda a: holds(sparql_ne(a, "Normal")))
    changed_omitted_invented("F-shelf", exp_shelf_nodes, "collection", "problem:expectedCollection",
                             lambda e: e == "Special", lambda a: holds(sparql_ne(a, "General")))

    for t in g.of_type("problem:ExpectedTopic"):
        for p in g.vals(t, "problem:expectedParent"):
            if p not in g.vals(t, "ParentTopic"):
                v["F-hierarchy"].append(f"{t} is missing parent link to {p}")
    for t in g.subjects_with("ParentTopic"):
        for p in g.vals(t, "ParentTopic"):
            if p not in g.vals(t, "problem:allowedAncestor"):
                v["F-hierarchy"].append(f"{t} has invented parent link to {p}")

    return {k: msgs for k, msgs in v.items() if msgs}


ALL_RULES = ["R1", "R2", "R3", "R4", "R5", "R6", "R7", "R9", "F-presence", "F-book", "F-shelf", "F-hierarchy"]
