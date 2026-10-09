
import os
import csv
import re
from pathlib import Path

from openai import OpenAI
from rdflib import Graph, Namespace, RDF
from pyshacl import validate


# --------------------------------------------------
# Configuration
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = BASE_DIR / "results" / "problem2"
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

SH = Namespace("http://www.w3.org/ns/shacl#")
EX = Namespace("http://example.org/bookshelf#")

client = OpenAI(
    base_url="https://maki.uni-mannheim.de/v1",
    api_key=os.environ["MAKI_API_KEY"],
)


# --------------------------------------------------
# Problem prompt
# --------------------------------------------------

PROMPT = """
You are responsible for organizing a university library.
Assign 18 books to 7 shelves while satisfying every rule.

BOOKS AND TOPICS
B1 Biology
B2 Biology
B3 Biology
B4 Biology
B5 Biology
B6 Chemistry
B7 Chemistry
B8 Chemistry
B9 Chemistry
B10 Chemistry
B11 Physics
B12 Physics
B13 Physics
B14 Physics
B15 ComputerScience
B16 ComputerScience
B17 ComputerScience
B18 Mathematics

SHELVES, TOPICS, AND CAPACITIES
S1 Biology capacity 3
S2 Biology capacity 2
S3 Chemistry capacity 3
S4 Chemistry capacity 2
S5 Physics capacity 3
S6 ComputerScience capacity 3
S7 Mathematics capacity 2

RULES
1. Every book must have exactly one topic.
2. Every book must be assigned to exactly one shelf.
3. A book's topic must match its shelf's topic.
4. No shelf may contain more books than its capacity.
5. Every shelf must have exactly one topic.
6. Every shelf must have exactly one integer capacity.
7. Include all 18 books and all 7 shelves.
8. Do not invent books, shelves, topics, or capacities.

RDF REQUIREMENTS
Use this namespace:
http://example.org/bookshelf#

Use these properties:
:bookTopic, :shelfTopic, :storedOn, and :capacity.

Declare every book as :Book, every shelf as :Shelf,
and every topic as :Topic. Use 'a' or rdf:type.

Return only a complete Turtle RDF graph.
Do not use Markdown fences or explanatory text.
"""


# --------------------------------------------------
# Helpers
# --------------------------------------------------

def extract_turtle(response_text):
    """Remove Markdown fences if a model includes them."""
    match = re.search(
        r"```(?:turtle|ttl)?\s*(.*?)```",
        response_text,
        flags=re.IGNORECASE | re.DOTALL,
    )
    return match.group(1).strip() if match else response_text.strip()


def get_validation_messages(results_graph):
    messages = set()

    for message in results_graph.objects(None, SH.resultMessage):
        messages.add(str(message))

    return sorted(messages)


def count_triples_for_type(graph, local_type):
    """Count resources explicitly declared with the requested class."""
    return len(set(graph.subjects(
        predicate=RDF.type,
        object=EX[local_type],
    )))


# --------------------------------------------------
# Load SHACL shapes and ontology
# --------------------------------------------------

shacl_graph = Graph()
shacl_graph.parse(str(SHACL_FILE), format="turtle")

ontology_graph = Graph()
ontology_graph.parse(str(ONTOLOGY_FILE), format="turtle")


# --------------------------------------------------
# Run experiment
# --------------------------------------------------

results = []

for model in MODELS:
    print(f"\n{'=' * 70}")
    print(f"Model: {model}")
    print("=" * 70)

    row = {
        "model": model,
        "generation": "ERROR",
        "turtle_parses": "NOT TESTED",
        "shacl_conforms": "NOT TESTED",
        "book_count": "",
        "shelf_count": "",
        "validation_messages": "",
        "error": "",
    }

    try:
        response = client.chat.completions.create(
            model=model,
            messages=[{"role": "user", "content": PROMPT}],
            temperature=0.7,
        )

        response_text = response.choices[0].message.content or ""

        raw_file = OUTPUT_DIR / f"{model}_raw.txt"
        raw_file.write_text(response_text, encoding="utf-8")

        turtle_text = extract_turtle(response_text)
        ttl_file = OUTPUT_DIR / f"{model}.ttl"
        ttl_file.write_text(turtle_text, encoding="utf-8")

        row["generation"] = "SUCCESS"
        print("Generation: SUCCESS")

        # Parse RDF
        data_graph = Graph()

        try:
            data_graph.parse(str(ttl_file), format="turtle")
            row["turtle_parses"] = "YES"
            print(f"Turtle parsing: YES ({len(data_graph)} triples)")

        except Exception as exc:
            row["turtle_parses"] = "NO"
            row["error"] = f"Turtle parsing error: {exc}"
            print(f"Turtle parsing: NO\n{exc}")
            results.append(row)
            continue

        # Count explicitly typed books and shelves
        row["book_count"] = count_triples_for_type(data_graph, "Book")
        row["shelf_count"] = count_triples_for_type(data_graph, "Shelf")

        # Run SHACL validation
        conforms, results_graph, results_text = validate(
            data_graph,
            shacl_graph=shacl_graph,
            ont_graph=ontology_graph,
            inference="rdfs",
        )

        row["shacl_conforms"] = "YES" if conforms else "NO"

        messages = get_validation_messages(results_graph)
        row["validation_messages"] = " | ".join(messages)

        print(f"SHACL conforms: {row['shacl_conforms']}")
        print(f"Explicitly typed books: {row['book_count']}")
        print(f"Explicitly typed shelves: {row['shelf_count']}")

        if messages:
            print("Validation messages:")
            for message in messages:
                print(f"  - {message}")
        else:
            print("Validation messages: none")

        # Save full validation report
        report_file = OUTPUT_DIR / f"{model}_validation.txt"
        report_file.write_text(results_text, encoding="utf-8")

    except Exception as exc:
        row["error"] = str(exc)
        print(f"ERROR: {exc}")

    results.append(row)


# --------------------------------------------------
# Write summary CSV
# --------------------------------------------------

csv_file = OUTPUT_DIR / "experiment_summary.csv"

fieldnames = [
    "model",
    "generation",
    "turtle_parses",
    "shacl_conforms",
    "book_count",
    "shelf_count",
    "validation_messages",
    "error",
]

with csv_file.open("w", newline="", encoding="utf-8-sig") as file:
    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(results)

print(f"\n{'=' * 70}")
print("EXPERIMENT COMPLETE")
print(f"Outputs saved to: {OUTPUT_DIR}")
print(f"Summary CSV: {csv_file}")