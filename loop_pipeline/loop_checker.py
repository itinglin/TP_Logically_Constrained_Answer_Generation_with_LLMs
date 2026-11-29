"""Solution checker: LLM reply -> final answer -> Turtle -> given facts -> SHACL validation.

    from loop_pipeline.loop_checker import check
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
    2. graph       otherwise the fenced blocks: the one that mentions most books of the problem
                   is graded, ties go to the later block, so this is the last complete graph and
                   a small snippet before or after it is ignored (see extract_graph_block). It is
                   graded whether it is valid or not: a last complete graph that does not parse
                   is a syntax error, also when an earlier draft was valid.
    3. no format   no final UNSOLVABLE line and no fenced block: the whole reply is parsed as
                   Turtle (pure unfenced Turtle still works); format_followed = False.
    4. empty       a reply without any text is a "Turtle syntax" violation (kind "empty_reply").

CHECKER_VERSION names these grading rules and is logged with every round. Increase it whenever a
change can alter a verdict, so results made with different rules are never compared by accident.

result = {
    "conforms":        True / False,
    "unsolvable":      True if the final answer is UNSOLVABLE (Rule 8),
    "violations":      [{"source": "parse" | "compare" | "shacl", "rule": ..., "focus": ..., "message": ...,
                         "values": [...], "kind": what exactly is wrong, e.g. "missing_books"}],
    "raw_report":      pySHACL report text ("" if SHACL did not run),
    "format_followed": True if the reply ends with UNSOLVABLE or contains a fenced block,
    "graded_block":    "3/4" (third of four fenced blocks), "whole_text", or None for UNSOLVABLE,
}

Command line (checks the given file, or the latest saved answer of the config's model):
    python loop_pipeline/loop_checker.py [answer_file] [config.toml]
"""

import re
import sys
import threading
from functools import lru_cache
from pathlib import Path

from pyshacl import validate
from rdflib import XSD, Graph, Literal, RDF, URIRef

if not __package__:   # run as a script (python loop_pipeline/loop_checker.py): make the repo root importable
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from loop_pipeline.config import CONSISTENCY_MODES  # noqa: E402
from loop_pipeline.expected_graph import build_expected_graph  # noqa: E402
from loop_pipeline.vocab import EX, PROBLEM, SH, ancestors  # noqa: E402

# Grading rules of check(). v1 (not logged): the fenced block with most book/shelf subjects won, and
# blocks that did not parse were skipped, so a valid earlier draft could be graded instead of a broken
# final graph. v2: see extract_graph_block; empty replies are syntax errors; duplicate violations are dropped.
CHECKER_VERSION = "checker_v2"

# Prepended when a model forgets the @prefix lines (later declarations in the answer still win).
DEFAULT_PREFIXES = (
    "@prefix owl: <http://www.w3.org/2002/07/owl#> .\n"
    "@prefix : <http://example.org/bookshelf#> .\n"
    "@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .\n"
    "@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .\n"
    "@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .\n"
)

# Rule numbers as in pipeline_input/rules_{easy,medium,hard}.txt
RULE_BY_PATH = {EX.bookTopic: "Rule 1", EX.storedOn: "Rule 2", EX.capacity: "Rule 4",
                EX.bookSize: "Rule 5", EX.shelfSize: "Rule 5", EX.isRare: "Rule 6", EX.collection: "Rule 6",
                EX.series: "Rule 7", EX.ParentTopic: "Rule 9"}
RULE_BY_SHAPE = {EX.TopicCompatibilityShape: "Rule 3", EX.ShelfCapacityShape: "Rule 4", EX.BookSizeShape: "Rule 5",
                 EX.RareBookShape: "Rule 6", EX.SeriesShape: "Rule 7", EX.SeriesShelfShape: "Rule 7"}
PROBLEM_BY_SHAPE = {
    **dict.fromkeys((PROBLEM.BookTopicMatchShape, PROBLEM.BookSizeMatchShape, PROBLEM.BookRareMatchShape,
                     PROBLEM.BookSeriesMatchShape, PROBLEM.ExpectedBookPresenceShape, PROBLEM.NoInventedBooksShape),
                    "Book Consistency"),
    **dict.fromkeys((PROBLEM.MissingShelvesShape, PROBLEM.NoInventedShelvesShape, PROBLEM.ShelfCapacityMatchShape,
                     PROBLEM.ShelfSizeMatchShape, PROBLEM.ShelfCollectionMatchShape), "Shelf Consistency"),
    PROBLEM.TopicHierarchyShape: "Topic Hierarchy Consistency",
}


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


def violation(source, rule, focus, message, values=(), kind=None):
    """kind says what exactly is wrong (e.g. "missing_books", "changed:size"); it tells apart
    violations that share rule and focus, see answer_generation.violation_keys."""
    return {"source": source, "rule": rule, "focus": focus, "message": message, "values": list(values),
            "kind": kind}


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


# Like FENCE, but keeps the language tag: (tag on its own fence line, turtle/ttl, block text).
TAGGED_FENCE = re.compile(r"```(?:([\w+-]+)[ \t]*(?=\r?\n)|(turtle|ttl))?\s*(.*?)```", re.IGNORECASE | re.DOTALL)
TURTLE_TAGS = ("", "turtle", "ttl")
BLOCK_SELECTIONS = ("final", "most_ids")


