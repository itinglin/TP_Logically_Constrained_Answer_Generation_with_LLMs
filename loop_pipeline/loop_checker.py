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

Final answer (prompt version final_answer_v1, see answer_generation.OUTPUT_FORMAT): the model may
reason first; only the end of the reply is graded.
    1. UNSOLVABLE  the last non-empty line is exactly UNSOLVABLE (ignoring case, Markdown emphasis,
                   a trailing period and fence-only lines), see claims_unsolvable. Earlier graphs
                   are ignored.
    2. graph       otherwise the fenced blocks: the one that covers most books/shelves of the
                   problem is graded, ties go to the later block, so this is the last complete
                   graph (see extract_graph). It is graded whether it is valid or not.
    3. no format   no final UNSOLVABLE line and no fenced block: the whole reply is parsed as
                   Turtle (pure unfenced Turtle still works); format_followed = False.

result = {
    "conforms":        True / False,
    "unsolvable":      True if the final answer is UNSOLVABLE (Rule 8),
    "violations":      [{"source": "parse" | "compare" | "shacl", "rule": ..., "focus": ..., "message": ..., "values": [...]}],
    "raw_report":      pySHACL report text ("" if SHACL did not run),
    "format_followed": True if the reply ends with UNSOLVABLE or contains a fenced block,
    "graded_block":    "3/4" (third of four fenced blocks), "whole_text", or None for UNSOLVABLE,
}

