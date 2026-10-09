
import os
import csv
import re
from pathlib import Path

from openai import OpenAI
from rdflib import Graph, Namespace, RDF, Literal, XSD
from pyshacl import validate


# ============================================================
# CONFIGURATION
# ============================================================

BASE_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = BASE_DIR / "results" / "problem3"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

SOLUTION_DIR = BASE_DIR / "solution Checker"
SHACL_FILE = SOLUTION_DIR / "shacl.ttl"
ONTOLOGY_FILE = SOLUTION_DIR / "ontology_owl.ttl"

MODELS = [
    "gemma4-26b",
    "llama-3.3-70b",
    "ministral-3-14b",
    "qwen3.5-122b",
    "qwen3.6-36b",
]

EX = Namespace("http://example.org/bookshelf#")
SH = Namespace("http://www.w3.org/ns/shacl#")

client = OpenAI(
    base_url="https://maki.uni-mannheim.de/v1",
    api_key=os.environ["MAKI_API_KEY"],
)


# ============================================================
# PROBLEM DEFINITION
# ============================================================

TOPICS = {
    "Biology": range(1, 8),
    "Chemistry": range(8, 15),
    "Physics": range(15, 22),
    "ComputerScience": range(22, 29),
    "Mathematics": range(29, 36),
    "History": range(36, 43),
}

SHELVES = [
    ("S1", "Biology", 3),
    ("S2", "Biology", 4),
    ("S3", "Chemistry", 4),
    ("S4", "Chemistry", 3),
    ("S5", "Physics", 3),
    ("S6", "Physics", 4),
    ("S7", "ComputerScience", 4),
    ("S8", "ComputerScience", 3),
    ("S9", "Mathematics", 3),
    ("S10", "Mathematics", 4),
    ("S11", "History", 4),
    ("S12", "History", 3),
]

book_lines = [
    f"- B{i}: {topic}"
    for topic, ids in TOPICS.items()
    for i in ids
]

shelf_lines = [
    f"- {shelf}: {topic}, capacity {capacity}"
    for shelf, topic, capacity in SHELVES
]

PROMPT = f"""
You are responsible for organizing a university library.

Assign 42 books to 12 shelves while satisfying every rule.

BOOKS AND TOPICS
{chr(10).join(book_lines)}

SHELVES, TOPICS, AND CAPACITIES
{chr(10).join(shelf_lines)}

RULES
1. Every book must have exactly one topic.
2. Every book must be assigned to exactly one shelf.
3. A book's topic must match its shelf's topic.
4. No shelf may contain more books than its capacity.
5. Every shelf must have exactly one topic.
6. Every shelf must have exactly one integer capacity.
7. Include all 42 books and all 12 shelves.
8. Do not invent books, shelves, topics, or capacities.

RDF REQUIREMENTS
Use exactly this namespace:
http://example.org/bookshelf#

Use these properties:
:bookTopic for book topics.
:shelfTopic for shelf topics.
:storedOn for book-to-shelf assignments.
:capacity for shelf capacities.

Declare every book as :Book, every shelf as :Shelf,
and every topic as :Topic, using 'a' or rdf:type.

Return only a complete RDF graph in Turtle syntax.
Do not use Markdown fences or explanatory text.
Check every assignment and shelf capacity before responding.
"""


# ============================================================
# HELPER FUNCTIONS
# ============================================================

def extract_turtle(text):
    """Remove Markdown fences if the model returns them."""
    match = re.search(
        r"```(?:turtle|ttl)?\s*(.*?)```",
        text,
        flags=re.IGNORECASE | re.DOTALL,
    )
    return match.group(1).strip() if match else text.strip()


def get_shacl_messages(report_graph):
    return sorted({
        str(message)
        for message in report_graph.objects(None, SH.resultMessage)
    })