def fenced_blocks(text):
    """[(language tag in lower case or "", block text)] of every fenced block."""
    return [((tag or inline_tag).lower(), block.strip()) for tag, inline_tag, block in TAGGED_FENCE.findall(text)]


def extract_graph(text, problem):
    """The graph that is graded (extract_graph_block without the block name)."""
    return extract_graph_block(text, problem)[0]


def extract_graph_block(text, problem, selection="final"):
    """The graph of the final answer and which block it is: (graph, "3/4") or (graph, "whole_text").

    Models often quote a small snippet or an earlier draft in a fenced block before the final
    graph, and sometimes add a snippet after it. So not the first or the last block is graded,
    but the block that mentions most books of the problem; ties go to the later block. Every
    complete graph mentions all books, so this is the last complete graph.

    A block that does not parse still competes when it looks like an answer graph (untagged or
    tagged turtle/ttl, and it contains storedOn): if it wins, its parse error is raised. A broken
    final graph is therefore a syntax error and no longer hides behind a valid earlier draft.
    Other unparsable blocks (prose in a ```text block, a quoted error message) are skipped.

    Blocks without triples (only comments, or the empty block of an inline ```turtle``` mention)
    are never chosen over a parse error: if no block has triples, the last parse error is raised,
    so the feedback names the syntax error instead of "No resource uses the namespace".
    An empty graph is returned only if every block is empty and none fails to parse.
    Without any fenced block the whole text is parsed (with a stray fence line removed).

    selection = "most_ids" is the rule of checker v1 (most book/shelf subjects, unparsable blocks
    skipped); rescore.py uses it to measure what the new rule changes in saved answers.
    """
    if selection not in BLOCK_SELECTIONS:
        raise ValueError(f"Unknown block selection: {selection!r} (use one of {BLOCK_SELECTIONS})")
    fenced = fenced_blocks(text)
    blocks = fenced or [("", extract_turtle(text))]
    name = (lambda index: f"{index + 1}/{len(blocks)}") if fenced else (lambda index: "whole_text")
    if selection == "most_ids":
        graph, index = _most_ids_block([block for _, block in blocks], problem)
        return graph, name(index)

    books = set(problem["books"])
    book_terms = {EX[b] for b in books}
    best = None            # (score, graph or None, parse error or None, index)
    last_error, empty = None, None
    for index, (tag, block) in enumerate(blocks):
        try:
            graph = parse_turtle(block)
        except Exception as exc:  # keep the last parse error for the feedback
            last_error = exc
            if not (fenced and tag in TURTLE_TAGS and "storedOn" in block):
                continue
            candidate = (len(books & set(re.findall(r"[A-Za-z_]\w*", block))), None, exc, index)
        else:
            if not len(graph):
                empty = (graph, index)
                continue
            mentioned = set(graph.subjects()) | set(graph.objects())
            candidate = (len(book_terms & mentioned), graph, None, index)
        if best is None or candidate[0] >= best[0]:
            best = candidate
    if best is None:
        if last_error is not None:
            raise last_error
        return empty[0], name(empty[1])
    if best[1] is None:
        raise best[2]
    return best[1], name(best[3])


def _most_ids_block(blocks, problem):
    """Block choice of checker v1: most book/shelf subjects, ties to the later block."""
    ids = {EX[i] for i in (*problem["books"], *problem["shelves"])}
    best, best_score, best_index, error, empty, empty_index = None, -1, None, None, None, None
    for index, block in enumerate(blocks):
        try:
            graph = parse_turtle(block)
        except Exception as exc:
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
    return (best, best_index) if best is not None else (empty, empty_index)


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
                                       f"{written}. Do not change given facts.", kind=f"changed:{key}"))
            elif not actual and key not in REQUIRED_KEYS:
                found.append(violation("compare", "Given facts", item,
                                       f"{kind} {item} has {key} {value} in the problem, but your answer "
                                       f"leaves it out. Include every given fact.", kind=f"omitted:{key}"))
        elif {str(a) for a in actual} - ({str(default)} if default is not None else set()):
            found.append(violation("compare", "Given facts", item,
                                   f"{kind} {item} has no {key} in the problem, but you wrote "
                                   f"{written}. Do not add facts that are not given.", kind=f"added:{key}"))
    return found


# problem attribute -> (property, value that is assumed when the attribute is not given)
BOOK_FACTS = {"topic": (EX.bookTopic, None), "size": (EX.bookSize, EX.Normal),
              "rare": (EX.isRare, Literal(False)), "series": (EX.series, None)}
SHELF_FACTS = {"capacity": (EX.capacity, None), "size": (EX.shelfSize, EX.Normal),
               "collection": (EX.collection, EX.General)}
