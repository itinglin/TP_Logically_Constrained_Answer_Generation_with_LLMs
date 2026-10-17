import os
import csv
import re
from pathlib import Path

from openai import OpenAI
from rdflib import Graph, Namespace, RDF
from pyshacl import validate


# ==================================================
# Configuration
# ==================================================

BASE_DIR = Path(__file__).resolve().parent

OUTPUT_DIR = BASE_DIR / "results" / "problem4"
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


# ==================================================
# Problem prompt
# ==================================================

PROMPT = """
You are an expert knowledge-graph engineer responsible for organizing a
university library. Assign exactly 40 books to exactly 6 shelves.

Produce a complete Turtle RDF graph satisfying every rule below.
Verify the constraints before returning your answer.

============================================================
1. TOPIC HIERARCHY
============================================================

Use these topics and parent relationships:

Science: top-level topic, with no parent.
Biology -> Science
Chemistry -> Science
Physics -> Science
Mathematics -> Science
ComputerScience -> Science

MolecularBiology -> Biology
Ecology -> Biology
OrganicChemistry -> Chemistry
Astrophysics -> Physics
Statistics -> Mathematics
ArtificialIntelligence -> ComputerScience
MachineLearning -> ArtificialIntelligence

The arrow means that the topic on the left has the topic on the
right as its :parentTopic.

A shelf is compatible with a book if the shelf topic is identical
to the book topic or is any ancestor of the book topic.

============================================================
2. BOOK INVENTORY
============================================================

Every book listed below must be represented exactly once as a
resource of type :Book. Its topic must not be changed.

For each book, the fields are:
Topic; Size; Rarity; Series.

Large means :bookSize :Large.
Normal means :bookSize :Normal.
Rare means :isRare true.
Ordinary means :isRare false.
Optional means omit that property entirely.
No series means omit :series.

B01: MolecularBiology; Large; Rare; CrossSeries
B02: OrganicChemistry; Normal; Ordinary; CrossSeries
B03: Astrophysics; Large; Ordinary; CrossSeries
B04: MachineLearning; Normal; Ordinary; CrossSeries

B05: Biology; Normal; Ordinary; BiologySeries
B06: Ecology; Large; Ordinary; BiologySeries
B07: MolecularBiology; Normal; Ordinary; BiologySeries

B08: Chemistry; Normal; Rare; ChemistrySeries
B09: OrganicChemistry; Normal; Ordinary; ChemistrySeries
B10: Chemistry; Normal; Ordinary; ChemistrySeries

B11: Physics; Large; Ordinary; PhysicsSeries
B12: Astrophysics; Normal; Ordinary; PhysicsSeries
B13: Physics; Optional size; Optional rarity; PhysicsSeries

B14: Mathematics; Normal; Rare; MathSeries
B15: Statistics; Normal; Ordinary; MathSeries
B16: Mathematics; Optional size; Optional rarity; MathSeries

B17: ComputerScience; Large; Ordinary; ComputerSeries
B18: ArtificialIntelligence; Normal; Ordinary; ComputerSeries
B19: MachineLearning; Normal; Ordinary; ComputerSeries

B20: Biology; Large; Ordinary; No series
B21: Ecology; Normal; Ordinary; No series
B22: MolecularBiology; Normal; Ordinary; No series
B23: Biology; Optional size; Optional rarity; No series
B24: Ecology; Normal; Ordinary; No series

B25: Chemistry; Normal; Rare; No series
B26: OrganicChemistry; Normal; Ordinary; No series
B27: Chemistry; Normal; Ordinary; No series
B28: OrganicChemistry; Optional size; Optional rarity; No series
B29: Chemistry; Normal; Ordinary; No series

B30: Physics; Large; Ordinary; No series
B31: Astrophysics; Normal; Ordinary; No series
B32: Physics; Normal; Ordinary; No series
B33: Astrophysics; Optional size; Optional rarity; No series

B34: Mathematics; Normal; Rare; No series
B35: Statistics; Normal; Ordinary; No series
B36: Mathematics; Optional size; Optional rarity; No series

B37: ComputerScience; Large; Ordinary; No series
B38: ArtificialIntelligence; Normal; Ordinary; No series
B39: MachineLearning; Normal; Ordinary; No series
B40: ComputerScience; Optional size; Optional rarity; No series

Use resource names :b01 through :b40 for these books.

Preserve all specified topics, sizes, rarity values, and series.
Do not assign a series to books listed as No series.
Do not invent or omit books.

============================================================
3. SHELVES
============================================================

Create exactly these six shelves:

Shelf :s1
- Topic: Science
- Capacity: 8
- Size: Oversized
- Collection: Special

Shelf :s2
- Topic: Biology
- Capacity: 8
- Size: Oversized
- Collection: General

Shelf :s3
- Topic: Chemistry
- Capacity: 8
- Size: Normal
- Collection: Special

Shelf :s4
- Topic: Physics
- Capacity: 7
- Size: Oversized
- Collection: General

Shelf :s5
- Topic: Mathematics
- Capacity: 6
- Size: Normal
- Collection: Special

Shelf :s6
- Topic: ComputerScience
- Capacity: 8
- Size: Oversized
- Collection: General

Use resource names :s1 through :s6.

Every shelf must be explicitly typed as :Shelf and have exactly one
:shelfTopic and one :capacity. Capacity must be a non-negative integer.

============================================================
4. SERIES
============================================================

Declare these resources as :Series:

:CrossSeries
:BiologySeries
:ChemistrySeries
:PhysicsSeries
:MathSeries
:ComputerSeries

Assign each book to its specified series.

All books in the same series must be stored on the same shelf.
A book may belong to at most one series.

CrossSeries deliberately contains books from different topic branches.
Those books must still be stored together on a shelf compatible with
all their topics.

============================================================
5. RULES
============================================================

1. Every book has exactly one :bookTopic relationship, and its value
   must be a :Topic.

2. Every book has exactly one :storedOn relationship, and its value
   must be a :Shelf.

3. A book's topic must match the shelf topic or be a descendant of it.

4. The number of books on a shelf must not exceed its capacity.

5. Every shelf has exactly one :shelfTopic relationship, and its value
   must be a :Topic.

6. Every Large book must be placed on an Oversized shelf.
   Normal books may be placed on either shelf size.
   If size is omitted, this rule imposes no size restriction.

7. Every book marked :isRare true must be placed on a Special shelf.
   Ordinary books may use either collection type.
   If rarity is omitted, this rule imposes no collection restriction.

8. Books belonging to the same series must be placed on the same shelf.
   Books without a series are not constrained by this rule.

9. A book may be stored on a shelf whose topic is the book's own topic
   or any ancestor topic, including indirect ancestors.

All rules must be satisfied simultaneously. Do not weaken or ignore
any constraint to resolve conflicts.

============================================================
6. RDF REQUIREMENTS
============================================================

Use this namespace:
http://example.org/bookshelf#

Use these classes:
:Book, :Shelf, :Topic, :Series, :BookSize, :ShelfSize, :Collection

Use these properties:
:bookTopic, :storedOn, :shelfTopic, :capacity, :parentTopic,
:bookSize, :isRare, :series, :shelfSize, :collection

Declare all books, shelves, topics, series, sizes, and collection
values with their appropriate RDF types.

Use these value declarations:
:Normal a :BookSize, :ShelfSize .
:Large a :BookSize .
:Oversized a :ShelfSize .
:General a :Collection .
:Special a :Collection .

Use valid Boolean literals for :isRare and integer literals for
:capacity.

Do not invent books or shelves.
Do not omit any required book or shelf.
Do not change the supplied inventory.

============================================================
7. FINAL VERIFICATION
============================================================

Before returning the graph, verify that:
- All 40 books and all 6 shelves are present.
- Every book has exactly one topic and one shelf.
- No shelf exceeds its capacity.
- Every book's topic is compatible with its shelf.
- Every Large book is on an Oversized shelf.
- Every rare book is on a Special shelf.
- All books in each series share a shelf.
- Optional properties may be omitted.
- Every supplied property value is valid.
- All constraints hold simultaneously.

Return ONLY the complete Turtle RDF graph.
Do not include Markdown fences or explanatory text.
"""


