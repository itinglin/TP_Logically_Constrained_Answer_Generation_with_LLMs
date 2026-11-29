"""New Hard instances for the hard-only E4 follow-up (E4-H), disjoint from every existing instance.

Why: E4 showed that on Easy/Medium problems round 1 is already right about 75% of the time, so the
feedback loop has little room to act. E4-H therefore uses Hard problems only. Its instances must not
overlap with any instance used so far (baseline, E4, shared Hard-5 sets, component ablation), so this
script draws new instances with the existing generator and skips every instance whose seed or content
already exists in one of the known instance CSV files.

Properties of the output (same generator, solver and labels as generate_instances.py):
- difficulty Hard (Rules 1-9, topic hierarchy), 11-14 books, 5-6 shelves;
- half solvable, half unsolvable; every unsolvable instance passes the cheap pre-check, so it is not
  trivially unsolvable; labels come from the exact solver;
- case ids hardh_001 ... (prefix "hardh" = Hard held-out), so they never collide with hard_0xx.

Run from the repository root:
    python Problem_instance_generator/generate_hard_holdout.py                 # 30 instances, seed 2027
    python Problem_instance_generator/generate_hard_holdout.py --cases 30 --seed 2027 --out generated_data
Output: Problem_instance_generator/generated_data/hard_holdout_instances.csv
"""

import argparse
import json
import random
from pathlib import Path

try:  # imported as a package (tests) or run as a script
    from .generate_instances import generate_instance, label, load_csv, save_to_csv
except ImportError:
    from generate_instances import generate_instance, label, load_csv, save_to_csv

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
CASE_PREFIX = "hardh"
OUTPUT_NAME = "hard_holdout_instances.csv"
# Every instance CSV used so far; instances in these files are never drawn again.
KNOWN_CSV_FILES = (
    HERE / "generated_data" / "easy_instances.csv",
    HERE / "generated_data" / "medium_instances.csv",
    HERE / "generated_data" / "hard_instances.csv",
    ROOT / "loop_pipeline" / "datasets" / "shared_hard_5_v1" / "instances.csv",
    ROOT / "loop_pipeline" / "datasets" / "shared_hard_5_v2" / "instances.csv",
    ROOT / "loop_pipeline" / "datasets" / "component_ablation_v1" / "instances.csv",
)


def content_key(instance):
    """Order-independent identity of an instance (books and shelves with all attributes)."""
    books = sorted(json.dumps(b, sort_keys=True) for b in instance["books"])
    shelves = sorted(json.dumps(s, sort_keys=True) for s in instance["shelves"])
    return json.dumps([books, shelves])


def known_instances(files=KNOWN_CSV_FILES, output=None):
    """(seeds, content keys) of all instances that exist already (the output file itself is ignored).

    A listed file that does not exist is an error: skipping it silently could put instances that
    were used before into the held-out set.
    """
    seeds, contents = set(), set()
    for path in files:
        path = Path(path)
        if output is not None and path.resolve() == Path(output).resolve():
            continue
        if not path.is_file():
            raise FileNotFoundError(f"Known instance file not found: {path} (see KNOWN_CSV_FILES)")
        for row in load_csv(path):
            seeds.add(row["seed"])
            contents.add(content_key(row))
    return seeds, contents


def generate_holdout(number_of_cases=30, seed=2027, known=(set(), set()), max_attempts=200_000):
    """number_of_cases new Hard instances (half solvable, half unsolvable), none of them in `known`."""
    known_seeds, known_contents = known
    rng = random.Random(seed)
    wanted = {True: number_of_cases - number_of_cases // 2, False: number_of_cases // 2}
    found = {True: [], False: []}
    used_seeds = set()
    for _ in range(max_attempts):
        if all(len(found[k]) >= wanted[k] for k in wanted):
            break
        instance_seed = rng.randint(0, 1_000_000)
        if instance_seed in known_seeds or instance_seed in used_seeds:
            continue
        used_seeds.add(instance_seed)
        instance = generate_instance("Hard", instance_seed)
        if content_key(instance) in known_contents:
            continue
        instance = label(instance)
        key = instance["solvable"]
        if not key and not instance["passes_precheck"]:
            continue  # trivially unsolvable (the pre-check alone would find it)
        if len(found[key]) < wanted[key]:
            found[key].append(instance)
            known_contents = known_contents | {content_key(instance)}
    else:
        raise RuntimeError(f"Could not generate {number_of_cases} new balanced Hard instances")
    dataset = found[True] + found[False]
    rng.shuffle(dataset)
    for i, instance in enumerate(dataset):
        instance["case_id"] = f"{CASE_PREFIX}_{i + 1:03d}"
    return dataset


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--cases", type=int, default=30, help="number of instances (half solvable)")
    parser.add_argument("--seed", type=int, default=2027)
    parser.add_argument("--out", default=None, help="output folder (default: generated_data/)")
    args = parser.parse_args()

    out_folder = Path(args.out) if args.out else HERE / "generated_data"
    data = generate_holdout(args.cases, args.seed, known_instances(output=out_folder / OUTPUT_NAME))
    path = save_to_csv(data, OUTPUT_NAME, out_folder)
    n_solvable = sum(i["solvable"] for i in data)
    print(f"Hard held-out: {len(data)} instances ({n_solvable} solvable, {len(data) - n_solvable} unsolvable) -> {path}")
