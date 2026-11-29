"""Quick comparison of several MAKI models: a thin wrapper around run_batch.run_experiment.

Same result folder as run_batch.py (results/{YYYY-MM-DD_HHMM}_{tag}/ with experiment.json,
stats.jsonl, answers/, problems/, summary.md). The differences are only the defaults:

    --models       5 models (MODELS below) instead of [llm] model of the config
    --max-rounds   3, always replaces [run] max_rounds
    --limit        1 instance per CSV file (with --case-ids: all listed instances)
    precheck       always false
    a failed LLM request is recorded as the outcome "llm_error" of that problem and the other
    problems and models still run (on_llm_error = "continue")

For everything else use run_batch.py (--model, --parallel, --resume).

Run from the repository root, with MAKI_API_KEY set:
    python loop_pipeline/run_models.py --tag baseline
    python loop_pipeline/run_models.py --tag solv_unsolv --case-ids easy_001 easy_002 medium_001 medium_004 hard_001 hard_002
    python loop_pipeline/run_models.py --models llama-3.3-70b gemma4-26b --max-rounds 5
"""

import argparse
import sys
from pathlib import Path

if not __package__:   # run as a script (python loop_pipeline/run_models.py): make the repo root importable
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from loop_pipeline import run_batch  # noqa: E402

MODELS = [
    "qwen3.5-122b-thinking",
    "llama-3.3-70b",
    "gemma4-26b",
    "qwen3.8-27b-short",
    "ministral-3-14b",
]


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("config", nargs="?", default=str(run_batch.DEFAULT_CONFIG))
    parser.add_argument("--models", nargs="+", default=MODELS)
    parser.add_argument("--case-ids", nargs="+", default=None, help="run exactly these instances, e.g. easy_002 hard_002")
    parser.add_argument("--limit", type=int, default=None,
                        help="instances per CSV file (default 1; with --case-ids: all listed; 0 = all)")
    parser.add_argument("--max-rounds", type=int, default=3)
    parser.add_argument("--tag", default="run", help="short name of the experiment, used in the folder name")
    parser.add_argument("--note", default="", help="free text stored in experiment.json (what you are testing)")
    parser.add_argument("--parallel", type=int, default=1, metavar="N", help="run up to N models at the same time")
    args = parser.parse_args(argv)
    if args.limit is None:
        args.limit = 0 if args.case_ids else 1   # 0 = no limit

    return run_batch.run_experiment(
        args.config, tag=args.tag, note=args.note, limit=args.limit, models=args.models, parallel=args.parallel,
        overrides={"max_rounds": args.max_rounds, "precheck": False, "case_ids": args.case_ids,
                   "on_llm_error": "continue"})


if __name__ == "__main__":
    main()
