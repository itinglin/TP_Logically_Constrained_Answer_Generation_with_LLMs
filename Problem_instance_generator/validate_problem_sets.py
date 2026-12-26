"""Check the six committed text variants against the original Hard instances.

This offline audit understands the templates used in Problem Sets. It is not a
general natural-language parser or a Loop 2 input loader. Only the standard
library and the existing instance generator and solver are needed.
"""

import argparse
import json
import re
from collections import Counter
from pathlib import Path

try:
    from .generate_instances import load_csv, to_problem
    from .solver import check_assignment, solve
except ImportError:
    from generate_instances import load_csv, to_problem
    from solver import check_assignment, solve


ROOT = Path(__file__).resolve().parents[1]
VARIANTS = {
    "pv1": "Problem Set Variant 1",
    "pv2a": "Problem Set Variant 2a",
    "pv2b": "Problem Set Variant 2b",
    "pv2c": "Problem Set Variant 2c",
    "pv3a": "Problem Set Variant 3a",
    "pv3b": "Problem Set Variant 3b",
}
SOURCE = ROOT / "Problem_instance_generator/generated_data/hard_instances.csv"
# Problem sets that Loop 2 can read: source CSV (facts and gold), text folder and available wordings.
#   dev     : the 20 Hard problems used while building the pipeline (six hand-written wordings)
#   heldout : new problems for the final evaluation (generate_heldout_set.py, render_problem_texts.py)
DATASETS = {
    "dev": {"source": SOURCE, "problem_sets": ROOT / "Problem Sets", "variants": tuple(VARIANTS)},
    "heldout": {"source": ROOT / "Problem_instance_generator/generated_data/heldout_instances.csv",
                "problem_sets": ROOT / "Problem Sets Heldout", "variants": ("pv1", "pv2a", "pv3b")},
    # pilot: throw-away problems to choose the size of a new tier before it is drawn for the held-out set
    "pilot": {"source": ROOT / "Problem_instance_generator/generated_data/pilot_instances.csv",
              "problem_sets": ROOT / "Problem Sets Pilot", "variants": ("pv1", "pv2a", "pv3b")},
    # final: the problems of the pipeline test plan (generate_final_set.py), two thirds solvable
    "final": {"source": ROOT / "Problem_instance_generator/generated_data/final_instances.csv",
              "problem_sets": ROOT / "Problem Sets Final", "variants": ("pv1", "pv3b")},
}
CASE_ID = r"(?:hard|ho|pi|fi)_\d{3}"


def require(condition, message):
    if not condition:
        raise ValueError(message)


def match(pattern, text):
    result = re.fullmatch(pattern, text)
    require(result is not None, f"Unsupported or malformed text: {text!r}")
    return result


def add(items, item_id, attributes):
    require(item_id not in items, f"Duplicate item: {item_id}")
    items[item_id] = attributes


def normalize(problem):
    """Compare rule semantics while allowing explicit or omitted defaults."""
    return {
        "books": {key: {"size": "Normal", "rare": False, **value}
                  for key, value in problem["books"].items()},
        "shelves": {key: {"size": "Normal", "collection": "General", **value}
                    for key, value in problem["shelves"].items()},
    }


def parse_items(lines, kind):
    items = {}
    allowed = {"topic", "size", "rare", "series"} if kind == "books" else {"capacity", "size", "collection"}
    for line in lines:
        item_id, body = match(r"- ([BS]\d+): (.+)", line).groups()
        require(item_id.startswith("B" if kind == "books" else "S"), f"Wrong item section: {line}")
        attributes = {}
        for part in body.split(", "):
            key, value = match(r"(\w+) (\w+)", part).groups()
            require(key in allowed and key not in attributes, f"Invalid or duplicate attribute: {part}")
            if key == "capacity":
                require(value.isdecimal(), f"Invalid capacity: {value}")
                value = int(value)
            elif key == "rare":
                require(value in ("true", "false"), f"Invalid rare flag: {value}")
                value = value == "true"
            elif key == "size":
                values = ("Normal", "Large") if kind == "books" else ("Normal", "Oversized")
                require(value in values, f"Invalid size: {value}")
            elif key == "collection":
                require(value in ("General", "Special"), f"Invalid collection: {value}")
            elif key == "series":
                match(r"Series\d+", value)
            attributes[key] = value
        require(("topic" if kind == "books" else "capacity") in attributes, f"Missing required attribute: {line}")
        add(items, item_id, attributes)
    return items


