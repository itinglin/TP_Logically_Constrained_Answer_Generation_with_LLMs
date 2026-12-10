"""Tests built from one random world: valid edge cases and targeted mutations.

Every test has a target rule and an expected set of violated rules, computed by the
independent checker. A test is "isolated" when the checker says it violates exactly
its target rule (or, for valid tests, nothing). Isolated tests are what the per-rule
diagnosis uses: if an isolated Rule-4 test is accepted by the SHACL, the SHACL's
Rule 4 is missing or incomplete, whatever the rest of the SHACL does.

Two kinds of change:
  world mutations   change the problem itself (facts and answer stay consistent),
                    e.g. "the shelf only has capacity 1" - tests a placement rule
  answer mutations  change only the answer triples, the given facts stay as they were,
                    e.g. "the answer drops a book" - tests fact consistency or
                    malformed answers
"""
import random
from dataclasses import dataclass, field

from checker import check
from scenario import (HIERARCHY, Book, Lit, World, bool_lit, family, int_lit,
                      root_of, to_triples)


@dataclass
class Test:
    name: str                 # mutation / edge-case name, e.g. "R4_reduce_capacity"
    target: str               # rule the test is about ("R4", "F-book", ...)
    valid: bool               # True for edge cases that must conform
    answer: list
    problem: list
    expected: dict = field(default_factory=dict)   # checker result {rule: [messages]}
    isolated: bool = False
    seed: int = 0


# ------------------------------------------------------------------ helpers

def compatible(w: World, topic, shelf_id, ignore=None):
    return all(root_of(b.topic) == root_of(topic) for b in w.books_on(shelf_id) if b.id != ignore)


def spare(w: World, shelf_id):
    return w.shelves[shelf_id].capacity - len(w.books_on(shelf_id))


def fits(w: World, b: Book, shelf_id):
    """Would book b satisfy Rules 3-7 on shelf_id (ignoring its own current place)?"""
    s = w.shelves[shelf_id]
    on = [x for x in w.books_on(shelf_id) if x.id != b.id]
    if any(root_of(x.topic) != root_of(b.topic) for x in on):
        return False
    if len(on) + 1 > s.capacity:
        return False
    if b.size == "Large" and s.size != "Oversized":
        return False
    if b.rare is True and s.collection != "Special":
        return False
    has_series = any(x.series for x in on)
    if on and (bool(b.series) != has_series):
        return False
    return True


def w_test(name, target, w, valid=False):
    a, p = to_triples(w)
    return Test(name, target, valid, a, p)


def a_test(name, target, w, edit):
    """Answer mutation: facts from w, answer edited by edit(answer_list) -> answer_list."""
    a, p = to_triples(w)
    return Test(name, target, False, edit(list(a)), p)


def drop(pred):
    return lambda a: [t for t in a if not pred(t)]


def add(*triples):
    return lambda a: a + list(triples)


def replace(old, new):
    return lambda a: [new if t == old else t for t in a]


# ------------------------------------------------------------------ valid edge cases
# Each yields candidate worlds; the first one the checker accepts as fully valid is used.

