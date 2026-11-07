"""Batch run: generated instances (CSV) -> problem text -> LLM loop -> check -> stats.jsonl.

Connects Problem_instance_generator to the loop of answer_generation.py:
for every instance of the CSV files in the config, the instance is converted to problem text
(instances.py), the rules file of its difficulty is used as system prompt, and run_loop() runs the
generate -> check -> feedback loop. Every round is logged with case_id, difficulty and the
solver's ground truth (expected_solvable); the final round also has the outcome.

Every command-line run is one experiment with its own folder (as in run_models.py), so runs never mix:

    loop_pipeline/results/{YYYY-MM-DD_HHMM}_{tag}/
        experiment.json   settings of this experiment (models, case_ids, max_rounds, ...)
        stats.jsonl       one JSON line per round (all models)
        answers/          {case_id}_{model}_round{n}.txt
        problems/         {case_id}.txt, the problem text sent to the models
        summary.md        result tables, written at the end (see summarize.py)

The [output] paths of the config are only used when main() is called without experiment_dir.

Run from the repository root:
    python loop_pipeline/run_batch.py                                    # configs/batch_loop.toml, MAKI
    python loop_pipeline/run_batch.py loop_pipeline/configs/batch_loop.toml --tag my_test --limit 2
    python loop_pipeline/run_batch.py --difficulty Easy --limit 1 --note "quick check"
    python loop_pipeline/run_batch.py loop_pipeline/configs/example_batch_loop.toml --model qwen3.8-27b
"""

import argparse
import json
import os
import re
import sys
try:
    import tomllib
except ModuleNotFoundError:
    import tomli as tomllib
import time
from collections import Counter
from datetime import datetime
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
for path in (BASE_DIR, BASE_DIR.parent):   # loop_pipeline/ (for loop_checker) and the repo root
    if str(path) not in sys.path:
        sys.path.append(str(path))

from openai import OpenAI  # noqa: E402

from loop_pipeline.answer_generation import (PROMPT_VERSION, check_consistency_mode, is_solvable,  # noqa: E402
                                             problem_from_text, run_loop)
from loop_pipeline.instances import instance_to_problem_text, load_csv, to_problem  # noqa: E402
from loop_pipeline.summarize import write_summary  # noqa: E402
from loop_pipeline.verbalizer import MODES  # noqa: E402

DEFAULT_CONFIG = BASE_DIR / "configs" / "batch_loop.toml"
DIFFICULTIES = ("Easy", "Medium", "Hard")
RESULTS_DIR = BASE_DIR / "results"


def load_batch_config(path):
    """Read a batch config. Paths in it are relative to loop_pipeline/."""
    with open(path, "rb") as f:
        cfg = tomllib.load(f)
    # [output] is optional: command-line runs write to results/{date_time}_{tag}/ instead
    inp, run, out = cfg["input"], cfg["run"], cfg.setdefault("output", {})

    inp["instances_files"] = [BASE_DIR / p for p in inp["instances_files"]]
    inp["rules_files"] = {d: BASE_DIR / p for d, p in inp["rules_files"].items()}
    for key in ("ontology_file", "shacl_file"):
        inp[key] = BASE_DIR / inp[key]
    out["dir"] = BASE_DIR / out.get("dir", "runs/batch")
    out["log_file"] = BASE_DIR / out.get("log_file", "stats.jsonl")
    out["problem_dir"] = BASE_DIR / out["problem_dir"] if out.get("problem_dir") else None
    run["answer_file"] = None   # a batch always starts with an LLM answer

    for file in [*inp["instances_files"], *inp["rules_files"].values(), inp["ontology_file"], inp["shacl_file"]]:
        if not file.is_file():
            raise ValueError(f"{path}: file not found: {file}")
    unknown = set(run["difficulties"]) - set(DIFFICULTIES)
    if unknown:
        raise ValueError(f"{path}: unknown difficulties {sorted(unknown)} (use {DIFFICULTIES})")
    if run["max_rounds"] < 1:
        raise ValueError(f"{path}: max_rounds must be at least 1")
    if not run["check"] and run["max_rounds"] > 1:
        raise ValueError(f"{path}: max_rounds > 1 needs check = true")
    if not isinstance(run["precheck"], bool):
        raise ValueError(f"{path}: precheck must be true or false")
    if cfg["feedback"]["mode"] not in MODES:
        raise ValueError(f"{path}: feedback mode must be one of {MODES}")
    check_consistency_mode(inp, path)
    models = cfg["llm"]["model"]
    if not models or not all(isinstance(m, str) and m for m in ([models] if isinstance(models, str) else models)):
        raise ValueError(f'{path}: [llm] model must be a model name or a list of names, e.g. ["qwen3.5-122b", "llama-3.3-70b"]')
    return cfg


