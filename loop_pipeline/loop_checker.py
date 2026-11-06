"""Solution checker for the max pipeline: LLM response -> Turtle -> compare with the problem -> SHACL validation.

Same checks as checker.py, but the problem, ontology and SHACL shapes come from the run config
(configs/*.toml, read with answer_generation.load_config).

    from loop_checker import check
    result = check(response_text, problem, shacl_file, ontology_file, consistency="python")

consistency (config key [input] consistency, default "python"):
    "python"  given facts are compared in Python (compare_with_problem); only the rule shapes
              (Rules 1-9) of shacl.ttl are used. Same behaviour as all experiments before the
              SHACL consistency migration, so results stay comparable.
    "shacl"   given facts are checked by the problem: shapes of shacl.ttl; the expected graph
              (expected_graph.py) is merged into the answer graph first.

Turtle extraction: every fenced block is parsed and the one that covers most books/shelves of
the problem is checked (ties: the later block), see extract_graph.

UNSOLVABLE (Rule 8): an answer that starts with UNSOLVABLE counts as UNSOLVABLE unless it also
contains a graph that conforms. Models without a reasoning phase sometimes commit to UNSOLVABLE in
the first word, then find a solution while writing the reason and append it; such an answer is
graded as that solution. A graph with violations does not override the UNSOLVABLE claim (an
answer to an unsolvable problem may show a failed attempt).

result = {
    "conforms":   True / False,
    "unsolvable": True if the model's reply starts with "UNSOLVABLE" (Rule 8) and contains no
                  conforming graph,
    "unsolvable_claimed": True if the reply starts with "UNSOLVABLE" (also when a conforming
                  graph overrides it),
    "violations": [{"source": "parse" | "compare" | "shacl", "rule": ..., "focus": ..., "message": ..., "values": [...]}],
    "raw_report": pySHACL report text ("" if SHACL did not run),
}

Command line (checks the given file, or the latest saved answer of the config's model):
    python max_pipeline/max_checker.py [answer_file] [config.toml]
"""

import re
import sys
from functools import lru_cache
from pathlib import Path

from pyshacl import validate
from rdflib import XSD, Graph, Literal, Namespace, RDF, URIRef

from answer_generation import DEFAULT_CONFIG, load_config, load_problem
from expected_graph import build_expected_graph

EX = Namespace("http://example.org/bookshelf#")
SH = Namespace("http://www.w3.org/ns/shacl#")
PROBLEM = Namespace("http://example.org/problem#")
CONSISTENCY_MODES = ("python", "shacl")

# Prepended when a model forgets the @prefix lines (later declarations in the answer still win).
DEFAULT_PREFIXES = (
    "@prefix owl: <http://www.w3.org/2002/07/owl#> .\n"
    "@prefix : <http://example.org/bookshelf#> .\n"
    "@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .\n"
    "@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .\n"
    "@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .\n"
)

# Rule numbers as in pipeline_input/rules.txt
RULE_BY_PATH = {EX.bookTopic: "Rule 1", EX.storedOn: "Rule 2", EX.capacity: "Rule 4",
                EX.bookSize: "Rule 5", EX.shelfSize: "Rule 5", EX.isRare: "Rule 6", EX.collection: "Rule 6",
                EX.series: "Rule 7", EX.ParentTopic: "Rule 9"}
RULE_BY_SHAPE = {EX.TopicCompatibilityShape: "Rule 3", EX.ShelfCapacityShape: "Rule 4", EX.BookSizeShape: "Rule 5",
                 EX.RareBookShape: "Rule 6", EX.SeriesShape: "Rule 7", EX.SeriesShelfShape: "Rule 7"} 
PROBLEM_BY_SHAPE= {PROBLEM.BookTopicMatchShape: "Book Consistency", PROBLEM.BookSizeMatchShape: "Book Consistency",PROBLEM.BookRareMatchShape: "Book Consistency",
                   PROBLEM.BookSeriesMatchShape: "Book Consistency", PROBLEM.ExpectedBookPresenceShape: "Book Consistency", PROBLEM.NoInventedBooksShape: "Book Consistency",
                   PROBLEM.MissingShelvesShape: "Shelf Consistency", PROBLEM.NoInventedShelvesShape: "Shelf Consistency", PROBLEM.ShelfCapacityMatchShape: "Shelf Consistency", 
                   PROBLEM.ShelfSizeMatchShape: "Shelf Consistency", PROBLEM.ShelfCollectionMatchShape: "Shelf Consistency", PROBLEM.TopicHierarchyShape: "Topic Hierarchy Consistency"}


