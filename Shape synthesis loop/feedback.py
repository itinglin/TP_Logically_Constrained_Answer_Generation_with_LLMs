"""Gate report -> feedback text for the next round of LLM call A.

The feedback says what is wrong, quotes the rule, and shows one small counterexample
in the LLM's own names. It never shows the reference SHACL or how to fix a shape.
The next round uses new random tests, so a fix aimed only at the example does not pass.

Optional: rephrase_feedback() translates the structured feedback into plain natural
language via a second LLM call (--nl-feedback flag in shape_loop.py). Inspired by
SHACL-in-the-Loop (Jensen et al., ETFA 2026) which showed that human-readable repair
instructions reduce inconsistencies from 24 to 5 on 499 documents.
"""
import re

from render import PROBLEM_NS, render_triples
from turtle_errors import describe as describe_syntax

RULE_LABEL = {
    "R1": "Rule 1", "R2": "Rule 2", "R3": "Rule 3", "R4": "Rule 4", "R5": "Rule 5", "R6": "Rule 6",
    "R7": "Rule 7", "R9": "Rule 9",
    "F-presence": "Given facts: books and shelves", "F-book": "Given facts: book attributes",
    "F-shelf": "Given facts: shelf attributes", "F-hierarchy": "Given facts: parent-topic links",
}
FACT_QUOTE = {
    "F-presence": "Every book and shelf of the problem (problem:ExpectedBook, problem:ExpectedShelf) must be in the answer, and the answer may not contain other books or shelves.",
    "F-book": "A book's topic, size, rare flag and series must be as given (problem:expectedTopic, ...); a fact that is not given may only be left out or stated as its default.",
    "F-shelf": "A shelf's capacity, size and collection must be as given (problem:expectedCapacity, ...); a fact that is not given may only be left out or stated as its default.",
    "F-hierarchy": "Every parent link of Rule 9 (problem:expectedParent) must be in the answer, and the answer may not add links that are not ancestors (problem:allowedAncestor).",
}
RULE_PROPERTY_TERMS = {"R1": ["bookTopic"], "R2": ["storedOn"], "R4": ["capacity"], "R5": ["bookSize", "shelfSize"],
                       "R6": ["isRare", "collection"], "R7": ["series"]}