def model_list(llm):
    """[llm] model as a list: "qwen3.5-122b" -> ["qwen3.5-122b"]; a list stays a list."""
    return [llm["model"]] if isinstance(llm["model"], str) else list(llm["model"])


def select_instances(cfg):
    """Instances of the config, filtered by difficulties / case_ids, at most `limit` per file."""
    run = cfg["run"]
    selected = []
    for file in cfg["input"]["instances_files"]:
        rows = [r for r in load_csv(file)
                if (not run["difficulties"] or r["difficulty"] in run["difficulties"])
                and (not run["case_ids"] or r["case_id"] in run["case_ids"])]
        for row in rows:
            row["source_file"] = file.name
        selected += rows[:run["limit"]] if run["limit"] else rows
    return selected


def prepare(instance, cfg):
    """Instance -> (problem_text, problem dict, rules text). Checks that the text round-trips."""
    difficulty = instance["difficulty"]
    if difficulty not in cfg["input"]["rules_files"]:
        raise ValueError(f"No rules file for difficulty {difficulty} in [input.rules_files]")
    rules = cfg["input"]["rules_files"][difficulty].read_text(encoding="utf-8")
    problem_text = instance_to_problem_text(instance)
    problem = problem_from_text(problem_text, rules)

    expected = to_problem(instance)
    if problem["books"] != expected["books"] or problem["shelves"] != expected["shelves"]:
        raise ValueError(f"{instance['case_id']}: problem text does not match the instance")
    return problem_text, problem, rules


def load_selection(config_path, limit=None, difficulty=None, models=None):
    """Batch config with the command-line filters applied, and the instances it selects.

    models: list of model names that replaces [llm] model of the config (None = keep the config's).
    """
    cfg = load_batch_config(config_path)
    if models:
        if not all(isinstance(m, str) and m.strip() for m in models):
            raise ValueError(f"--model needs model names, got {models!r}")
        cfg["llm"]["model"] = list(dict.fromkeys(m.strip() for m in models))   # keep order, drop duplicates
    if limit is not None:
        cfg["run"]["limit"] = limit
    if difficulty:
        cfg["run"]["difficulties"] = [difficulty]
    return cfg, select_instances(cfg)


