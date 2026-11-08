#!/usr/bin/env python3
"""E4 - time-matched feedback loop.

Research question: if a smaller model runs a few more feedback rounds, can it match or beat a large
model's single answer within the time the large model needs for that problem?

Design (details and reasoning: loop_pipeline/experiments/README.md):
  reference    qwen3.5-122b-thinking, 1 round (Liu Xi category B)
  challengers  C and D models of Liu Xi's classification (2026-10-27) that receive feedback:
               qwen3.8-flash-next, gemma4-12b (C), ministral-3-14b, qwen3.6-36b (D).
               A and B models are not used: they can already match the reference without feedback.
  conditions   every challenger runs the loop once per feedback mode:
               detailed (verbalized violations, "Ours") and minimal ("not valid yet" only: retry
               control without constraint information). The comparison of feedback types is done
               by another team; E4 uses the pair to attribute logical corrections and syntax
               recoveries to the constraint information (--modes detailed raw minimal adds the pySHACL report).
               blind (--modes blind) is the "no checker" control: every round gets the same neutral
               self-review instruction, the checker is not called inside the loop, so it neither stops
               the loop nor selects the answer. The loop ends on UNSOLVABLE, max_rounds or the budget,
               and the answer in hand at the deadline (the last round finished within the budget) is
               scored. minimal - blind measures the value of the checker signal itself.
  rounds       at most 10, and no new round is started once the per-problem time budget is used up
  budget       the reference model's end-to-end time on the same problem in the same block
  problems     12 held-out cases (2 solvable + 2 unsolvable per difficulty, all pass the precheck)
               that were not used in the baseline from which the categories were derived
  block        one complete replicate: the reference and all challengers x all modes on the
               12 problems. Problems are interleaved (reference on a problem, then all challengers
               on the same problem), so a budget and the runs that use it are minutes apart.

Output (same layout as run_models.py; one folder per block and condition, so runs never mix):
    loop_pipeline/results/{YYYY-MM-DD_HHMM}_e4_b{block}_{condition}/
        experiment.json   settings + an "e4" section (group_id, block, condition, ...)
        stats.jsonl       one JSON line per round
        answers/          {case_id}_{model}_round{n}.txt
        problems/         {case_id}.txt
        summary.md        written at the end of the block (summarize.py)
condition = reference | detailed | minimal (| raw | blind with --modes). All folders of one E4 run share a group_id.
--reuse-reference adds challengers to a finished group: folders {YYYY-MM-DD_HHMM}_e4_b{block}_{mode}_add/.

Run from the repository root (MAKI_API_KEY must be set, except for --dry-run):
    python loop_pipeline/experiments/e4_time_budget.py --dry-run
    python loop_pipeline/experiments/e4_time_budget.py --blocks 1
    python loop_pipeline/experiments/e4_time_budget.py --blocks 2 3 --group 2026-10-28_1500_e4
    python loop_pipeline/experiments/e4_time_budget.py --group 2026-10-28_1500_e4 --reuse-reference --models gemma4-12b
    python loop_pipeline/experiments/e4_time_budget.py --group 2026-10-28_1500_e4 --reuse-reference --modes blind
    python loop_pipeline/experiments/e4_analysis.py --group 2026-10-28_1500_e4

E4-H (hard-only follow-up: 30 new Hard instances, one block, detailed feedback only, consistency = "shacl"):
    python Problem_instance_generator/generate_hard_holdout.py
    python loop_pipeline/experiments/e4_time_budget.py --config loop_pipeline/configs/e4_hard_holdout.toml \
        --modes detailed --blocks 1 --difficulties Hard --cases-per-cell 15
    python loop_pipeline/experiments/e4_gain_sources.py --group <group_id>

Continue a block that was interrupted (Ctrl+C, closed terminal): same command plus --resume
    python loop_pipeline/experiments/e4_time_budget.py ... --group <group_id> --blocks 1 --resume
"""

from __future__ import annotations

import argparse
import copy
import csv
import json
import os
import random
import sys
import time
import traceback
from datetime import datetime
from pathlib import Path

HERE = Path(__file__).resolve().parent
LOOP_PIPELINE = HERE.parent
ROOT = LOOP_PIPELINE.parent
for path in (LOOP_PIPELINE, ROOT):   # loop_pipeline/ (for loop_checker) and the repo root
    if str(path) not in sys.path:
        sys.path.append(str(path))

from loop_pipeline import run_batch  # noqa: E402
from loop_pipeline.answer_generation import (LLM_FIELDS, append_log, final_stats, round_stats,  # noqa: E402
                                             run_loop)
from loop_pipeline.summarize import group_runs, load_rows, write_summary  # noqa: E402

# ---------------------------------------------------------------- design constants

REFERENCE_MODEL = "qwen3.5-122b-thinking"
CHALLENGER_MODELS = ("qwen3.8-flash-next", "gemma4-12b", "ministral-3-14b", "qwen3.6-36b")
FEEDBACK_MODES = ("detailed", "minimal")
E4_MODES = ("detailed", "raw", "minimal", "blind")   # allowed with --modes ("self" refuses a time budget)
MAX_ROUNDS = 10                 # the time budget, not the round limit, should end most unsuccessful runs
REFERENCE_TIMEOUT_S = 900.0     # per LLM request; a reference timeout counts as a reference failure
REFERENCE_ATTEMPTS = 3          # connection/server errors (not timeouts) are retried from scratch
CHALLENGER_ATTEMPTS = 2
CASES_PER_CELL = 2              # per difficulty and per solvable/unsolvable
CASE_SEED = 2026
DEFAULT_BLOCKS = (1, 2, 3)
BUDGET_BASES = ("problem", "llm")
CHALLENGER_CATEGORIES = ("C", "D")   # challengers must come from these categories

