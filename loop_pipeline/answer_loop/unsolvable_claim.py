"""Check the reason of an UNSOLVABLE answer against the facts of the problem (Rule 8).

A model that answers UNSOLVABLE has to give a reason with the numbers of the problem: the rule and the
count that cannot be met (loop_pipeline/answer_loop/runner.py, UNSOLVABLE_V3). This module reads the rule
numbers the reason names and recomputes the matching necessary conditions from the problem:

    Rules 2, 4   the books are more than the capacity of all shelves
    Rule 5       the Large books are more than the capacity of the Oversized shelves
    Rule 6       the Rare books are more than the capacity of the Special shelves
    Rules 5 + 6  the books that are Large and Rare are more than the capacity of the shelves that are both
    Rule 7       a series fits on no shelf (capacity, Oversized for a Large member, Special for a Rare member)
    Rules 3, 7   a series has two books whose topics are not compatible: they can never share a shelf

Result of check_claim(reply, problem), field "status":

    supported    one named condition is violated: the problem is certainly unsolvable (the reason is true)
    unsupported  every named condition holds: the reason is not shown by its counts; "message" lists the
                 numbers of the problem, without saying whether the problem has a solution
    unchecked    no rule number, or a rule that counts cannot check (1, 9), or a combination of steps

Sound in one direction only: "supported" proves the problem unsolvable; "unsupported" does NOT prove it
solvable, because the problem can still be unsolvable for a reason that needs several steps (Rule 3 with
capacity, for example). That is why the answer loop only uses it to end the run early on a true reason
and to give factual feedback on the others (claim_check = "fallback"); the old confirmation still applies.

Fact check (claim_check = "facts", on top of "fallback"): the reason is also read for statements about single books and
shelves ("B15 is Large and Rare", "S5 has capacity 3"). A statement that differs from the problem is listed in
the feedback, whatever the status. It never makes a claim "supported": a wrong fact does not show that the
problem is solvable.

Pure Python, no rdflib. problem = {"books": {...}, "shelves": {...}} as in Problem_instance_generator/solver.py.
"""

import re

from Problem_instance_generator.solver import compatible, is_large, is_oversized, is_rare, is_special

COUNTING_RULES = {2, 3, 4, 5, 6, 7}   # rules whose necessary condition can be recomputed from the problem
NEUTRAL_RULES = {8}                # "Rule 8" names the UNSOLVABLE answer itself, not a reason
REASON_CHARS = 900                 # the reason is the end of the reply; earlier text lists the rules

_RULE_LIST = re.compile(r"\brules?\s*(\d+(?:\s*(?:,|and|&|/|\+|or)\s*\d+)*)", re.IGNORECASE)
_BOOKS = r"((?:B\d+(?:\s*(?:,|and|&)\s*)?)+)"
_BOOK_STATEMENT = re.compile(_BOOKS + r"\s*(?:\([^)]*\)\s*)?(?:is|are)\s+(?:both\s+)?([^.;\n]{0,50})", re.IGNORECASE)
_CAPACITY = re.compile(r"\b(S\d+)\b\s*(?:\([^)]*?)?(?:has\s+)?(?:a\s+)?cap(?:acity)?\s*(?:of|:|=|is)?\s*(\d+)", re.IGNORECASE)
_CAPACITY_SHORT = re.compile(r"\b(S\d+)\s*\(\s*(?:cap\.?\s*)?(\d+)\s*[,)]", re.IGNORECASE)
_NOT_A_FACT = re.compile(r"\b(if|suppose|assume|assuming|unless|whether)\b", re.IGNORECASE)
_REMAINING = re.compile(r"\b(remaining|left|free|available|spare|used|full|already|after)\b", re.IGNORECASE)
_NEGATION = re.compile(r"\b(not|non|neither)\b|n't", re.IGNORECASE)
MAX_FACT_ERRORS = 5
_REVISION = re.compile(r"^#+\s*SHACL REVISION REQUEST", re.IGNORECASE | re.MULTILINE)


def reason_text(reply):
    """The last REASON_CHARS characters of the reply before the final UNSOLVABLE line.

    A C+R reply may carry a "SHACL REVISION REQUEST" section before that line; it talks about the
    SHACL, not about the problem, so everything from its heading on is dropped."""
    text = reply.strip()
    cut = _REVISION.search(text)
    if cut:
        text = text[:cut.start()]
    lines = text.rstrip().split("\n")
    while lines and re.sub(r"[*_`.\s]", "", lines[-1]).upper() in ("", "UNSOLVABLE"):
        lines.pop()
    return "\n".join(lines)[-REASON_CHARS:]


def cited_rules(text):
    """Rule numbers named in the text: "Rule 5", "Rules 4, 5 and 6", "rule 5/6"."""
    found = set()
    for match in _RULE_LIST.finditer(text):
        found.update(int(n) for n in re.findall(r"\d+", match.group(1)))
    return found


def counts(problem):
    """The numbers behind the necessary conditions."""
    books, shelves = list(problem["books"].values()), list(problem["shelves"].values())

    def capacity(shelf_ok):
        return sum(s["capacity"] for s in shelves if shelf_ok(s))

    return {
        "books": len(books), "capacity": capacity(lambda s: True),
        "large": sum(map(is_large, books)), "oversized": capacity(is_oversized),
        "rare": sum(map(is_rare, books)), "special": capacity(is_special),
        "both": sum(is_large(b) and is_rare(b) for b in books),
        "both_capacity": capacity(lambda s: is_oversized(s) and is_special(s)),
    }


