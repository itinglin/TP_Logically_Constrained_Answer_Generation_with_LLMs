"""Run the three experiments of experiments/README.md in one go, within a fixed total time.

    python experiments/run_experiments.py --dry-run          # show the plan, the time estimate and the commands
    python experiments/run_experiments.py                    # run everything (needs MAKI_API_KEY)
    python experiments/run_experiments.py --only E1          # only the steps whose id starts with E1
    python experiments/run_experiments.py --total-minutes 60

Every step is one run_models.py call with its own results folder (tag below) and its own
wall-clock cap; a step only gets the time that is still left of --total-minutes. A step that
fails (e.g. a model is not available) is reported and the next step runs. At the end
compare.py writes experiments/results/report_{date_time}.md.
Results go to experiments/results/ (not loop_pipeline/results/).
"""

import argparse
import sys
import time
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent          # experiments/
REPO_DIR = BASE_DIR.parent
for path in (BASE_DIR, REPO_DIR, REPO_DIR / "loop_pipeline"):
    if str(path) not in sys.path:
        sys.path.append(str(path))

STRONG = "qwen3.5-122b-thinking"
WEAK = "gemma4-26b"          # experiments 1 and 3: fast, and it often gets round 1 right
FEEDBACK_MODEL = "gemma4-26b"   # experiment 2: fast and able to repair answers from feedback

# 2 solvable + 2 unsolvable instances per difficulty (all pass the precheck)
CASES = ["easy_001", "easy_003", "easy_002", "easy_004",
         "medium_001", "medium_002", "medium_004", "medium_005",
         "hard_001", "hard_003", "hard_002", "hard_007"]
SOLVABLE = ["easy_001", "easy_003", "medium_001", "medium_002", "hard_001", "hard_003"]

# id, tag, cap (minutes), expected minutes, run_models.py arguments
STEPS = [
    ("E1a", "e1_strong", 22, 17,
     ["--models", STRONG, "--max-rounds", "1", "--feedback-mode", "detailed", "--case-ids", *CASES]),
    ("E1b", "e1_weak_budget", 16, 8,
     ["--models", WEAK, "--max-rounds", "10", "--feedback-mode", "detailed", "--case-ids", *CASES,
      "--time-budget-from", "e1_strong", "--budget-model", STRONG]),
    ("E2-minimal", "e2_minimal", 7, 4,
     ["--models", FEEDBACK_MODEL, "--max-rounds", "5", "--feedback-mode", "minimal", "--case-ids", *CASES]),
    ("E2-raw", "e2_raw", 7, 4,
     ["--models", FEEDBACK_MODEL, "--max-rounds", "5", "--feedback-mode", "raw", "--case-ids", *CASES]),
    ("E2-detailed", "e2_detailed", 7, 4,
     ["--models", FEEDBACK_MODEL, "--max-rounds", "5", "--feedback-mode", "detailed", "--case-ids", *CASES]),
    ("E3a", "e3_alarm_weak", 6, 4,
     ["--models", WEAK, "--max-rounds", "2", "--fake-alarm", "--solvable-only", "--limit", "8"]),
    ("E3b", "e3_alarm_strong", 8, 5,
     ["--models", STRONG, "--max-rounds", "2", "--fake-alarm", "--case-ids", *SOLVABLE,
      "--round1-from", "e1_strong"]),
]


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--dry-run", action="store_true", help="only print the plan and the commands")
    parser.add_argument("--only", nargs="+", default=None, help="step id prefixes, e.g. E1 E3b")
    parser.add_argument("--total-minutes", type=float, default=88)
    args = parser.parse_args(argv)

    steps = [s for s in STEPS if not args.only or any(s[0].startswith(p) for p in args.only)]
    print(f"{'step':12} {'tag':16} {'expected':>9} {'cap':>5}")
    for step_id, tag, cap, expected, _ in steps:
        print(f"{step_id:12} {tag:16} {expected:>7} min {cap:>3} min")
    print(f"{'total':29} {sum(s[3] for s in steps):>7} min {sum(s[2] for s in steps):>3} min "
          f"(hard limit {args.total_minutes:g} min)\n")
    if args.dry_run:
        for step_id, tag, cap, _, step_args in steps:
            print(f"# {step_id}\npython loop_pipeline/run_models.py --tag {tag} --max-minutes {cap} "
                  f"--results-dir experiments/results {' '.join(step_args)}\n")
        print("python experiments/compare.py")
        return

    import compare   # experiments/compare.py; also points run_models at experiments/results
    from loop_pipeline import run_models
    run_models.check_api_key()   # fail once here instead of in every step
    deadline = time.time() + args.total_minutes * 60
    for step_id, tag, cap, _, step_args in steps:
        left = (deadline - time.time()) / 60
        if left < 1:
            print(f"\n######## {step_id}: skipped, the total time limit is reached")
            continue
        minutes = min(cap, left)
        print(f"\n\n######################## {step_id} ({tag}), at most {minutes:.0f} min")
        try:
            run_models.main(["--tag", tag, "--max-minutes", f"{minutes:.1f}", *step_args])
        except (SystemExit, Exception) as e:   # keep going with the next step
            print(f"######## {step_id} failed: {e}")
    compare.write_report()


if __name__ == "__main__":
    main()
