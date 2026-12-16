"""Exact solver for the bookshelf problem (Rules 1-7 and 9 of loop_pipeline/pipeline_input/rules_*.txt).

Used to label generated instances as solvable / unsolvable (ground truth for Rule 8)
and to produce one valid assignment for solvable instances.

Problem format (the same dicts as loop_pipeline.answer_generation.parse_problem):
    books   : {book_id: {"topic": str, "size": "Normal"|"Large", "rare": bool, "series": str}}
    shelves : {shelf_id: {"capacity": int, "size": "Normal"|"Oversized", "collection": "General"|"Special"}}
    topics  : {topic: [parent topics]}   (optional; missing topic = top-level topic)
Attributes that are not given are left out (defaults: size Normal, not rare, no series,
shelf not Oversized, shelf not Special), exactly as stated in the rules.

    from solver import solve, check_assignment
    assignment = solve(problem)          # {book_id: shelf_id} or None if unsolvable
    errors = check_assignment(problem, assignment)   # [] if the assignment satisfies all rules
"""

from itertools import combinations


# ---------------------------------------------------------------- attribute helpers (rule defaults)

def is_large(book):
    return book.get("size") == "Large"


def is_rare(book):
    return book.get("rare") is True


def is_oversized(shelf):
    return shelf.get("size") == "Oversized"


def is_special(shelf):
    return shelf.get("collection") == "Special"


def ancestors_or_self(topic, topics):
    """The topic and all of its ancestors (:ParentTopic is transitive)."""
    found, todo = set(), [topic]
    while todo:
        t = todo.pop()
        if t not in found:
            found.add(t)
            todo += (topics or {}).get(t, [])
    return found


def compatible(topic1, topic2, topics):
    """Rule 3: same top-level topic = the two topics reach a common topic via :ParentTopic*."""
    return bool(ancestors_or_self(topic1, topics) & ancestors_or_self(topic2, topics))


# ---------------------------------------------------------------- independent rule check

def check_assignment(problem, assignment):
    """Check an assignment {book: shelf} against the rules. Returns a list of (rule, message).

    Written independently of solve(), so the two can be cross-checked in the tests.
    """
    books, shelves, topics = problem["books"], problem["shelves"], problem.get("topics", {})
    errors = []

    for book in books:
        if book not in assignment:
            errors.append(("Rule 2", f"{book} is not stored on a shelf"))
        elif assignment[book] not in shelves:
            errors.append(("Rule 2", f"{book} is stored on unknown shelf {assignment[book]}"))
    on_shelf = {s: [b for b in books if assignment.get(b) == s] for s in shelves}

    for shelf, content in on_shelf.items():
        if len(content) > shelves[shelf]["capacity"]:
            errors.append(("Rule 4", f"{shelf} holds {len(content)} books, capacity {shelves[shelf]['capacity']}"))
        for b1, b2 in combinations(content, 2):
            if not compatible(books[b1]["topic"], books[b2]["topic"], topics):
                errors.append(("Rule 3", f"{shelf}: {b1} ({books[b1]['topic']}) and {b2} ({books[b2]['topic']})"))
        if any(books[b].get("series") for b in content):
            for b in content:
                if not books[b].get("series"):
                    errors.append(("Rule 7", f"{shelf} holds a series book and the non-series book {b}"))
        for b in content:
            if is_large(books[b]) and not is_oversized(shelves[shelf]):
                errors.append(("Rule 5", f"large book {b} on {shelf}, which is not oversized"))
            if is_rare(books[b]) and not is_special(shelves[shelf]):
                errors.append(("Rule 6", f"rare book {b} on {shelf}, which is not special"))

    series_shelves = {}
    for b, book in books.items():
        if book.get("series") and b in assignment:
            series_shelves.setdefault(book["series"], set()).add(assignment[b])
    for series, used in series_shelves.items():
        if len(used) > 1:
            errors.append(("Rule 7", f"series {series} is spread over {', '.join(sorted(used))}"))
    return errors


# ---------------------------------------------------------------- necessary conditions (cheap pre-check)

