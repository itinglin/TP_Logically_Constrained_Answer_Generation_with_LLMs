"""Exact E4 prefix sensitivity helpers from db151fd; secondary analysis only.

Kept local so reproducing this study does not require baseline/E4 experiment folders.
Primary checker/scoring rules are unchanged.
"""
from pathlib import Path
import re

FENCE = "`" * 3
UNSOLVABLE_VARIANT = re.compile(r"^\W*(?:" + FENCE + r"[A-Za-z]*\s*)?\W*(UNS[A-Z]*?(?:ABLE|IBLE)|INSOLVABLE|INFEASIBLE)\b",
                                flags=re.IGNORECASE)


def unsolvable_variant(text):
    """The UNSOLVABLE-like first word of an answer (e.g. "UNSATISFIABLE"), or None."""
    match = UNSOLVABLE_VARIANT.match(text or "")
    return match.group(1).upper() if match else None


def rescore_rounds(rounds, answers_dir):
    """Cut a run at the first round whose 'invalid Turtle' answer is an UNSOLVABLE variant (see SCORINGS).

    Returns (rounds, variant word or None). The new final row is what the checker would have logged for an
    UNSOLVABLE answer: syntax valid, no violations, outcome unsolvable_correct / unsolvable_wrong.
    """
    for index, row in enumerate(rounds):
        if row.get("syntax_valid") != 0 or not row.get("answer_file"):
            continue
        answer_file = Path(answers_dir) / row["answer_file"]
        if not answer_file.is_file():
            continue
        word = unsolvable_variant(answer_file.read_text(encoding="utf-8", errors="replace"))
        if word is None:
            continue
        solvable = row["expected_solvable"]
        previous = rounds[index - 1] if index else None
        new = dict(row, conforms=False, unsolvable=True, syntax_valid=1, n_violations=0, by_rule={}, by_source={},
                   final=True, outcome="unsolvable_wrong" if solvable else "unsolvable_correct",
                   total_rounds=row["round"], unsolvable_identified=None if solvable else 1,
                   unsolved=1 if solvable else None, stopped_by_budget=False,
                   problem_seconds=row.get("elapsed_seconds") or row.get("problem_seconds"),
                   rescored_from=word)
        if previous is not None:
            new.update(fixed=previous.get("n_violations") or 0, persisting=0, new=0,
                       fixed_violations=[], new_violations=[])
        return rounds[:index] + [new], word
    return rounds, None
