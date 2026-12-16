"""Problem instance generator for the bookshelf task (based on Xi's generator).

Three difficulty levels, matching loop_pipeline/pipeline_input/rules_{easy,medium,hard}.txt:
    Easy    Rules 1-4, 8     books: topic                     shelves: capacity
    Medium  Rules 1-8        + book size, rare, series         + shelf size, collection
    Hard    Rules 1-9        + sub-topics (topic hierarchy, Rule 9)
    Harder  Rules 1-9        held-out tier only (generate_heldout_set.py): more books / shelves / series

Changes compared with Xi's version:
- shelves have no topic any more (rules without :shelfTopic), but a capacity;
- topic names without spaces (MolecularBiology), the same list as Rule 9 in rules_hard.txt;
- every instance is labelled with the exact solver (solver.py): `solvable` and, if solvable, one `solution`;
- generate_dataset() returns 50 % solvable and 50 % unsolvable instances per difficulty.
  Unsolvable instances also pass the cheap pre-check (passes_precheck), so they are not trivially unsolvable.

Run (writes generated_data/{easy,medium,hard}_instances.csv):
    python Problem_instance_generator/generate_instances.py [--cases 20] [--seed 42]
"""

import argparse
import csv
import json
import random
from pathlib import Path

try:  # imported as a package (tests, loop_pipeline) or run as a script
    from .solver import passes_precheck, solve
except ImportError:
    from solver import passes_precheck, solve


# Top-level topics
PARENT_TOPICS = ["Biology", "Chemistry", "Physics"]

# Sub-topics, used only for Hard instances (Rule 9). Must match Rule 9 in rules_hard.txt.
TOPIC_HIERARCHY = {
    "MolecularBiology": "Biology",
    "Genetics": "Biology",
    "OrganicChemistry": "Chemistry",
    "InorganicChemistry": "Chemistry",
    "Mechanics": "Physics",
    "Optics": "Physics",
}

DIFFICULTIES = ("Easy", "Medium", "Hard")

# Size of the instances and probabilities per difficulty
SETTINGS = {
    "Easy":   {"books": (6, 9),   "shelves": (3, 4), "slack": (0, 2), "attributes": False},
    "Medium": {"books": (8, 11),  "shelves": (4, 5), "slack": (0, 3), "attributes": True},
    "Hard":   {"books": (11, 14), "shelves": (5, 6), "slack": (0, 3), "attributes": True},
    # Held-out tier above Hard: same rules (Rules 1-9), more books / shelves, more series, less slack.
    # Not part of DIFFICULTIES, so the default run still writes only Easy / Medium / Hard.
    "Harder": {"books": (15, 18), "shelves": (6, 8), "slack": (0, 1), "attributes": True,
               "series_counts": [1, 2, 2, 3], "min_subtopics": 2},
    # Held-out tier above Harder (2026-12-16): set by size only, chosen before any model result on it.
    # Pilot 1 (pi_001-pi_010) used 20-24 books, 8-10 shelves, series [2, 2, 3, 3], 3 sub-topics: about as hard
    # as Harder for maki-chat, so pilot 2 (pi_011-pi_020) is one size larger.
    "Hardest": {"books": (28, 32), "shelves": (10, 12), "slack": (0, 1), "attributes": True,
                "series_counts": [3, 3, 4, 4], "min_subtopics": 4},
}
SERIES_COUNTS = [0, 1, 1, 2]           # number of series per instance (default for every level)
HIERARCHY_LEVELS = ("Hard", "Harder", "Hardest")  # levels that use the topic hierarchy (Rule 9)
P_LARGE, P_RARE = 0.3, 0.3             # book is Large / rare
P_OVERSIZED, P_SPECIAL = 0.5, 0.5      # shelf is Oversized / Special
P_UNSPECIFIED = 0.2                    # optional attribute left out (rule defaults apply)
P_SAME_TOPIC_SERIES = 0.8              # series books share their top-level topic; otherwise mixed (trap)
CSV_FIELDS = ["case_id", "difficulty", "seed", "solvable", "passes_precheck", "n_books", "n_shelves",
              "books", "shelves", "topic_hierarchy", "solution"]


def get_parent_topic(topic):
    return TOPIC_HIERARCHY.get(topic, topic)


def maybe(rng, value):
    """The value, or None (= not given in the problem) with probability P_UNSPECIFIED."""
    return None if rng.random() < P_UNSPECIFIED else value