# what each test shows, as part of a sentence
TEST_TEXT = {
    "R1_missing_topic": "a book without a topic",
    "R1_two_topics": "a book with two topics",
    "R1_topic_is_a_literal": "a book whose topic is a string literal, not a topic",
    "R2_missing_shelf": "a book that is not stored on any shelf",
    "R2_two_shelves": "a book stored on two shelves",
    "R2_shelf_is_a_literal": "a book stored on a string literal instead of a shelf",
    "R3_incompatible_topics_on_shelf": "a shelf holding books of incompatible topics",
    "R3_child_topics_of_different_parents": "a shelf holding two books whose topics have different parents (no common top-level topic)",
    "R4_over_capacity": "a shelf holding more books than its capacity",
    "R4_negative_capacity": "a shelf with a negative capacity",
    "R4_missing_capacity": "a shelf without a capacity",
    "R4_capacity_as_string": 'a shelf whose capacity is the string "3" instead of the integer 3',
    "R4_two_capacities": "a shelf with two capacities",
    "R5_large_book_on_shelf_without_size": "a Large book on a shelf that has no :shelfSize at all (a shelf without a size is not Oversized)",
    "R5_large_book_on_normal_size_shelf": "a Large book on a shelf whose size is Normal",
    "R5_invalid_book_size": "a book whose size is not one of the allowed book sizes",
    "R5_invalid_shelf_size": "a shelf whose size is not one of the allowed shelf sizes",
    "R5_two_book_sizes": "a book with two sizes",
    "R6_rare_book_on_shelf_without_collection": "a rare book on a shelf that has no :collection at all (a shelf without a collection is not Special)",
    "R6_rare_book_on_general_collection_shelf": "a rare book on a shelf whose collection is General",
    "R6_rare_not_boolean": 'a book whose rare flag is the string "yes" instead of a boolean',
    "R6_invalid_collection": "a shelf whose collection is not one of the allowed collections",
    "R7_series_split_over_shelves": "books of one series stored on different shelves",
    "R7_non_series_book_on_series_shelf": "a shelf holding a series book and a book that belongs to no series",
    "R7_series_is_a_literal": "a book whose series is a string literal, not a series",
    "R9_parent_is_a_literal": "a topic whose parent topic is a string literal, not a topic",
    "R9_parent_is_a_literal_in_answer_only": "a topic whose parent topic is a string literal, not a topic",
    "F_missing_book": "an answer that leaves out a book of the problem",
    "F_invented_book": "an answer with a book that is not in the problem",
    "F_missing_shelf": "an answer that leaves out a shelf of the problem",
    "F_changed_topic": "an answer that changes a book's given topic",
    "F_omitted_large_size": "an answer that leaves out a book's given size Large",
    "F_omitted_rare_true": "an answer that leaves out a book's given rare flag true",
    "F_invented_rare_true": "an answer that marks a book as rare although no rare flag is given",
    "F_omitted_series": "an answer that leaves out a book's given series",
    "F_changed_capacity": "an answer that changes a shelf's given capacity",
    "F_invented_special_collection": "an answer that puts a shelf in the Special collection although no collection is given",
    "F_omitted_oversized": "an answer that leaves out a shelf's given size Oversized",
    "F_missing_parent_link": "an answer that leaves out a parent-topic link of Rule 9",
    "F_invented_parent_link": "an answer that adds a parent-topic link that is not in Rule 9",
    "valid_base": "a correct answer",
    "valid_R3_parent_and_child": "a shelf holding a book of a topic and a book of its parent topic",
    "valid_R3_siblings": "a shelf holding books of two topics with the same parent",
    "valid_R4_exactly_full": "a shelf holding exactly as many books as its capacity",
    "valid_R4_empty_shelf_capacity_0": "an empty shelf with capacity 0",
    "valid_R5_no_size_on_normal_shelf": "a book without a size (so Normal) on a shelf that is not Oversized",
    "valid_R5_normal_book_on_oversized_shelf": "a Normal book on an Oversized shelf",
    "valid_R5_large_book_on_oversized_shelf": "a Large book on an Oversized shelf",
    "valid_R6_rare_false_on_general_shelf": "a book with rare flag false on a shelf that is not Special",
    "valid_R6_non_rare_on_special_shelf": "a book that is not rare on a Special shelf",
    "valid_R7_two_series_share_a_shelf": "a shelf holding books of two different series",
}


# ------------------------------------------------------------------ rule quotes

def rule_quote(rule, rules_text):
    """The rule's section of the rules text (plus the property lines it depends on)."""
    if rule.startswith("F-"):
        return FACT_QUOTE[rule]
    number = rule[1:]
    m = re.search(rf"^#+\s*{number}\.\s*(.+?)$(.*?)(?=^#)", rules_text + "\n#", re.MULTILINE | re.DOTALL)
    if not m:
        return RULE_LABEL[rule]
    lines = [m.group(1).strip()] + [l.strip() for l in m.group(2).strip().splitlines() if l.strip()]
    head = rules_text.split("## The Rules")[0]
    for term in RULE_PROPERTY_TERMS.get(rule, []):
        lines += [l.strip() for l in head.splitlines() if f":`{term}`" in l]
    return "\n".join("   > " + l for l in lines)


# ------------------------------------------------------------------ counterexamples

def _nodes(triples, vocab):
    out = set()
    for s, p, o in triples:
        for x in (s, o):
            if isinstance(x, str) and x != "a" and not x.startswith("problem:") and x not in vocab:
                out.add(x)
    return out


# tests whose example needs the whole shelf (placement rules); all other examples show only
# the books / shelves the test changed
PLACEMENT_TESTS = {
    "R2_two_shelves", "R3_incompatible_topics_on_shelf", "R3_child_topics_of_different_parents",
    "R4_over_capacity", "R5_large_book_on_shelf_without_size", "R5_large_book_on_normal_size_shelf",
    "R6_rare_book_on_shelf_without_collection", "R6_rare_book_on_general_collection_shelf",
    "R7_series_split_over_shelves", "R7_non_series_book_on_series_shelf",
}