def valid_cases(w: World, rng):
    yield "valid_base", "base", [w]

    def parent_child():
        for s in w.shelves:
            on = w.books_on(s)
            if len(on) >= 2:
                x = w.copy()
                root = root_of(on[0].topic)
                kids = [t for t in family(root) if t != root]
                x.books[on[0].id].topic, x.books[on[1].id].topic = root, rng.choice(kids)
                yield x
    yield "valid_R3_parent_and_child", "R3", parent_child()

    def siblings():
        for s in w.shelves:
            on = w.books_on(s)
            if len(on) >= 2:
                x = w.copy()
                root = root_of(on[0].topic)
                k1, k2 = [t for t in family(root) if t != root][:2]
                x.books[on[0].id].topic, x.books[on[1].id].topic = k1, k2
                yield x
    yield "valid_R3_siblings", "R3", siblings()

    def full():
        for s in w.shelves:
            if w.books_on(s):
                x = w.copy()
                x.shelves[s].capacity = len(w.books_on(s))
                yield x
    yield "valid_R4_exactly_full", "R4", full()

    def empty_zero():
        x = w.copy()
        sid = f"S{len(x.shelves) + 1}"
        from scenario import Shelf
        x.shelves[sid] = Shelf(sid, capacity=0)
        yield x
    yield "valid_R4_empty_shelf_capacity_0", "R4", empty_zero()

    def implicit_normal():
        for b in w.books.values():
            if w.shelves[b.shelf].size != "Oversized":
                x = w.copy()
                x.books[b.id].size = None
                yield x
    yield "valid_R5_no_size_on_normal_shelf", "R5", implicit_normal()

    def normal_on_oversized():
        for b in w.books.values():
            if w.shelves[b.shelf].size == "Oversized":
                x = w.copy()
                x.books[b.id].size = "Normal"
                yield x
    yield "valid_R5_normal_book_on_oversized_shelf", "R5", normal_on_oversized()

    def large_on_oversized():
        for b in w.books.values():
            if w.shelves[b.shelf].size == "Oversized":
                x = w.copy()
                x.books[b.id].size = "Large"
                yield x
    yield "valid_R5_large_book_on_oversized_shelf", "R5", large_on_oversized()

    def rare_false():
        for b in w.books.values():
            if w.shelves[b.shelf].collection != "Special":
                x = w.copy()
                x.books[b.id].rare = False
                yield x
    yield "valid_R6_rare_false_on_general_shelf", "R6", rare_false()

    def nonrare_on_special():
        for b in w.books.values():
            if w.shelves[b.shelf].collection == "Special":
                x = w.copy()
                x.books[b.id].rare = rng.choice([None, False])
                yield x
    yield "valid_R6_non_rare_on_special_shelf", "R6", nonrare_on_special()

    def two_series_one_shelf():
        for s in w.shelves:
            on = w.books_on(s)
            if len(on) >= 2 and all(b.series for b in on):
                x = w.copy()
                x.books[on[0].id].series, x.books[on[1].id].series = "SeriesX", "SeriesY"
                for b in on[2:]:
                    x.books[b.id].series = "SeriesY"
                yield x
    yield "valid_R7_two_series_share_a_shelf", "R7", two_series_one_shelf()


# ------------------------------------------------------------------ mutations
# Each yields candidate tests; the first isolated one is kept (else the first that
# at least violates the target).

