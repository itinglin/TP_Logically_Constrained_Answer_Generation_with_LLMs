"""Count the valid assignments of a bookshelf problem (up to a cap), as a measure of how tight it is.

A tight problem has few valid assignments: a model that guesses or repairs locally runs into rule
violations more often, and is more likely to answer UNSOLVABLE by mistake. Uses the same rules as
solver.py (series placed as one unit, Rule 3 topic compatibility, Rule 7 series / non-series shelves).
"""
from itertools import combinations

try:
    from .solver import _units, compatible, is_large, is_oversized, is_rare, is_special
except ImportError:
    from solver import _units, compatible, is_large, is_oversized, is_rare, is_special


def count_solutions(problem, cap=100_000):
    """Number of valid assignments {book: shelf}, stopping at cap."""
    books, shelves, topics = problem["books"], problem["shelves"], problem.get("topics", {})
    plan = []
    for is_series, members in _units(books):
        unit_topics = sorted({books[b]["topic"] for b in members})
        if any(not compatible(t1, t2, topics) for t1, t2 in combinations(unit_topics, 2)):
            return 0
        large = any(is_large(books[b]) for b in members)
        rare = any(is_rare(books[b]) for b in members)
        allowed = [s for s in shelves if shelves[s]["capacity"] >= len(members)
                   and (is_oversized(shelves[s]) or not large) and (is_special(shelves[s]) or not rare)]
        if not allowed:
            return 0
        plan.append((is_series, len(members), unit_topics, allowed))
    plan.sort(key=lambda u: (len(u[3]), -u[1]))
    load = dict.fromkeys(shelves, 0)
    shelf_topics = {s: [] for s in shelves}
    kind = dict.fromkeys(shelves)
    count = 0

    def place(i):
        nonlocal count
        if count >= cap:
            return
        if i == len(plan):
            count += 1
            return
        is_series, size, unit_topics, allowed = plan[i]
        for s in allowed:
            if load[s] + size > shelves[s]["capacity"]:
                continue
            if kind[s] is not None and kind[s] != is_series:
                continue
            if not all(compatible(t, u, topics) for t in unit_topics for u in shelf_topics[s]):
                continue
            previous = kind[s]
            load[s] += size; shelf_topics[s] += unit_topics; kind[s] = is_series
            place(i + 1)
            load[s] -= size; del shelf_topics[s][-len(unit_topics):]; kind[s] = previous

    place(0)
    return count
