"""Append a second batch of random Harder problems to the held-out set: ho_051 ... ho_066 (16 problems).

Why (2026-12-16): on ho_001 ... ho_050 the arms could only be told apart on the Harder problems (every arm solved
every Hard problem), and there were only 12 solvable Harder problems. This batch adds more Harder problems.

The problems are drawn at random with the unchanged Harder settings of generate_instances.py (15-18 books, 6-8
shelves, 1-3 series, slack 0-1, at least 2 books with a sub-topic) and the same rules as generate_heldout_set.py:
half solvable, every unsolvable problem passes the cheap pre-check, no seed or content of an earlier instance
CSV is reused. No other selection is made (in particular nothing learnt from the model results), so the batch
is as representative of the Harder tier as ho_031 ... ho_050.

Run from the repository root:
    python Problem_instance_generator/add_harder_batch.py
Then render the wordings (render_problem_texts.py) and audit them (validate_problem_sets.py --dataset heldout).
"""

import argparse
import random

try:  # imported as a package (tests) or run as a script
    from .generate_hard_holdout import known_instances
    from .generate_heldout_set import HERE, KNOWN_FILES, OUTPUT_NAME, generate_tier, save_heldout_csv
    from .generate_instances import load_csv
except ImportError:
    from generate_hard_holdout import known_instances
    from generate_heldout_set import HERE, KNOWN_FILES, OUTPUT_NAME, generate_tier, save_heldout_csv
    from generate_instances import load_csv

BATCH_SIZE, SEED, SHUFFLE_SEED = 16, 4001, 4002


def harder_batch(existing, known, number=BATCH_SIZE, seed=SEED, shuffle_seed=SHUFFLE_SEED):
    """`number` new random Harder instances (half solvable), numbered after the existing ones.

    known  (seeds, content keys) of every earlier instance, including `existing`.
    """
    drawn = generate_tier("Harder", number, random.Random(seed), set(known[0]), set(known[1]))
    random.Random(shuffle_seed).shuffle(drawn)
    for i, instance in enumerate(drawn):
        instance["case_id"] = f"ho_{len(existing) + i + 1:03d}"
    return drawn


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--number", type=int, default=BATCH_SIZE)
    args = parser.parse_args()
    path = HERE / "generated_data" / OUTPUT_NAME
    existing = load_csv(path)
    if len(existing) != 50:
        raise SystemExit(f"{path} should have the 50 problems ho_001 ... ho_050 (found {len(existing)})")
    batch = harder_batch(existing, known_instances([*KNOWN_FILES, path]), args.number)
    save_heldout_csv(existing + batch, path)
    for instance in batch:
        print(instance["case_id"], "solvable" if instance["solvable"] else "unsolvable",
              len(instance["books"]), "books", len(instance["shelves"]), "shelves")
    print(f"{len(batch)} Harder instances appended to {path}")


if __name__ == "__main__":
    main()
