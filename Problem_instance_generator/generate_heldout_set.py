"""Held-out problem set for Loop 2: new Hard and Harder instances, disjoint from every instance used so far.

Why: the 20 Hard problems in `generated_data/hard_instances.csv` (and their text variants in
`Problem Sets/`) were used while developing the pipeline, so they are the dev set. Results on a
fresh, unseen set are needed to show that the pipeline generalises. Loop 1 only sees the rules,
which do not change, so the SHACL shapes are unaffected by the new problems.

Two tiers, both with the Hard rules (Rules 1-9, topic hierarchy):
- Hard   : the current Hard settings, 11-14 books, 5-6 shelves, 0-2 series, slack 0-3;
- Harder : 15-18 books, 6-8 shelves, 1-3 series, slack 0-1, at least 2 books with a sub-topic.

Properties of the output (same generator, solver and labels as generate_instances.py):
- per tier, half solvable and half unsolvable; every unsolvable instance passes the cheap pre-check,
  so it is not trivially unsolvable; labels and one solution come from the exact solver;
- no seed and no content (books and shelves) of any earlier instance CSV is reused, including the
  E4-H hold-out (hard_holdout_instances.csv);
- tiers are shuffled together and numbered ho_001 ... (prefix "ho" = held-out), so a case id does
  not reveal the tier; the `tier` column records it for the analysis;
- the `difficulty` column is "Hard" for both tiers, because both use rules_hard.txt.

The `solvable` and `solution` columns are the gold answer. They are used for scoring only and are
never shown to Loop 1 or Loop 2.

Run from the repository root:
    python Problem_instance_generator/generate_heldout_set.py                  # 30 Hard + 10 Harder, seed 3001
    python Problem_instance_generator/generate_heldout_set.py --hard 30 --harder 10 --seed 3001
Output: Problem_instance_generator/generated_data/heldout_instances.csv
Then write the three wordings with render_problem_texts.py and audit them with validate_problem_sets.py.
"""

import argparse
import csv
import json
import random
from pathlib import Path

try:  # imported as a package (tests) or run as a script
    from .generate_hard_holdout import KNOWN_CSV_FILES, content_key, known_instances
    from .generate_instances import CSV_FIELDS, generate_instance, label
except ImportError:
    from generate_hard_holdout import KNOWN_CSV_FILES, content_key, known_instances
    from generate_instances import CSV_FIELDS, generate_instance, label

HERE = Path(__file__).resolve().parent
CASE_PREFIX = "ho"
OUTPUT_NAME = "heldout_instances.csv"
TIERS = ("Hard", "Harder")
HELDOUT_CSV_FIELDS = CSV_FIELDS[:2] + ["tier"] + CSV_FIELDS[2:]
# Every instance CSV used so far, including the E4-H hold-out; instances in these files are never drawn again.
KNOWN_FILES = (*KNOWN_CSV_FILES, HERE / "generated_data" / "hard_holdout_instances.csv")


def generate_tier(tier, number_of_cases, rng, known_seeds, known_contents, max_attempts=200_000):
    """number_of_cases new instances of one tier (half solvable). Updates the known sets in place."""
    wanted = {True: number_of_cases - number_of_cases // 2, False: number_of_cases // 2}
    found = {True: [], False: []}
    for _ in range(max_attempts):
        if all(len(found[k]) >= wanted[k] for k in wanted):
            break
        instance_seed = rng.randint(0, 1_000_000)
        if instance_seed in known_seeds:
            continue
        known_seeds.add(instance_seed)
        instance = generate_instance(tier, instance_seed)
        key_content = content_key(instance)
        if key_content in known_contents:
            continue
        instance = label(instance)
        key = instance["solvable"]
        if not key and not instance["passes_precheck"]:
            continue  # trivially unsolvable (the pre-check alone would find it)
        if len(found[key]) < wanted[key]:
            instance["tier"], instance["difficulty"] = tier, "Hard"
            found[key].append(instance)
            known_contents.add(key_content)
    else:
        raise RuntimeError(f"Could not generate {number_of_cases} new balanced {tier} instances")
    return found[True] + found[False]


def generate_heldout(counts=None, seed=3001, known=(set(), set())):
    """New held-out instances: {tier: number of cases}, none of them in `known` (seeds, content keys)."""
    counts = counts or {"Hard": 30, "Harder": 10}
    rng = random.Random(seed)
    known_seeds, known_contents = set(known[0]), set(known[1])
    dataset = []
    for tier in TIERS:
        if counts.get(tier):
            dataset += generate_tier(tier, counts[tier], rng, known_seeds, known_contents)
    rng.shuffle(dataset)
    for i, instance in enumerate(dataset):
        instance["case_id"] = f"{CASE_PREFIX}_{i + 1:03d}"
    return dataset


def save_heldout_csv(dataset, path):
    """Like generate_instances.save_to_csv, with the extra `tier` column (load_csv reads it as text)."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=HELDOUT_CSV_FIELDS)
        writer.writeheader()
        for instance in dataset:
            writer.writerow({
                "case_id": instance["case_id"],
                "difficulty": instance["difficulty"],
                "tier": instance["tier"],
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
    return path


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--hard", type=int, default=30, help="number of Hard instances (half solvable)")
    parser.add_argument("--harder", type=int, default=10, help="number of Harder instances (half solvable)")
    parser.add_argument("--seed", type=int, default=3001)
    parser.add_argument("--out", default=None, help="output folder (default: generated_data/)")
    args = parser.parse_args()

    out_path = (Path(args.out) if args.out else HERE / "generated_data") / OUTPUT_NAME
    data = generate_heldout({"Hard": args.hard, "Harder": args.harder}, args.seed,
                            known_instances(KNOWN_FILES, output=out_path))
    path = save_heldout_csv(data, out_path)
    for tier in TIERS:
        rows = [i for i in data if i["tier"] == tier]
        n_solvable = sum(i["solvable"] for i in rows)
        print(f"{tier:6} {len(rows)} instances ({n_solvable} solvable, {len(rows) - n_solvable} unsolvable)")
    print(f"-> {path}")
