"""A neutral digest of the problem: the totals a solver has to keep in view (--prompt-digest).

Computed from the problem facts only. It lists counts and groups, never a placement and never a verdict on
whether the problem has a solution. It is added after the problem text of the first prompt.
"""

from collections import defaultdict

from Problem_instance_generator.solver import is_large, is_oversized, is_rare, is_special


def roots(topic, topics):
    """The top-level topics (no parent) that `topic` reaches through :ParentTopic."""
    found, todo, top = set(), [topic], set()
    while todo:
        t = todo.pop()
        if t in found:
            continue
        found.add(t)
        parents = (topics or {}).get(t, [])
        todo += parents
        if not parents:
            top.add(t)
    return sorted(top)


def digest_text(problem):
    books, shelves, topics = problem["books"], problem["shelves"], problem.get("topics", {})

    def ids(items):
        return ", ".join(items) if items else "none"

    large = [b for b, v in books.items() if is_large(v)]
    rare = [b for b, v in books.items() if is_rare(v)]
    both = [b for b in large if b in rare]
    oversized = [s for s, v in shelves.items() if is_oversized(v)]
    special = [s for s, v in shelves.items() if is_special(v)]
    both_shelves = [s for s in oversized if s in special]

    def capacity(shelf_ids):
        return sum(shelves[s]["capacity"] for s in shelf_ids)

    def with_capacity(shelf_ids):
        return ids([f"{s} cap {shelves[s]['capacity']}" for s in shelf_ids])

    lines = ["Totals of this problem (counted from the lists above; they are not a solution):",
             f"- {len(books)} books; all {len(shelves)} shelves hold {capacity(shelves)} books in total "
             f"({capacity(shelves) - len(books)} places to spare).",
             f"- Large books ({len(large)}): {ids(large)}. Oversized shelves hold {capacity(oversized)} "
             f"({with_capacity(oversized)}).",
             f"- Rare books ({len(rare)}): {ids(rare)}. Special shelves hold {capacity(special)} "
             f"({with_capacity(special)}).",
             f"- Books that are Large and Rare ({len(both)}): {ids(both)}. Shelves that are Oversized and "
             f"Special hold {capacity(both_shelves)} ({ids(both_shelves)})."]
    groups = defaultdict(list)
    for b, v in books.items():
        groups[tuple(roots(v["topic"], topics))].append(b)
    lines.append("- Books by top-level topic (a shelf holds books of one top-level topic only): "
                 + "; ".join(f"{'/'.join(k)}: {len(v)}" for k, v in sorted(groups.items())) + ".")
    series = defaultdict(list)
    for b, v in books.items():
        if v.get("series"):
            series[v["series"]].append(b)
    if series:
        lines.append("- Series (each series goes on one shelf, with no other books): "
                     + "; ".join(f"{name}: {len(m)} books ({ids(m)})" for name, m in sorted(series.items())) + ".")
    return "\n".join(lines)