# ---------------------------------------------------------------- books and shelves

def generate_books(rng, difficulty):
    settings = SETTINGS[difficulty]
    topics = PARENT_TOPICS + list(TOPIC_HIERARCHY) if difficulty in HIERARCHY_LEVELS else PARENT_TOPICS
    books = []
    for i in range(rng.randint(*settings["books"])):
        book = {"id": f"B{i + 1}", "topic": rng.choice(topics), "size": None, "isRare": None, "series": None}
        if settings["attributes"]:
            book["size"] = maybe(rng, "Large" if rng.random() < P_LARGE else "Normal")
            book["isRare"] = maybe(rng, rng.random() < P_RARE)
        books.append(book)

    if difficulty == "Hard" and not any(b["topic"] in TOPIC_HIERARCHY for b in books):
        rng.choice(books)["topic"] = rng.choice(list(TOPIC_HIERARCHY))  # make sure Rule 9 is used
    minimum = settings.get("min_subtopics", 0)
    while sum(b["topic"] in TOPIC_HIERARCHY for b in books) < minimum:  # Harder: Rule 9 used several times
        rng.choice([b for b in books if b["topic"] not in TOPIC_HIERARCHY])["topic"] = rng.choice(list(TOPIC_HIERARCHY))

    if settings["attributes"]:
        add_series(rng, books, settings.get("series_counts", SERIES_COUNTS))
    return books


def add_series(rng, books, series_counts=SERIES_COUNTS):
    """0-2 series (Harder: 1-3) of 2-3 books. Usually within one top-level topic; sometimes mixed (never fits, Rule 3)."""
    for number in range(1, rng.choice(series_counts) + 1):
        free = [b for b in books if b["series"] is None]
        size = rng.randint(2, 3)
        if rng.random() < P_SAME_TOPIC_SERIES:
            by_root = {}
            for b in free:
                by_root.setdefault(get_parent_topic(b["topic"]), []).append(b)
            candidates = [group for group in by_root.values() if len(group) >= size]
            if not candidates:
                continue
            members = rng.sample(rng.choice(candidates), size)
        else:
            if len(free) < size:
                continue
            members = rng.sample(free, size)
        for b in members:
            b["series"] = f"Series{number}"


def generate_shelves(rng, difficulty, number_of_books):
    """Shelves with capacity (and size / collection from Medium on).

    Total capacity = number of books + a small slack, so the instance is never unsolvable just
    because there is too little space: unsolvable instances come from the combination of rules.
    """
    settings = SETTINGS[difficulty]
    shelves = []
    for i in range(rng.randint(*settings["shelves"])):
        shelf = {"id": f"S{i + 1}", "capacity": rng.randint(1, 4), "size": None, "collection": None}
        if settings["attributes"]:
            shelf["size"] = maybe(rng, "Oversized" if rng.random() < P_OVERSIZED else "Normal")
            shelf["collection"] = maybe(rng, "Special" if rng.random() < P_SPECIAL else "General")
        shelves.append(shelf)

    target = number_of_books + rng.randint(*settings["slack"])
    while sum(s["capacity"] for s in shelves) < target:
        rng.choice(shelves)["capacity"] += 1
    while sum(s["capacity"] for s in shelves) > target:
        rng.choice([s for s in shelves if s["capacity"] > 1])["capacity"] -= 1
    return shelves


def generate_instance(difficulty, seed=None):
    rng = random.Random(seed)
    books = generate_books(rng, difficulty)
    shelves = generate_shelves(rng, difficulty, len(books))
    rng.shuffle(books)
    rng.shuffle(shelves)
    return {
        "difficulty": difficulty,
        "seed": seed,
        "books": books,
        "shelves": shelves,
        "topic_hierarchy": dict(TOPIC_HIERARCHY) if difficulty in HIERARCHY_LEVELS else {},
    }


# Names as in Xi's version
def generate_easy_instance(seed=None):
    return generate_instance("Easy", seed)


def generate_medium_instance(seed=None):
    return generate_instance("Medium", seed)


def generate_hard_instance(seed=None):
    return generate_instance("Hard", seed)


# ---------------------------------------------------------------- labelling