RESULTS_DIR = LOOP_PIPELINE / "results"
DEFAULT_CONFIG = run_batch.DEFAULT_CONFIG
BASELINE_DIR = RESULTS_DIR / "2026-10-25_0118_baseline"
CATEGORY_CSV = LOOP_PIPELINE / "analysis" / "2026-10-25_0118_baseline_model_comparison" / "model_comparison.csv"
PROBLEM_LIST = ROOT / "defaults" / "problem_list.txt"

# Used only if Liu Xi's model_comparison.csv is missing (values of the 2026-10-27 analysis).
FALLBACK_CATEGORIES = {
    "qwen3.8-27b": "A", "qwen3.8-27b-thinking": "A",
    "gemma4-26b-thinking": "B", "qwen3.5-122b-thinking": "B", "qwen3.6-36b-thinking": "B",
    "gemma4-12b": "C", "maki-chat": "C", "minicpm5-2b": "C", "qwen3.5-122b": "C",
    "qwen3.8-27b-short": "C", "qwen3.8-flash-next": "C",
    "llama-3.3-70b": "D", "ministral-3-14b": "D", "qwen3.6-36b": "D",
}
# The ten baseline cases (used for the categories, so they are excluded from E4).
FALLBACK_BASELINE_CASES = ("easy_001", "easy_002", "easy_003", "medium_001", "medium_002", "medium_004",
                           "hard_001", "hard_002", "hard_003", "hard_004")


# ---------------------------------------------------------------- inputs

