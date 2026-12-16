"""Tight held-out problems: 14 new instances (10 solvable + 4 unsolvable) appended to the held-out set as
ho_051 ... ho_064, tier "Tight".

Why (2026-12-16): on the 50 held-out problems the arms (A / C, verbalizer, SHACL source) could not be told apart.
Every Hard problem was solved by every arm, and almost every error was a false UNSOLVABLE on a few Harder problems.
Those problems (ho_016, ho_018, ho_019, ho_043) have no free space (slack 0-1) and several capacity-1 shelves,
so each top-level topic group has to be split exactly over the shelves (Rule 3). The number of valid
assignments alone did not predict the errors (some Hard problems with 2-9 solutions were always solved).

Tight tier: same rules (Rules 1-9) and the Harder size (15-18 books, 6-8 shelves, 1-3 series, at least 2 books
with a sub-topic), plus
- slack 0: total capacity = number of books;
- at least 3 shelves of capacity 1;
- solvable: at most MAX_SOLUTIONS valid assignments (count_solutions.py);
- unsolvable: passes the cheap pre-check and becomes solvable when one shelf gets one more place,
  so it is not obviously impossible.
No seed or content of an earlier instance CSV (including ho_001 ... ho_050) is reused.

Run from the repository root:
    python Problem_instance_generator/generate_tight_set.py
Then render the wordings (render_problem_texts.py) and audit them (validate_problem_sets.py --dataset heldout).
"""

import argparse
import copy
import random

try:  # imported as a package (tests) or run as a script
    from .count_solutions import count_solutions
    from .generate_hard_holdout import content_key, known_instances
    from .generate_heldout_set import HELDOUT_CSV_FIELDS, KNOWN_FILES, OUTPUT_NAME, HERE, save_heldout_csv
    from . import generate_instances
    from .generate_instances import SETTINGS, generate_instance, label, load_csv, solve, to_problem
except ImportError:
    import generate_instances
    from count_solutions import count_solutions
    from generate_hard_holdout import content_key, known_instances
    from generate_heldout_set import HELDOUT_CSV_FIELDS, KNOWN_FILES, OUTPUT_NAME, HERE, save_heldout_csv
    from generate_instances import SETTINGS, generate_instance, label, load_csv, solve, to_problem

TIER = "Tight"
SETTINGS[TIER] = dict(SETTINGS["Harder"], slack=(0, 0))
# The tight tier uses the topic hierarchy (Rule 9) like Hard and Harder
generate_instances.HIERARCHY_LEVELS = (*generate_instances.HIERARCHY_LEVELS, TIER)
MIN_CAPACITY_ONE = 3
MAX_SOLUTIONS = 200
COUNTS = {True: 10, False: 4}


def near_solvable(instance):
    """True if one more place on some shelf makes the unsolvable instance solvable."""
    for i in range(len(instance["shelves"])):
        relaxed = copy.deepcopy(instance)
        relaxed["shelves"][i]["capacity"] += 1
        if solve(to_problem(relaxed)) is not None:
            return True
    return False


def generate_tight(seed=4001, known=(set(), set()), counts=None, max_attempts=500_000):
    counts = counts or dict(COUNTS)
    rng = random.Random(seed)
    known_seeds, known_contents = set(known[0]), set(known[1])
    found = {True: [], False: []}
    for _ in range(max_attempts):
        if all(len(found[k]) >= counts[k] for k in counts):
            break
        instance_seed = rng.randint(0, 1_000_000)
        if instance_seed in known_seeds:
            continue
        known_seeds.add(instance_seed)
        instance = generate_instance(TIER, instance_seed)
        if sum(s["capacity"] == 1 for s in instance["shelves"]) < MIN_CAPACITY_ONE:
            continue
        key = content_key(instance)
        if key in known_contents:
            continue
        instance = label(instance)
        solvable = instance["solvable"]
        if len(found[solvable]) >= counts[solvable]:
            continue
        if solvable:
            n = count_solutions(to_problem(instance), cap=MAX_SOLUTIONS + 1)
            if n > MAX_SOLUTIONS:
                continue
            instance["n_solutions"] = n
        elif not (instance["passes_precheck"] and near_solvable(instance)):
            continue
        instance["tier"], instance["difficulty"] = TIER, "Hard"
        found[solvable].append(instance)
        known_contents.add(key)
    else:
        raise RuntimeError("Could not generate the tight instances")
    dataset = found[True] + found[False]
    rng.shuffle(dataset)
    return dataset


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--seed", type=int, default=4001)
    args = parser.parse_args()
    path = HERE / "generated_data" / OUTPUT_NAME
    existing = load_csv(path)
    if any(row.get("tier") == TIER for row in existing):
        raise SystemExit(f"{path} already has {TIER} instances")
    known = known_instances([*KNOWN_FILES, path])
    tight = generate_tight(args.seed, known)
    for i, instance in enumerate(tight):
        instance["case_id"] = f"ho_{len(existing) + i + 1:03d}"
        print(instance["case_id"], "solvable" if instance["solvable"] else "unsolvable",
              len(instance["books"]), "books", len(instance["shelves"]), "shelves",
              "solutions:", instance.get("n_solutions", 0))
    save_heldout_csv(existing + tight, path)
    print(f"{len(tight)} {TIER} instances appended to {path}")


if __name__ == "__main__":
    main()