def to_problem(instance):
    """Instance (lists, as in the CSV) -> problem dict of the solver / pipeline. None = not given."""
    books = {}
    for b in instance["books"]:
        book = {"topic": b["topic"]}
        if b.get("size") is not None:
            book["size"] = b["size"]
        if b.get("isRare") is not None:
            book["rare"] = b["isRare"]
        if b.get("series") is not None:
            book["series"] = b["series"]
        books[b["id"]] = book
    shelves = {}
    for s in instance["shelves"]:
        shelf = {"capacity": s["capacity"]}
        if s.get("size") is not None:
            shelf["size"] = s["size"]
        if s.get("collection") is not None:
            shelf["collection"] = s["collection"]
        shelves[s["id"]] = shelf
    topics = {t: [] for t in PARENT_TOPICS}
    topics.update({child: [parent] for child, parent in instance.get("topic_hierarchy", {}).items()})
    return {"books": books, "shelves": shelves, "topics": topics}


def label(instance):
    problem = to_problem(instance)
    solution = solve(problem)
    instance["solvable"] = solution is not None
    instance["passes_precheck"] = passes_precheck(problem)
    instance["solution"] = solution or {}
    return instance


# ---------------------------------------------------------------- dataset

def generate_dataset(difficulty, number_of_cases, seed=42, max_attempts=100_000):
    """number_of_cases instances: half solvable, half unsolvable (not trivially unsolvable)."""
    if difficulty not in DIFFICULTIES:
        raise ValueError(f"Difficulty must be one of {DIFFICULTIES}.")
    rng = random.Random(seed)
    wanted = {True: number_of_cases - number_of_cases // 2, False: number_of_cases // 2}
    found = {True: [], False: []}

    for _ in range(max_attempts):
        if all(len(found[k]) >= wanted[k] for k in wanted):
            break
        instance = label(generate_instance(difficulty, rng.randint(0, 1_000_000)))
        key = instance["solvable"]
        if not key and not instance["passes_precheck"]:
            continue  # trivially unsolvable (e.g. not enough capacity for large books)
        if len(found[key]) < wanted[key]:
            found[key].append(instance)
    else:
        raise RuntimeError(f"Could not generate {number_of_cases} balanced {difficulty} instances")

    dataset = found[True] + found[False]
    rng.shuffle(dataset)
    for i, instance in enumerate(dataset):
        instance["case_id"] = f"{difficulty.lower()}_{i + 1:03d}"
    return dataset


def save_to_csv(dataset, filename, output_folder=None):
    output_folder = Path(output_folder or Path(__file__).parent / "generated_data")
    output_folder.mkdir(parents=True, exist_ok=True)
    output_path = output_folder / filename
    with open(output_path, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=CSV_FIELDS)
        writer.writeheader()
        for instance in dataset:
            writer.writerow({
                "case_id": instance["case_id"],
                "difficulty": instance["difficulty"],
                "seed": instance["seed"],
                "solvable": instance["solvable"],
                "passes_precheck": instance["passes_precheck"],
                "n_books": len(instance["books"]),
                "n_shelves": len(instance["shelves"]),
                "books": json.dumps(instance["books"]),
                "shelves": json.dumps(instance["shelves"]),
                "topic_hierarchy": json.dumps(instance["topic_hierarchy"]),
                "solution": json.dumps(instance["solution"]),
            })
    return output_path


def load_csv(path):
    """Read a generated CSV back into instance dicts (JSON columns decoded, booleans restored)."""
    with open(path, newline="", encoding="utf-8") as file:
        rows = list(csv.DictReader(file))
    for row in rows:
        for key in ("books", "shelves", "topic_hierarchy", "solution"):
            row[key] = json.loads(row[key])
        for key in ("solvable", "passes_precheck"):
            row[key] = row[key] == "True"
        for key in ("seed", "n_books", "n_shelves"):
            row[key] = int(row[key])
    return rows


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--cases", type=int, default=20, help="instances per difficulty (half solvable)")
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--out", default=None, help="output folder (default: generated_data/)")
    args = parser.parse_args()

    for difficulty in DIFFICULTIES:
        data = generate_dataset(difficulty, args.cases, seed=args.seed)
        path = save_to_csv(data, f"{difficulty.lower()}_instances.csv", args.out)
        n_solvable = sum(i["solvable"] for i in data)
        print(f"{difficulty:6} {len(data)} instances ({n_solvable} solvable, {len(data) - n_solvable} unsolvable) -> {path}")
