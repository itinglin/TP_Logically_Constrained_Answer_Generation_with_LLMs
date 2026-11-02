"""Feedback verbalizer: check result (from checker.py) -> feedback text for the next LLM round.

Modes (the variable we compare in the evaluation), from least to most informative:
    self      neutral self-review instruction, independent of any check result
    blind     the same neutral instruction as self, used as the "no checker" control of E4: the
              answers are checked only after the run (answer_generation.run_loop), so the checker
              neither stops the loop nor selects the answer; unlike self it allows a time budget
    minimal   only says that the answer is not valid (no rule, book or shelf is named);
              used as the "retry only" control of experiment E4
    raw       the unchanged pySHACL report; parse/compare problems are listed above it,
              because SHACL does not produce them
    detailed  one numbered line per violation, naming the book / shelf / values

External-feedback modes use the same header and footer. Self-review uses neither.
"""

MODES = ("minimal", "raw", "detailed", "self", "blind")
DEFERRED_MODES = ("self", "blind")   # modes that never call the checker inside the loop

SELF_REVIEW = "Please review your previous answer and correct any mistakes you identify."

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
    # Deliberately independent of result, including pass/fail and violation counts.
    if mode in DEFERRED_MODES:
        return SELF_REVIEW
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