def mutations(w: World, rng):
    books = list(w.books.values())
    shelves = list(w.shelves)

    # --- R1 topic
    yield "R1_missing_topic", "R1", (a_test("", "", w, drop(lambda t, b=b: t[0] == b.id and t[1] == "bookTopic")) for b in books)
    yield "R1_two_topics", "R1", (a_test("", "", w, add((b.id, "bookTopic", t)))
                                  for b in books for t in family(root_of(b.topic)) if t != b.topic)
    yield "R1_topic_is_a_literal", "R1", (a_test("", "", w, replace((b.id, "bookTopic", b.topic), (b.id, "bookTopic", Lit(b.topic, "xsd:string"))))
                                          for b in books)

    # --- R2 shelf
    yield "R2_missing_shelf", "R2", (a_test("", "", w, drop(lambda t, b=b: t[0] == b.id and t[1] == "storedOn")) for b in books)

    def second_shelf():
        for b in books:
            for s in shelves:
                if s != b.shelf and fits(w, b, s):
                    yield a_test("", "", w, add((b.id, "storedOn", s)))
    yield "R2_two_shelves", "R2", second_shelf()
    yield "R2_shelf_is_a_literal", "R2", (a_test("", "", w, replace((b.id, "storedOn", b.shelf), (b.id, "storedOn", Lit(b.shelf, "xsd:string"))))
                                          for b in books)

    # --- R3 topic compatibility
    def incompatible_move():
        for b in books:
            for s in shelves:
                on = w.books_on(s)
                if s != b.shelf and on and not compatible(w, b.topic, s):
                    x = w.copy()
                    x.books[b.id].shelf = s
                    x.shelves[s].capacity += 1
                    x.shelves[s].size = x.shelves[s].size if b.size != "Large" else "Oversized"
                    x.shelves[s].collection = x.shelves[s].collection if b.rare is not True else "Special"
                    yield w_test("", "", x)
    yield "R3_incompatible_topics_on_shelf", "R3", incompatible_move()

    def cousin_topics():  # child topics of different roots: no common ancestor two levels up
        for s in shelves:
            on = w.books_on(s)
            if len(on) >= 2:
                x = w.copy()
                r1 = root_of(on[0].topic)
                r2 = rng.choice([r for r in ("Biology", "Chemistry", "Physics") if r != r1])
                x.books[on[0].id].topic = [t for t in family(r1) if t != r1][0]
                x.books[on[1].id].topic = [t for t in family(r2) if t != r2][0]
                yield w_test("", "", x)
    yield "R3_child_topics_of_different_parents", "R3", cousin_topics()

    # --- R4 capacity
    yield "R4_over_capacity", "R4", (w_test("", "", _set(w, "shelves", s, capacity=len(w.books_on(s)) - 1)) for s in shelves if w.books_on(s))
    yield "R4_negative_capacity", "R4", (w_test("", "", _set(w, "shelves", s, capacity=-1)) for s in sorted(shelves, key=lambda s: len(w.books_on(s))))
    yield "R4_missing_capacity", "R4", (a_test("", "", w, drop(lambda t, s=s: t[0] == s and t[1] == "capacity")) for s in shelves)
    yield "R4_capacity_as_string", "R4", (a_test("", "", w, replace((s, "capacity", int_lit(w.shelves[s].capacity)), (s, "capacity", Lit(str(w.shelves[s].capacity), "xsd:string"))))
                                          for s in shelves)
    yield "R4_two_capacities", "R4", (a_test("", "", w, add((s, "capacity", int_lit(w.shelves[s].capacity + 5)))) for s in shelves)

    # --- R5 sizes
    def placed(book_attr, book_val, shelf_attr, shelf_val):
        """Every book in turn gets book_val, and its shelf gets shelf_val (None = no value at all)."""
        for b in books:
            x = w.copy()
            setattr(x.books[b.id], book_attr, book_val)
            setattr(x.shelves[b.shelf], shelf_attr, shelf_val)
            yield w_test("", "", x)

    # the default case (no value) and an explicit other value are separate tests, so a SHACL that
    # forgets "a shelf without a size is not Oversized" is caught in every round, not by chance
    yield "R5_large_book_on_shelf_without_size", "R5", placed("size", "Large", "size", None)
    yield "R5_large_book_on_normal_size_shelf", "R5", placed("size", "Large", "size", "Normal")
    yield "R5_invalid_book_size", "R5", (w_test("", "", _set(w, "books", b.id, size="Oversized")) for b in books)
    yield "R5_invalid_shelf_size", "R5", (w_test("", "", _set(w, "shelves", s, size="Large")) for s in shelves
                                          if not any(b.size == "Large" for b in w.books_on(s)))
    yield "R5_two_book_sizes", "R5", (a_test("", "", w, add((b.id, "bookSize", "Normal"), (b.id, "bookSize", "Large"))) for b in books
                                      if w.shelves[b.shelf].size == "Oversized" and b.size is None)

    # --- R6 rarity
    yield "R6_rare_book_on_shelf_without_collection", "R6", placed("rare", True, "collection", None)
    yield "R6_rare_book_on_general_collection_shelf", "R6", placed("rare", True, "collection", "General")
    yield "R6_rare_not_boolean", "R6", (a_test("", "", w, add((b.id, "isRare", Lit("yes", "xsd:string")))) for b in books if b.rare is None)
    yield "R6_invalid_collection", "R6", (w_test("", "", _set(w, "shelves", s, collection="Normal")) for s in shelves
                                          if not any(b.rare is True for b in w.books_on(s)))

    # --- R7 series
    def split_series():
        for b in books:
            if b.series:
                for s in shelves:
                    if s != b.shelf and w.books_on(s) and all(x.series for x in w.books_on(s)) and compatible(w, b.topic, s):
                        x = w.copy()
                        x.books[b.id].shelf = s
                        x.shelves[s].capacity += 1
                        if b.size == "Large":
                            x.shelves[s].size = "Oversized"
                        if b.rare is True:
                            x.shelves[s].collection = "Special"
                        yield w_test("", "", x)
                # or move it to an empty shelf of its own
                for s in shelves:
                    if s != b.shelf and not w.books_on(s) and len([y for y in books if y.series == b.series]) > 1:
                        x = w.copy()
                        x.books[b.id].shelf = s
                        x.shelves[s].capacity = max(1, x.shelves[s].capacity)
                        if b.size == "Large":
                            x.shelves[s].size = "Oversized"
                        if b.rare is True:
                            x.shelves[s].collection = "Special"
                        yield w_test("", "", x)
    yield "R7_series_split_over_shelves", "R7", split_series()
    yield "R7_non_series_book_on_series_shelf", "R7", (w_test("", "", _set(w, "books", b.id, series=None)) for b in books
                                                       if b.series and len(w.books_on(b.shelf)) >= 2)
    yield "R7_series_is_a_literal", "R7", (a_test("", "", w, replace((b.id, "series", b.series), (b.id, "series", Lit(b.series, "xsd:string"))))
                                           for b in books if b.series)

    # --- R9 hierarchy typing
    def literal_parent_in_problem():  # the problem itself states the bad link, so facts stay consistent
        for c, p in HIERARCHY.items():
            if p:
                x = w.copy()
                x.hierarchy[c] = Lit(p, "xsd:string")
                yield w_test("", "", x)
    yield "R9_parent_is_a_literal", "R9", literal_parent_in_problem()
    yield "R9_parent_is_a_literal_in_answer_only", "R9", (a_test("", "", w, replace((t, "ParentTopic", p), (t, "ParentTopic", Lit(p, "xsd:string"))))
                                           for t, p in HIERARCHY.items() if p)

    # --- given facts
    yield "F_missing_book", "F-presence", (a_test("", "", w, drop(lambda t, b=b: t[0] == b.id)) for b in books)

    def invented_book():
        for s in shelves:
            on = w.books_on(s)
            if spare(w, s) > 0 and not any(b.series for b in on):
                topic = on[0].topic if on else "Optics"
                yield a_test("", "", w, add(("B99", "a", "Book"), ("B99", "bookTopic", topic), ("B99", "storedOn", s)))
    yield "F_invented_book", "F-presence", invented_book()
    yield "F_missing_shelf", "F-presence", (a_test("", "", w, drop(lambda t, s=s: t[0] == s)) for s in shelves if not w.books_on(s))
    def changed_topic():
        for b in books:  # a sibling topic keeps Rule 3 satisfied (Hard) ...
            for t in family(root_of(b.topic)):
                if t != b.topic and t in w.hierarchy:
                    yield a_test("", "", w, replace((b.id, "bookTopic", b.topic), (b.id, "bookTopic", t)))
        for b in books:  # ... without a hierarchy only a book alone on its shelf can change topic
            if len(w.books_on(b.shelf)) == 1:
                for t in w.hierarchy:
                    if t != b.topic:
                        yield a_test("", "", w, replace((b.id, "bookTopic", b.topic), (b.id, "bookTopic", t)))
    yield "F_changed_topic", "F-book", changed_topic()
    yield "F_omitted_large_size", "F-book", (a_test("", "", w, drop(lambda t, b=b: t[0] == b.id and t[1] == "bookSize")) for b in books if b.size == "Large")
    yield "F_omitted_rare_true", "F-book", (a_test("", "", w, drop(lambda t, b=b: t[0] == b.id and t[1] == "isRare")) for b in books if b.rare is True)
    yield "F_invented_rare_true", "F-book", (a_test("", "", w, add((b.id, "isRare", bool_lit(True)))) for b in books
                                             if b.rare is None and w.shelves[b.shelf].collection == "Special")
    yield "F_omitted_series", "F-book", (a_test("", "", w, drop(lambda t, b=b: t[0] == b.id and t[1] == "series")) for b in books
                                         if b.series and len(w.books_on(b.shelf)) == 1)
    yield "F_changed_capacity", "F-shelf", (a_test("", "", w, replace((s, "capacity", int_lit(w.shelves[s].capacity)), (s, "capacity", int_lit(w.shelves[s].capacity + 3))))
                                            for s in shelves)
    yield "F_invented_special_collection", "F-shelf", (a_test("", "", w, add((s, "collection", "Special"))) for s in shelves if w.shelves[s].collection is None)
    yield "F_omitted_oversized", "F-shelf", (a_test("", "", w, drop(lambda t, s=s: t[0] == s and t[1] == "shelfSize")) for s in shelves
                                             if w.shelves[s].size == "Oversized" and not any(b.size == "Large" for b in w.books_on(s)))
    yield "F_missing_parent_link", "F-hierarchy", (a_test("", "", w, drop(lambda t, c=c: t == (c, "ParentTopic", HIERARCHY[c])))
                                                   for c in HIERARCHY if HIERARCHY[c])
    yield "F_invented_parent_link", "F-hierarchy", (a_test("", "", w, add((r, "ParentTopic", o))) for r in ("Biology", "Chemistry", "Physics")
                                                    for o in ("Biology", "Chemistry", "Physics") if r != o)