def main(config_path=DEFAULT_CONFIG, limit=None, difficulty=None, extra_info=None, experiment_dir=None,
         on_model_done=None, models=None):
    """Run all selected instances.

    extra_info      fields added to every log line (e.g. experiment_id)
    experiment_dir  write answers, problems and stats.jsonl into this folder instead of the [output] paths
    on_model_done   called as on_model_done(model, timing) after each model (also after an error), with
                    timing = {"started", "finished", "seconds", "batch_seconds", "llm_seconds"}
    models          list of model names that replaces [llm] model of the config (None = keep it)
    """
    cfg, instances = load_selection(config_path, limit, difficulty, models)
    run, llm = cfg["run"], cfg["llm"]
    if experiment_dir:
        cfg["output"].update(dir=experiment_dir / "answers", problem_dir=experiment_dir / "problems",
                             log_file=experiment_dir / "stats.jsonl")

    if not instances:
        print("No instances selected.")
        return []

    if "MAKI_API_KEY" not in os.environ:
        raise SystemExit("Set the environment variable MAKI_API_KEY.")
    client, models = OpenAI(base_url=llm["base_url"], api_key=os.environ["MAKI_API_KEY"]), model_list(llm)

    ontology = cfg["input"]["ontology_file"].read_text(encoding="utf-8")
    run_id = f"{datetime.now().astimezone().isoformat(timespec='seconds')}_{Path(config_path).stem}"
    print(f"Config: {Path(config_path).name}  models: {', '.join(models)}  instances: {len(instances)}  "
          f"max rounds: {run['max_rounds']}  feedback: {cfg['feedback']['mode']}")

    summaries = []

    def run_model(model, timing):
        """All instances with one model; adds the LLM time of every run to timing["llm_seconds"]."""
        for n, instance in enumerate(instances, 1):
            case_id, difficulty = instance["case_id"], instance["difficulty"]
            print(f"\n################ [{n}/{len(instances)}] {case_id} ({difficulty}, "
                  f"{'solvable' if instance['solvable'] else 'unsolvable'}) - {model}")
            problem_text, problem, rules = prepare(instance, cfg)
            if cfg["output"]["problem_dir"]:
                cfg["output"]["problem_dir"].mkdir(parents=True, exist_ok=True)
                (cfg["output"]["problem_dir"] / f"{case_id}.txt").write_text(problem_text, encoding="utf-8")

            if run["precheck"] and not is_solvable(problem):
                print("unsolvable (pre-check): the problem is not sent to the LLM")
                summaries.append({"model": model, "case_id": case_id, "difficulty": difficulty,
                                  "outcome": "precheck_skipped"})
                continue

            run_info = {
                "run_id": run_id,
                "config": Path(config_path).name,
                "model": model,
                "temperature": llm["temperature"],
                "problem_file": instance["source_file"],
                "rules_file": cfg["input"]["rules_files"][difficulty].name,
                "case_id": case_id,
                "difficulty": difficulty,
                "expected_solvable": instance["solvable"],
                "precheck": run["precheck"],
                "feedback_mode": cfg["feedback"]["mode"],
                "consistency": cfg["input"]["consistency"],
                "max_rounds": run["max_rounds"],
                **(extra_info or {}),
            }
            summary = run_loop(cfg, problem_text, problem, rules, ontology, run_info,
                               file_prefix=f"{case_id}_", client=client)
            timing["llm_seconds"] += summary["llm_seconds"]
            summaries.append({"model": model, "case_id": case_id, "difficulty": difficulty,
                              "outcome": summary["outcome"], "rounds": summary["rounds"]})

    for model in models:
        llm["model"] = model   # run_loop reads the model from the config
        print(f"\n\n==================================== MODEL: {model}")
        # seconds: wall-clock time of the whole pipeline for this model (LLM calls, checks, files);
        # llm_seconds: only the LLM response time (sum of the per-round "seconds" in stats.jsonl)
        timing = {"started": datetime.now().astimezone().isoformat(timespec="seconds"), "finished": None,
                  "seconds": None, "batch_seconds": None, "llm_seconds": 0.0}
        start = time.perf_counter()
        try:
            run_model(model, timing)
        finally:   # also records the time of a model that stopped with an error
            batch_seconds = round(time.perf_counter() - start, 1)
            timing.update(finished=datetime.now().astimezone().isoformat(timespec="seconds"),
                          seconds=batch_seconds,       # legacy name
                          batch_seconds=batch_seconds,
                          llm_seconds=round(timing["llm_seconds"], 1))
            print(f"\nModel {model}: {timing['seconds']} s in total, {timing['llm_seconds']} s LLM response time")
            if on_model_done:
                on_model_done(model, timing)

    print_summary(summaries)
    print(f"\nStatistics appended to {cfg['output']['log_file']}")
    return summaries


def print_summary(summaries):
    print("\n================ Summary (outcome per model and difficulty)")
    counts = Counter((s["model"], s["difficulty"], s["outcome"]) for s in summaries)
    outcomes = sorted({s["outcome"] for s in summaries}, key=str)
    models = list(dict.fromkeys(s["model"] for s in summaries))
    width = max(len(m) for m in models) + 2
    print(f"{'model':{width}}{'difficulty':10} " + " ".join(f"{o:>18}" for o in outcomes))
    for model in models:
        for difficulty in DIFFICULTIES:
            if any(s["model"] == model and s["difficulty"] == difficulty for s in summaries):
                print(f"{model:{width}}{difficulty:10} "
                      + " ".join(f"{counts[(model, difficulty, o)]:>18}" for o in outcomes))