def counterexample(test, base, variant, vocab):
    """The part of a test answer that differs from the base world.

    Placement tests (and valid edge cases) show the whole shelves involved; value tests
    show only the changed book or shelf. Given facts are shown only for given-fact tests,
    since they are what those tests are about.
    """
    changed_a = set(test.answer) ^ set(base.answer)
    changed_p = set(test.problem) ^ set(base.problem)
    involved = _nodes(changed_a | changed_p, vocab)
    topics = {s for s, p, o in test.answer if p == "a" and o == "Topic"}
    show = set(involved)
    if test.name in PLACEMENT_TESTS or test.valid:
        shelf_of = {s: o for s, p, o in test.answer if p == "storedOn" and isinstance(o, str)}
        shelves = {s for s, p, o in test.answer if p == "a" and o == "Shelf"} | set(shelf_of.values())
        touched = {x for x in involved if x in shelves} | {shelf_of[x] for x in involved if x in shelf_of}
        show |= touched | {b for b, sh in shelf_of.items() if sh in touched}
    show -= topics
    answer = [t for t in test.answer if t[0] in show]
    if test.target in ("R9", "F-hierarchy"):   # the hierarchy itself is what the test is about
        answer = [t for t in test.answer if t[0] in involved & topics] + answer
    else:
        answer = with_topics(answer, test.answer)
    given = [t for t in test.problem if t[0] in show and t[2] != "problem:ExpectedTopic"] \
        if test.target.startswith("F-") else []
    return _block(given, answer, variant)


def with_topics(shown, full_answer):
    """Shown triples plus the topic lines (type and parent links, up to the top) of every
    topic a shown book uses, so an example about topics always shows the hierarchy it needs."""
    parents = {}
    for s, p, o in full_answer:
        if p == "ParentTopic" and isinstance(o, str):
            parents.setdefault(s, []).append(o)
    todo = [o for s, p, o in shown if p == "bookTopic" and isinstance(o, str)]
    seen = set()
    while todo:
        t = todo.pop()
        if t not in seen:
            seen.add(t)
            todo += parents.get(t, [])
    order = {t: i for i, t in enumerate(s for s, p, o in full_answer if p == "a" and o == "Topic")}
    lines = [t for t in full_answer if t[0] in seen and (t[1] == "ParentTopic" or (t[1] == "a" and t[2] == "Topic"))]
    lines.sort(key=lambda t: order.get(t[0], 0))
    return lines + list(shown)


def _block(given, answer, variant):
    lines = [f"   (: = <{variant.ns}>, problem: = <{PROBLEM_NS}>)"]
    if given:
        lines += ["   # given facts"] + ["   " + l.replace("\n", "\n   ") for l in render_triples(given, variant)]
    lines += ["   # answer"] + ["   " + l.replace("\n", "\n   ") for l in render_triples(answer, variant)]
    return "\n".join(lines)


def _new_messages(row, limit=3):
    msgs = []
    for sig in row.get("new_results", []):
        focus, _, _, msg = sig.split("|", 3)
        msgs.append(f"{focus.rsplit('#', 1)[-1].rsplit('/', 1)[-1]}: {msg}")
    return msgs[:limit]


# ------------------------------------------------------------------ feedback text

HEADER = "Your ontology and SHACL did not pass validation."
FOOTER = ("Fix only what is listed above. Return all sections complete (not just the changed parts), "
          "in the same format as before.")


def format_feedback(problems):
    return ("Your reply could not be read:\n" + "\n".join(f"- {p}" for p in problems) +
            "\nReply again with all sections, in exactly the requested format.")


ORDER = {"MISSING": 0, "MISSING + STRICT": 0, "INCOMPLETE": 1, "INCOMPLETE + STRICT": 1, "TOO STRICT": 2}