@lru_cache
def load_graph(path):
    """Parse a Turtle file once (SHACL shapes / ontology are reused in every round)."""
    return Graph().parse(path, format="turtle")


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
    if match:
        return match.group(1).strip()
    # a single unmatched fence (only an opening or only a closing ```): drop the fence line
    return re.sub(r"^[ \t]*```[A-Za-z]*[ \t]*$", "", text, flags=re.MULTILINE).strip()


def is_unsolvable_answer(text):
    """Leading UNSOLVABLE keyword, ignoring an optional Markdown fence and emphasis.

    Synonyms and misspellings are not silently reclassified. This is the UNSOLVABLE claim only:
    check() still grades a conforming graph in the same answer as a solution. Self-review modes
    (no check inside the loop) stop on this predicate alone.
    """
    text = re.sub(r"\A\s*```[A-Za-z0-9_-]*\s*", "", text.strip())
    return re.match(r"\W*UNSOLVABLE\b", text, flags=re.IGNORECASE) is not None


def parse_turtle(turtle):
    """Parse Turtle; if that fails, retry once with the default @prefix lines added."""
    try:
        return Graph().parse(data=turtle, format="turtle")
    except Exception:
        return Graph().parse(data=DEFAULT_PREFIXES + turtle, format="turtle")


# Opening fence with an optional language tag. Any tag (```text, ```rdf, ```n3) is dropped when it
# ends the fence line; turtle/ttl also when the Turtle starts on the same line ("```turtle @prefix").
FENCE = re.compile(r"```(?:[\w+-]+[ \t]*(?=\r?\n)|turtle|ttl)?\s*(.*?)```", re.IGNORECASE | re.DOTALL)


def extract_graph(text, problem):
    """Parse every fenced block and keep the one that covers most books/shelves of the problem.

    Models often quote a small snippet or an earlier draft in a fenced block before the final
    graph. Taking only the first block (extract_turtle) then checks the wrong graph and reports
    books or shelves as missing although they are in the answer.
    Ties go to the later block (the model's final version). Without any fenced block the old
    behaviour is kept (the whole text, with a stray fence line removed).
    Blocks without triples (only comments, or the empty block of an inline ```turtle``` mention)
    are never chosen over a parse error: if no block has triples, the last parse error is raised,
    so the feedback names the syntax error instead of "No resource uses the namespace".
    An empty graph is returned only if every block is empty and none fails to parse.
    """
    blocks = [b.strip() for b in FENCE.findall(text)] or [extract_turtle(text)]
    ids = {EX[i] for i in (*problem["books"], *problem["shelves"])}
    best, best_score, error, empty = None, -1, None, None
    for block in blocks:
        try:
            graph = parse_turtle(block)
        except Exception as exc:  # keep the last parse error for the feedback
            error = exc
            continue
        if not len(graph):
            empty = graph
            continue
        score = len(ids & set(graph.subjects()))
        if score >= best_score:
            best, best_score = graph, score
    if best is not None:
        return best
    if error is not None:
        raise error
    return empty


# ---------------------------------------------------------------- checks

def given_value(value):
    """Lexical form of a given problem value, comparable with str() of a graph term.

    Lexical comparison, so a wrong datatype ("3", "true") is left to SHACL.
    """
    if isinstance(value, bool):
        return str(value).lower()
    if isinstance(value, int):
        return str(value)
    return str(EX[value])


def compare_facts(item, kind, attributes, graph, facts):
    """Compare the given attributes of one book or shelf with the graph.

    facts: {key: (property, default)}. A missing required value (default None and required in
    SHACL: topic, capacity) is left to SHACL. An attribute that is not given may only be absent
    or its default (e.g. size Normal), so the model cannot make a shelf :Oversized or :Special.
    """
    found = []
    for key, (prop, default) in facts.items():
        actual = set(graph.objects(EX[item], prop))
        written = ", ".join(sorted(map(short, actual)))
        if key in attributes:
            value = attributes[key]
            expected = given_value(value)
            value = str(value).lower() if isinstance(value, bool) else value  # as written in the problem
            if actual and {str(a) for a in actual} != {expected}:
                found.append(violation("compare", "Given facts", item,
                                       f"{kind} {item} has {key} {value} in the problem, but you wrote "
                                       f"{written}. Do not change given facts."))
            elif not actual and key not in REQUIRED_KEYS:
                found.append(violation("compare", "Given facts", item,
                                       f"{kind} {item} has {key} {value} in the problem, but your answer "
                                       f"leaves it out. Include every given fact."))
        elif {str(a) for a in actual} - ({str(default)} if default is not None else set()):
            found.append(violation("compare", "Given facts", item,
                                   f"{kind} {item} has no {key} in the problem, but you wrote "
                                   f"{written}. Do not add facts that are not given."))
    return found