def check_solution(graph):
    """Check the eight problem rules independently of SHACL."""
    errors = []

    expected_books = {EX[f"B{i}"] for i in range(1, 43)}
    expected_shelves = {EX[f"S{i}"] for i in range(1, 13)}
    expected_topics = {EX[name] for name in TOPICS}

    declared_books = set(graph.subjects(RDF.type, EX.Book))
    declared_shelves = set(graph.subjects(RDF.type, EX.Shelf))
    declared_topics = set(graph.subjects(RDF.type, EX.Topic))

    # Rule 7: every expected resource is declared.
    for resource in sorted(expected_books - declared_books, key=str):
        errors.append(f"Missing or untyped book: {resource}")

    for resource in sorted(expected_shelves - declared_shelves, key=str):
        errors.append(f"Missing or untyped shelf: {resource}")

    for resource in sorted(expected_topics - declared_topics, key=str):
        errors.append(f"Missing or untyped topic: {resource}")

    # Rule 8: no additional resources of these classes.
    for resource in sorted(declared_books - expected_books, key=str):
        errors.append(f"Unexpected book: {resource}")

    for resource in sorted(declared_shelves - expected_shelves, key=str):
        errors.append(f"Unexpected shelf: {resource}")

    for resource in sorted(declared_topics - expected_topics, key=str):
        errors.append(f"Unexpected topic: {resource}")

    expected_book_topics = {}
    for topic_name, ids in TOPICS.items():
        for i in ids:
            expected_book_topics[EX[f"B{i}"]] = EX[topic_name]

    expected_shelf_topics = {
        EX[shelf]: EX[topic]
        for shelf, topic, _ in SHELVES
    }
    expected_capacities = {
        EX[shelf]: capacity
        for shelf, _, capacity in SHELVES
    }

    # Rules 1 and 2: exactly one topic and shelf per book.
    assignments = {}

    for book in sorted(expected_books, key=str):
        topics = list(graph.objects(book, EX.bookTopic))
        shelves = list(graph.objects(book, EX.storedOn))

        if len(topics) != 1:
            errors.append(
                f"{book}: expected exactly one bookTopic; found {len(topics)}"
            )
        elif topics[0] != expected_book_topics[book]:
            errors.append(
                f"{book}: expected topic {expected_book_topics[book]}, "
                f"found {topics[0]}"
            )

        if len(shelves) != 1:
            errors.append(
                f"{book}: expected exactly one storedOn; found {len(shelves)}"
            )
        else:
            assignments[book] = shelves[0]

    # Rules 3, 5, and 6: topic consistency and shelf properties.
    for book, shelf in assignments.items():
        book_topics = list(graph.objects(book, EX.bookTopic))
        shelf_topics = list(graph.objects(shelf, EX.shelfTopic))

        if len(book_topics) == 1 and len(shelf_topics) == 1:
            if book_topics[0] != shelf_topics[0]:
                errors.append(
                    f"Topic mismatch: {book} has topic {book_topics[0]}, "
                    f"but {shelf} has topic {shelf_topics[0]}"
                )

    for shelf in sorted(expected_shelves, key=str):
        topics = list(graph.objects(shelf, EX.shelfTopic))
        capacities = list(graph.objects(shelf, EX.capacity))

        if len(topics) != 1:
            errors.append(
                f"{shelf}: expected exactly one shelfTopic; found {len(topics)}"
            )
        elif topics[0] != expected_shelf_topics[shelf]:
            errors.append(
                f"{shelf}: expected topic {expected_shelf_topics[shelf]}, "
                f"found {topics[0]}"
            )

        if len(capacities) != 1:
            errors.append(
                f"{shelf}: expected exactly one capacity; found {len(capacities)}"
            )
        else:
            capacity = capacities[0]

            if not isinstance(capacity, Literal):
                errors.append(f"{shelf}: capacity must be an integer literal")
            elif capacity.datatype != XSD.integer:
                errors.append(
                    f"{shelf}: capacity must have datatype xsd:integer"
                )
            else:
                try:
                    actual = int(capacity)
                    if actual != expected_capacities[shelf]:
                        errors.append(
                            f"{shelf}: expected capacity "
                            f"{expected_capacities[shelf]}, found {actual}"
                        )
                except (ValueError, TypeError):
                    errors.append(f"{shelf}: invalid integer capacity")

    # Rule 4: no shelf exceeds its capacity.
    for shelf in sorted(expected_shelves, key=str):
        assigned = [
            book for book, target in assignments.items()
            if target == shelf
        ]

        capacities = list(graph.objects(shelf, EX.capacity))
        if len(capacities) == 1:
            try:
                capacity = int(capacities[0])
                if len(assigned) > capacity:
                    errors.append(
                        f"{shelf}: {len(assigned)} books exceed "
                        f"capacity {capacity}"
                    )
            except (ValueError, TypeError):
                pass

    return errors


# ============================================================
# LOAD SHACL SHAPES AND ONTOLOGY
# ============================================================

for file_path in (SHACL_FILE, ONTOLOGY_FILE):
    if not file_path.exists():
        raise FileNotFoundError(f"Required file not found: {file_path}")