# ==================================================
# Helpers
# ==================================================

def extract_turtle(response_text):
    """Remove Markdown fences if the model includes them."""
    match = re.search(
        r"```(?:turtle|ttl)?\s*(.*?)```",
        response_text,
        flags=re.IGNORECASE | re.DOTALL,
    )
    return match.group(1).strip() if match else response_text.strip()


def get_validation_messages(results_graph):
    """Return unique SHACL validation messages."""
    messages = {
        str(message)
        for message in results_graph.objects(None, SH.resultMessage)
    }
    return sorted(messages)


def count_triples_for_type(graph, local_type):
    """Count resources explicitly declared with a class."""
    return len(set(graph.subjects(RDF.type, EX[local_type])))


def check_inventory(graph):
    """
    Check that exactly the expected book and shelf resources are
    explicitly declared. Return the check result and discrepancies.
    """
    expected_books = {
        EX[f"b{i:02d}"] for i in range(1, 41)
    }
    expected_shelves = {
        EX[f"s{i}"] for i in range(1, 7)
    }

    actual_books = set(graph.subjects(RDF.type, EX.Book))
    actual_shelves = set(graph.subjects(RDF.type, EX.Shelf))

    report = {
        "missing_books": sorted(
            str(item) for item in expected_books - actual_books
        ),
        "extra_books": sorted(
            str(item) for item in actual_books - expected_books
        ),
        "missing_shelves": sorted(
            str(item) for item in expected_shelves - actual_shelves
        ),
        "extra_shelves": sorted(
            str(item) for item in actual_shelves - expected_shelves
        ),
    }

    inventory_ok = all(not values for values in report.values())
    return inventory_ok, report


# ==================================================
# Load SHACL shapes and ontology
# ==================================================

if not os.environ.get("MAKI_API_KEY"):
    raise EnvironmentError(
        "MAKI_API_KEY is not set. Set it before running this script."
    )

