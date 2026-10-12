"""Solution checker: LLM response -> Turtle -> compare with the problem -> SHACL validation.

    from checker import check
    result = check(response_text, PROBLEMS["problem2"])

result = {
    "conforms":   True / False,
    "unsolvable": True if the model answered only "UNSOLVABLE",
    "violations": [{"source": "parse" | "compare" | "shacl", "rule": ..., "focus": ..., "message": ..., "values": [...]}],
    "raw_report": pySHACL report text ("" if SHACL did not run),
}

Command line (prints the result for a saved model answer):
    python checker.py results/problem2/gemma4-26b_raw.txt problem2
"""

import re
import sys
from pathlib import Path

from pyshacl import validate
from rdflib import XSD, Graph, Literal, Namespace, RDF, URIRef

BASE_DIR = Path(__file__).resolve().parent
SHACL_FILE = BASE_DIR / "solution Checker" / "shacl.ttl"
ONTOLOGY_FILE = BASE_DIR / "solution Checker" / "ontology_owl.ttl"

EX = Namespace("http://example.org/bookshelf#")
SH = Namespace("http://www.w3.org/ns/shacl#")

# Prepended when a model forgets the @prefix lines (later declarations in the answer still win).
DEFAULT_PREFIXES = (
    "@prefix : <http://example.org/bookshelf#> .\n"
    "@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .\n"
    "@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .\n"
    "@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .\n"
)

# Rule numbers as in "solution Checker/RULES.md"
RULE_BY_PATH = {EX.bookTopic: "Rule 1", EX.storedOn: "Rule 2", EX.capacity: "Rule 4", EX.shelfTopic: "Rule 5"}
RULE_BY_SHAPE = {EX.BookTopicShelfShape: "Rule 3", EX.ShelfCapacityShape: "Rule 4"}

SHACL_GRAPH = Graph().parse(SHACL_FILE, format="turtle")
ONTOLOGY_GRAPH = Graph().parse(ONTOLOGY_FILE, format="turtle")


# ---------------------------------------------------------------- helpers

def short(term):
    """:S5 -> 'S5', "3" (string literal) -> '"3"', 3 (integer) -> '3'."""
    if isinstance(term, Literal) and term.datatype in (None, XSD.string):
        return f'"{term}"'
    return str(term).replace(str(EX), "")


def violation(source, rule, focus, message, values=()):
    return {"source": source, "rule": rule, "focus": focus, "message": message, "values": list(values)}


def extract_turtle(text):
    """Remove Markdown fences if the model includes them (same as in problem2.py)."""
    match = re.search(r"```(?:turtle|ttl)?\s*(.*?)```", text, flags=re.IGNORECASE | re.DOTALL)
    return match.group(1).strip() if match else text.strip()


def is_unsolvable_answer(text):
    return re.fullmatch(r"\W*UNSOLVABLE\W*", text.strip(), flags=re.IGNORECASE) is not None


def parse_turtle(turtle):
    """Parse Turtle; if that fails, retry once with the default @prefix lines added."""
    try:
        return Graph().parse(data=turtle, format="turtle")
    except Exception:
        return Graph().parse(data=DEFAULT_PREFIXES + turtle, format="turtle")


# ---------------------------------------------------------------- checks

