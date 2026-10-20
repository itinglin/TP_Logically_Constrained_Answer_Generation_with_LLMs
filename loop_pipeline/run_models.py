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

Experiment options (see experiments/README.md):
    --feedback-mode     minimal | raw | detailed (default: the config's mode)
    --time-budget-from  earlier experiment (folder or tag): each case gets the LLM time that
                        --budget-model needed there as its time budget; no new round starts after it
    --round1-from       earlier experiment: reuse its round-1 answers of the same model (no LLM call)
    --fake-alarm        a valid round-1 answer gets a false Rule 4 violation as feedback
    --solvable-only     only solvable instances
    --max-minutes       wall-clock limit of this call; instances that did not start in time are not run

Run from the repository root (TP_tiered_pipeline), with MAKI_API_KEY set:
    python loop_pipeline/run_models.py --tag baseline
    python loop_pipeline/run_models.py --tag solv_unsolv --case-ids easy_001 easy_002 medium_001 medium_004 hard_001 hard_002
    python loop_pipeline/run_models.py --tag all --limit 0 --models llama-3.3-70b gemma4-26b --max-rounds 5
"""

import argparse
import json
import os
import re
import sys
import time
import traceback
from collections import defaultdict
from datetime import datetime
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
for path in (BASE_DIR, BASE_DIR.parent):
    if str(path) not in sys.path:
        sys.path.append(str(path))

from loop_pipeline import run_batch  # noqa: E402
from loop_pipeline.summarize import write_summary  # noqa: E402
from loop_pipeline.verbalizer import MODES  # noqa: E402

MODELS = [
    "qwen3.5-122b-thinking",
    "llama-3.3-70b",
    "gemma4-26b",
    "qwen3.8-27b-short",
    "ministral-3-14b",
]
RESULTS_DIR = BASE_DIR / "results"

_load = run_batch.load_batch_config


def check_api_key():
    """Stop early with a clear message if MAKI_API_KEY is missing or not a real key."""
    key = os.environ.get("MAKI_API_KEY", "").strip()
    if not key:
        raise SystemExit("Set the environment variable MAKI_API_KEY first.")
    if not key.isascii() or " " in key:
        raise SystemExit("MAKI_API_KEY is not a valid key (it contains spaces or non-ASCII characters, "
                         "e.g. a placeholder text). Set it to your real key: $env:MAKI_API_KEY = \"sk-...\"")


def find_experiment(ref):
    """Experiment folder from a path, a folder name in results/, or a tag (the latest *_{tag} folder)."""
    for candidate in (Path(ref), RESULTS_DIR / ref):
        if (candidate / "stats.jsonl").is_file():
            return candidate.resolve()
    matches = sorted(p for p in RESULTS_DIR.glob(f"*_{ref}") if (p / "stats.jsonl").is_file())
    if not matches:
        raise SystemExit(f"No experiment with stats.jsonl found for {ref!r} in {RESULTS_DIR}")
    return matches[-1]


def time_budgets(exp_dir, model):
    """{case_id: LLM seconds} of `model` in an experiment (the latest run of each case)."""
    runs = defaultdict(dict)
    for line in (exp_dir / "stats.jsonl").read_text(encoding="utf-8").splitlines():
        if line.strip():
            r = json.loads(line)
            if r["model"] == model:
                runs[(r["case_id"], r["run_id"])][r["round"]] = r["seconds"] or 0
    budgets = {}
    for (case_id, _), rounds in sorted(runs.items(), key=lambda kv: kv[0][1]):
        budgets[case_id] = round(sum(rounds.values()), 2)
    if not budgets:
        raise SystemExit(f"{exp_dir.name}: no rows of model {model!r} for the time budget")
    return budgets


def main(argv=None):
    """Run one experiment and return its folder. argv: list of arguments (None = command line)."""
    parser = argparse.ArgumentParser()
    parser.add_argument("config", nargs="?", default=str(run_batch.DEFAULT_CONFIG))
    parser.add_argument("--models", nargs="+", default=MODELS)
    parser.add_argument("--case-ids", nargs="+", default=None, help="run exactly these instances, e.g. easy_002 hard_002")
    parser.add_argument("--limit", type=int, default=None,
                        help="instances per difficulty: default 1, 0 = all (with --case-ids: all listed)")
    parser.add_argument("--max-rounds", type=int, default=3)
    parser.add_argument("--tag", default="run", help="short name of the experiment, used in the folder name")
    parser.add_argument("--note", default="", help="free text stored in experiment.json (what you are testing)")
    parser.add_argument("--feedback-mode", choices=MODES, default=None, help="default: the config's mode")
    parser.add_argument("--time-budget-from", default=None, help="experiment folder or tag with the reference model")
    parser.add_argument("--budget-model", default="qwen3.5-122b-thinking", help="reference model for the time budget")
    parser.add_argument("--round1-from", default=None, help="experiment folder or tag with saved round-1 answers")
    parser.add_argument("--fake-alarm", action="store_true", help="false Rule 4 feedback after a valid round 1")
    parser.add_argument("--solvable-only", action="store_true", help="only solvable instances")
    parser.add_argument("--max-minutes", type=float, default=None, help="wall-clock limit of this call")
    parser.add_argument("--results-dir", default=None, help="parent folder of the experiment folders "
                                                             "(default: loop_pipeline/results)")
    args = parser.parse_args(argv)
    global RESULTS_DIR
    if args.results_dir:
        RESULTS_DIR = Path(args.results_dir).resolve()
    if args.limit is None:
        args.limit = 0 if args.case_ids else 1   # 0 = no limit

    check_api_key()

    budget_dir = find_experiment(args.time_budget_from) if args.time_budget_from else None
    budgets = time_budgets(budget_dir, args.budget_model) if budget_dir else None
    round1_dir = find_experiment(args.round1_from) / "answers" if args.round1_from else None
    deadline = time.time() + args.max_minutes * 60 if args.max_minutes else None

    started = datetime.now()
    tag = re.sub(r"[^A-Za-z0-9_-]+", "_", args.tag)
    experiment_id = f"{started:%Y-%m-%d_%H%M}_{tag}"
    exp_dir = RESULTS_DIR / experiment_id
    exp_dir.mkdir(parents=True, exist_ok=False)   # never overwrite an earlier experiment

    base_cfg = _load(args.config)
    feedback_mode = args.feedback_mode or base_cfg["feedback"]["mode"]
    experiment = {
        "experiment_id": experiment_id,
        "note": args.note,
        "started": started.isoformat(timespec="seconds"),
        "finished": None,
        "config": Path(args.config).name,
        "models": args.models,
        "case_ids": args.case_ids,
        "limit_per_difficulty": args.limit,
        "solvable_only": args.solvable_only,
        "max_rounds": args.max_rounds,
        "precheck": False,
        "temperature": base_cfg["llm"]["temperature"],
        "feedback_mode": feedback_mode,
        "time_budget_from": budget_dir.name if budget_dir else None,
        "budget_model": args.budget_model if budget_dir else None,
        "round1_from": round1_dir.parent.name if round1_dir else None,
        "fake_alarm": args.fake_alarm,
        "max_minutes": args.max_minutes,
        "errors": {},
    }
    exp_file = exp_dir / "experiment.json"
    exp_file.write_text(json.dumps(experiment, indent=2, ensure_ascii=False), encoding="utf-8")

    def load(path, model):
        cfg = _load(path)
        cfg["llm"]["model"] = model
        cfg["feedback"]["mode"] = feedback_mode
        run = cfg["run"]
        run.update(max_rounds=args.max_rounds, precheck=False, solvable_only=args.solvable_only,
                   time_budgets=budgets, round1_dir=round1_dir, fake_alarm=args.fake_alarm, deadline=deadline)
        if args.case_ids:
            run["case_ids"] = args.case_ids
        cfg["output"].update(dir=exp_dir / "answers", problem_dir=exp_dir / "problems",
                             log_file=exp_dir / "stats.jsonl")
        return cfg

    extra_info = {"experiment_id": experiment_id, "fake_alarm_mode": args.fake_alarm}
    try:
        for model in args.models:
            run_batch.load_batch_config = lambda path, model=model: load(path, model)   # main() reads the config here
            print(f"\n\n==================================== MODEL: {model}")
            try:
                run_batch.main(args.config, limit=args.limit, extra_info=extra_info)
            except Exception as e:   # one failing model (wrong name, timeout, ...) does not stop the others
                traceback.print_exc()
                experiment["errors"][model] = f"{type(e).__name__}: {e}"
    finally:
        run_batch.load_batch_config = _load

    experiment["finished"] = datetime.now().isoformat(timespec="seconds")
    exp_file.write_text(json.dumps(experiment, indent=2, ensure_ascii=False), encoding="utf-8")
    summary = write_summary(exp_dir)
    print("\n\n" + summary)
    print(f"Experiment folder: {exp_dir}")
    return exp_dir


if __name__ == "__main__":
    main()