REQUIRED_KEYS = ("topic", "capacity")  # missing values are reported by SHACL (Rules 1 and 4)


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
                                   f"answer leaves it out. Include every :ParentTopic link of Rule 9.",
                                   kind="missing_parent"))

    for topic, parents in sorted(written.items()):
        invented = sorted(parents - ancestors(topic, topics))
        if invented:
            found.append(violation("compare", "Rule 9", topic,
                                   f"Topic {topic} does not have the parent topic {', '.join(invented)} in Rule 9. "
                                   f"Do not add or change :ParentTopic links.", kind="invented_parent"))
    return found


def compare_with_problem(graph, problem):
    """Compare the LLM graph with the given problem (SHACL cannot know what was given).

    Finds: missing books/shelves, invented books/shelves, changed, left out or added attributes.
    """
    if not any(str(s).startswith(str(EX)) for s in graph.subjects()):
        return [violation("compare", "Given facts", None,
                          f"No resource uses the namespace {EX}. Use exactly this namespace.", kind="namespace")]

    found = []
    books, shelves = problem["books"], problem["shelves"]

    missing_books = [b for b in books if (EX[b], None, None) not in graph]
    if missing_books:
        found.append(violation("compare", "Given facts", None,
                               f"Books from the problem are missing: {', '.join(missing_books)}. "
                               f"Include every book with exactly these IDs.", kind="missing_books"))

    for book, attributes in books.items():
        if book not in missing_books:
            found += compare_facts(book, "Book", attributes, graph, BOOK_FACTS)

    for shelf, attributes in shelves.items():
        if (EX[shelf], None, None) not in graph:
            given = ", ".join(f"{k} {v}" for k, v in attributes.items())
            found.append(violation("compare", "Given facts", shelf,
                                   f"Shelf {shelf} from the problem is missing. Include every shelf "
                                   f"with its given facts ({given}).", kind="missing_shelf"))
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
                               f"Do not invent or rename books.", kind="unknown_books"))
    if unknown_shelves:
        found.append(violation("compare", "Given facts", None,
                               f"These are not shelves of this problem: {', '.join(unknown_shelves)}. "
                               f"Available shelves: {', '.join(shelves)}.", kind="unknown_shelves"))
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
    found = {}
    for result in report.subjects(RDF.type, SH.ValidationResult):
        focus = report.value(result, SH.focusNode)
        path = report.value(result, SH.resultPath)
        shape = report.value(result, SH.sourceShape)
        component = report.value(result, SH.sourceConstraintComponent)
        rule = RULE_BY_PATH.get(path) or RULE_BY_SHAPE.get(shape) or PROBLEM_BY_SHAPE.get(shape) or short(shape)
        message = str(report.value(result, SH.resultMessage) or "").replace(str(EX), "")
        values = sorted(short(v) for v in graph.objects(focus, path)) if isinstance(path, URIRef) else []
        kind = str(component).replace(str(SH), "") if component is not None else None
        # Two constraints of one property shape share one sh:message (datatype and minInclusive of
        # :capacity). The model reads one sentence, so it counts as one violation; the kinds are joined.
        key = (rule, short(focus), message)
        if key in found:
            kinds = {k for k in [*(found[key]["kind"] or "").split("+"), kind or ""] if k}
            found[key]["kind"] = "+".join(sorted(kinds)) or None
        else:
            found[key] = violation("shacl", rule, short(focus), message, values, kind)
    return sorted(found.values(), key=lambda v: (v["rule"], v["focus"] or "", v["message"])), report_text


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


def check_graph(response_text, problem, shacl_file, ontology_file, consistency="python", selection="final"):
    """Check the Turtle graph of an answer (extraction, given facts, SHACL), ignoring UNSOLVABLE.

    selection: which fenced block is graded, see extract_graph_block ("most_ids" = checker v1, for rescore.py).
    """
    result = {"conforms": False, "unsolvable": False, "violations": [], "raw_report": "",
              "format_followed": FENCE.search(response_text) is not None, "graded_block": None}
    if not response_text.strip():
        # typical for a reasoning model that used up its output tokens (finish_reason = "length")
        result["violations"].append(violation(
            "parse", "Turtle syntax", None,
            "Your reply was empty. Reply with the complete graph in a ```turtle block, or with a last line "
            "containing only UNSOLVABLE.", kind="empty_reply"))
        return result
    try:
        graph, result["graded_block"] = extract_graph_block(response_text, problem, selection)
    except Exception as exc:
        error = " ".join(str(exc).split())[:300]
        result["violations"].append(violation("parse", "Turtle syntax", None,
                                              f"Your answer is not valid Turtle: {error}", kind="syntax"))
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
    from loop_pipeline.answer_generation import DEFAULT_CONFIG, load_problem
    from loop_pipeline.config import load_config

    cfg = load_config(sys.argv[2] if len(sys.argv) > 2 else DEFAULT_CONFIG)
    inp = cfg["input"]
    answer_file = (Path(sys.argv[1]) if len(sys.argv) > 1
                   else cfg["output"]["dir"] / f"{cfg['llm']['model']}_raw.txt")
    problem = load_problem(inp)
    res = check(answer_file.read_text(encoding="utf-8"), problem, inp["shacl_file"], inp["ontology_file"],
                inp.get("consistency", "python"))
    print_result(res, answer_file.name)