def behaviour_body(report, variant, rules_text, max_rules=3):
    """The per-rule part of the behaviour feedback (no header / footer).

    At most max_rules failing rules, missing rules first; the others are only named,
    so the model can fix a few things at a time instead of rewriting everything.
    """
    verdicts, tests = report["verdicts"], report["_tests"]
    vocab = set(variant.terms)
    hierarchy_wrong = verdicts.get("R9", {}).get("verdict", "OK") != "OK"   # then Rule 3's shapes must change
    passed = [RULE_LABEL[r] for r, v in verdicts.items() if v["verdict"] == "OK"
              and not (r == "R3" and hierarchy_wrong)]
    failed = sorted(((r, v) for r, v in verdicts.items() if v["verdict"] != "OK"),
                    key=lambda rv: ORDER.get(rv[1]["verdict"], 3))
    out = []
    if passed:
        out.append("PASSED (keep these shapes unchanged): " + ", ".join(passed) + ".")
    for w in report.get("sparql_warnings") or []:
        desc = f' ("{w["description"]}")' if w["description"] else ""
        out.append(f"\nProblem found in your SHACL: in {w['shape']}{desc}, {w['problem']}")

    n = 0
    if report.get("too_strict_examples"):
        ex = report["too_strict_examples"][0]
        n += 1
        out.append(f"\n{n}. TOO STRICT: your shapes reject a correct answer. The smallest correct answer they reject:")
        topic_nodes = {s for s, p, o in ex["_answer"] if p == "a" and o == "Topic"}
        answer = with_topics([t for t in ex["_answer"] if t[0] not in topic_nodes], ex["_answer"])
        out.append(_block([], answer, variant))
        out.append("   Your SHACL reported:\n" + "\n".join(f"   - {m}" for m in ex["messages"][:4]))

    for rule, v in failed[:max_rules]:
        n += 1
        if rule == "R9":   # no shapes of its own: the hierarchy is used by the Rule 3 shapes
            out.append(f"\n{n}. Rule 9 (topic hierarchy, used by Rule 3):\n{rule_quote('R3', rules_text)}\n"
                       "   Rule 9 lists each topic's parent. It needs no shape of its own: these cases are about how "
                       "your Rule 3 shapes use the parent links. Fix the Rule 3 shapes.")
        else:
            out.append(f"\n{n}. {RULE_LABEL[rule]}:\n{rule_quote(rule, rules_text)}")
        if v["missed"]:
            v = dict(v, missed=sorted(v["missed"], key=lambda m: "without" not in m))  # the default case first
            what = "; ".join(TEST_TEXT.get(m, m) for m in v["missed"])
            kind = "MISSING (no violation of this rule is detected)" if v["verdict"].startswith("MISSING") else "INCOMPLETE"
            out.append(f"   {kind}. Your shapes accept: {what}. These must be rejected.")
            row = next(r for r in report["tests"] if r["name"] == v["missed"][0] and r["isolated"] and not r["new_results"])
            t, base = tests[(row["seed"], row["name"])], tests[(row["seed"], "valid_base")]
            out.append(f"   Example your SHACL accepted ({TEST_TEXT.get(t.name, t.name)}; it must be rejected):")
            out.append(counterexample(t, base, variant, vocab))
        if v["false_alarms"]:
            what = "; ".join(TEST_TEXT.get(m, m) for m in v["false_alarms"])
            out.append(f"   TOO STRICT. Your shapes reject: {what}. This is valid and must be accepted.")
            row = next(r for r in report["tests"] if r["name"] == v["false_alarms"][0] and r["new_results"])
            t, base = tests[(row["seed"], row["name"])], tests[(row["seed"], "valid_base")]
            out.append("   Example your SHACL rejected (it must be accepted):")
            out.append(counterexample(t, base, variant, vocab))
            msgs = _new_messages(row)
            if msgs:
                out.append("   Your SHACL reported:\n" + "\n".join(f"   - {m}" for m in msgs))
    if len(failed) > max_rules:
        later = ", ".join(RULE_LABEL[r] for r, _ in failed[max_rules:])
        out.append(f"\nAlso not correct yet: {later}. Details follow once the rules above are fixed.")
    out.append("\nThe examples only illustrate the problem: your shapes must handle any books, shelves and values.")
    return "\n".join(out)


def _clip(text, lines=25):
    rows = text.strip().splitlines()
    return "\n".join("   " + r for r in rows[:lines]) + ("\n   ..." if len(rows) > lines else "")