def bracket_attributes(topic, flags):
    attributes = {"topic": topic}
    seen = set()
    for flag in flags.split(", ") if flags else []:
        require(flag not in seen, f"Duplicate flag: {flag}")
        seen.add(flag)
        if flag == "Large":
            attributes["size"] = "Large"
        elif flag == "rare":
            attributes["rare"] = True
        else:
            match(r"Series\d+", flag)
            require("series" not in attributes, "Multiple series for one book")
            attributes["series"] = flag
    return attributes


def parse_structured(text, variant):
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    require(lines and lines[0] == "Books:", "Missing Books heading")
    require(lines.count("Books:") == 1 and lines.count("Shelves:") == 1, "Expected one Books and one Shelves heading")
    divider = lines.index("Shelves:")
    shelves = parse_items(lines[divider + 1:], "shelves")
    if variant in ("pv1", "pv2a"):
        return {"books": parse_items(lines[1:divider], "books"), "shelves": shelves}

    books, topics = {}, set()
    for line in lines[1:divider]:
        topic, body = match(r"(\w+): (.+)", line).groups()
        require(topic not in topics, f"Duplicate topic group: {topic}")
        topics.add(topic)
        for item in re.split(r", (?=[^\]]*(?:\[|$))", body):
            pattern = r"(\d+) books?(?: \[([^\]]+)\])?" if variant == "pv2c" else r"(B\d+)(?: \[([^\]]+)\])?"
            item_id, flags = match(pattern, item).groups()
            attributes = bracket_attributes(topic, flags)
            if variant == "pv2c":
                count = int(item_id)
                require(count > 0, "Book counts must be positive")
                for _ in range(count):
                    books[f"anonymous_{len(books) + 1}"] = dict(attributes)
            else:
                add(books, item_id, attributes)
    return {"books": books, "shelves": shelves}


def parse_ids(text):
    match(r"B\d+(?:(?:, |,? and )B\d+)*", text)
    ids = re.findall(r"B\d+", text)
    require(len(set(ids)) == len(ids), f"Repeated book ID: {text}")
    return ids


def parenthetical_books(text, shared):
    books = {}
    for part in re.split(r", (?=B\d+ \()", text):
        item_id, topic, large = match(r"(B\d+) \((\w+)(, large)?\)", part).groups()
        attributes = {"topic": topic, **shared}
        if large:
            attributes["size"] = "Large"
        add(books, item_id, attributes)
    return books


def parse_natural_books(line):
    """Read the finite sentence patterns used in the committed PV3b files."""
    if " — " not in line and " is a large" not in line:
        # One series book that is neither large nor rare (render_problem_texts.py)
        item_id, topic, series = match(r"(B\d+) is an? (\w+) book in (Series\d+)\.", line).groups()
        return {item_id: {"topic": topic, "series": series}}
    if " — " not in line:
        item_id, rare, topic, series = match(
            r"(B\d+) is a large(, rare)? (\w+) book(?: in (Series\d+))?\.", line
        ).groups()
        attributes = {"topic": topic, "size": "Large", "rare": bool(rare)}
        if series:
            attributes["series"] = series
        return {item_id: attributes}

    if line.startswith("The remaining book — "):
        body = match(r"The remaining book — (B\d+ \(\w+\)) — is standard\.", line).group(1)
        return parenthetical_books(body, {})
    if line.startswith("The remaining books — "):
        body = match(r"The remaining books — (.+) — are standard\.", line).group(1)
        return parenthetical_books(body, {})

    left, right = match(r"(.+) — (.+)\.", line).groups()
    single = re.fullmatch(r"(B\d+) is rare", left)
    if single:
        topic, series = match(r"it covers (\w+)(?: and belongs to (Series\d+))?", right).groups()
        attributes = {"topic": topic, "rare": True}
        if series:
            attributes["series"] = series
        return {single.group(1): attributes}

    rare_group = re.fullmatch(r"(.+) are rare(?: (Series\d+) books)?", left)
    if rare_group:
        listed_ids, series = rare_group.groups()
        books = {}
        for part in re.split(r",? and |, ", right):
            item_id, topic = match(r"(B\d+) covers (\w+)", part).groups()
            attributes = {"topic": topic, "rare": True}
            if series:
                attributes["series"] = series
            add(books, item_id, attributes)
    else:
        listed_ids, series = match(r"(.+) are (Series\d+) books", left).groups()
        books = parenthetical_books(right, {"series": series})
    require(parse_ids(listed_ids) == list(books), "Book IDs in the sentence and its details disagree")
    return books


