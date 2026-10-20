"""Batch run: generated instances (CSV) -> problem text -> LLM loop -> check -> stats.jsonl.

Connects Problem_instance_generator to the loop of answer_generation.py:
for every instance of the CSV files in the config, the instance is converted to problem text
(instances.py), the rules file of its difficulty is used as system prompt, and run_loop() runs the
generate -> check -> feedback loop. Every round is logged with case_id, difficulty and the
solver's ground truth (expected_solvable); the final round also has the outcome.

Run from the repository root:
    python loop_pipeline/run_batch.py                                    # configs/batch_loop.toml, MAKI
    python loop_pipeline/run_batch.py loop_pipeline/configs/batch_loop.toml --limit 2
    python loop_pipeline/run_batch.py --difficulty Easy --limit 1
"""

import argparse
import os
import sys
import time
import tomllib
from collections import Counter
from datetime import datetime
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
for path in (BASE_DIR, BASE_DIR.parent):   # loop_pipeline/ (for loop_checker) and the repo root
    if str(path) not in sys.path:
        sys.path.append(str(path))

from openai import OpenAI  # noqa: E402

from loop_pipeline.answer_generation import is_solvable, problem_from_text, run_loop  # noqa: E402
from loop_pipeline.instances import instance_to_problem_text, load_csv, to_problem  # noqa: E402
from loop_pipeline.verbalizer import MODES  # noqa: E402

DEFAULT_CONFIG = BASE_DIR / "configs" / "batch_loop.toml"
DIFFICULTIES = ("Easy", "Medium", "Hard")


def load_batch_config(path):
    """Read a batch config. Paths in it are relative to loop_pipeline/."""
    with open(path, "rb") as f:
        cfg = tomllib.load(f)
    inp, run, out = cfg["input"], cfg["run"], cfg["output"]

    inp["instances_files"] = [BASE_DIR / p for p in inp["instances_files"]]
    inp["rules_files"] = {d: BASE_DIR / p for d, p in inp["rules_files"].items()}
    for key in ("ontology_file", "shacl_file"):
        inp[key] = BASE_DIR / inp[key]
    out["dir"] = BASE_DIR / out["dir"]
    out["log_file"] = BASE_DIR / out["log_file"]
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
    return cfg


def select_instances(cfg):
    """Instances of the config, filtered by difficulties / case_ids (/ solvable_only), at most `limit` per file."""
    run = cfg["run"]
    selected = []
    for file in cfg["input"]["instances_files"]:
        rows = [r for r in load_csv(file)
                if (not run["difficulties"] or r["difficulty"] in run["difficulties"])
                and (not run["case_ids"] or r["case_id"] in run["case_ids"])
                and (not run.get("solvable_only") or r["solvable"])]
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


def main(config_path=DEFAULT_CONFIG, limit=None, difficulty=None, extra_info=None):
    """Run all selected instances. extra_info: fields added to every log line (e.g. experiment_id)."""
    cfg = load_batch_config(config_path)
    run, llm = cfg["run"], cfg["llm"]
    if limit is not None:
        run["limit"] = limit
    if difficulty:
        run["difficulties"] = [difficulty]

    instances = select_instances(cfg)
    if not instances:
        print("No instances selected.")
        return []

    if "MAKI_API_KEY" not in os.environ:
        raise SystemExit("Set the environment variable MAKI_API_KEY.")
    client, model = OpenAI(base_url=llm["base_url"], api_key=os.environ["MAKI_API_KEY"]), llm["model"]

    ontology = cfg["input"]["ontology_file"].read_text(encoding="utf-8")
    run_id = f"{datetime.now().isoformat(timespec='seconds')}_{Path(config_path).stem}"
    print(f"Config: {Path(config_path).name}  model: {model}  instances: {len(instances)}  "
          f"max rounds: {run['max_rounds']}  feedback: {cfg['feedback']['mode']}")

    summaries = []
    for n, instance in enumerate(instances, 1):
        case_id, difficulty = instance["case_id"], instance["difficulty"]
        if run.get("deadline") and time.time() > run["deadline"]:
            print("\nTime limit of this experiment reached: the remaining instances are not run.")
            summaries += [{"case_id": i["case_id"], "difficulty": i["difficulty"], "outcome": "not_run"}
                          for i in instances[n - 1:]]
            break
        print(f"\n################ [{n}/{len(instances)}] {case_id} ({difficulty}, "
              f"{'solvable' if instance['solvable'] else 'unsolvable'})")
        problem_text, problem, rules = prepare(instance, cfg)
        if cfg["output"]["problem_dir"]:
            cfg["output"]["problem_dir"].mkdir(parents=True, exist_ok=True)
            (cfg["output"]["problem_dir"] / f"{case_id}.txt").write_text(problem_text, encoding="utf-8")

        # optional experiment settings (set by run_models.py), see the run_models.py docstring
        if run.get("time_budgets") is not None:
            if case_id not in run["time_budgets"]:
                print(f"No time budget for {case_id}: skipped")
                continue
            run["time_budget_s"] = run["time_budgets"][case_id]
        if run.get("round1_dir"):
            saved = run["round1_dir"] / f"{case_id}_{model}_round1.txt"
            if not saved.is_file():
                print(f"No saved round-1 answer {saved.name}: skipped")
                continue
            run["answer_file"] = saved

        if run["precheck"] and not is_solvable(problem):
            print("unsolvable (pre-check): the problem is not sent to the LLM")
            summaries.append({"case_id": case_id, "difficulty": difficulty, "outcome": "precheck_skipped"})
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
            "max_rounds": run["max_rounds"],
            **(extra_info or {}),
        }
        try:
            summary = run_loop(cfg, problem_text, problem, rules, ontology, run_info,
                               file_prefix=f"{case_id}_", client=client)
        except Exception as e:   # e.g. a timeout of the LLM server: log it and go on with the next instance
            print(f"\nError in {case_id}: {type(e).__name__}: {e}")
            summaries.append({"case_id": case_id, "difficulty": difficulty, "outcome": "error"})
            continue
        summaries.append({"case_id": case_id, "difficulty": difficulty,
                          "outcome": summary["outcome"], "rounds": summary["rounds"]})

    print_summary(summaries)
    print(f"\nStatistics appended to {cfg['output']['log_file']}")
    return summaries


def print_summary(summaries):
    print("\n================ Summary (outcome per difficulty)")
    counts = Counter((s["difficulty"], s["outcome"]) for s in summaries)
    outcomes = sorted({s["outcome"] for s in summaries}, key=str)
    print(f"{'difficulty':10} " + " ".join(f"{o:>18}" for o in outcomes))
    for difficulty in DIFFICULTIES:
        if any(s["difficulty"] == difficulty for s in summaries):
            print(f"{difficulty:10} " + " ".join(f"{counts[(difficulty, o)]:>18}" for o in outcomes))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Run the LLM loop on generated instances.")
    parser.add_argument("config", nargs="?", default=DEFAULT_CONFIG)
    parser.add_argument("--limit", type=int, default=None, help="at most N instances per CSV file")
    parser.add_argument("--difficulty", choices=DIFFICULTIES, default=None, help="only this difficulty")
    args = parser.parse_args()
    main(args.config, limit=args.limit, difficulty=args.difficulty)