def passes_precheck(problem):
    """False if the problem is certainly unsolvable (necessary conditions only, no search).

    Checks total capacity, capacity for large / rare books, and that every series fits on some shelf.
    An instance that fails this is "trivially" unsolvable.
    """
    books, shelves = problem["books"].values(), problem["shelves"].values()

    def capacity(shelf_ok):
        return sum(s["capacity"] for s in shelves if shelf_ok(s))

    if len(books) > capacity(lambda s: True):
        return False
    if sum(map(is_large, books)) > capacity(is_oversized):
        return False
    if sum(map(is_rare, books)) > capacity(is_special):
        return False
    if sum(is_large(b) and is_rare(b) for b in books) > capacity(lambda s: is_oversized(s) and is_special(s)):
        return False
    for series in {b["series"] for b in books if b.get("series")}:
        members = [b for b in books if b.get("series") == series]
        if not any(s["capacity"] >= len(members)
                   and (is_oversized(s) or not any(map(is_large, members)))
                   and (is_special(s) or not any(map(is_rare, members)))
                   for s in shelves):
            return False
    return True


# ---------------------------------------------------------------- exact search

def _units(books):
    """Books that must move together: one unit per series, one unit per book without a series."""
    units = {}
    for b, book in books.items():
        key = ("series", book["series"]) if book.get("series") else ("book", b)
        units.setdefault(key, []).append(b)
    return [(key[0] == "series", members) for key, members in units.items()]


class SearchLimit(Exception):
    """solve() gave up after max_steps placements (only when max_steps is given)."""


def solve(problem, max_steps=None):
    """Return one valid assignment {book: shelf}, or None if the problem is unsolvable.

    max_steps: give up with SearchLimit after this many tried placements (default: no limit). Used by the
    generator to skip instances the exact solver cannot label quickly, because Loop 2 and the scoring
    re-solve every problem.

    Backtracking over units (a series is placed as a whole), most constrained unit first.
    Empty shelves with identical attributes are interchangeable, so only the first one is tried.
    """
    books, shelves, topics = problem["books"], problem["shelves"], problem.get("topics", {})
    shelf_ids = list(shelves)

    plan = []
    for is_series, members in _units(books):
        unit_topics = sorted({books[b]["topic"] for b in members})
        if any(not compatible(t1, t2, topics) for t1, t2 in combinations(unit_topics, 2)):
            return None  # a series whose books can never share a shelf (Rule 3 + Rule 7)
        large = any(is_large(books[b]) for b in members)
        rare = any(is_rare(books[b]) for b in members)
        allowed = [s for s in shelf_ids
                   if shelves[s]["capacity"] >= len(members)
                   and (is_oversized(shelves[s]) or not large)
                   and (is_special(shelves[s]) or not rare)]
        if not allowed:
            return None
        plan.append((is_series, members, unit_topics, allowed))
    plan.sort(key=lambda u: (len(u[3]), -len(u[1])))

    load = dict.fromkeys(shelf_ids, 0)
    shelf_topics = {s: [] for s in shelf_ids}   # topics of the books on the shelf
    kind = dict.fromkeys(shelf_ids)             # None (empty), True (series books), False (other books)
    assignment = {}

    def signature(s):
        shelf = shelves[s]
        return shelf["capacity"], is_oversized(shelf), is_special(shelf)

    steps = [0]

    def place(i):
        if i == len(plan):
            return True
        steps[0] += 1
        if max_steps is not None and steps[0] > max_steps:
            raise SearchLimit
        is_series, members, unit_topics, allowed = plan[i]
        tried_empty = set()
        for s in allowed:
            if load[s] + len(members) > shelves[s]["capacity"]:
                continue
            if kind[s] is not None and kind[s] != is_series:
                continue  # Rule 7: series books and other books never share a shelf
            if not all(compatible(t, u, topics) for t in unit_topics for u in shelf_topics[s]):
                continue  # Rule 3
            if load[s] == 0:
                if signature(s) in tried_empty:
                    continue
                tried_empty.add(signature(s))
            previous_kind = kind[s]
            load[s] += len(members)
            shelf_topics[s] += unit_topics
            kind[s] = is_series
            for b in members:
                assignment[b] = s
            if place(i + 1):
                return True
            load[s] -= len(members)
            del shelf_topics[s][-len(unit_topics):]
            kind[s] = previous_kind
            for b in members:
                del assignment[b]
        return False

    return dict(assignment) if place(0) else None
