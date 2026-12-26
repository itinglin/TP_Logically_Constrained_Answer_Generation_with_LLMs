"""The problem set of the pipeline test plan (2026-12-26): 15 Hard and 27 Hardest problems, two thirds solvable.

New random draws with the same generator, solver and labels as the held-out set. No seed or content of an
earlier instance CSV (dev, held-out, pilot, shared sets) is reused, every unsolvable problem passes the cheap
pre-check, and no problem is selected on model results. Case ids: fi_001 ... in a fixed shuffled order.

Run from the repository root:
    python Problem_instance_generator/generate_final_set.py
    python Problem_instance_generator/render_problem_texts.py --variants pv1 pv3b \\
        --source Problem_instance_generator/generated_data/final_instances.csv --out "Problem Sets Final"
    python Problem_instance_generator/validate_problem_sets.py --dataset final
"""

import random

try:  # imported as a package (tests) or run as a script
    from .generate_hard_holdout import known_instances
    from .generate_hardest import HELDOUT_PATH, PILOT_PATH, generate_tier
    from .generate_heldout_set import HERE, KNOWN_FILES, save_heldout_csv
except ImportError:
    from generate_hard_holdout import known_instances
    from generate_hardest import HELDOUT_PATH, PILOT_PATH, generate_tier
    from generate_heldout_set import HERE, KNOWN_FILES, save_heldout_csv

FINAL_PATH = HERE / "generated_data" / "final_instances.csv"
EARLIER_FILES = (*KNOWN_FILES, HELDOUT_PATH, PILOT_PATH)
COUNTS = {"Hard": (15, 10), "Hardest": (27, 18)}   # tier: (problems, solvable)
SEED, SHUFFLE_SEED = 7001, 7002


def draw_final():
    seeds, contents = known_instances(EARLIER_FILES)
    rng = random.Random(SEED)
    data = []
    for tier, (number, solvable) in COUNTS.items():
        data += generate_tier(tier, number, rng, seeds, contents, solvable_count=solvable)
    random.Random(SHUFFLE_SEED).shuffle(data)
    for i, instance in enumerate(data, start=1):
        instance["case_id"] = f"fi_{i:03d}"
    return data


if __name__ == "__main__":
    if FINAL_PATH.exists():
        raise SystemExit(f"{FINAL_PATH} exists already; it is never redrawn")
    dataset = draw_final()
    save_heldout_csv(dataset, FINAL_PATH)
    for tier in COUNTS:
        rows = [i for i in dataset if i["tier"] == tier]
        print(f"{tier}: {len(rows)} problems, {sum(i['solvable'] for i in rows)} solvable")
    print(f"-> {FINAL_PATH}")