shacl_graph = Graph()
shacl_graph.parse(str(SHACL_FILE), format="turtle")

ontology_graph = Graph()
ontology_graph.parse(str(ONTOLOGY_FILE), format="turtle")


# ============================================================
# RUN MODELS
# ============================================================

results = []

for model in MODELS:
    print(f"\n{'=' * 70}")
    print(f"MODEL: {model}")
    print("=" * 70)

    row = {
        "model": model,
        "generation": "ERROR",
        "turtle_parses": "NOT TESTED",
        "shacl_conforms": "NOT TESTED",
        "eight_rules_pass": "NOT TESTED",
        "triple_count": "",
        "book_count": "",
        "shelf_count": "",
        "shacl_messages": "",
        "rule_errors": "",
        "error": "",
    }

    try:
        response = client.chat.completions.create(
            model=model,
            messages=[{"role": "user", "content": PROMPT}],
            temperature=0.7,
        )

        raw_text = response.choices[0].message.content or ""

        (OUTPUT_DIR / f"{model}_raw.txt").write_text(
            raw_text, encoding="utf-8"
        )

        turtle_text = extract_turtle(raw_text)
        ttl_path = OUTPUT_DIR / f"{model}.ttl"
        ttl_path.write_text(turtle_text, encoding="utf-8")

        row["generation"] = "SUCCESS"
        print("Generation: SUCCESS")

        # Parse RDF/Turtle.
        data_graph = Graph()

        try:
            data_graph.parse(str(ttl_path), format="turtle")
        except Exception as exc:
            row["turtle_parses"] = "NO"
            row["error"] = f"Turtle parse error: {exc}"
            print(f"Turtle parsing: FAILED\n{exc}")
            results.append(row)
            continue

        row["turtle_parses"] = "YES"
        row["triple_count"] = len(data_graph)
        row["book_count"] = len(set(
            data_graph.subjects(RDF.type, EX.Book)
        ))
        row["shelf_count"] = len(set(
            data_graph.subjects(RDF.type, EX.Shelf)
        ))

        print(f"Turtle parsing: YES ({len(data_graph)} triples)")

        # Run SHACL validation.
        conforms, report_graph, report_text = validate(
            data_graph,
            shacl_graph=shacl_graph,
            ont_graph=ontology_graph,
            inference="rdfs",
        )

        row["shacl_conforms"] = "YES" if conforms else "NO"

        messages = get_shacl_messages(report_graph)
        row["shacl_messages"] = " | ".join(messages)

        (OUTPUT_DIR / f"{model}_shacl_report.txt").write_text(
            report_text, encoding="utf-8"
        )

        # Independently check the complete eight-rule problem.
        errors = check_solution(data_graph)

        row["eight_rules_pass"] = "YES" if not errors else "NO"
        row["rule_errors"] = " | ".join(errors)

        (OUTPUT_DIR / f"{model}_rule_checks.txt").write_text(
            "\n".join(errors) if errors else "All eight rules passed.",
            encoding="utf-8",
        )

        print(f"Books declared: {row['book_count']}/42")
        print(f"Shelves declared: {row['shelf_count']}/12")
        print(f"SHACL conforms: {row['shacl_conforms']}")
        print(f"All eight rules pass: {row['eight_rules_pass']}")

        if messages:
            print("\nSHACL messages:")
            for message in messages:
                print(f"  - {message}")

        if errors:
            print("\nProblem rule violations:")
            for error in errors:
                print(f"  - {error}")

    except Exception as exc:
        row["error"] = str(exc)
        print(f"ERROR: {exc}")

    results.append(row)


# ============================================================
# SAVE SUMMARY CSV
# ============================================================

csv_path = OUTPUT_DIR / "experiment_summary.csv"

columns = [
    "model",
    "generation",
    "turtle_parses",
    "shacl_conforms",
    "eight_rules_pass",
    "triple_count",
    "book_count",
    "shelf_count",
    "shacl_messages",
    "rule_errors",
    "error",
]

with csv_path.open("w", newline="", encoding="utf-8-sig") as file:
    writer = csv.DictWriter(file, fieldnames=columns)
    writer.writeheader()
    writer.writerows(results)

print("\n" + "=" * 70)
print("EXPERIMENT COMPLETE")
print(f"Output folder: {OUTPUT_DIR}")
print(f"Summary CSV: {csv_path}")