def _set(w, kind, key, **changes):
    x = w.copy()
    obj = getattr(x, kind)[key]
    for k, val in changes.items():
        setattr(obj, k, val)
    return x


# ------------------------------------------------------------------ battery

# Lowest difficulty whose rules file has what a test needs (default: Easy).
MEDIUM_TESTS = {
    "valid_R5_no_size_on_normal_shelf", "valid_R5_normal_book_on_oversized_shelf", "valid_R5_large_book_on_oversized_shelf",
    "valid_R6_rare_false_on_general_shelf", "valid_R6_non_rare_on_special_shelf", "valid_R7_two_series_share_a_shelf",
    "F_omitted_large_size", "F_omitted_rare_true", "F_invented_rare_true", "F_omitted_series",
    "F_invented_special_collection", "F_omitted_oversized",
}
HARD_TESTS = {
    "valid_R3_parent_and_child", "valid_R3_siblings", "R3_child_topics_of_different_parents",
    "F_missing_parent_link", "F_invented_parent_link",
}
RULES_BY_DIFFICULTY = {
    "Easy": ["R1", "R2", "R3", "R4"],
    "Medium": ["R1", "R2", "R3", "R4", "R5", "R6", "R7"],
    "Hard": ["R1", "R2", "R3", "R4", "R5", "R6", "R7", "R9"],
}
# Rule 9 (the topic hierarchy) has no shapes of its own: Rule 3's shapes use it. Its row in the logs
# groups the Rule 3 tests whose outcome depends on the hierarchy; the typing tests of :ParentTopic
# (a parent given as a string) are left out.
HIERARCHY_TESTS = {"valid_R3_parent_and_child", "valid_R3_siblings", "R3_child_topics_of_different_parents"}
SKIPPED_TESTS = {"R9_parent_is_a_literal", "R9_parent_is_a_literal_in_answer_only"}
FACT_RULES_BY_DIFFICULTY = {
    "Easy": ["F-presence", "F-book", "F-shelf"],
    "Medium": ["F-presence", "F-book", "F-shelf"],
    "Hard": ["F-presence", "F-book", "F-shelf", "F-hierarchy"],
}