def parse_prose(text, variant):
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    require(bool(lines), "Empty problem text")
    n_books, n_shelves = map(int, match(r"There are (\d+) books and (\d+) shelves\.", lines[0]).groups())
    problem = {"books": {}, "shelves": {}}
    shelves_started = False
    for line in lines[1:]:
        if line.startswith(("Shelf ", "S")):
            shelves_started = True
            if variant == "pv3a":
                item_id, capacity, oversized, collection = match(
                    r"Shelf (S\d+) has a capacity of (\d+)(,? (?:and )?is oversized)?"
                    r"(?:,? and belongs to the (General|Special) collection)?\.", line
                ).groups()
            else:
                simple = re.fullmatch(r"(S\d+) has capacity (\d+)\.", line)
                if simple:
                    item_id, capacity = simple.groups()
                    oversized = collection = None
                else:
                    item_id, oversized, collection, capacity = match(
                        r"(S\d+) is (?:a|an) (oversized )?(?:(General|Special) )?shelf with capacity (\d+)\.", line
                    ).groups()
            attributes = {"capacity": int(capacity)}
            if oversized:
                attributes["size"] = "Oversized"
            if collection:
                attributes["collection"] = collection
            add(problem["shelves"], item_id, attributes)
        else:
            require(not shelves_started, "Book sentence after shelf sentences")
            if variant == "pv3a":
                item_id, topic, size, rare, series = match(
                    r"Book (B\d+) covers (\w+), is (normal-sized|large), (?:and )?is (not rare|rare)"
                    r"(?:, and belongs to (Series\d+))?\.", line
                ).groups()
                attributes = {"topic": topic, "size": "Large" if size == "large" else "Normal", "rare": rare == "rare"}
                if series:
                    attributes["series"] = series
                books = {item_id: attributes}
            else:
                books = parse_natural_books(line)
            for item_id, attributes in books.items():
                add(problem["books"], item_id, attributes)
    require(len(problem["books"]) == n_books and len(problem["shelves"]) == n_shelves,
            "Declared book or shelf count does not match the listed items")
    return problem


def validate_text(text, variant, expected):
    """Return parsed facts, or raise ValueError when a text changes facts or uses an unknown template."""
    require(variant in VARIANTS, f"Unknown variant: {variant}")
    parsed = parse_structured(text, variant) if variant in ("pv1", "pv2a", "pv2b", "pv2c") else parse_prose(text, variant)
    actual, gold = normalize(parsed), normalize(expected)
    require(actual["shelves"] == gold["shelves"], "Shelf IDs, capacities, sizes or collections differ from the source")
    if variant == "pv2c":
        def profiles(books):
            return Counter(tuple(sorted(book.items())) for book in books.values())
        require(profiles(actual["books"]) == profiles(gold["books"]),
                "Anonymous book counts or attributes differ from the source")
    else:
        require(actual["books"] == gold["books"], "Book IDs, topics, sizes, rare flags or series differ from the source")
    return parsed