# problem attribute -> (property, value that is assumed when the attribute is not given)
BOOK_FACTS = {"topic": (EX.bookTopic, None), "size": (EX.bookSize, EX.Normal),
              "rare": (EX.isRare, Literal(False)), "series": (EX.series, None)}
SHELF_FACTS = {"capacity": (EX.capacity, None), "size": (EX.shelfSize, EX.Normal),
               "collection": (EX.collection, EX.General)}
REQUIRED_KEYS = ("topic", "capacity")  # missing values are reported by SHACL (Rules 1 and 4)


def ancestors(topic, topics):
    """All ancestors of a topic in the Rule 9 hierarchy (:ParentTopic is transitive)."""
    found, todo = set(), list(topics.get(topic, []))
    while todo:
        parent = todo.pop()
        if parent not in found:
            found.add(parent)
            todo += topics.get(parent, [])
    return found


def compare_topics(graph, topics):
    """Compare the :ParentTopic links of the graph with the topic hierarchy of Rule 9.

    Every parent link of Rule 9 must be in the graph. A link to an ancestor further up is also
    accepted (it follows from transitivity); any other link is invented.
    """
    found = []
    written = {}
    for child, parent in graph.subject_objects(EX.ParentTopic):
        written.setdefault(short(child), set()).add(short(parent))

    for topic, parents in topics.items():
        missing = [p for p in parents if p not in written.get(topic, set())]
        if missing:
            found.append(violation("compare", "Rule 9", topic,
                                   f"Topic {topic} has the parent topic {', '.join(missing)} in Rule 9, but your "
                                   f"answer leaves it out. Include every :ParentTopic link of Rule 9."))

    for topic, parents in sorted(written.items()):
        invented = sorted(parents - ancestors(topic, topics))
        if invented:
            found.append(violation("compare", "Rule 9", topic,
                                   f"Topic {topic} does not have the parent topic {', '.join(invented)} in Rule 9. "
                                   f"Do not add or change :ParentTopic links."))
    return found


def compare_with_problem(graph, problem):
    """Compare the LLM graph with the given problem (SHACL cannot know what was given).

    Finds: missing books/shelves, invented books/shelves, changed, left out or added attributes.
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

    for book, attributes in books.items():
        if book not in missing_books:
            found += compare_facts(book, "Book", attributes, graph, BOOK_FACTS)

    for shelf, attributes in shelves.items():
        if (EX[shelf], None, None) not in graph:
            given = ", ".join(f"{k} {v}" for k, v in attributes.items())
            found.append(violation("compare", "Given facts", shelf,
                                   f"Shelf {shelf} from the problem is missing. Include every shelf "
                                   f"with its given facts ({given})."))
            continue
        found += compare_facts(shelf, "Shelf", attributes, graph, SHELF_FACTS)

    if "topics" in problem:
        found += compare_topics(graph, problem["topics"])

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


@lru_cache
def rule_shapes(path):
    """The SHACL shapes without the problem: consistency shapes (only Rules 1-9).

    The problem: shapes need the expected graph in the data graph. Without it they report
    every book and shelf as invented, so they are removed for consistency = "python".
    """
    shapes = Graph()
    for triple in load_graph(path):
        shapes.add(triple)
    for shape in {s for s in shapes.subjects() if str(s).startswith(str(PROBLEM))}:
        for triple in list(shapes.cbd(shape)):
            shapes.remove(triple)
    return shapes


def has_consistency_shapes(path):
    return any(str(s).startswith(str(PROBLEM)) for s in load_graph(path).subjects())


def shacl_check(graph, shacl_file, ontology_file, consistency="python"):
    """Validate with the team's SHACL shapes. Returns (violations, report_text)."""
    shapes = load_graph(shacl_file) if consistency == "shacl" else rule_shapes(shacl_file)
    conforms, report, report_text = validate(
        graph, shacl_graph=shapes, ont_graph=load_graph(ontology_file), inference="rdfs")
    found = []
    for result in report.subjects(RDF.type, SH.ValidationResult):
        focus = report.value(result, SH.focusNode)
        path = report.value(result, SH.resultPath)
        shape = report.value(result, SH.sourceShape)
        rule = RULE_BY_PATH.get(path) or RULE_BY_SHAPE.get(shape) or PROBLEM_BY_SHAPE.get(shape) or short(shape)
        message = str(report.value(result, SH.resultMessage) or "").replace(str(EX), "")
        values = sorted(short(v) for v in graph.objects(focus, path)) if isinstance(path, URIRef) else []
        found.append(violation("shacl", rule, short(focus), message, values))
    found.sort(key=lambda v: (v["rule"], v["focus"] or ""))
    return found, report_text