Command line (checks the given file, or the latest saved answer of the config's model):
    python max_pipeline/max_checker.py [answer_file] [config.toml]
"""

import re
import sys
import threading
from functools import lru_cache
from pathlib import Path

from pyshacl import validate
from rdflib import XSD, Graph, Literal, Namespace, RDF, URIRef

if __package__:
    from .answer_generation import DEFAULT_CONFIG, load_config, load_problem
    from .expected_graph import build_expected_graph
else:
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
    """First fenced block, or the whole text with a stray fence line removed.

    Old extraction: experiments/e4_analysis.py uses it for runs of the old output format; check()
    uses it only for the whole-text fallback when an answer has no fenced block.
    """
    match = re.search(r"```(?:turtle|ttl)?\s*(.*?)```", text, flags=re.IGNORECASE | re.DOTALL)
    if match:
        return match.group(1).strip()
    # a single unmatched fence (only an opening or only a closing ```): drop the fence line
    return re.sub(r"^[ \t]*```[A-Za-z]*[ \t]*$", "", text, flags=re.MULTILINE).strip()


def is_unsolvable_answer(text):
    """Leading UNSOLVABLE keyword, ignoring an optional Markdown fence and emphasis.

    Old output format (git tag turtle-only-format): only experiments/e4_analysis.py uses it, to
    analyse runs made with that format. The checker and the loop use claims_unsolvable.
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
FENCE_LINE = re.compile(r"`{3,}[\w+-]*")   # a line that is only a fence marker, e.g. ``` or ```text


def claims_unsolvable(text):
    """True if the final answer is UNSOLVABLE: the last non-empty line is exactly UNSOLVABLE.

    Case, surrounding Markdown emphasis or backticks and a trailing period are ignored, and so are
    fence-only lines (a model may put the word in a ```text block). "UNSOLVABLE: reason" or
    "The problem is UNSOLVABLE" as the last line are not a claim: the prompt asks for the word alone.
    """
    lines = [line.strip() for line in text.splitlines()]
    lines = [line for line in lines if line and not FENCE_LINE.fullmatch(line)]
    if not lines:
        return False
    word = lines[-1].strip("*_` \t").rstrip(".").strip("*_` \t")
    return word.upper() == "UNSOLVABLE"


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
    return extract_graph_block(text, problem)[0]


def extract_graph_block(text, problem, *, namespace=EX, parse=parse_turtle):
    """extract_graph, plus which block was chosen: (graph, "3/4") or (graph, "whole_text").

    Every complete graph (all books and shelves of the problem) has the maximum score, so the
    rule "most books/shelves, ties to the later block" grades the last complete graph.
    """
    fenced = [b.strip() for b in FENCE.findall(text)]
    blocks = fenced or [extract_turtle(text)]
    ids = {namespace[i] for i in (*problem["books"], *problem["shelves"])}
    best, best_score, best_index, error, empty, empty_index = None, -1, None, None, None, None
    for index, block in enumerate(blocks):
        try:
            graph = parse(block)
        except Exception as exc:  # keep the last parse error for the feedback
            error = exc
            continue
        if not len(graph):
            empty, empty_index = graph, index
            continue
        score = len(ids & set(graph.subjects()))
        if score >= best_score:
            best, best_score, best_index = graph, score, index
    if best is None and error is not None:
        raise error
    graph, index = (best, best_index) if best is not None else (empty, empty_index)
    return graph, (f"{index + 1}/{len(blocks)}" if fenced else "whole_text")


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


class ShaclRuntimeError(RuntimeError):
    """pySHACL could not run the shapes on the data (e.g. a SPARQL constraint it cannot execute)."""


def shacl_check(graph, shacl_file, ontology_file, consistency="python"):
    """Validate with the team's SHACL shapes. Returns (violations, report_text).

    Raises ShaclRuntimeError when pySHACL cannot run the shapes (it then returns a failure object
    instead of a report graph); the caller decides how to report it.
    """
    shapes = load_graph(shacl_file) if consistency == "shacl" else rule_shapes(shacl_file)
    try:
        conforms, report, report_text = validate(
            graph, shacl_graph=shapes, ont_graph=load_graph(ontology_file), inference="rdfs")
    except Exception as exc:
        raise ShaclRuntimeError(" ".join(str(exc).split())[:400]) from exc
    if not hasattr(report, "subjects"):
        raise ShaclRuntimeError(" ".join(str(getattr(report, "message", report)).split())[:400])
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


CHECK_LOCK = threading.Lock()


def check(response_text, problem, shacl_file, ontology_file, consistency="python"):
    """Full check of one LLM answer for one problem (see module docstring for the result).

    Thread-safe: run_batch --parallel checks answers of several models at the same time, and the
    shapes and ontology graphs are cached and shared (load_graph). Checks run one at a time; at
    about 0.3 s per answer this costs nothing compared with the LLM calls.
    """
    with CHECK_LOCK:
        return _check(response_text, problem, shacl_file, ontology_file, consistency)


def _check(response_text, problem, shacl_file, ontology_file, consistency):
    if consistency not in CONSISTENCY_MODES:
        raise ValueError(f"Unknown consistency mode: {consistency!r} (use one of {CONSISTENCY_MODES})")
    if consistency == "shacl" and not has_consistency_shapes(shacl_file):
        raise ValueError(f"consistency = \"shacl\" needs the problem: shapes, but {shacl_file} has none")
    if claims_unsolvable(response_text):   # Rule 8: the final answer is UNSOLVABLE
        return {"conforms": False, "unsolvable": True, "violations": [], "raw_report": "",
                "format_followed": True, "graded_block": None}
    return check_graph(response_text, problem, shacl_file, ontology_file, consistency)


def parse_answer_graph(response_text, problem, *, namespace=EX, parse=parse_turtle):
    """Extract the answer graph and initialize the checker result, including any parse violation."""
    result = {"conforms": False, "unsolvable": False, "violations": [], "raw_report": "",
              "format_followed": FENCE.search(response_text) is not None, "graded_block": None}
    try:
        graph, result["graded_block"] = extract_graph_block(response_text, problem, namespace=namespace, parse=parse)
    except Exception as exc:
        error = " ".join(str(exc).split())[:300]
        result["violations"].append(violation("parse", "Turtle syntax", None,
                                              f"Your answer is not valid Turtle: {error}"))
        return None, result

    return graph, result


def check_graph(response_text, problem, shacl_file, ontology_file, consistency="python"):
    """Check the Turtle graph of an answer (extraction, given facts, SHACL), ignoring UNSOLVABLE."""
    graph, result = parse_answer_graph(response_text, problem)
    if graph is None:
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
        return
    if res.get("format_followed") is False:
        print("The reply does not end with a final answer (no fenced block, no final UNSOLVABLE line); "
              "the whole reply was checked as Turtle.")
    elif res.get("graded_block"):
        print(f"Graded fenced block {res['graded_block']}.")
    if res["conforms"]:
        print("valid solution")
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