def _no_prefixes(ttl):
    return "\n".join(l for l in ttl.splitlines() if not l.lstrip().lower().startswith(("@prefix", "prefix "))).strip("\n")


def examples_body(report, rules_text, max_rules=3):
    """Level 2: which of the LLM's own examples its SHACL got wrong.

    At level 2 the examples are the only reference, so the feedback does not say which side is
    wrong. It shows the LLM's own shape for the rule next to the example and asks it to check the
    shape first (the examples are usually right; the shapes usually are not).
    """
    verdicts, results = report["verdicts"], report["example_results"]
    passed = [RULE_LABEL[r] for r, v in verdicts.items() if v["verdict"] == "OK"]
    failed = [(r, v) for r, v in verdicts.items() if v["verdict"] != "OK"]
    out = []
    if passed:
        out.append("PASSED (your SHACL agrees with your examples; keep these shapes unchanged): " + ", ".join(passed) + ".")
    for n, (rule, v) in enumerate(failed[:max_rules], start=1):
        out.append(f"\n{n}. {RULE_LABEL[rule]}:\n{rule_quote(rule, rules_text)}")
        shapes = (report.get("_rule_shapes") or {}).get(rule) or []
        if not v["invalid_rejected"]:
            out.append(f"   Your SHACL ACCEPTS your own invalid example for {RULE_LABEL[rule]}: no shape reported a "
                       "violation.")
            out.append("   Your invalid example:\n" + _clip(_no_prefixes(report["_examples"][(int(rule[1:]), "invalid")])))
        if not v["valid_accepted"]:
            msgs = results[rule]["valid"]["messages"][:4]
            out.append(f"   Your SHACL REJECTS your own valid example for {RULE_LABEL[rule]}.")
            out.append("   Your valid example:\n" + _clip(_no_prefixes(report["_examples"][(int(rule[1:]), "valid")])))
            if msgs:
                out.append("   Your SHACL reported:\n" + "\n".join(f"   - {m}" for m in msgs))
        if shapes:
            out.append(f"   Your shape(s) for {RULE_LABEL[rule]}:\n" + "\n\n".join(_clip(t) for t in shapes))
        else:
            out.append(f"   No shape in your SHACL mentions \"{RULE_LABEL[rule]}\"; find the shapes that check it.")
        if not v["invalid_rejected"]:
            out.append("   Check the shape first: go through the invalid example with it. Which nodes does it target, "
                       "and what does its query return for each of them (with $this bound to that node)? If it returns "
                       "nothing, the shape is wrong: fix it. Change the example only if it does not break the rule "
                       "as written above.")
        else:
            out.append("   Check the shape first: which condition in it matches the valid example? Fix that condition. "
                       "Change the example only if it really breaks a rule.")
    if len(failed) > max_rules:
        out.append("\nAlso not correct yet: " + ", ".join(RULE_LABEL[r] for r, _ in failed[max_rules:]) + ".")
    return "\n".join(out)


_SPARQL_WORDS = {"a", "as", "in", "not", "exists", "filter", "optional", "union", "minus", "bind", "values",
                 "select", "where", "distinct", "graph", "service", "true", "false", "undef"}


def bare_words(query):
    """Words used as a predicate in a triple pattern without a prefix (e.g. `?t1 sameAs ?t2`)."""
    q = re.sub(r"#[^\n]*", "", query)
    q = re.sub(r'"[^"\n]*"|<[^>\s]*>', " ", q)
    found = []
    for m in re.finditer(r"[?$]\w+\s+([A-Za-z_]\w*)\s+(?=[?$:<\"\w])", q):
        w = m.group(1)
        if w.lower() not in _SPARQL_WORDS and w not in found:
            found.append(w)
    return found


