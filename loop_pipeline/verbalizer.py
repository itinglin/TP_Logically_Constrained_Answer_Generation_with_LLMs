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

A check result may carry "feedback_note" (variant C+R, answer_loop/revision.py): text put above the
feedback in the external-feedback modes, e.g. what happened to a SHACL revision request.

Two texts do not depend on the mode:
    CONFIRMATION  sent instead of the feedback after an unconfirmed UNSOLVABLE answer (all modes,
                  including self/blind: it is neutral and contains no check result)
    FORMAT_HINT   first line of the feedback when the reply did not end with a final answer
                  (no fenced block, no final UNSOLVABLE line); not in self/blind
"""

MODES = ("minimal", "raw", "detailed", "self", "blind")
DEFERRED_MODES = ("self", "blind")   # modes that never call the checker inside the loop

SELF_REVIEW = "Please review your previous answer and correct any mistakes you identify."

HEADER = "Your solution is not valid yet."
FOOTER = ("Fix all problems. Check every rule again, shelf by shelf, before you answer. End your reply with "
          "the complete corrected graph in a ```turtle block, or with a last line containing only UNSOLVABLE "
          "if no assignment can satisfy all rules.")
FORMAT_HINT = ("Your reply did not end with a final answer. The last part of your reply must be the complete "
               "graph in a block that starts with ```turtle and ends with ```, or a last line containing only "
               "UNSOLVABLE.")
CONFIRMATION = ("Are you sure? Check again for a valid answer. If there is one, end your reply with the complete "
                "graph in a ```turtle block. If there is none, end your reply with a last line containing only "
                "UNSOLVABLE.")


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


def verbalize(result, mode="detailed", max_items=20, footer=FOOTER):
    """Feedback text for one check result; footer replaces FOOTER in the external-feedback modes."""
    # Deliberately independent of result, including pass/fail and violation counts.
    if mode in DEFERRED_MODES:
        return SELF_REVIEW
    if result["conforms"]:
        return "Your solution satisfies all rules."
    hint = f"{FORMAT_HINT}\n" if result.get("format_followed") is False else ""
    if result.get("feedback_note"):
        hint += f"{result['feedback_note']}\n"

    if mode == "minimal":
        return f"{hint}{HEADER}\n{footer}"

    if mode == "raw":
        lines = [v["message"] for v in result["violations"] if v["source"] != "shacl"]
        body = "\n".join(lines + [result["raw_report"].strip()]).strip()
        return f"{hint}{HEADER}\n{body}\n{footer}"

    if mode == "detailed":
        sentences = list(dict.fromkeys(describe(v) for v in result["violations"]))  # unique, keep order
        lines = [f"{i}. {s}" for i, s in enumerate(sentences[:max_items], 1)]
        if len(sentences) > max_items:
            lines.append(f"... and {len(sentences) - max_items} more problems of the same kind.")
        return hint + "\n".join([f"{HEADER} I found {len(sentences)} problem(s):", *lines, footer])

    raise ValueError(f"Unknown mode: {mode!r} (use one of {MODES})")