def series_fit(problem):
    """{series: (number of books, shelves that can hold the whole series)}."""
    books, shelves = problem["books"], problem["shelves"]
    fit = {}
    for series in sorted({b["series"] for b in books.values() if b.get("series")}):
        members = [b for b in books.values() if b.get("series") == series]
        fits = [sid for sid, s in shelves.items()
                if s["capacity"] >= len(members)
                and (is_oversized(s) or not any(map(is_large, members)))
                and (is_special(s) or not any(map(is_rare, members)))]
        fit[series] = (len(members), fits)
    return fit


def series_topic_clash(problem):
    """[(series, book1, book2)]: pairs of books of one series whose topics are not compatible (Rule 3)."""
    books, topics = problem["books"], problem.get("topics", {})
    clashes = []
    for series in sorted({b["series"] for b in books.values() if b.get("series")}):
        members = [(bid, b["topic"]) for bid, b in books.items() if b.get("series") == series]
        clashes += [(series, x, y) for i, (x, tx) in enumerate(members) for y, ty in members[i + 1:]
                    if not compatible(tx, ty, topics)]
    return clashes


def rule_findings(problem, rules):
    """[(violated, sentence)] for every named rule that has a counting condition."""
    c, findings = counts(problem), []
    if rules & {2, 4}:
        findings.append((c["books"] > c["capacity"],
                         f"Rules 2 and 4: there are {c['books']} books; the shelves hold {c['capacity']} books in total."))
    if 5 in rules:
        findings.append((c["large"] > c["oversized"],
                         f"Rule 5: {c['large']} books are Large; the Oversized shelves hold {c['oversized']} books in total."))
    if 6 in rules:
        findings.append((c["rare"] > c["special"],
                         f"Rule 6: {c['rare']} books are Rare; the Special shelves hold {c['special']} books in total."))
    if {5, 6} <= rules:
        findings.append((c["both"] > c["both_capacity"],
                         f"Rules 5 and 6: {c['both']} books are Large and Rare; the shelves that are Oversized and "
                         f"Special hold {c['both_capacity']} books in total."))
    if rules & {3, 7} and problem.get("topics"):
        clashes = series_topic_clash(problem)
        shown = "; ".join(f"{a} and {b} of series {sr}" for sr, a, b in clashes[:3])
        findings.append((bool(clashes), "Rules 3 and 7: " + (
            f"books of one series with topics that are not compatible: {shown}." if clashes else
            "every series has books with compatible topics only.")))
    if 7 in rules:
        fit = series_fit(problem)
        if fit:
            parts = [f"{name}: {n} books, fits on {len(shelves)} shelf(s)" for name, (n, shelves) in fit.items()]
            findings.append((any(not shelves for _, shelves in fit.values()),
                             "Rule 7: " + "; ".join(parts) + "."))
        else:
            findings.append((False, "Rule 7: the problem has no series."))
    return findings


def fact_errors(text, problem):
    """Statements of the text about single books and shelves that differ from the problem (at most 5).

    Looks at "B7 is Large", "B7 and B9 are Rare" and "S5 has capacity 3"; sentences that start from an
    assumption, deny the value, or talk about remaining capacity are left out."""
    books, shelves, errors = problem["books"], problem["shelves"], []
    for sentence in re.split(r"(?<=[.!?])\s+|\n+", text):
        if _NOT_A_FACT.search(sentence):
            continue
        for match in _BOOK_STATEMENT.finditer(sentence):
            said = match.group(2)
            if _NEGATION.search(said):
                continue
            for book_id in re.findall(r"B\d+", match.group(1)):
                book = books.get(book_id)
                if book is None:
                    continue
                if re.search(r"\bLarge\b", said, re.IGNORECASE) and not is_large(book):
                    errors.append(f"{book_id} is not Large (the problem gives it size Normal).")
                if re.search(r"\bRare\b", said, re.IGNORECASE) and not is_rare(book):
                    errors.append(f"{book_id} is not Rare (the problem gives it rare false).")
        if _REMAINING.search(sentence):
            continue
        for pattern in (_CAPACITY, _CAPACITY_SHORT):
            for match in pattern.finditer(sentence):
                shelf_id, said = match.group(1), int(match.group(2))
                shelf = shelves.get(shelf_id)
                if shelf is not None and shelf["capacity"] != said:
                    errors.append(f"{shelf_id} has capacity {shelf['capacity']} in the problem, not {said}.")
    return list(dict.fromkeys(errors))[:MAX_FACT_ERRORS]


def check_claim(reply, problem, facts=False):
    """Judge the reason of an UNSOLVABLE reply: {"status", "rules", "message", "fact_errors"} (see the module docstring).

    facts=True: statements of the reason that differ from the problem go into "message" as well."""
    reason = reason_text(reply)
    rules = cited_rules(reason) - NEUTRAL_RULES
    wrong = fact_errors(reason, problem) if facts else []
    fact_message = ("Some facts in your reasoning differ from the problem:\n"
                    + "\n".join(f"- {line}" for line in wrong)
                    + "\nCheck every fact against the problem text.") if wrong else None
    if not rules or not rules <= COUNTING_RULES:
        return {"status": "unchecked", "rules": sorted(rules), "message": fact_message, "fact_errors": wrong}
    findings = rule_findings(problem, rules)
    if any(violated for violated, _ in findings):
        return {"status": "supported", "rules": sorted(rules), "message": None, "fact_errors": wrong}
    lines = "\n".join(f"- {sentence}" for _, sentence in findings)
    message = ("The numbers of the problem do not show the conflict that your reason names:\n"
               f"{lines}\nCheck your reasoning again, step by step.")
    if fact_message:
        message = f"{fact_message}\n{message}"
    return {"status": "unsupported", "rules": sorted(rules), "message": message, "fact_errors": wrong}