def build_feedback(report, variant, rules_text, max_rules=3):
    stage = report["failed_stage"]
    if stage is None:
        return "Your ontology and SHACL passed all checks."

    if stage == "ontology":
        lines = [f"- {msg}" for _, msg in report["ontology_problems"]]
        return (f"{HEADER}\nThe ontology does not match what the rules need:\n" + "\n".join(lines) +
                "\nFix the ontology (and the SHACL where it uses these terms). " + FOOTER)
    if stage == "ontology_syntax":
        return f"{HEADER}\n{describe_syntax('The ontology', report['ontology_syntax'])}\n{FOOTER}"
    if stage == "shacl_syntax":
        return f"{HEADER}\n{describe_syntax('The SHACL', report['shacl_syntax'])}\n{FOOTER}"
    if stage == "shacl_terms":
        terms = ", ".join(f"<{variant.ns}{t}>" for t in report["unknown_shacl_terms"])
        return (f"{HEADER}\nThe SHACL uses terms that your ontology does not define: {terms}.\n"
                "Use only the ontology's terms in the shapes and SPARQL queries (or define the term "
                "in the ontology if the rules need it).\n" + FOOTER)
    if stage == "sparql_syntax":
        parts = [HEADER]
        for b in report["sparql_syntax"]:
            if b.get("missing_prefixes") and not any(b["missing_prefixes"].values()):
                # declared nowhere, not even with @prefix in the file (lenient mode)
                names = ", ".join(f"{p}:" for p in b["missing_prefixes"])
                parts.append(f"The SPARQL query in {b['shape']} uses the prefix {names}, which is declared nowhere "
                             f"(not in the query and not with @prefix in the file). Use a prefix you declared, "
                             f"or declare it.")
                continue
            if b.get("missing_prefixes"):
                decl = "\n".join(f"      PREFIX {p}: <{iri or '...'}>" for p, iri in b["missing_prefixes"].items())
                parts.append(f"The SPARQL query in {b['shape']} {b['error']}. A SPARQL query does not see the "
                             f"@prefix lines of the Turtle file around it, so it must declare its own prefixes. "
                             f"Start the query (inside the \"\"\" string, as its first lines) with:\n{decl}\n"
                             f"Write it exactly like this inside the query; do not add an sh:prefixes line for it.")
                continue
            lines = b["query"].splitlines()   # numbered as the parser counts them (from the opening \"\"\")
            first = next((k for k, l in enumerate(lines) if l.strip()), 0)
            last = max((k for k, l in enumerate(lines) if l.strip()), default=len(lines) - 1)
            numbered = "\n".join(f"{'>>\'' if b['line'] and k + 1 == b['line'] else '  '} {k + 1:3d} | {lines[k]}"
                                  for k in range(first, last + 1))
            parts.append(f"The SPARQL query in {b['shape']} is not valid SPARQL: {b['error']}\n"
                         f"(line numbers of the query)\n{numbered}")
            bare = bare_words(b["query"])
            if bare:
                ws = ", ".join(f"`{w}`" for w in bare)
                parts.append(f"Most likely cause: {ws} has no prefix, so it is not a SPARQL term (the parser may "
                             f"report the error a few lines earlier, at the start of the block). Write every property "
                             f"with its prefix (e.g. :bookTopic). To test whether two variables are the same node, "
                             f"use FILTER(?x = ?y), e.g. {{ FILTER(?t1 = ?t2) }} as one branch of a UNION.")
        if any(not b.get("missing_prefixes") and re.search(r"\b(GROUP\s+BY|HAVING|COUNT|SUM|MIN|MAX|AVG)\b",
                                                               b["query"], re.IGNORECASE)
               for b in report["sparql_syntax"]):
            parts.append("Check the clause order: SELECT ... WHERE { ... } GROUP BY ... HAVING (...) ORDER BY ... ; "
                         "HAVING and GROUP BY go after the closing } of WHERE, and every variable you SELECT next to "
                         "an aggregate must be in GROUP BY.")
        return "\n\n".join(parts) + "\n" + FOOTER
    if stage == "sparql_focus":
        bullets = []
        for b in report["sparql_focus"]:
            label = f"{b['shape']} (Rule {b['rule']})" if b.get("rule") else b["shape"]
            bullets.append(f"- {label}: {b['problem']}.")
        parts = [HEADER, "These SPARQL constraints cannot report a violation of the node being checked:\n"
                 + "\n".join(bullets)]
        if any(b["kind"] == "no_this" for b in report["sparql_focus"]):
            parts.append("In sh:sparql, pySHACL runs the query once for every target node, with $this bound to that "
                         "node, and reports one violation per result row. So select $this and use it in the patterns, "
                         "e.g. for a shape with sh:targetClass :Shelf:\n"
                         "      SELECT $this WHERE { ?b1 :storedOn $this . ?b2 :storedOn $this . ... FILTER(...) }\n"
                         "A query with its own variable instead (SELECT ?shelf WHERE { ?shelf a :Shelf ... }) is "
                         "not tied to the node being checked and reports nothing.")
        if any(b["kind"] == "subquery" for b in report["sparql_focus"]):
            parts.append("To count per node, return the node from the subquery and group by it:\n"
                         "      { SELECT $this (COUNT(?b) AS ?n) WHERE { ?b :storedOn $this } GROUP BY $this }\n"
                         "or use no subquery: SELECT $this WHERE { ... } GROUP BY $this ... HAVING (...).")
        return "\n\n".join(parts) + "\n" + FOOTER
    if stage == "shacl_runtime":
        return (f"{HEADER}\nValidating with your shapes failed with an error, so they cannot be used:\n"
                f"{report['runtime_error']}\nCheck your SPARQL queries and shapes. {FOOTER}")
    if stage == "coverage":
        rules = ", ".join(RULE_LABEL[r] for r in report["uncovered_rules"])
        return (f"{HEADER}\nThese rules have no shape: {rules}. Write at least one shape for each of them and mark "
                f'it with sh:description "Rule <n>".\n{FOOTER}')
    if stage == "examples_format":
        return (f"{HEADER}\nThe EXAMPLES section is missing examples for: " + ", ".join(report["examples_missing"]) +
                ". Write a valid and an invalid example for every rule, each as '#### Rule <n> valid' or "
                "'#### Rule <n> invalid' followed by a ```turtle block.\n" + FOOTER)
    if stage == "examples_syntax":
        parts = [HEADER]
        for s in report["examples_syntax"]:
            parts.append(describe_syntax(f"Your {s['kind']} example for {RULE_LABEL[s['rule']]}", s))
        return "\n\n".join(parts) + "\n" + FOOTER
    if stage == "examples":
        return f"{HEADER}\n{examples_body(report, rules_text)}\n{FOOTER}"
    if stage == "meta_shacl":
        return f"{HEADER}\nThe shapes are not well-formed SHACL:\n{report['meta_shacl_error']}\n{FOOTER}"
    return f"{HEADER}\n{behaviour_body(report, variant, rules_text, max_rules)}\n{FOOTER}"