def check(response_text, problem, shacl_file, ontology_file, consistency="python"):
    """Full check of one LLM answer for one problem (see module docstring for the result)."""
    if consistency not in CONSISTENCY_MODES:
        raise ValueError(f"Unknown consistency mode: {consistency!r} (use one of {CONSISTENCY_MODES})")
    if consistency == "shacl" and not has_consistency_shapes(shacl_file):
        raise ValueError(f"consistency = \"shacl\" needs the problem: shapes, but {shacl_file} has none")
    if is_unsolvable_answer(response_text):
        # Rule 8 claim: graded as a solution only if the answer contains a conforming graph
        graph_result = check_graph(response_text, problem, shacl_file, ontology_file, consistency)
        if graph_result["conforms"]:
            return {**graph_result, "unsolvable_claimed": True}
        return {"conforms": False, "unsolvable": True, "unsolvable_claimed": True,
                "violations": [], "raw_report": ""}
    return {**check_graph(response_text, problem, shacl_file, ontology_file, consistency),
            "unsolvable_claimed": False}


def check_graph(response_text, problem, shacl_file, ontology_file, consistency="python"):
    """Check the Turtle graph of an answer (extraction, given facts, SHACL), ignoring UNSOLVABLE."""
    result = {"conforms": False, "unsolvable": False, "violations": [], "raw_report": ""}
    try:
        graph = extract_graph(response_text, problem)
    except Exception as exc:
        error = " ".join(str(exc).split())[:300]
        result["violations"].append(violation("parse", "Turtle syntax", None,
                                              f"Your answer is not valid Turtle: {error}"))
        return result

    if consistency == "python":
        # Given facts in Python, Rules 1-9 in SHACL (the setup of all earlier experiments)
        shacl_violations, result["raw_report"] = shacl_check(graph, shacl_file, ontology_file)
        result["violations"] = compare_with_problem(graph, problem) + shacl_violations
    else:
        # Given facts in SHACL: merge the expected graph built from the problem into the answer
        combined_graph = Graph()
        for triple in graph:
            combined_graph.add(triple)
        for triple in build_expected_graph(problem):
            combined_graph.add(triple)
        result["violations"], result["raw_report"] = shacl_check(
            combined_graph, shacl_file, ontology_file, consistency="shacl")
    result["conforms"] = not result["violations"]
    return result


def print_result(res, answer_name):
    """Print the check result directly (no verbalizer)."""
    print(f"Checked {answer_name}")
    if res["unsolvable"]:
        print("The model answered UNSOLVABLE.")
    elif res["conforms"]:
        print("valid solution" + (" (the answer starts with UNSOLVABLE, but its graph conforms)"
                                  if res.get("unsolvable_claimed") else ""))
    else:
        print(f"invalid solution ({len(res['violations'])} violation(s)):")
        for v in res["violations"]:
            focus = f" {v['focus']}:" if v["focus"] else ""
            print(f"  [{v['rule']}]{focus} {v['message']}")


if __name__ == "__main__":
    cfg = load_config(sys.argv[2] if len(sys.argv) > 2 else DEFAULT_CONFIG)
    inp = cfg["input"]
    answer_file = (Path(sys.argv[1]) if len(sys.argv) > 1
                   else cfg["output"]["dir"] / f"{cfg['llm']['model']}_raw.txt")
    problem = load_problem(inp)
    res = check(answer_file.read_text(encoding="utf-8"), problem, inp["shacl_file"], inp["ontology_file"],
                inp.get("consistency", "python"))
    print_result(res, answer_file.name)