def compare_with_problem(graph, problem):
    """Compare the LLM graph with the given problem (SHACL cannot know what was given).

    Finds: missing books/shelves, invented books/shelves, changed topics or capacities.
    """
    if not any(str(s).startswith(str(EX)) for s in graph.subjects()):
        return [violation("compare", "Given facts", None,
                          f"No resource uses the namespace {EX}. Use exactly this namespace.")]

    found = []
    books, shelves = problem["books"], problem["shelves"]

    missing_books = [b for b in books if (EX[b], None, None) not in graph]
    if missing_books:
        found.append(violation("compare", "Given facts", None,
                               f"Books from the problem are missing: {', '.join(missing_books)}. "
                               f"Include every book with exactly these IDs."))

    for book, topic in books.items():
        given = {EX[topic]}
        actual = set(graph.objects(EX[book], EX.bookTopic))
        if actual and actual != given:
            found.append(violation("compare", "Given facts", book,
                                   f"Book {book} has topic {topic} in the problem, but you wrote "
                                   f"{', '.join(sorted(map(short, actual)))}. Do not change given facts."))

    for shelf, (topic, capacity) in shelves.items():
        topics = set(graph.objects(EX[shelf], EX.shelfTopic))
        capacities = set(graph.objects(EX[shelf], EX.capacity))
        if (EX[shelf], None, None) not in graph:
            found.append(violation("compare", "Given facts", shelf,
                                   f"Shelf {shelf} from the problem is missing. Include every shelf "
                                   f"with its topic ({topic}) and capacity ({capacity})."))
            continue
        if topics and topics != {EX[topic]}:
            found.append(violation("compare", "Given facts", shelf,
                                   f"Shelf {shelf} has topic {topic} in the problem, but you wrote "
                                   f"{', '.join(sorted(map(short, topics)))}. Do not change given facts."))
        # compare the lexical value; a wrong datatype ("3") is reported by SHACL
        if capacities and {str(c) for c in capacities} != {str(capacity)}:
            found.append(violation("compare", "Given facts", shelf,
                                   f"Shelf {shelf} has capacity {capacity} in the problem, but you wrote "
                                   f"{', '.join(sorted(map(short, capacities)))}. Do not change given facts."))

    used_books = set(graph.subjects(RDF.type, EX.Book)) | set(graph.subjects(EX.storedOn, None))
    used_shelves = set(graph.subjects(RDF.type, EX.Shelf)) | set(graph.objects(None, EX.storedOn))
    unknown_books = sorted(short(t) for t in used_books - {EX[b] for b in books})
    unknown_shelves = sorted(short(t) for t in used_shelves - {EX[s] for s in shelves})
    if unknown_books:
        found.append(violation("compare", "Given facts", None,
                               f"These are not books of this problem: {', '.join(unknown_books)}. "
                               f"Do not invent or rename books."))
    if unknown_shelves:
        found.append(violation("compare", "Given facts", None,
                               f"These are not shelves of this problem: {', '.join(unknown_shelves)}. "
                               f"Available shelves: {', '.join(shelves)}."))
    return found


def shacl_check(graph):
    """Validate with the team's SHACL shapes. Returns (violations, report_text)."""
    conforms, report, report_text = validate(
        graph, shacl_graph=SHACL_GRAPH, ont_graph=ONTOLOGY_GRAPH, inference="rdfs")
    found = []
    for result in report.subjects(RDF.type, SH.ValidationResult):
        focus = report.value(result, SH.focusNode)
        path = report.value(result, SH.resultPath)
        shape = report.value(result, SH.sourceShape)
        rule = RULE_BY_PATH.get(path) or RULE_BY_SHAPE.get(shape) or short(shape)
        message = str(report.value(result, SH.resultMessage) or "").replace(str(EX), "")
        values = sorted(short(v) for v in graph.objects(focus, path)) if isinstance(path, URIRef) else []
        found.append(violation("shacl", rule, short(focus), message, values))
    found.sort(key=lambda v: (v["rule"], v["focus"] or ""))
    return found, report_text


def check(response_text, problem):
    """Full check of one LLM answer for one problem (see module docstring for the result)."""
    result = {"conforms": False, "unsolvable": False, "violations": [], "raw_report": ""}

    if is_unsolvable_answer(response_text):
        result["unsolvable"] = True
        return result

    try:
        graph = parse_turtle(extract_turtle(response_text))
    except Exception as exc:
        error = " ".join(str(exc).split())[:300]
        result["violations"].append(violation("parse", "Turtle syntax", None,
                                              f"Your answer is not valid Turtle: {error}"))
        return result

    shacl_violations, result["raw_report"] = shacl_check(graph)
    result["violations"] = compare_with_problem(graph, problem) + shacl_violations
    result["conforms"] = not result["violations"]
    return result


if __name__ == "__main__":
    from problems import PROBLEMS
    from verbalizer import verbalize

    answer_file, problem_name = sys.argv[1], sys.argv[2]
    res = check(Path(answer_file).read_text(encoding="utf-8"), PROBLEMS[problem_name])
    print(f"conforms={res['conforms']}  unsolvable={res['unsolvable']}  violations={len(res['violations'])}\n")
    print(verbalize(res, "detailed"))
