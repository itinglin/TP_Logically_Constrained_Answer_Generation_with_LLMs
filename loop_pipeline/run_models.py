"""Run the batch loop (scenario 3: generate -> check -> feedback) for several MAKI models.

Every call is one "experiment" and gets its own folder, so runs never mix:

    loop_pipeline/results/{YYYY-MM-DD_HHMM}_{tag}/
        experiment.json   settings of this experiment (models, case_ids, max_rounds, ...)
        stats.jsonl       one JSON line per round (all models)
        answers/          {case_id}_{model}_round{n}.txt
        problems/         {case_id}.txt, the problem text sent to the models
        summary.md        result tables, written at the end (see summarize.py)

Uses configs/batch_loop.toml, but overrides: model, max_rounds, precheck = false, output paths,
and limit = 1 (one Easy, one Medium, one Hard) unless --case-ids is given.

Run from the repository root (TP_tiered_pipeline), with MAKI_API_KEY set:
    python loop_pipeline/run_models.py --tag baseline
    python loop_pipeline/run_models.py --tag solv_unsolv --case-ids easy_001 easy_002 medium_001 medium_004 hard_001 hard_002
    python loop_pipeline/run_models.py --models llama-3.3-70b gemma4-26b --max-rounds 5
"""

import argparse
import os
import re
import sys
import time
import traceback
from datetime import datetime
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
for path in (BASE_DIR, BASE_DIR.parent):
    if str(path) not in sys.path:
        sys.path.append(str(path))

from loop_pipeline import run_batch  # noqa: E402
from loop_pipeline.summarize import write_summary  # noqa: E402

MODELS = [
    "qwen3.5-122b-thinking",
    "llama-3.3-70b",
    "gemma4-26b",
    "qwen3.8-27b-short",
    "ministral-3-14b",
]
RESULTS_DIR = BASE_DIR / "results"

_load = run_batch.load_batch_config


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("config", nargs="?", default=str(run_batch.DEFAULT_CONFIG))
    parser.add_argument("--models", nargs="+", default=MODELS)
    parser.add_argument("--case-ids", nargs="+", default=None, help="run exactly these instances, e.g. easy_002 hard_002")
    parser.add_argument("--limit", type=int, default=None,
                        help="instances per difficulty (default 1; with --case-ids: all listed)")
    parser.add_argument("--max-rounds", type=int, default=3)
    parser.add_argument("--tag", default="run", help="short name of the experiment, used in the folder name")
    parser.add_argument("--note", default="", help="free text stored in experiment.json (what you are testing)")
    args = parser.parse_args()
    if args.limit is None:
        args.limit = 0 if args.case_ids else 1   # 0 = no limit

    if "MAKI_API_KEY" not in os.environ:
        raise SystemExit("Set the environment variable MAKI_API_KEY first.")

    started, start = datetime.now().astimezone(), time.perf_counter()
    tag = re.sub(r"[^A-Za-z0-9_-]+", "_", args.tag)
    experiment_id = f"{started:%Y-%m-%d_%H%M}_{tag}"
    exp_dir = RESULTS_DIR / experiment_id
    exp_dir.mkdir(parents=True, exist_ok=False)   # never overwrite an earlier experiment

    base_cfg = _load(args.config)
    experiment = {
        "experiment_id": experiment_id,
        "note": args.note,
        "started": started.isoformat(timespec="seconds"),
        "finished": None,
        "seconds": None,          # wall-clock time of the whole experiment (all models)
        "wall_seconds": None,     # explicit alias; keep seconds for older readers
        "config": Path(args.config).name,
        "models": args.models,
        "model_times": {},        # per model: timestamps, batch/legacy seconds, llm_seconds
        "case_ids": args.case_ids,
        "limit_per_difficulty": args.limit,
        "max_rounds": args.max_rounds,
        "precheck": False,
        "temperature": base_cfg["llm"]["temperature"],
        "feedback_mode": base_cfg["feedback"]["mode"],
        "errors": {},
    }
    exp_file = exp_dir / "experiment.json"
    run_batch.write_experiment(exp_file, experiment)

    def model_done(model, timing):   # saved after every model, so an interrupted run keeps the finished ones
        experiment["model_times"][model] = timing
        run_batch.write_experiment(exp_file, experiment)

    def load(path, model):
        cfg = _load(path)
        cfg["llm"]["model"] = model
        cfg["run"]["max_rounds"] = args.max_rounds
        cfg["run"]["precheck"] = False
        if args.case_ids:
            cfg["run"]["case_ids"] = args.case_ids
        cfg["output"].update(dir=exp_dir / "answers", problem_dir=exp_dir / "problems",
                             log_file=exp_dir / "stats.jsonl")
        return cfg

    for model in args.models:
        run_batch.load_batch_config = lambda path, model=model: load(path, model)   # main() reads the config through this
        print(f"\n\n==================================== MODEL: {model}")
        try:
            run_batch.main(args.config, limit=args.limit, extra_info={"experiment_id": experiment_id},
                           on_model_done=model_done)
        except Exception as e:   # one failing model (wrong name, timeout, ...) does not stop the others
            traceback.print_exc()
            experiment["errors"][model] = f"{type(e).__name__}: {e}"
            run_batch.write_experiment(exp_file, experiment)

    experiment["finished"] = datetime.now().astimezone().isoformat(timespec="seconds")
    experiment["seconds"] = round(time.perf_counter() - start, 1)
    experiment["wall_seconds"] = experiment["seconds"]
    run_batch.write_experiment(exp_file, experiment)
    summary = write_summary(exp_dir)
    print("\n\n" + summary)
    print(f"Experiment folder: {exp_dir}")


if __name__ == "__main__":
    main()