def audit(problem_sets=ROOT / "Problem Sets", source=SOURCE, variants=tuple(VARIANTS)):
    """Validate file coverage, semantic equivalence and solver ground truth for the given wordings."""
    problem_sets, source = Path(problem_sets), Path(source)
    rows = load_csv(source)
    require(bool(rows), "The source dataset is empty")
    require(all(row["difficulty"] == "Hard" for row in rows), "Expected a Hard source dataset")
    ids = [row["case_id"] for row in rows]
    require(len(set(ids)) == len(ids), "Duplicate source case IDs")
    report = {"source": source.name, "base_cases": len(rows),
              "solvable": sum(row["solvable"] for row in rows), "unsolvable": sum(not row["solvable"] for row in rows),
              "source_labels_checked": 0, "source_errors": [], "variants": {}, "passed": False}
    for row in rows:
        try:
            match(CASE_ID, row["case_id"])
            expected = to_problem(row)
            require(len(expected["books"]) == row["n_books"] == len(row["books"]), "Source book count or IDs disagree")
            require(len(expected["shelves"]) == row["n_shelves"] == len(row["shelves"]), "Source shelf count or IDs disagree")
            require((solve(expected) is not None) == row["solvable"], "Solver disagrees with the stored solvability label")
            if row["solvable"]:
                require(set(row["solution"]) == set(expected["books"]), "Stored solution must assign exactly the given books")
                require(not check_assignment(expected, row["solution"]), "The stored solution violates the rules")
            else:
                require(not row["solution"], "An unsolvable source case has a stored solution")
            report["source_labels_checked"] += 1
        except ValueError as exc:
            report["source_errors"].append({"case_id": row["case_id"], "error": str(exc)})

    for variant in variants:
        folder = VARIANTS[variant]
        directory = problem_sets / folder
        expected_files = {f"problem_{row['case_id'].split('_')[1]}_{variant}.txt": row for row in rows}
        result = {"expected": len(rows), "checked": 0, "passed": 0, "errors": []}
        for filename, row in expected_files.items():
            path = directory / filename
            if not path.is_file():
                result["errors"].append({"file": filename, "error": "Missing problem file"})
                continue
            result["checked"] += 1
            try:
                validate_text(path.read_text(encoding="utf-8"), variant, to_problem(row))
                result["passed"] += 1
            except ValueError as exc:
                result["errors"].append({"file": filename, "error": str(exc)})
        for path in sorted(directory.glob("*.txt")):
            if path.name not in expected_files:
                result["errors"].append({"file": path.name, "error": "Unexpected problem file"})
        report["variants"][variant] = result
    report["passed"] = not report["source_errors"] and all(not result["errors"] for result in report["variants"].values())
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dataset", choices=tuple(DATASETS), default="dev",
                        help="dev (default): Problem Sets/ and hard_instances.csv; heldout: Problem Sets Heldout/ "
                             "and heldout_instances.csv (wordings pv1, pv2a, pv3b)")
    parser.add_argument("--problem-sets", type=Path, help="Override the text folder of the dataset")
    parser.add_argument("--source", type=Path, help="Override the source CSV of the dataset")
    parser.add_argument("--variants", nargs="+", choices=tuple(VARIANTS),
                        help="Wordings to audit (default: all wordings of the dataset)")
    parser.add_argument("--report", type=Path, help="Write the audit result as JSON")
    args = parser.parse_args()
    try:
        dataset = DATASETS[args.dataset]
        report = audit(args.problem_sets or dataset["problem_sets"], args.source or dataset["source"],
                       tuple(args.variants or dataset["variants"]))
    except (OSError, ValueError, KeyError, TypeError) as exc:
        parser.exit(1, f"Audit failed: {exc}\n")
    if args.report:
        args.report.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(f"Source: {report['base_cases']} Hard cases ({report['solvable']} solvable, {report['unsolvable']} unsolvable)")
    print(f"Solver labels and stored solutions checked: {report['source_labels_checked']}/{report['base_cases']}")
    for error in report["source_errors"]:
        print(f"  FAIL {error['case_id']}: {error['error']}")
    for variant, result in report["variants"].items():
        print(f"{variant}: {result['passed']}/{result['expected']} equivalent texts")
        for error in result["errors"]:
            print(f"  FAIL {error['file']}: {error['error']}")
    print("PASS" if report["passed"] else "FAIL")
    return 0 if report["passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
