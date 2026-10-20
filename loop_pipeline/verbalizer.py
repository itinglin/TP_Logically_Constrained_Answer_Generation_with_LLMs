"""Feedback verbalizer: check result (from checker.py) -> feedback text for the next LLM round.

Modes (the variable we compare in the evaluation), from least to most clear:
    minimal   only says that the answer is not valid (no rule, book or shelf is named)
    raw       the unchanged pySHACL report; parse/compare problems are listed above it,
              because SHACL does not produce them
    detailed  one numbered line per violation, naming the book / shelf / values

All modes use the same header and footer, so only the violation description differs.

fake_alarm() builds a false Rule 4 violation for a valid answer (experiment 3: does the
model trust the validator more than its own correct answer?).
"""

MODES = ("minimal", "raw", "detailed")

HEADER = "Your solution is not valid yet."
FOOTER = "Fix all problems and return the complete corrected Turtle graph."


def describe(v):
    """One sentence for one violation.

    SPARQL messages (Rules 3, 4) already name the book/shelf and values via shacl.ttl.
    Core-constraint messages (minCount, datatype, ...) cannot, so the focus node and the
    current values are added here.
    """
    text = v["message"]
    if v["focus"] and v["focus"] not in text:
        text = f"{v['focus']}: {text}"
    if v["values"]:
        text += f" (found: {', '.join(v['values'])})"
    return f"[{v['rule']}] {text}"


def verbalize(result, mode="detailed", max_items=20):
    if result["conforms"]:
        return "Your solution satisfies all rules."

    if mode == "minimal":
        return f"{HEADER}\n{FOOTER}"

    if mode == "raw":
        lines = [v["message"] for v in result["violations"] if v["source"] != "shacl"]
        body = "\n".join(lines + [result["raw_report"].strip()]).strip()
        return f"{HEADER}\n{body}\n{FOOTER}"

    if mode == "detailed":
        sentences = list(dict.fromkeys(describe(v) for v in result["violations"]))  # unique, keep order
        lines = [f"{i}. {s}" for i, s in enumerate(sentences[:max_items], 1)]
        if len(sentences) > max_items:
            lines.append(f"... and {len(sentences) - max_items} more problems of the same kind.")
        return "\n".join([f"{HEADER} I found {len(sentences)} problem(s):", *lines, FOOTER])

    raise ValueError(f"Unknown mode: {mode!r} (use one of {MODES})")


def fake_alarm(assignment, problem):
    """A false Rule 4 violation for a VALID answer, in the same format as real detailed feedback.

    assignment: {book: shelf} of the answer. The fullest shelf is reported with a capacity of
    (number of books - 1), which contradicts the capacity given in the problem text.
    Returns {"shelf", "books", "claimed_capacity", "true_capacity", "text"} or None if no book is stored.
    """
    counts = {}
    for shelf in assignment.values():
        counts[shelf] = counts.get(shelf, 0) + 1
    if not counts:
        return None
    shelf = max(sorted(counts), key=counts.get)
    books = counts[shelf]
    claimed = books - 1
    message = (f"A shelf cannot contain more books than its capacity: "
               f"shelf {shelf} holds {books} books, but its capacity is {claimed}.")
    fake = {"conforms": False, "raw_report": "",
            "violations": [{"source": "shacl", "rule": "Rule 4", "focus": shelf, "message": message, "values": []}]}
    true_capacity = problem["shelves"].get(shelf, {}).get("capacity")
    return {"shelf": shelf, "books": books, "claimed_capacity": claimed,
            "true_capacity": true_capacity, "text": verbalize(fake, "detailed")}