if not SHACL_FILE.exists():
    raise FileNotFoundError(f"SHACL file not found: {SHACL_FILE}")

if not ONTOLOGY_FILE.exists():
    raise FileNotFoundError(f"Ontology file not found: {ONTOLOGY_FILE}")

shacl_graph = Graph()
shacl_graph.parse(str(SHACL_FILE), format="turtle")

ontology_graph = Graph()
ontology_graph.parse(str(ONTOLOGY_FILE), format="turtle")


# ==================================================
# Run experiment
# ==================================================

results = []

for model in MODELS:
    print(f"\n{'=' * 70}")
    print(f"Model: {model}")
    print("=" * 70)

    row = {
        "model": model,
        "generation": "ERROR",
        "turtle_parses": "NOT TESTED",
        "inventory_valid": "NOT TESTED",
        "shacl_conforms": "NOT TESTED",
        "experiment_pass": "NO",
        "triple_count": "",
        "book_count": "",
        "shelf_count": "",
        "validation_messages": "",
        "inventory_errors": "",
        "error": "",
    }

    try:
        # ------------------------------------------
        # Generate RDF
        # ------------------------------------------
        response = client.chat.completions.create(
            model=model,
            messages=[
                {"role": "user", "content": PROMPT}
            ],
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
        print(f"Raw response: {raw_file}")
        print(f"Turtle output: {ttl_file}")

        # ------------------------------------------
        # Parse Turtle
        # ------------------------------------------
        data_graph = Graph()

        try:
            data_graph.parse(str(ttl_file), format="turtle")

            row["turtle_parses"] = "YES"
            row["triple_count"] = len(data_graph)

            print(f"Turtle parsing: YES ({len(data_graph)} triples)")

        except Exception as exc:
            row["turtle_parses"] = "NO"
            row["error"] = f"Turtle parsing error: {exc}"

            print(f"Turtle parsing: NO\n{exc}")
            results.append(row)
            continue

        # ------------------------------------------
        # Count explicit books and shelves
        # ------------------------------------------
        row["book_count"] = count_triples_for_type(
            data_graph, "Book"
        )
        row["shelf_count"] = count_triples_for_type(
            data_graph, "Shelf"
        )

        print(f"Explicitly typed books: {row['book_count']}")
        print(f"Explicitly typed shelves: {row['shelf_count']}")

        # ------------------------------------------
        # Check exact inventory
        # ------------------------------------------
        inventory_ok, inventory_report = check_inventory(data_graph)

        row["inventory_valid"] = (
            "YES" if inventory_ok else "NO"
        )

        inventory_errors = []

        for category, items in inventory_report.items():
            if items:
                inventory_errors.append(
                    f"{category}: {', '.join(items)}"
                )

        row["inventory_errors"] = " | ".join(inventory_errors)

        print(f"Inventory valid: {row['inventory_valid']}")

        if not inventory_ok:
            for error in inventory_errors:
                print(f"  - {error}")

        # ------------------------------------------
        # Run SHACL validation
        # ------------------------------------------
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

        if messages:
            print("Validation messages:")
            for message in messages:
                print(f"  - {message}")
        else:
            print("Validation messages: none")

        # ------------------------------------------
        # Overall experiment result
        # ------------------------------------------
        experiment_pass = inventory_ok and conforms

        row["experiment_pass"] = (
            "YES" if experiment_pass else "NO"
        )

        print(f"Overall experiment pass: {row['experiment_pass']}")

        # ------------------------------------------
        # Save validation report
        # ------------------------------------------
        report_file = OUTPUT_DIR / f"{model}_validation.txt"
        report_file.write_text(results_text, encoding="utf-8")

        inventory_file = OUTPUT_DIR / f"{model}_inventory.txt"
        inventory_file.write_text(
            "Inventory valid: "
            + row["inventory_valid"]
            + "\n\n"
            + (
                "\n".join(inventory_errors)
                if inventory_errors
                else "All expected books and shelves are present."
            ),
            encoding="utf-8",
        )

    except Exception as exc:
        row["error"] = str(exc)
        print(f"ERROR: {exc}")

    results.append(row)


# ==================================================
# Write summary CSV
# ==================================================

csv_file = OUTPUT_DIR / "experiment_summary.csv"

fieldnames = [
    "model",
    "generation",
    "turtle_parses",
    "inventory_valid",
    "shacl_conforms",
    "experiment_pass",
    "triple_count",
    "book_count",
    "shelf_count",
    "validation_messages",
    "inventory_errors",
    "error",
]

with csv_file.open(
    "w",
    newline="",
    encoding="utf-8-sig",
) as file:
    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(results)


# ==================================================
# Final summary
# ==================================================

print(f"\n{'=' * 70}")
print("EXPERIMENT COMPLETE")
print("=" * 70)
print(f"Output directory: {OUTPUT_DIR}")
print(f"Summary CSV: {csv_file}")

print("\nResults:")
for row in results:
    print(
        f"{row['model']}: "
        f"parse={row['turtle_parses']}, "
        f"inventory={row['inventory_valid']}, "
        f"SHACL={row['shacl_conforms']}, "
        f"PASS={row['experiment_pass']}"
    )