def write_experiment(path, experiment):
    Path(path).write_text(json.dumps(experiment, indent=2, ensure_ascii=False), encoding="utf-8")


def run_experiment(config_path=DEFAULT_CONFIG, tag="batch", note="", limit=None, difficulty=None, models=None):
    """main() in a new folder results/{YYYY-MM-DD_HHMM}_{tag}/ with experiment.json and summary.md."""
    cfg, instances = load_selection(config_path, limit, difficulty, models)
    if not instances:   # checked before the folder is created, so no empty experiment is left behind
        print("No instances selected.")
        return None
    if "MAKI_API_KEY" not in os.environ:
        raise SystemExit("Set the environment variable MAKI_API_KEY.")

    started, start = datetime.now().astimezone(), time.perf_counter()
    experiment_id = f"{started:%Y-%m-%d_%H%M}_{re.sub(r'[^A-Za-z0-9_-]+', '_', tag)}"
    experiment_dir = RESULTS_DIR / experiment_id
    experiment_dir.mkdir(parents=True, exist_ok=False)   # never overwrite an earlier experiment

    run = cfg["run"]
    experiment = {
        "experiment_id": experiment_id,
        "note": note,
        "started": started.isoformat(timespec="seconds"),
        "finished": None,
        "seconds": None,          # wall-clock time of the whole experiment (all models)
        "wall_seconds": None,     # explicit alias; keep seconds for older readers
        "config": Path(config_path).name,
        "models": model_list(cfg["llm"]),
        "models_from": "--model" if models else "config",   # --model replaced [llm] model of the config
        "model_times": {},        # per model: timestamps, batch/legacy seconds, llm_seconds
        "case_ids": sorted({i["case_id"] for i in instances}),
        "difficulties": run["difficulties"],
        "limit_per_file": run["limit"],
        "max_rounds": run["max_rounds"],
        "precheck": run["precheck"],
        "temperature": cfg["llm"]["temperature"],
        "feedback_mode": cfg["feedback"]["mode"],
        "consistency": cfg["input"]["consistency"],
        "prompt_version": PROMPT_VERSION,   # output format + Rule 8, see answer_generation.PROMPT_VERSION
        "errors": {},
    }
    experiment_file = experiment_dir / "experiment.json"
    write_experiment(experiment_file, experiment)

    def model_done(model, timing):   # saved after every model, so an interrupted run keeps the finished ones
        experiment["model_times"][model] = timing
        write_experiment(experiment_file, experiment)

    try:
        main(config_path, limit=limit, difficulty=difficulty, extra_info={"experiment_id": experiment_id},
             experiment_dir=experiment_dir, on_model_done=model_done, models=models)
    except Exception as e:   # keep what was logged so far; the summary is still written below
        experiment["errors"]["run"] = f"{type(e).__name__}: {e}"
        raise
    finally:
        experiment["finished"] = datetime.now().astimezone().isoformat(timespec="seconds")
        experiment["seconds"] = round(time.perf_counter() - start, 1)
        experiment["wall_seconds"] = experiment["seconds"]
        write_experiment(experiment_file, experiment)
        summary = write_summary(experiment_dir)
        print("\n\n" + summary)
        print(f"Experiment folder: {experiment_dir}")
    return experiment_dir


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Run the LLM loop on generated instances.")
    parser.add_argument("config", nargs="?", default=DEFAULT_CONFIG)
    parser.add_argument("--limit", type=int, default=None, help="at most N instances per CSV file")
    parser.add_argument("--difficulty", choices=DIFFICULTIES, default=None, help="only this difficulty")
    parser.add_argument("--tag", default="batch", help="short name of the experiment, used in the folder name")
    parser.add_argument("--note", default="", help="free text stored in experiment.json (what you are testing)")
    parser.add_argument("--model", nargs="+", default=None, metavar="NAME",
                        help="run only these models instead of [llm] model of the config, e.g. --model qwen3.8-27b")
    args = parser.parse_args()
    run_experiment(args.config, tag=args.tag, note=args.note, limit=args.limit, difficulty=args.difficulty,
                   models=args.model)
