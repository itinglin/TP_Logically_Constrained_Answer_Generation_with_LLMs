"""Hardest tier (2026-12-16): larger random problems, difficulty set by size only (as in ZebraLogic).

On ho_001 ... ho_066 the arms score close to the ceiling (Hard 98-100%, Harder about 90-98%). The Hardest tier makes
the problems harder by size alone, with the parameters fixed in generate_instances.SETTINGS["Hardest"]
(20-24 books, 8-10 shelves, 2-3 series, slack 0-1, at least 3 books with a sub-topic). No problem is selected
on model results: every instance is a random draw, half solvable, every unsolvable one passes the cheap pre-check,
and no seed or content of an earlier instance CSV is reused.

Two steps, so that the size is chosen without looking at the held-out problems:
1. pilot   : 10 throw-away problems (pi_001 ... pi_010, generated_data/pilot_instances.csv, Problem Sets Pilot/).
             A small Loop 2 run on them checks that the tier is neither solved by everyone nor by no one.
2. heldout : once the size is accepted, the held-out problems are drawn (default 26) and appended to the held-out
             set (ho_067 ...). The pilot instances are excluded.

Run from the repository root:
    python Problem_instance_generator/generate_hardest.py pilot
    python Problem_instance_generator/generate_hardest.py heldout --number 26
Then render the wordings (render_problem_texts.py --source ... --out ...) and audit them (validate_problem_sets.py).
"""

import argparse
import random

try:  # imported as a package (tests) or run as a script
    from .generate_hard_holdout import known_instances
    from .generate_hard_holdout import content_key
    from .generate_heldout_set import HERE, KNOWN_FILES, OUTPUT_NAME, save_heldout_csv
    from .generate_instances import generate_instance, load_csv, to_problem
    from .solver import SearchLimit, passes_precheck, solve
except ImportError:
    from generate_hard_holdout import content_key, known_instances
    from generate_heldout_set import HERE, KNOWN_FILES, OUTPUT_NAME, save_heldout_csv
    from generate_instances import generate_instance, load_csv, to_problem
    from solver import SearchLimit, passes_precheck, solve

TIER = "Hardest"
PILOT_PATH = HERE / "generated_data" / "pilot_instances.csv"
HELDOUT_PATH = HERE / "generated_data" / OUTPUT_NAME
PILOT_SEED, HELDOUT_SEED, SHUFFLE_SEED = 5001, 6001, 6002
# At this size the exact solver needs very long for some instances; Loop 2 and the scoring re-solve every
# problem, so an instance the solver cannot label within MAX_STEPS placements is skipped (deterministic).
MAX_STEPS = 200_000


def generate_tier(tier, number, rng, known_seeds, known_contents, max_attempts=200_000, solvable_count=None):
    """Like generate_heldout_set.generate_tier (unsolvable ones pass the pre-check, nothing reused), but
    instances the solver cannot label within MAX_STEPS are skipped. solvable_count: default half."""
    if solvable_count is None:
        solvable_count = number - number // 2
    wanted = {True: solvable_count, False: number - solvable_count}
    found = {True: [], False: []}
    for _ in range(max_attempts):
        if all(len(found[k]) >= wanted[k] for k in wanted):
            return found[True] + found[False]
        seed = rng.randint(0, 1_000_000)
        if seed in known_seeds:
            continue
        known_seeds.add(seed)
        instance = generate_instance(tier, seed)
        key = content_key(instance)
        if key in known_contents:
            continue
        problem = to_problem(instance)
        try:
            solution = solve(problem, max_steps=MAX_STEPS)
        except SearchLimit:
            continue
        solvable = solution is not None
        instance.update(solvable=solvable, passes_precheck=passes_precheck(problem), solution=solution or {})
        if (not solvable and not instance["passes_precheck"]) or len(found[solvable]) >= wanted[solvable]:
            continue
        instance["tier"], instance["difficulty"] = tier, "Hard"
        found[solvable].append(instance)
        known_contents.add(key)
    raise RuntimeError(f"Could not generate {number} {tier} instances")


def draw(number, prefix, start, seed, known):
    """`number` random Hardest instances (half solvable), numbered <prefix>_<start> ..."""
    drawn = generate_tier(TIER, number, random.Random(seed), set(known[0]), set(known[1]))
    random.Random(SHUFFLE_SEED).shuffle(drawn)
    for i, instance in enumerate(drawn):
        instance["case_id"] = f"{prefix}_{start + i:03d}"
    return drawn


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("step", choices=("pilot", "heldout"))
    parser.add_argument("--number", type=int, help="number of problems (default: pilot 10, heldout 26)")
    args = parser.parse_args()
    if args.step == "pilot":
        earlier = load_csv(PILOT_PATH) if PILOT_PATH.exists() else []  # earlier pilots are kept
        known = known_instances([*KNOWN_FILES, HELDOUT_PATH, PILOT_PATH])
        data = draw(args.number or 10, "pi", len(earlier) + 1, PILOT_SEED + len(earlier), known)
        save_heldout_csv(earlier + data, PILOT_PATH)
        path = PILOT_PATH
    else:
        existing = load_csv(HELDOUT_PATH)
        if any(row["tier"] == TIER for row in existing):
            raise SystemExit(f"{HELDOUT_PATH} already has {TIER} problems")
        known = known_instances([*KNOWN_FILES, HELDOUT_PATH, PILOT_PATH])
        data = draw(args.number or 26, "ho", len(existing) + 1, HELDOUT_SEED, known)
        save_heldout_csv(existing + data, HELDOUT_PATH)
        path = HELDOUT_PATH
    for instance in data:
        print(instance["case_id"], "solvable" if instance["solvable"] else "unsolvable",
              len(instance["books"]), "books", len(instance["shelves"]), "shelves")
    print(f"{len(data)} {TIER} instances -> {path}")


if __name__ == "__main__":
    main()