def load_categories(csv_file=CATEGORY_CSV):
    """{model: "A" | "B" | "C" | "D"} from Liu Xi's model_comparison.csv (fallback: copied values)."""
    if not Path(csv_file).is_file():
        return dict(FALLBACK_CATEGORIES)
    with open(csv_file, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    categories = {row["Model"]: row["Primary category"] for row in rows if row.get("Primary category")}
    return categories or dict(FALLBACK_CATEGORIES)


def baseline_case_ids():
    """Case ids that informed the model categories; E4 uses other cases (held-out evaluation)."""
    excluded = set(FALLBACK_BASELINE_CASES)
    experiment_file = BASELINE_DIR / "experiment.json"
    if experiment_file.is_file():
        excluded |= set(json.loads(experiment_file.read_text(encoding="utf-8")).get("case_ids") or [])
    if PROBLEM_LIST.is_file():
        try:
            excluded |= set(json.loads(PROBLEM_LIST.read_text(encoding="utf-8")))
        except json.JSONDecodeError:
            pass
    return excluded


def all_instances(base_cfg):
    """Every generated instance of the config's CSV files (no difficulty / case / limit filter)."""
    cfg = copy.deepcopy(base_cfg)
    cfg["run"].update(difficulties=[], case_ids=[], limit=0)
    return run_batch.select_instances(cfg)


def select_cases(instances, excluded, per_cell=CASES_PER_CELL, seed=CASE_SEED, difficulties=None):
    """Held-out cases: per difficulty `per_cell` solvable + `per_cell` unsolvable, drawn with a fixed seed.

    difficulties: the difficulty levels to draw from (default: all; E4-H uses only "Hard").

    Only instances that pass the precheck are used, so an unsolvable case cannot be recognised
    by the simple capacity checks alone. The result is the same on every computer and in every block.
    """
    rng = random.Random(seed)
    chosen = []
    for difficulty in (difficulties or run_batch.DIFFICULTIES):
        for solvable in (True, False):
            pool = sorted(i["case_id"] for i in instances
                          if i["difficulty"] == difficulty and i["solvable"] == solvable
                          and i["passes_precheck"] and i["case_id"] not in excluded)
            if len(pool) < per_cell:
                raise ValueError(f"Only {len(pool)} unused {difficulty} {'solvable' if solvable else 'unsolvable'} "
                                 f"instances, {per_cell} needed")
            chosen += sorted(rng.sample(pool, per_cell))
    if difficulties and list(difficulties) != list(run_batch.DIFFICULTIES):
        # E4-H (one difficulty, many cases): run in case-id order, which the generator shuffled, so solvable
        # and unsolvable problems alternate and a slow server period does not hit only one of the two halves.
        # The default draw over all difficulties keeps its original order (earlier groups stay reproducible).
        chosen = sorted(chosen)
    return chosen


# ---------------------------------------------------------------- groups and folders

def new_group_id(now):
    return f"{now:%Y-%m-%d_%H%M}_e4"


def group_folders(results_dir, group_id):
    """[(folder, experiment)] of all result folders that belong to this E4 group."""
    found = []
    for exp_file in sorted(Path(results_dir).glob("*/experiment.json")):
        try:
            experiment = json.loads(exp_file.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            continue
        if (experiment.get("e4") or {}).get("group_id") == group_id:
            found.append((exp_file.parent, experiment))
    return found


def check_group(results_dir, group_id, blocks, cases, settings, allow_repeat_block=False):
    """A later session must use the same cases and settings, and must not repeat a block number."""
    existing = group_folders(results_dir, group_id)
    if not existing:
        return
    first = existing[0][1]
    if sorted(first["case_ids"]) != sorted(cases):
        raise SystemExit(f"Group {group_id} uses other cases: {first['case_ids']}")
    for key in ("max_rounds", "time_budget_basis", "reference_model", "consistency", "max_tokens"):
        # groups from before the consistency setting was recorded were all checked with "python"
        old = first["e4"].get(key, first.get(key, "python" if key == "consistency" else None))
        if old != settings[key]:
            raise SystemExit(f"Group {group_id} was run with {key} = {old!r}, not {settings[key]!r}")
    done = sorted({e["e4"]["block"] for _, e in existing})
    repeated = sorted(set(blocks) & set(done))
    if repeated and not allow_repeat_block:
        raise SystemExit(f"Block(s) {repeated} of group {group_id} already exist (done: {done}). "
                         f"Use other block numbers or --allow-repeat-block.")


def create_block_folders(results_dir, block, started, group_id, cases, settings, categories, note,
                         reused_reference=None):
    """One result folder per condition; returns {condition: {"dir", "experiment", "run_id"}}.

    reused_reference: experiment id of an existing reference folder of this block. Then no reference folder is
    created, the challenger folders get the suffix "_add" and point to the reused reference.
    """
    folders = {}
    conditions = ([] if reused_reference else ["reference"]) + list(settings["feedback_modes"])
    suffix = "_add" if reused_reference else ""
    for condition in conditions:
        experiment_id = f"{started:%Y-%m-%d_%H%M}_e4_b{block}_{condition}{suffix}"
        folder = Path(results_dir) / experiment_id
        folder.mkdir(parents=True, exist_ok=False)   # never overwrite an earlier experiment
        is_reference = condition == "reference"
        models = [settings["reference_model"]] if is_reference else list(settings["challenger_models"])
        experiment = {
            "experiment_id": experiment_id,
            "note": note,
            "started": started.isoformat(timespec="seconds"),
            "finished": None,
            "seconds": None,          # wall-clock time of the whole block (all conditions)
            "wall_seconds": None,
            "config": Path(settings["config"]).name,
            "models": models,
            "model_times": {},        # per model: summed llm_seconds / problem_seconds (problems interleaved)
            "case_ids": list(cases),
            "limit_per_difficulty": 0,
            "max_rounds": 1 if is_reference else settings["max_rounds"],
            "precheck": False,
            "temperature": settings["temperature"],
            "feedback_mode": None if is_reference else condition,
            "errors": {},
            "e4": {
                "group_id": group_id,
                "block": block,
                "condition": condition,
                "role": "reference" if is_reference else "challenger",
                "reference_model": settings["reference_model"],
                "challenger_models": list(settings["challenger_models"]),
                "feedback_modes": list(settings["feedback_modes"]),
                "checker_in_loop": condition not in ("blind",),   # blind: answers are checked after the run
                "max_rounds": settings["max_rounds"],
                "time_budget_basis": settings["time_budget_basis"],
                "consistency": settings["consistency"],   # checker mode of every check in this group
                "max_tokens": settings.get("max_tokens"),   # output-token limit per request (None = server default)
                "reference_timeout_s": settings["reference_timeout_s"],
                "case_seed": settings["case_seed"],
                "cases_per_cell": settings["cases_per_cell"],
                "difficulties": settings.get("difficulties", list(run_batch.DIFFICULTIES)),
                "excluded_case_ids": settings["excluded_case_ids"],
                "categories": {m: categories.get(m) for m in [settings["reference_model"],
                                                              *settings["challenger_models"]]},
                "reference_experiment": None,   # set below for the challenger folders
                "interleaving": "problem",
                "status": "running",
                "completed_cases": 0,
                "design": "loop_pipeline/experiments/README.md",
            },
        }
        folders[condition] = {"dir": folder, "experiment": experiment,
                              "run_id": f"{started.isoformat(timespec='seconds')}_{experiment_id}"}
    reference_id = reused_reference or folders["reference"]["experiment"]["experiment_id"]
    for condition, folder in folders.items():
        if condition != "reference":
            folder["experiment"]["e4"]["reference_experiment"] = reference_id
            folder["experiment"]["e4"]["reference_reused"] = bool(reused_reference)
        save(folder)
    return folders


def reference_results(results_dir, group_id, block, settings):
    """Stored reference outcome and budget per case of one block (for --reuse-reference)."""
    found = [(folder, e) for folder, e in group_folders(results_dir, group_id)
             if e["e4"]["block"] == block and e["e4"]["role"] == "reference"]
    if len(found) != 1:
        raise SystemExit(f"Group {group_id}, block {block}: expected one reference folder, found {len(found)}")
    folder, experiment = found[0]
    results = {}
    for (model, case), rounds in group_runs(load_rows(folder / "stats.jsonl")).items():
        final = rounds[-1]
        if not final.get("final"):
            continue
        timeout = final.get("outcome") == "llm_timeout"
        results[case] = {"status": "timeout" if timeout else "ok", "outcome": final["outcome"],
                         "problem_seconds": final.get("problem_seconds"),
                         "llm_seconds": final.get("llm_seconds_total") or final.get("llm_seconds")}
    return experiment["experiment_id"], results


def resume_block_folders(results_dir, group_id, block, settings):
    """Folders of an interrupted block (for --resume), with what is already finished in them.

    Returns (folders, stored_reference, done): folders as create_block_folders() returns them, but with a new
    run_id per resume session (summarize.group_runs keeps only the latest run_id of a model x problem, so a
    run that was cut off mid-way is replaced by its rerun); stored_reference = {case: result} of the reference
    runs that finished; done = {(condition, model, case)} of challenger runs that finished.
    """
    found = [(folder, e) for folder, e in group_folders(results_dir, group_id) if e["e4"]["block"] == block]
    by_condition = {e["e4"]["condition"]: (folder, e) for folder, e in found}
    if "reference" not in by_condition or len(by_condition) != len(found):
        raise SystemExit(f"Group {group_id}, block {block}: expected one reference folder and one folder per mode, "
                         f"found {sorted(e['e4']['condition'] for _, e in found)}")
    missing = [m for m in settings["feedback_modes"] if m not in by_condition]
    if missing:
        raise SystemExit(f"Group {group_id}, block {block} has no folder for mode(s) {missing}")
    stamp = datetime.now().astimezone().isoformat(timespec="seconds")
    folders, stored, done = {}, {}, set()
    for condition in ["reference", *settings["feedback_modes"]]:
        folder, experiment = by_condition[condition]
        experiment["e4"].setdefault("resumed", []).append(stamp)
        experiment["e4"]["status"] = "running"
        run_id = f"{experiment['started']}_{experiment['experiment_id']}_resume{len(experiment['e4']['resumed'])}"
        folders[condition] = {"dir": folder, "experiment": experiment, "run_id": run_id}
        stats_file = folder / "stats.jsonl"
        rows = load_rows(stats_file) if stats_file.is_file() else []
        for (model, case), rounds in group_runs(rows).items():
            final = rounds[-1]
            if not final.get("final"):
                continue
            if condition == "reference":
                timeout = final.get("outcome") == "llm_timeout"
                stored[case] = {"status": "timeout" if timeout else "ok", "outcome": final["outcome"],
                                "problem_seconds": final.get("problem_seconds"),
                                "llm_seconds": final.get("llm_seconds_total") or final.get("llm_seconds")}
            else:
                done.add((condition, model, case))
        save(folders[condition])
    return folders, stored, done


def save(folder):
    run_batch.write_experiment(folder["dir"] / "experiment.json", folder["experiment"])


def add_model_time(folder, model, llm_seconds, problem_seconds):
    times = folder["experiment"]["model_times"].setdefault(
        model, {"llm_seconds": 0.0, "problem_seconds": 0.0, "seconds": 0.0, "batch_seconds": 0.0, "cases": 0})
    times["llm_seconds"] = round(times["llm_seconds"] + (llm_seconds or 0.0), 2)
    times["problem_seconds"] = round(times["problem_seconds"] + (problem_seconds or 0.0), 2)
    # problems are interleaved, so there is no separate model batch: seconds = summed problem time
    times["seconds"] = times["batch_seconds"] = times["problem_seconds"]
    times["cases"] += 1


# ---------------------------------------------------------------- one run

def case_config(base_cfg, folder_dir, model, max_rounds, mode, budget=None, basis="problem"):
    cfg = copy.deepcopy(base_cfg)
    cfg["llm"]["model"] = model
    cfg["run"].update(max_rounds=max_rounds, precheck=False, check=True, answer_file=None,
                      time_budget_s=budget, time_budget_basis=basis)
    cfg["feedback"]["mode"] = mode
    cfg["output"].update(dir=folder_dir / "answers", problem_dir=folder_dir / "problems",
                         log_file=folder_dir / "stats.jsonl")
    return cfg


def run_info_for(instance, cfg, settings, folder, model, mode, run_id, role, block, categories, extra=None):
    difficulty = instance["difficulty"]
    experiment = folder["experiment"]
    return {
        "run_id": run_id,
        "config": Path(settings["config"]).name,
        "model": model,
        "temperature": cfg["llm"]["temperature"],
        "problem_file": instance["source_file"],
        "rules_file": cfg["input"]["rules_files"][difficulty].name,
        "case_id": instance["case_id"],
        "difficulty": difficulty,
        "expected_solvable": instance["solvable"],
        "precheck": False,
        "feedback_mode": mode,
        "consistency": cfg["input"]["consistency"],
        "max_tokens": cfg["llm"].get("max_tokens"),   # None = server default (all groups before E4-H)
        "max_rounds": cfg["run"]["max_rounds"],
        "experiment_id": experiment["experiment_id"],
        "e4_group": experiment["e4"]["group_id"],
        "e4_block": block,
        "e4_condition": experiment["e4"]["condition"],
        "e4_role": role,
        "category": categories.get(model),
        **(extra or {}),
    }


def is_timeout(error):
    try:
        import openai
        if isinstance(error, openai.APITimeoutError):
            return True
    except ImportError:
        pass
    return "timeout" in type(error).__name__.lower()


def log_timeout(cfg, run_info, seconds):
    """A reference request that hit the timeout: one final round with outcome "llm_timeout" (= failure)."""
    seconds = round(seconds, 2)
    solvable = run_info["expected_solvable"]
    append_log(cfg["output"]["log_file"], {
        **run_info,
        "timestamp": datetime.now().astimezone().isoformat(timespec="seconds"),
        "round": 1,
        "answer_source": "llm",
        "answer_file": None,
        **round_stats(None, None),
        **dict.fromkeys(LLM_FIELDS),
        "seconds": seconds,
        "llm_seconds": seconds,
        "finish_reason": "timeout",
        "final": True,
        "outcome": "llm_timeout",
        **final_stats(None, solvable, 1, True),
        "unsolvable_identified": 0 if solvable is False else None,
        "unsolved": 1 if solvable is True else None,
        "problem_seconds": seconds,
        "elapsed_seconds": seconds,
        "llm_seconds_total": seconds,
        "time_budget_s": None,
        "time_budget_basis": None,
        "stopped_by_budget": False,
    })


def last_logged_row(log_file, run_id, model, case_id):
    """The latest stats.jsonl row of this run (None if the file or the row is missing)."""
    if not Path(log_file).is_file():
        return None
    for line in reversed(Path(log_file).read_text(encoding="utf-8").splitlines()):
        if line.strip():
            row = json.loads(line)
            if (row.get("run_id"), row.get("model"), row.get("case_id")) == (run_id, model, case_id):
                return row
    return None


def run_one(cfg, prepared, run_info, client, attempts, allow_timeout_record):
    """run_loop() with retries for connection/server errors. Returns a status dict."""
    problem_text, problem, rules, ontology, case_id = prepared
    error_text = None
    for attempt in range(1, attempts + 1):
        info = dict(run_info, run_id=run_info["run_id"] if attempt == 1 else f"{run_info['run_id']}_retry{attempt - 1}")
        start = time.perf_counter()
        try:
            summary = run_loop(cfg, problem_text, problem, rules, ontology, info,
                               file_prefix=f"{case_id}_", client=client)
            # use the times of the logged final round, so the budget equals what stats.jsonl shows
            final = last_logged_row(cfg["output"]["log_file"], info["run_id"], info["model"], case_id)
            problem_seconds = (final or {}).get("problem_seconds") or summary["problem_seconds"]
            llm_seconds = (final or {}).get("llm_seconds_total") or summary["llm_seconds"]
            return {"status": "ok", "outcome": summary["outcome"], "rounds": summary["rounds"],
                    "llm_seconds": llm_seconds, "problem_seconds": problem_seconds}
        except Exception as error:   # one failing request does not stop the block
            elapsed = time.perf_counter() - start
            error_text = f"{type(error).__name__}: {error}"
            traceback.print_exc()
            if allow_timeout_record and is_timeout(error):
                log_timeout(cfg, info, elapsed)
                return {"status": "timeout", "outcome": "llm_timeout", "rounds": 1,
                        "llm_seconds": round(elapsed, 2), "problem_seconds": round(elapsed, 2)}
            if attempt < attempts:
                print(f"Attempt {attempt} failed ({error_text}); retrying this problem from scratch.")
                time.sleep(5)
    return {"status": "error", "error": error_text}


# ---------------------------------------------------------------- one block

def run_block(block, base_cfg, instances_by_id, cases, settings, categories, clients, results_dir, group_id,
              note="", now=None, reuse_reference=False, resume=False):
    """One block. reuse_reference=True: do not run the reference again; use its stored outcome and time on each
    problem as the budget (used to add a challenger to a finished group).
    resume=True: continue an interrupted block in its own folders: finished reference and challenger runs are
    kept, everything else (also a run that was cut off mid-way) is run again."""
    started = now or datetime.now().astimezone()
    block_start = time.perf_counter()
    done = set()
    if resume:
        folders, stored, done = resume_block_folders(results_dir, group_id, block, settings)
        print(f"Resuming block {block}: {len(stored)} reference runs and {len(done)} challenger runs already finished")
    else:
        reused_id, stored = (reference_results(results_dir, group_id, block, settings) if reuse_reference
                             else (None, {}))
        folders = create_block_folders(results_dir, block, started, group_id, cases, settings, categories, note,
                                       reused_reference=reused_id)
    ontology = base_cfg["input"]["ontology_file"].read_text(encoding="utf-8")
    modes, challengers = settings["feedback_modes"], settings["challenger_models"]
    combos = [(model, mode) for mode in modes for model in challengers]
    print(f"\n\n#################### E4 group {group_id}  block {block}: {len(cases)} problems, "
          f"reference {settings['reference_model']}, {len(combos)} challenger runs per problem")
    status = "interrupted"
    try:
        for index, case_id in enumerate(cases):
            instance = instances_by_id[case_id]
            problem_text, problem, rules = run_batch.prepare(instance, base_cfg)
            prepared = (problem_text, problem, rules, ontology, case_id)
            for folder in folders.values():
                (folder["dir"] / "problems").mkdir(parents=True, exist_ok=True)
                (folder["dir"] / "problems" / f"{case_id}.txt").write_text(problem_text, encoding="utf-8")

            # 1. reference: one round; its time on this problem becomes the challengers' budget
            if reuse_reference or (resume and case_id in stored):
                result = stored.get(case_id)
                if result is None:
                    for folder in folders.values():
                        folder["experiment"]["errors"][f"budget/{case_id}"] = "no stored reference; problem skipped"
                        save(folder)
                    continue
                print(f"\n================ [block {block}] [{index + 1}/{len(cases)}] {case_id} "
                      f"- stored reference result ({result['outcome']}, {result['problem_seconds']} s)")
            else:
                ref = folders["reference"]
                print(f"\n================ [block {block}] [{index + 1}/{len(cases)}] {case_id} "
                      f"({instance['difficulty']}, {'solvable' if instance['solvable'] else 'unsolvable'}) "
                      f"- reference {settings['reference_model']}")
                cfg = case_config(base_cfg, ref["dir"], settings["reference_model"], 1, "detailed")
                info = run_info_for(instance, cfg, settings, ref, settings["reference_model"], None, ref["run_id"],
                                    "reference", block, categories)
                result = run_one(cfg, prepared, info, clients["reference"], REFERENCE_ATTEMPTS,
                                 allow_timeout_record=True)
                if result["status"] == "error":
                    ref["experiment"]["errors"][f"{settings['reference_model']}/{case_id}"] = result["error"]
                    for folder in folders.values():
                        folder["experiment"]["errors"][f"budget/{case_id}"] = "reference failed; problem skipped"
                        save(folder)
                    continue
                add_model_time(ref, settings["reference_model"], result["llm_seconds"], result["problem_seconds"])
            if result["status"] == "timeout":   # the reference did not answer: the full timeout is the budget
                budget = float(settings["reference_timeout_s"])
            else:
                budget = result["problem_seconds"] if settings["time_budget_basis"] == "problem" else result["llm_seconds"]
            budget = round(max(budget, 0.01), 2)
            print(f"\nBudget for {case_id}: {budget} s ({settings['time_budget_basis']} time of the reference, "
                  f"outcome {result['outcome']})")

            # 2. challengers x feedback modes on the same problem, in a rotating order
            shift = (index + block - 1) % len(combos)
            for model, mode in combos[shift:] + combos[:shift]:
                if (mode, model, case_id) in done:
                    continue   # --resume: finished in the interrupted session
                folder = folders[mode]
                print(f"\n================ [block {block}] {case_id} - {model} ({mode}, budget {budget} s)")
                cfg = case_config(base_cfg, folder["dir"], model, settings["max_rounds"], mode,
                                  budget=budget, basis=settings["time_budget_basis"])
                info = run_info_for(instance, cfg, settings, folder, model, mode, folder["run_id"], "challenger",
                                    block, categories,
                                    extra={"reference_outcome": result["outcome"],
                                           "reference_problem_seconds": result["problem_seconds"],
                                           "reference_llm_seconds": result["llm_seconds"]})
                outcome = run_one(cfg, prepared, info, clients["challenger"], CHALLENGER_ATTEMPTS,
                                  allow_timeout_record=False)
                if outcome["status"] == "ok":
                    add_model_time(folder, model, outcome["llm_seconds"], outcome["problem_seconds"])
                else:
                    folder["experiment"]["errors"][f"{model}/{case_id}"] = outcome["error"]
                save(folder)

            for folder in folders.values():
                folder["experiment"]["e4"]["completed_cases"] = index + 1
                save(folder)
        status = "complete"
    finally:   # also after Ctrl+C: keep what was logged and write the summaries
        seconds = round(time.perf_counter() - block_start, 1)
        for folder in folders.values():
            folder["experiment"].update(finished=datetime.now().astimezone().isoformat(timespec="seconds"),
                                        seconds=seconds, wall_seconds=seconds)
            folder["experiment"]["e4"]["status"] = status
            save(folder)
            write_summary(folder["dir"])
        print(f"\nBlock {block} {status} after {seconds} s. Folders:")
        for folder in folders.values():
            print(f"  {folder['dir']}")
    return [folder["dir"] for folder in folders.values()]


# ---------------------------------------------------------------- plan and estimate

CHECK_SECONDS = 0.3   # measured validation time per round (parse + SHACL), used only for the estimate


def baseline_estimate(settings, results_dir=RESULTS_DIR):
    """Expected minutes per block, estimated from the baseline run (K=5, detailed feedback).

    detailed: the baseline trajectory; a run that failed after 5 rounds is extended to max_rounds with
              the model's mean round time. minimal: upper bound, every run that does not end in round 1
              continues to max_rounds. blind: like minimal, but a valid round 1 does not stop the loop
              either (only UNSOLVABLE does). All are capped by the reference's round-1 time on the same
              case (the budget). None if the baseline is missing.
    """
    stats_file = Path(results_dir) / BASELINE_DIR.name / "stats.jsonl"
    if not stats_file.is_file():
        return None
    runs = group_runs(load_rows(stats_file))
    seconds = lambda r: r.get("llm_seconds") if r.get("llm_seconds") is not None else (r.get("seconds") or 0.0)  # noqa: E731
    reference = {case: seconds(rounds[0]) for (model, case), rounds in runs.items()
                 if model == settings["reference_model"]}
    if not reference:
        return None
    k = settings["max_rounds"]
    estimate = {"reference_round1_s": sum(reference.values()) / len(reference), "challengers": {}}
    for model in settings["challenger_models"]:
        mine = {case: rounds for (m, case), rounds in runs.items() if m == model and case in reference}
        if not mine:
            continue
        round_s = sum(seconds(r) for rs in mine.values() for r in rs) / sum(len(rs) for rs in mine.values())
        times = {mode: [] for mode in ("detailed", "minimal", "blind")}
        capped = {mode: 0 for mode in times}
        for case, rounds in mine.items():
            first, last = rounds[0], rounds[-1]
            detailed = sum(seconds(r) + CHECK_SECONDS for r in rounds)
            if last.get("outcome") == "failed":
                detailed += max(k - len(rounds), 0) * (round_s + CHECK_SECONDS)
            ends_in_round1 = bool(first.get("conforms") or first.get("unsolvable"))
            minimal = seconds(first) + CHECK_SECONDS if ends_in_round1 else k * (round_s + CHECK_SECONDS)
            blind = seconds(first) if first.get("unsolvable") else k * round_s
            for mode, value in (("detailed", detailed), ("minimal", minimal), ("blind", blind)):
                if value > reference[case]:
                    capped[mode] += 1
                    value = reference[case]
                times[mode].append(value)
        estimate["challengers"][model] = {
            "round_s": round_s, "cases": len(mine),
            "detailed_s": sum(times["detailed"]) / len(mine), "minimal_s": sum(times["minimal"]) / len(mine),
            "blind_s": sum(times["blind"]) / len(mine), "detailed_capped": capped["detailed"],
            "minimal_capped": capped["minimal"], "blind_capped": capped["blind"]}
    n_cases = settings["n_cases"]
    per_mode = {mode: n_cases * sum(v[f"{mode if mode in ('minimal', 'blind') else 'detailed'}_s"]
                                    for v in estimate["challengers"].values()) / 60
                for mode in settings["feedback_modes"]}
    estimate["mode_minutes"] = per_mode
    estimate["reference_minutes"] = n_cases * (estimate["reference_round1_s"] + CHECK_SECONDS) / 60
    estimate["block_minutes"] = estimate["reference_minutes"] + sum(per_mode.values())
    return estimate


def print_plan(group_id, blocks, cases, instances_by_id, settings, categories, estimate, reuse_reference=False):
    print(f"E4 group: {group_id}   blocks: {list(blocks)}")
    print(f"Reference: {settings['reference_model']} (category {categories.get(settings['reference_model'])}), "
          f"1 round, request timeout {settings['reference_timeout_s']} s")
    print("Challengers: " + ", ".join(f"{m} ({categories.get(m)})" for m in settings["challenger_models"]))
    print(f"Feedback modes: {', '.join(settings['feedback_modes'])}   max rounds: {settings['max_rounds']}   "
          f"budget basis: {settings['time_budget_basis']} time of the reference   "
          f"consistency: {settings['consistency']}   max_tokens: {settings.get('max_tokens') or 'server default'}")
    print(f"Excluded (baseline) cases: {', '.join(settings['excluded_case_ids'])}")
    print(f"\nHeld-out cases (seed {settings['case_seed']}):")
    for case_id in cases:
        instance = instances_by_id[case_id]
        print(f"  {case_id:12} {instance['difficulty']:7} {'solvable' if instance['solvable'] else 'unsolvable'}")
    if estimate:
        print("\nEstimate from the baseline (LLM time + 0.3 s check per round; MAKI load varies by day):")
        print(f"  reference round 1: {estimate['reference_round1_s']:.1f} s per problem "
              f"-> {estimate['reference_minutes']:.0f} min per block")
        for model, value in estimate["challengers"].items():
            print(f"  {model:22} {value['round_s']:5.1f} s/round; detailed {value['detailed_s']:5.1f} s/problem "
                  f"(budget stops {value['detailed_capped']}/{value['cases']}), minimal <= {value['minimal_s']:5.1f} "
                  f"s/problem (budget stops {value['minimal_capped']}/{value['cases']}), blind <= "
                  f"{value['blind_s']:5.1f} s/problem (budget stops {value['blind_capped']}/{value['cases']})")
        for mode, minutes in estimate["mode_minutes"].items():
            print(f"  all challengers, {mode}: {minutes:.0f} min per block")
        # with --reuse-reference the reference is not run again
        block_minutes = estimate["block_minutes"] - (estimate["reference_minutes"] if reuse_reference else 0)
        print(f"  => about {block_minutes:.0f} min per block, "
              f"{block_minutes * len(blocks) / 60:.1f} h for {len(blocks)} block(s) "
              f"(a day with a 2x slower server roughly doubles this)")
    extra = ("" if Path(settings["config"]).resolve() == Path(DEFAULT_CONFIG).resolve()
             else f" --config {settings['config']}") + (" --reuse-reference" if reuse_reference else "") + (
        "" if settings["feedback_modes"] == list(FEEDBACK_MODES) else " --modes " + " ".join(settings["feedback_modes"])) + (
        "" if settings.get("difficulties", list(run_batch.DIFFICULTIES)) == list(run_batch.DIFFICULTIES)
        else " --difficulties " + " ".join(settings["difficulties"])) + (
        "" if settings["cases_per_cell"] == CASES_PER_CELL else f" --cases-per-cell {settings['cases_per_cell']}")
    print("\nCommand:")
    print(f"  python loop_pipeline/experiments/e4_time_budget.py --blocks {' '.join(map(str, blocks))} "
          f"--group {group_id}{extra}")


# ---------------------------------------------------------------- main

def default_client_factory(base_url, timeout, max_retries):
    from openai import OpenAI
    return OpenAI(base_url=base_url, api_key=os.environ["MAKI_API_KEY"], timeout=timeout, max_retries=max_retries)


def check_models(client, models):
    available = {m.id for m in client.models.list().data}
    missing = [m for m in models if m not in available]
    if missing:
        raise SystemExit(f"Not available on MAKI: {', '.join(missing)}\nAvailable: {', '.join(sorted(available))}")


def parse_args(argv=None):
    parser = argparse.ArgumentParser(description="E4: small models + feedback loop vs a large model in the same time.")
    parser.add_argument("--config", default=str(DEFAULT_CONFIG), help="batch config (input files, temperature)")
    parser.add_argument("--blocks", type=int, nargs="+", default=list(DEFAULT_BLOCKS),
                        help="block numbers to run in this session (default: 1 2 3)")
    parser.add_argument("--group", default=None, help="add blocks to an existing E4 group (id printed by a run)")
    parser.add_argument("--models", nargs="+", default=list(CHALLENGER_MODELS), help="challenger models")
    parser.add_argument("--modes", nargs="+", default=list(FEEDBACK_MODES), choices=E4_MODES,
                        help="feedback modes; blind = no-checker control (neutral retry, answers checked afterwards)")
    parser.add_argument("--max-rounds", type=int, default=MAX_ROUNDS)
    parser.add_argument("--budget-basis", choices=BUDGET_BASES, default="problem",
                        help="problem: end-to-end time (LLM + checks); llm: LLM response time only")
    parser.add_argument("--reference-timeout", type=float, default=REFERENCE_TIMEOUT_S,
                        help="seconds per LLM request (reference and challengers)")
    parser.add_argument("--cases", nargs="+", default=None, help="explicit case ids instead of the held-out draw")
    parser.add_argument("--case-seed", type=int, default=CASE_SEED)
    parser.add_argument("--cases-per-cell", type=int, default=CASES_PER_CELL)
    parser.add_argument("--difficulties", nargs="+", default=list(run_batch.DIFFICULTIES),
                        choices=run_batch.DIFFICULTIES,
                        help="difficulty levels of the held-out draw (E4-H: --difficulties Hard --cases-per-cell 15)")
    parser.add_argument("--note", default="", help="free text stored in experiment.json")
    parser.add_argument("--results-dir", default=str(RESULTS_DIR))
    parser.add_argument("--dry-run", action="store_true", help="print the plan and the time estimate only")
    parser.add_argument("--skip-model-check", action="store_true", help="do not ask MAKI for the model list")
    parser.add_argument("--allow-any-category", action="store_true",
                        help="allow A/B challengers (not part of the E4 design)")
    parser.add_argument("--allow-repeat-block", action="store_true", help="allow a block number twice in a group")
    parser.add_argument("--resume", action="store_true",
                        help="continue an interrupted block of --group (same --blocks, cases and settings): finished "
                             "runs are kept, the rest is run in the same folders")
    parser.add_argument("--reuse-reference", action="store_true",
                        help="add challengers to an existing group (--group): reuse the stored reference results "
                             "of each block as budgets instead of running the reference again")
    return parser.parse_args(argv)


def main(argv=None, client_factory=None, now=None):
    args = parse_args(argv)
    results_dir = Path(args.results_dir)
    base_cfg = run_batch.load_batch_config(args.config)
    categories = load_categories()
    instances = all_instances(base_cfg)
    instances_by_id = {i["case_id"]: i for i in instances}

    excluded = sorted(baseline_case_ids())
    difficulties = list(dict.fromkeys(args.difficulties))
    cases = list(args.cases) if args.cases else select_cases(instances, set(excluded), args.cases_per_cell,
                                                             args.case_seed, difficulties)
    unknown = [c for c in cases if c not in instances_by_id]
    if unknown:
        raise SystemExit(f"Unknown case ids: {unknown}")
    if args.max_rounds < 1:
        raise SystemExit("--max-rounds must be at least 1")
    wrong = [m for m in args.models if categories.get(m) not in CHALLENGER_CATEGORIES]
    if wrong and not args.allow_any_category:
        raise SystemExit("E4 uses only C/D challengers; not allowed: "
                         + ", ".join(f"{m} ({categories.get(m)})" for m in wrong))

    settings = {
        "config": args.config,
        "reference_model": REFERENCE_MODEL,
        "challenger_models": list(dict.fromkeys(args.models)),
        "feedback_modes": list(dict.fromkeys(args.modes)),
        "max_rounds": args.max_rounds,
        "time_budget_basis": args.budget_basis,
        "consistency": base_cfg["input"]["consistency"],
        "max_tokens": base_cfg["llm"].get("max_tokens"),
        "reference_timeout_s": args.reference_timeout,
        "case_seed": args.case_seed,
        "cases_per_cell": args.cases_per_cell,
        "difficulties": difficulties,
        "excluded_case_ids": excluded,
        "temperature": base_cfg["llm"]["temperature"],
        "n_cases": len(cases),
    }
    now = now or datetime.now().astimezone()
    group_id = args.group or new_group_id(now)
    blocks = list(dict.fromkeys(args.blocks))
    if args.reuse_reference:
        if not args.group:
            raise SystemExit("--reuse-reference needs --group (the group whose reference results are reused)")
        existing = group_folders(results_dir, group_id)
        if not existing:
            raise SystemExit(f"Group {group_id} not found in {results_dir}")
        if sorted(existing[0][1]["case_ids"]) != sorted(cases):
            raise SystemExit(f"Group {group_id} uses other cases: {existing[0][1]['case_ids']}")
        old_consistency = existing[0][1]["e4"].get("consistency", "python")
        if old_consistency != settings["consistency"]:
            raise SystemExit(f"Group {group_id} was run with consistency = {old_consistency!r}, "
                             f"not {settings['consistency']!r}")
        for folder, experiment in existing:
            e4 = experiment["e4"]
            if (e4["role"] != "challenger" or e4["block"] not in blocks or args.allow_repeat_block
                    or e4["condition"] not in settings["feedback_modes"]):   # another mode never blocks a rerun
                continue
            # only finished runs count: a folder left by an aborted call (no rows yet) does not block a rerun
            stats_file = folder / "stats.jsonl"
            logged = {model for (model, _), rounds in group_runs(load_rows(stats_file)).items()
                      if rounds[-1].get("final")} if stats_file.is_file() else set()
            done = logged & set(settings["challenger_models"])
            if done:
                raise SystemExit(f"{folder.name} already contains finished runs of {sorted(done)}")
    elif args.resume:
        if not args.group:
            raise SystemExit("--resume needs --group (the group with the interrupted block)")
        if not group_folders(results_dir, group_id):
            raise SystemExit(f"Group {group_id} not found in {results_dir}")
        check_group(results_dir, group_id, blocks, cases, settings, allow_repeat_block=True)   # same cases/settings
    else:
        check_group(results_dir, group_id, blocks, cases, settings, args.allow_repeat_block)

    if args.dry_run:
        print_plan(group_id, blocks, cases, instances_by_id, settings, categories,
                   baseline_estimate(settings, results_dir), reuse_reference=args.reuse_reference)
        return []

    if client_factory is None:
        if "MAKI_API_KEY" not in os.environ:
            raise SystemExit("Set the environment variable MAKI_API_KEY first.")
        client_factory = default_client_factory
    base_url = base_cfg["llm"]["base_url"]
    # max_retries = 0: a silent client retry would add time to a measured run; run_one() retries a whole
    # problem from scratch instead (and a timeout of the reference is recorded as a failure).
    clients = {"reference": client_factory(base_url, args.reference_timeout, 0),
               "challenger": client_factory(base_url, args.reference_timeout, 0)}
    if not args.skip_model_check:
        check_models(clients["reference"], ([] if args.reuse_reference else [REFERENCE_MODEL])
                     + settings["challenger_models"])

    folders = []
    for block in blocks:
        block_now = now if block == blocks[0] and args.group is None else None
        folders += run_block(block, base_cfg, instances_by_id, cases, settings, categories, clients, results_dir,
                             group_id, note=args.note, now=block_now, reuse_reference=args.reuse_reference,
                             resume=args.resume)
    print(f"\nE4 group {group_id}: {len(blocks)} block(s) done.")
    print(f"Analysis: python loop_pipeline/experiments/e4_analysis.py --group {group_id}")
    return folders


if __name__ == "__main__":
    main()