def active_rules(difficulty, fact_rules=True):
    return RULES_BY_DIFFICULTY[difficulty] + (FACT_RULES_BY_DIFFICULTY[difficulty] if fact_rules else [])


def test_allowed(name, target, difficulty, fact_rules):
    from scenario import LEVEL
    if target != "base" and target not in active_rules(difficulty, fact_rules):
        return False
    if name in SKIPPED_TESTS:
        return False
    if name in HARD_TESTS:
        return LEVEL[difficulty] >= 2
    if name in MEDIUM_TESTS:
        return LEVEL[difficulty] >= 1
    return True


def build_battery(seed, rdfs_inference=True, max_candidates=60, difficulty="Hard", fact_rules=True):
    """One random world of the difficulty and its tests (valid edge cases + isolated mutations).

    fact_rules=False leaves out the given-fact tests (F-*), for SHACL files without fact shapes.
    """
    rng = random.Random(seed)
    from scenario import generate_world
    w = generate_world(rng, difficulty)
    tests, skipped = [], []
    allowed = lambda name, target: test_allowed(name, target, difficulty, fact_rules)
    active = set(active_rules(difficulty, fact_rules))
    # only the rules being tested count: with fact_rules=False a test that also breaks a
    # given fact still tests exactly one rule
    expect = lambda t: {k: v for k, v in check(t.answer, t.problem, rdfs_inference).items() if k in active}

    for name, target, worlds in valid_cases(w, rng):
        if not allowed(name, target):
            continue
        chosen = None
        for i, x in enumerate(worlds):
            if i >= max_candidates:
                break
            t = w_test(name, target, x, valid=True)
            t.expected = expect(t)
            if not t.expected:
                t.isolated, chosen = True, t
                break
        (tests.append(chosen) if chosen else skipped.append(name))

    seen = set()
    for name, target, candidates in mutations(w, rng):
        if name in seen or not allowed(name, target):
            continue
        isolated = fallback = None
        for i, t in enumerate(candidates):
            if i >= max_candidates:
                break
            t.name, t.target = name, target
            t.expected = expect(t)
            if set(t.expected) == {target}:
                isolated = t
                break
            if target in t.expected and fallback is None:
                fallback = t
        chosen = isolated or fallback
        if chosen:
            chosen.isolated = isolated is not None
            tests.append(chosen)
            seen.add(name)
    names_with_tests = {t.name for t in tests}
    all_names = {n for n, tg, _ in mutations(w, random.Random(0)) if allowed(n, tg)}
    skipped += sorted(all_names - names_with_tests)
    for t in tests:
        t.seed = seed
    for t in tests:   # reported under Rule 9 (after isolation was decided against Rule 3)
        if t.name in HIERARCHY_TESTS and "R9" in active:
            t.target = "R9"
    return w, tests, sorted(set(skipped))