NL_SYSTEM = (
    "You are a concise teaching assistant. You will receive a structured validation report "
    "about an OWL ontology and SHACL shapes that failed checks. "
    "Rewrite it as short, plain English repair instructions (3-6 bullet points). "
    "Keep rule numbers. Do not include any RDF, Turtle, or SPARQL syntax. "
    "End with: 'Return all sections complete in the same format as before.'"
)


def rephrase_feedback(fb_text, client, llm):
    """Translate structured feedback into plain English via a second LLM call.

    Returns (rephrased_text, stats) where stats is a dict with:
      - nl_tokens: total tokens used by the rephraser (None on failure)
      - nl_seconds: wall-clock time of the rephraser call
      - nl_fallback: True if the call failed and raw feedback was returned unchanged
    """
    import time as _time
    start = _time.perf_counter()
    try:
        response = client.chat.completions.create(
            model=llm["current_model"],
            messages=[
                {"role": "system", "content": NL_SYSTEM},
                {"role": "user", "content": fb_text},
            ],
            temperature=0.2,
            max_tokens=512,
        )
        elapsed = round(_time.perf_counter() - start, 2)
        usage = response.usage
        return response.choices[0].message.content.strip(), {
            "nl_tokens": usage.total_tokens if usage else None,
            "nl_seconds": elapsed,
            "nl_fallback": False,
        }
    except Exception:
        elapsed = round(_time.perf_counter() - start, 2)
        return fb_text, {"nl_tokens": None, "nl_seconds": elapsed, "nl_fallback": True}
