#!/usr/bin/env python3
"""Reproduce the baseline model comparison from the existing experiment logs.

This script is intentionally read-only with respect to the source experiment. It
uses the latest run_id for each (model, case_id), matching summarize.py, and writes
the report, CSV, and figures into this analysis directory.

Run from the repository root with Python 3.11+:

    python loop_pipeline/analysis/2026-10-25_0118_baseline_model_comparison/analyze_baseline.py

Matplotlib is needed only for the PNG figures. Use --no-plots to regenerate the
CSV and Markdown report without that optional dependency.
"""

from __future__ import annotations

import argparse
import csv
import itertools
import json
import math
from collections import Counter, defaultdict
from pathlib import Path
from statistics import mean


HERE = Path(__file__).resolve().parent
LOOP_PIPELINE = HERE.parents[1]
DEFAULT_EXPERIMENT = LOOP_PIPELINE / "results" / "2026-10-25_0118_baseline"
SUCCESS_OUTCOMES = {"solved", "unsolvable_correct"}
DIFFICULTIES = ("Easy", "Medium", "Hard")
PRIMARY_HIGH_THRESHOLD = 0.75
LOWER_THRESHOLD = 0.50
SENSITIVITY_THRESHOLDS = (0.70, 0.75, 0.80, 0.85)
CATEGORY_LABELS = {
    "A": "A — High-performing & Pareto-efficient",
    "B": "B — High-performing but Pareto-dominated",
    "C": "C — Intermediate / Baseline-level Performance",
    "D": "D — Below Baseline-level Performance",
}

# All behavioral features are rates on [0, 1]. The weights give equal total
# importance to four concepts while reducing double-counting within each concept:
# initial capability (1.0), feedback outcome (0.5 + 0.5), correction mode
# (0.5 + 0.5), and reliability (0.25 × 4).
BEHAVIOR_FEATURE_WEIGHTS = {
    "btsr1": 1.0,
    "delta_btsr": 0.5,
    "feedback_recovery_rate": 0.5,
    "logical_correction_rate": 0.5,
    "successful_syntax_recovery_rate": 0.5,
    "false_unsolvable_rate": 0.25,
    "syntax_valid_rate": 0.25,
    "persistent_failure_rate": 0.25,
    "new_violation_round_rate": 0.25,
}
BEHAVIOR_FEATURE_LABELS = {
    "btsr1": "BTSR@1",
    "delta_btsr": "Delta BTSR",
    "feedback_recovery_rate": "feedback recovery",
    "logical_correction_rate": "logical correction",
    "successful_syntax_recovery_rate": "syntax recovery",
    "false_unsolvable_rate": "false UNSOLVABLE",
    "syntax_valid_rate": "syntax validity",
    "persistent_failure_rate": "persistent failure",
    "new_violation_round_rate": "new-violation rounds",
}

# The exact served checkpoints are not recorded in experiment.json. Size therefore
# describes the experiment alias, not independently verified architecture metadata.
MODEL_META = {
    "gemma4-12b": ("Gemma", "12B (alias)", 12.0),
    "gemma4-26b-thinking": ("Gemma", "26B (alias)", 26.0),
    "llama-3.3-70b": ("Llama", "70B (alias)", 70.0),
    "maki-chat": ("MAKI", "Not recorded", None),
    "minicpm5-2b": ("MiniCPM", "2B (alias)", 2.0),
    "ministral-3-14b": ("Ministral", "14B (alias)", 14.0),
    "qwen3.5-122b": ("Qwen", "122B (alias)", 122.0),
    "qwen3.5-122b-thinking": ("Qwen", "122B (alias)", 122.0),
    "qwen3.6-36b": ("Qwen", "36B (alias)", 36.0),
    "qwen3.6-36b-thinking": ("Qwen", "36B (alias)", 36.0),
    "qwen3.8-27b": ("Qwen", "27B (alias)", 27.0),
    "qwen3.8-27b-short": ("Qwen", "27B (alias)", 27.0),
    "qwen3.8-27b-thinking": ("Qwen", "27B (alias)", 27.0),
    "qwen3.8-flash-next": ("Qwen", "Not recorded", None),
}

def load_rows(stats_file: Path) -> list[dict]:
    return [json.loads(line) for line in stats_file.read_text(encoding="utf-8").splitlines() if line.strip()]


def group_latest_runs(rows: list[dict]) -> dict[tuple[str, str], list[dict]]:
    """Match summarize.py: retain the latest run_id for every model/case pair."""
    runs: dict[tuple[str, str, str], list[dict]] = defaultdict(list)
    last_position: dict[tuple[str, str, str], int] = {}
    for position, row in enumerate(rows):
        key = (row["model"], row["case_id"], row["run_id"])
        runs[key].append(row)
        last_position[key] = position

    latest: dict[tuple[str, str], tuple[str, str, str]] = {}
    for key in runs:
        pair = key[:2]
        if pair not in latest or last_position[key] > last_position[latest[pair]]:
            latest[pair] = key
    return {pair: sorted(runs[key], key=lambda row: row["round"]) for pair, key in latest.items()}


def llm_seconds(row: dict) -> float:
    value = row.get("llm_seconds")
    if value is None:
        value = row.get("seconds")
    return float(value or 0.0)


def is_success(row: dict) -> bool:
    return row.get("outcome") in SUCCESS_OUTCOMES


def is_round_success(row: dict) -> bool:
    """Reconstruct task success for any round from logged ground truth/checker fields."""
    if row["expected_solvable"]:
        return bool(row.get("conforms")) and not bool(row.get("unsolvable"))
    return bool(row.get("unsolvable"))


def pct(numerator: float, denominator: float) -> float:
    return 100.0 * numerator / denominator if denominator else 0.0


def rate_or_none(numerator: float, denominator: float) -> float | None:
    return numerator / denominator if denominator else None


def balanced_task_success(solved: int, solvable_n: int, identified: int, unsolvable_n: int) -> float:
    """Project-specific macro average over solvable and unsolvable task success."""
    if not solvable_n or not unsolvable_n:
        raise ValueError("BTSR requires at least one solvable and one unsolvable case")
    return 0.5 * (solved / solvable_n + identified / unsolvable_n)


def summarize_model(model: str, model_runs: dict[str, list[dict]], experiment: dict) -> dict:
    runs = list(model_runs.values())
    finals = [run[-1] for run in runs]
    all_rounds = [row for run in runs for row in run]
    solvable = [run for run in runs if run[0]["expected_solvable"]]
    unsolvable = [run for run in runs if not run[0]["expected_solvable"]]

    pass1_count = sum(is_round_success(run[0]) for run in runs)
    passk_count = sum(is_success(row) for row in finals)
    solved_round1 = sum(is_round_success(run[0]) for run in solvable)
    unsolvable_round1 = sum(is_round_success(run[0]) for run in unsolvable)
    solved_count = sum(row["outcome"] == "solved" for row in finals)
    unsolvable_count = sum(int(row.get("unsolvable_identified") or 0) for row in finals)
    false_unsolvable = sum(row["outcome"] == "unsolvable_wrong" for row in finals)
    recovered = sum(is_success(run[-1]) and run[-1]["round"] > 1 for run in runs)
    initially_incorrect = len(runs) - pass1_count
    logical_correction_opportunities = sum(
        run[0]["expected_solvable"]
        and run[0].get("syntax_valid") == 1
        and not run[0].get("unsolvable")
        and (run[0].get("n_violations") or 0) > 0
        for run in runs
    )
    syntax_recovery_opportunities = sum(run[0].get("syntax_valid") == 0 for run in runs)
    feedback_rounds = sum(len(run) - 1 for run in runs)
    new_violation_rounds = sum(
        (row.get("new") or 0) > 0 for run in runs for row in run[1:]
    )

    syntax_recovery_cases = []
    successful_syntax_recovery_cases = []
    logical_correction_cases = []
    unsolvable_recovery_cases = []
    new_violation_cases = []
    persistent_failure_cases = []
    for case_id, run in model_runs.items():
        if run[0].get("syntax_valid") == 0 and any(row.get("syntax_valid") == 1 for row in run[1:]):
            syntax_recovery_cases.append(case_id)
            if is_success(run[-1]):
                successful_syntax_recovery_cases.append(case_id)
        if (
            len(run) > 1
            and run[0].get("syntax_valid") == 1
            and not run[0].get("unsolvable")
            and (run[0].get("n_violations") or 0) > 0
            and run[-1].get("outcome") == "solved"
        ):
            logical_correction_cases.append(case_id)
        if (
            not run[0]["expected_solvable"]
            and not is_round_success(run[0])
            and run[-1].get("outcome") == "unsolvable_correct"
        ):
            unsolvable_recovery_cases.append(case_id)
        if any((row.get("new") or 0) > 0 for row in run[1:]):
            new_violation_cases.append(case_id)
        if not is_success(run[-1]) and any(
            (row.get("persisting") or 0) > 0 for row in run[1:]
        ):
            persistent_failure_cases.append(case_id)

    difficulty = {}
    for name in DIFFICULTIES:
        subset = [run for run in runs if run[0]["difficulty"] == name]
        difficulty[name] = (sum(is_success(run[-1]) for run in subset), len(subset))

    rule_counts = Counter()
    for row in all_rounds:
        rule_counts.update(row.get("by_rule") or {})

    family, size_label, size_b = MODEL_META[model]
    response_total = sum(llm_seconds(row) for row in all_rounds)
    tokens_prompt = sum(int(row.get("prompt_tokens") or 0) for row in all_rounds)
    tokens_completion = sum(int(row.get("completion_tokens") or 0) for row in all_rounds)
    tokens_total = sum(int(row.get("total_tokens") or 0) for row in all_rounds)
    syntax_valid_count = sum(int(row.get("syntax_valid") or 0) for row in all_rounds)
    fixed_total = sum(int(row.get("fixed") or 0) for row in all_rounds)
    new_total = sum(int(row.get("new") or 0) for row in all_rounds)
    persisting_total = sum(int(row.get("persisting") or 0) for row in all_rounds)
    violations_total = sum(int(row.get("n_violations") or 0) for row in all_rounds)
    model_time = experiment.get("model_times", {}).get(model, {})
    btsr1 = balanced_task_success(solved_round1, len(solvable), unsolvable_round1, len(unsolvable))
    btsrk = balanced_task_success(solved_count, len(solvable), unsolvable_count, len(unsolvable))

    return {
        "model": model,
        "family": family,
        "size_label": size_label,
        "size_b": size_b,
        "n_cases": len(runs),
        "solvable_n": len(solvable),
        "unsolvable_n": len(unsolvable),
        "pass1_count": pass1_count,
        "passk_count": passk_count,
        "pass1_pct": pct(pass1_count, len(runs)),
        "passk_pct": pct(passk_count, len(runs)),
        "delta_accuracy_pp": pct(passk_count - pass1_count, len(runs)),
        "solvable_solved_round1": solved_round1,
        "unsolvable_identified_round1": unsolvable_round1,
        "btsr1": btsr1,
        "btsrk": btsrk,
        "delta_btsr": btsrk - btsr1,
        "solvable_solved": solved_count,
        "unsolvable_identified": unsolvable_count,
        "unsolved": sum(int(row.get("unsolved") or 0) for row in finals),
        "false_unsolvable": false_unsolvable,
        "false_unsolvable_rate_pct": pct(false_unsolvable, len(solvable)),
        "false_unsolvable_rate": rate_or_none(false_unsolvable, len(solvable)),
        "avg_total_rounds": mean(int(row["total_rounds"]) for row in finals),
        "total_rounds": sum(int(row["total_rounds"]) for row in finals),
        "avg_rounds_success": mean(row["round"] for row in finals if is_success(row)) if passk_count else None,
        "syntax_valid_count": syntax_valid_count,
        "syntax_valid_total": len(all_rounds),
        "syntax_valid_pct": pct(syntax_valid_count, len(all_rounds)),
        "syntax_valid_rate": rate_or_none(syntax_valid_count, len(all_rounds)),
        "prompt_tokens": tokens_prompt,
        "completion_tokens": tokens_completion,
        "total_tokens": tokens_total,
        "avg_tokens_problem": tokens_total / len(runs),
        "response_seconds_total": response_total,
        "response_seconds_problem": response_total / len(runs),
        "response_seconds_round": response_total / len(all_rounds),
        "response_seconds_success": response_total / passk_count if passk_count else None,
        "batch_seconds": model_time.get("batch_seconds", model_time.get("seconds")),
        "recovered_count": recovered,
        "feedback_recovery_rate_pct": pct(recovered, initially_incorrect),
        "initial_failure_opportunities": initially_incorrect,
        "feedback_recovery_rate": rate_or_none(recovered, initially_incorrect),
        "syntax_recovery_cases": sorted(syntax_recovery_cases),
        "successful_syntax_recovery_cases": sorted(successful_syntax_recovery_cases),
        "syntax_recovery_opportunities": syntax_recovery_opportunities,
        "successful_syntax_recovery_rate": rate_or_none(
            len(successful_syntax_recovery_cases), syntax_recovery_opportunities
        ),
        "logical_correction_cases": sorted(logical_correction_cases),
        "logical_correction_opportunities": logical_correction_opportunities,
        "logical_correction_rate": rate_or_none(
            len(logical_correction_cases), logical_correction_opportunities
        ),
        "unsolvable_recovery_cases": sorted(unsolvable_recovery_cases),
        "unsuccessful_correction_count": len(runs) - passk_count,
        "new_violation_cases": sorted(new_violation_cases),
        "persistent_failure_cases": sorted(persistent_failure_cases),
        "persistent_failure_rate": rate_or_none(len(persistent_failure_cases), initially_incorrect),
        "feedback_rounds": feedback_rounds,
        "new_violation_rounds": new_violation_rounds,
        "new_violation_round_rate": rate_or_none(new_violation_rounds, feedback_rounds),
        "fixed_violations_total": fixed_total,
        "new_violations_total": new_total,
        "persisting_violations_total": persisting_total,
        "n_violations_total": violations_total,
        "top_rules": rule_counts.most_common(3),
        "difficulty": difficulty,
    }


def build_analysis(experiment_dir: Path) -> tuple[dict, list[dict], dict[tuple[str, str], list[dict]]]:
    experiment = json.loads((experiment_dir / "experiment.json").read_text(encoding="utf-8"))
    rows = load_rows(experiment_dir / "stats.jsonl")
    runs = group_latest_runs(rows)
    model_order = list(experiment["models"])
    per_model_runs = {
        model: {case: run for (run_model, case), run in runs.items() if run_model == model}
        for model in model_order
    }
    metrics = [summarize_model(model, per_model_runs[model], experiment) for model in model_order]
    assign_primary_categories(metrics)
    assign_representative_selection(metrics)
    validate_source(experiment, rows, runs, metrics)
    return experiment, metrics, runs


def validate_source(experiment: dict, rows: list[dict], runs: dict, metrics: list[dict]) -> None:
    """Fail loudly if the source data or aggregation assumptions change."""
    assert len(experiment["models"]) == 14, "Expected 14 model variants"
    assert len(experiment["case_ids"]) == 10, "Expected 10 baseline cases"
    assert len(runs) == 140, "Expected one latest run for each of 14×10 pairs"
    assert len(rows) == 309, "Unexpected round-row count; re-audit before comparing"
    assert all(metric["n_cases"] == 10 for metric in metrics)
    assert all(metric["solvable_n"] == 7 and metric["unsolvable_n"] == 3 for metric in metrics)
    assert all(metric["passk_count"] == metric["solvable_solved"] + metric["unsolvable_identified"] for metric in metrics)
    assert all(metric["passk_count"] >= metric["pass1_count"] for metric in metrics)
    assert all(math.isclose(metric["btsrk"], balanced_task_success(
        metric["solvable_solved"], 7, metric["unsolvable_identified"], 3
    )) for metric in metrics)
    assert all(metric["category"] in CATEGORY_LABELS for metric in metrics)
    assert Counter(metric["category"] for metric in metrics) == Counter({"A": 2, "B": 3, "C": 6, "D": 3})
    assert sum(metric["selected"] for metric in metrics) == 8
    assert all(sum(metric["selected"] for metric in metrics if metric["category"] == category) == 2
               for category in CATEGORY_LABELS)
    assert len({metric["model"] for metric in metrics}) == len(metrics)
    assert all(metric["total_rounds"] == metric["syntax_valid_total"] for metric in metrics)
    assert all(row.get("seconds") is not None for row in rows)
    assert all(row.get("total_tokens") is not None for row in rows)
    assert all(row.get("syntax_valid") is not None for row in rows)
    assert not any(row.get("outcome") == "checker_mismatch" for row in rows)
    logged_llm = sum(float(value.get("llm_seconds", 0.0)) for value in experiment["model_times"].values())
    derived_llm = sum(metric["response_seconds_total"] for metric in metrics)
    assert math.isclose(logged_llm, derived_llm, abs_tol=0.15), (logged_llm, derived_llm)


def pareto_frontier(metrics: list[dict]) -> set[str]:
    """Maximise BTSR@K and minimise full-precision average LLM response time."""
    frontier = set()
    for candidate in metrics:
        dominated = any(
            other["response_seconds_problem"] <= candidate["response_seconds_problem"]
            and other["btsrk"] >= candidate["btsrk"]
            and (
                other["response_seconds_problem"] < candidate["response_seconds_problem"]
                or other["btsrk"] > candidate["btsrk"]
            )
            for other in metrics
        )
        if not dominated:
            frontier.add(candidate["model"])
    return frontier


def category_for(btsrk: float, pareto_efficient: bool, high_threshold: float = PRIMARY_HIGH_THRESHOLD,
                 lower_threshold: float = LOWER_THRESHOLD) -> str:
    if btsrk >= high_threshold:
        return "A" if pareto_efficient else "B"
    if btsrk >= lower_threshold:
        return "C"
    return "D"


def category_explanation(metric: dict) -> str:
    if metric["category"] == "A":
        return f'BTSR@K {metric["btsrk"]:.3f} ≥ 0.75 and on the global Pareto frontier.'
    if metric["category"] == "B":
        return f'BTSR@K {metric["btsrk"]:.3f} ≥ 0.75, but Pareto-dominated on BTSR–latency.'
    if metric["category"] == "C":
        return f'0.50 ≤ BTSR@K {metric["btsrk"]:.3f} < 0.75.'
    return f'BTSR@K {metric["btsrk"]:.3f} < the 0.50 always-UNSOLVABLE reference.'


def assign_primary_categories(metrics: list[dict]) -> None:
    frontier = pareto_frontier(metrics)
    for metric in metrics:
        metric["pareto_efficient"] = metric["model"] in frontier
        metric["category"] = category_for(metric["btsrk"], metric["pareto_efficient"])
        metric["category_label"] = CATEGORY_LABELS[metric["category"]]
        metric["category_explanation"] = category_explanation(metric)


def behavior_feature_values(metric: dict) -> dict[str, float | None]:
    return {name: metric[name] for name in BEHAVIOR_FEATURE_WEIGHTS}


def behavior_distance(left: dict, right: dict) -> tuple[float, float]:
    """Pairwise normalized Manhattan distance with N/A features omitted."""
    left_values = behavior_feature_values(left)
    right_values = behavior_feature_values(right)
    available = [
        name for name in BEHAVIOR_FEATURE_WEIGHTS
        if left_values[name] is not None and right_values[name] is not None
    ]
    if not available:
        raise ValueError("No comparable behavioral features")
    used_weight = sum(BEHAVIOR_FEATURE_WEIGHTS[name] for name in available)
    total_weight = sum(BEHAVIOR_FEATURE_WEIGHTS.values())
    distance = sum(
        BEHAVIOR_FEATURE_WEIGHTS[name] * abs(left_values[name] - right_values[name])
        for name in available
    ) / used_weight
    return distance, used_weight / total_weight


def behavior_distance_contributions(left: dict, right: dict) -> list[tuple[str, float]]:
    left_values = behavior_feature_values(left)
    right_values = behavior_feature_values(right)
    available = [
        name for name in BEHAVIOR_FEATURE_WEIGHTS
        if left_values[name] is not None and right_values[name] is not None
    ]
    used_weight = sum(BEHAVIOR_FEATURE_WEIGHTS[name] for name in available)
    return sorted(
        (
            (name, BEHAVIOR_FEATURE_WEIGHTS[name] * abs(left_values[name] - right_values[name]) / used_weight)
            for name in available
        ),
        key=lambda item: (-item[1], item[0]),
    )


def within_class_distances(metrics: list[dict]) -> dict[str, list[dict]]:
    results = {}
    for category in CATEGORY_LABELS:
        members = [metric for metric in metrics if metric["category"] == category]
        pairs = []
        for left, right in itertools.combinations(members, 2):
            distance, coverage = behavior_distance(left, right)
            pairs.append({
                "models": tuple(sorted((left["model"], right["model"]))),
                "distance": distance,
                "coverage": coverage,
            })
        results[category] = sorted(
            pairs, key=lambda pair: (-pair["distance"], pair["models"])
        )
    return results


def alias_configuration(model: str) -> str:
    if model.endswith("-thinking"):
        return "thinking-labelled"
    if model.endswith("-short"):
        return "short-labelled"
    return "no configuration suffix"


def comparable_size_pairs(metrics: list[dict], selected_only: bool = True) -> list[tuple[dict, dict]]:
    pool = [metric for metric in metrics if metric.get("selected")] if selected_only else metrics
    return [
        (left, right)
        for left, right in itertools.combinations(pool, 2)
        if left["family"] == right["family"]
        and left["size_b"] is not None
        and right["size_b"] is not None
        and left["size_b"] != right["size_b"]
        and alias_configuration(left["model"]) == alias_configuration(right["model"])
    ]


def assign_representative_selection(metrics: list[dict]) -> None:
    """Select the maximum-distance pair in each fixed A/B/C/D category."""
    distances = within_class_distances(metrics)
    for metric in metrics:
        metric["selected"] = False
        metric["selection_partner"] = None
        metric["selection_distance"] = None
        metric["selection_distance_coverage"] = None

    by_model = {metric["model"]: metric for metric in metrics}
    for category, pairs in distances.items():
        best = pairs[0]
        left_name, right_name = best["models"]
        for model, partner in ((left_name, right_name), (right_name, left_name)):
            metric = by_model[model]
            metric["selected"] = True
            metric["selection_partner"] = partner
            metric["selection_distance"] = best["distance"]
            metric["selection_distance_coverage"] = best["coverage"]

        for metric in (item for item in metrics if item["category"] == category and not item["selected"]):
            farthest = max(
                (pair for pair in pairs if metric["model"] in pair["models"]),
                key=lambda pair: pair["distance"],
            )
            metric["selection_partner"] = next(
                model for model in farthest["models"] if model != metric["model"]
            )
            metric["selection_distance"] = farthest["distance"]
            metric["selection_distance_coverage"] = farthest["coverage"]

    selected = [metric for metric in metrics if metric["selected"]]
    # Size comparability is an explicit feasibility condition for the provisional
    # two-per-category shortlist, not an after-the-fact performance claim.
    if not comparable_size_pairs(selected, selected_only=False):
        raise AssertionError("Shortlist lacks a same-family, same-suffix smaller/larger comparison")

    for metric in metrics:
        if metric["selected"]:
            metric["selection_comparison"] = f'Within-class pair with {metric["selection_partner"]}'
            metric["selection_rationale"] = (
                f'Maximum-distance {metric["category"]} pair '
                f'(d={metric["selection_distance"]:.3f}; '
                f'{metric["selection_distance_coverage"]:.0%} comparable feature weight).'
            )
        else:
            best = distances[metric["category"]][0]
            metric["selection_comparison"] = (
                f'Maximum distance for this model is with {metric["selection_partner"]}'
            )
            metric["selection_rationale"] = (
                f'Not in the two-model maximum-distance pair '
                f'{best["models"][0]} + {best["models"][1]} (d={best["distance"]:.3f}).'
            )


def threshold_sensitivity(metrics: list[dict]) -> list[dict]:
    """Reclassify with alternative high thresholds; the 0.50 boundary is fixed."""
    primary = {metric["model"]: metric["category"] for metric in metrics}
    rows = []
    for threshold in SENSITIVITY_THRESHOLDS:
        assignments = {
            metric["model"]: category_for(metric["btsrk"], metric["pareto_efficient"], threshold)
            for metric in metrics
        }
        rows.append({
            "threshold": threshold,
            "assignments": assignments,
            "counts": Counter(assignments.values()),
            "movers": sorted(model for model, category in assignments.items() if category != primary[model]),
        })
    return rows


def leave_one_case_out(experiment: dict, metrics: list[dict], runs: dict[tuple[str, str], list[dict]]) -> dict[str, dict]:
    """Recompute BTSR, latency, Pareto membership and categories after excluding each case."""
    baseline = {metric["model"]: metric["category"] for metric in metrics}
    results = {model: {"changes": 0, "changed_cases": [], "categories": Counter()} for model in baseline}
    for excluded_case in experiment["case_ids"]:
        subset = []
        for model in experiment["models"]:
            model_runs = {
                case: run for (run_model, case), run in runs.items()
                if run_model == model and case != excluded_case
            }
            subset.append(summarize_model(model, model_runs, experiment))
        assign_primary_categories(subset)
        for metric in subset:
            record = results[metric["model"]]
            record["categories"][metric["category"]] += 1
            if metric["category"] != baseline[metric["model"]]:
                record["changes"] += 1
                record["changed_cases"].append(f'{excluded_case}→{metric["category"]}')
    return results


def write_csv(metrics: list[dict], output_file: Path) -> None:
    def csv_rate(value: float | None) -> str:
        return "N/A" if value is None else f"{value:.6f}"

    columns = [
        "Model", "Family", "Size", "Size basis",
        "Pass@1 (%)", "Pass@K (%)", "ΔAccuracy (pp)", "Solvable solved",
        "Unsolvable identified", "BTSR@1", "BTSR@K", "Delta BTSR",
        "Pareto status", "Primary category", "Category explanation",
        "Unsolved", "Gave up on solvable",
        "total_rounds", "Avg. total_rounds", "Syntax validity (%)", "n_violations",
        "fixed_violations", "new_violations", "prompt_tokens",
        "completion_tokens", "total_tokens", "Response time total (s)",
        "Avg. response time/problem (s)", "Avg. response time/round (s)",
        "Derived: response time/successful case (s)",
        "Model batch wall-clock (s)", "Derived: False UNSOLVABLE Rate (%)",
        "Derived: Feedback Recovery Rate (%)", "Derived: syntax recovery cases",
        "Derived: successful syntax recovery cases", "Derived: logical correction cases",
        "Derived: UNSOLVABLE recovery cases", "Derived: unsuccessful correction cases",
        "Derived: cases with new violations", "Derived: persistent failure cases",
        "Derived: initial failure opportunities", "Derived: logical correction opportunities",
        "Derived: logical correction rate", "Derived: syntax recovery opportunities",
        "Derived: successful syntax recovery rate", "Derived: feedback rounds",
        "Derived: new-violation rounds", "Derived: new-violation round rate",
        "Derived: persistent failure rate", "Derived: syntax validity rate",
        "Behavior distance", "Behavior distance feature coverage",
        "Selected", "Selection comparison", "Selection rationale",
    ]
    with output_file.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=columns, lineterminator="\n")
        writer.writeheader()
        for metric in metrics:
            writer.writerow({
                "Model": metric["model"],
                "Family": metric["family"],
                "Size": metric["size_label"],
                "Size basis": "experiment model alias" if metric["size_b"] is not None else "not recorded",
                "Pass@1 (%)": f'{metric["pass1_pct"]:.1f}',
                "Pass@K (%)": f'{metric["passk_pct"]:.1f}',
                "ΔAccuracy (pp)": f'{metric["delta_accuracy_pp"]:.1f}',
                "Solvable solved": metric["solvable_solved"],
                "Unsolvable identified": metric["unsolvable_identified"],
                "BTSR@1": f'{metric["btsr1"]:.6f}',
                "BTSR@K": f'{metric["btsrk"]:.6f}',
                "Delta BTSR": f'{metric["delta_btsr"]:.6f}',
                "Pareto status": "efficient" if metric["pareto_efficient"] else "dominated",
                "Primary category": metric["category"],
                "Category explanation": metric["category_explanation"],
                "Unsolved": metric["unsolved"],
                "Gave up on solvable": metric["false_unsolvable"],
                "total_rounds": metric["total_rounds"],
                "Avg. total_rounds": f'{metric["avg_total_rounds"]:.2f}',
                "Syntax validity (%)": f'{metric["syntax_valid_pct"]:.1f}',
                "n_violations": metric["n_violations_total"],
                "fixed_violations": metric["fixed_violations_total"],
                "new_violations": metric["new_violations_total"],
                "prompt_tokens": metric["prompt_tokens"],
                "completion_tokens": metric["completion_tokens"],
                "total_tokens": metric["total_tokens"],
                "Response time total (s)": f'{metric["response_seconds_total"]:.2f}',
                "Avg. response time/problem (s)": f'{metric["response_seconds_problem"]:.2f}',
                "Avg. response time/round (s)": f'{metric["response_seconds_round"]:.2f}',
                "Derived: response time/successful case (s)": (
                    f'{metric["response_seconds_success"]:.2f}' if metric["response_seconds_success"] is not None else ""
                ),
                "Model batch wall-clock (s)": f'{metric["batch_seconds"]:.2f}',
                "Derived: False UNSOLVABLE Rate (%)": f'{metric["false_unsolvable_rate_pct"]:.1f}',
                "Derived: Feedback Recovery Rate (%)": f'{metric["feedback_recovery_rate_pct"]:.1f}',
                "Derived: syntax recovery cases": ";".join(metric["syntax_recovery_cases"]),
                "Derived: successful syntax recovery cases": ";".join(metric["successful_syntax_recovery_cases"]),
                "Derived: logical correction cases": ";".join(metric["logical_correction_cases"]),
                "Derived: UNSOLVABLE recovery cases": ";".join(metric["unsolvable_recovery_cases"]),
                "Derived: unsuccessful correction cases": metric["unsuccessful_correction_count"],
                "Derived: cases with new violations": len(metric["new_violation_cases"]),
                "Derived: persistent failure cases": ";".join(metric["persistent_failure_cases"]),
                "Derived: initial failure opportunities": metric["initial_failure_opportunities"],
                "Derived: logical correction opportunities": metric["logical_correction_opportunities"],
                "Derived: logical correction rate": csv_rate(metric["logical_correction_rate"]),
                "Derived: syntax recovery opportunities": metric["syntax_recovery_opportunities"],
                "Derived: successful syntax recovery rate": csv_rate(metric["successful_syntax_recovery_rate"]),
                "Derived: feedback rounds": metric["feedback_rounds"],
                "Derived: new-violation rounds": metric["new_violation_rounds"],
                "Derived: new-violation round rate": csv_rate(metric["new_violation_round_rate"]),
                "Derived: persistent failure rate": csv_rate(metric["persistent_failure_rate"]),
                "Derived: syntax validity rate": csv_rate(metric["syntax_valid_rate"]),
                "Behavior distance": f'{metric["selection_distance"]:.6f}',
                "Behavior distance feature coverage": f'{metric["selection_distance_coverage"]:.6f}',
                "Selected": "yes" if metric["selected"] else "no",
                "Selection comparison": metric["selection_comparison"],
                "Selection rationale": metric["selection_rationale"],
            })


def plot_tradeoff(metrics: list[dict], output_file: Path) -> None:
    import matplotlib.pyplot as plt

    colors = {
        "Gemma": "#e76f51", "Llama": "#6d597a", "MAKI": "#8d99ae",
        "MiniCPM": "#2a9d8f", "Ministral": "#f4a261", "Qwen": "#457b9d",
    }
    frontier = pareto_frontier(metrics)
    fig, ax = plt.subplots(figsize=(11.5, 7.2))
    for metric in metrics:
        edge = "#d00000" if metric["model"] in frontier else "white"
        linewidth = 2.3 if metric["model"] in frontier else 0.8
        ax.scatter(
            metric["response_seconds_problem"], metric["btsrk"], s=105,
            marker="o", color=colors[metric["family"]],
            edgecolor=edge, linewidth=linewidth, alpha=0.9, zorder=3,
        )
        label = metric["model"]
        offsets = {
            "minicpm5-2b": (-58, 9),
            "qwen3.6-36b": (5, -16),
        }
        x_offset, y_offset = offsets.get(metric["model"], (5, 4))
        ax.annotate(label, (metric["response_seconds_problem"], metric["btsrk"]),
                    xytext=(x_offset, y_offset), textcoords="offset points", fontsize=7.8)

    ordered = sorted((metric for metric in metrics if metric["model"] in frontier),
                     key=lambda metric: metric["response_seconds_problem"])
    ax.plot([m["response_seconds_problem"] for m in ordered], [m["btsrk"] for m in ordered],
            color="#d00000", linestyle="--", linewidth=1.2, label="Pareto frontier")
    for family, color in colors.items():
        ax.scatter([], [], marker="o", color=color, label=family, s=55)
    ax.set_xscale("log")
    ax.set_xlabel("Average LLM response time per problem (seconds; log scale)")
    ax.set_ylabel("BTSR@K (K=5)")
    ax.set_title("Balanced task success–latency trade-off")
    ax.grid(True, alpha=0.25)
    ax.set_ylim(0, 1.06)
    ax.legend(loc="lower right", frameon=True, fontsize=8)
    fig.tight_layout()
    fig.savefig(output_file, dpi=180)
    plt.close(fig)


def plot_categories(metrics: list[dict], output_file: Path) -> None:
    import matplotlib.pyplot as plt

    counts = Counter(metric["category"] for metric in metrics)
    categories = list(CATEGORY_LABELS)
    colors = ["#2a9d8f", "#457b9d", "#e9c46a", "#e76f51"]
    fig, ax = plt.subplots(figsize=(8.8, 5.4))
    bars = ax.bar(categories, [counts[category] for category in categories], color=colors)
    for bar, category in zip(bars, categories):
        names = "\n".join(metric["model"] for metric in metrics if metric["category"] == category)
        ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 0.08, str(counts[category]),
                ha="center", va="bottom", fontweight="bold")
        ax.text(bar.get_x() + bar.get_width() / 2, 0.12, names, ha="center", va="bottom", fontsize=7,
                rotation=90, color="white", fontweight="bold")
    ax.set_ylabel("Number of model variants")
    ax.set_xlabel("Primary quantitative category")
    ax.set_title("Rule-based category distribution (BTSR@K + Pareto status)")
    ax.set_ylim(0, max(counts.values()) + 1.0)
    ax.grid(axis="y", alpha=0.2)
    fig.tight_layout()
    fig.savefig(output_file, dpi=180)
    plt.close(fig)


def plot_feedback(metrics: list[dict], output_file: Path) -> None:
    import matplotlib.pyplot as plt

    ordered = sorted(metrics, key=lambda metric: (metric["passk_pct"], metric["delta_accuracy_pp"]), reverse=True)
    names = [metric["model"] for metric in ordered]
    pass1 = [metric["pass1_pct"] for metric in ordered]
    delta = [metric["delta_accuracy_pp"] for metric in ordered]
    positions = list(range(len(ordered)))
    fig, ax = plt.subplots(figsize=(12.5, 7.2))
    ax.bar(positions, pass1, color="#457b9d", label="Pass@1")
    ax.bar(positions, delta, bottom=pass1, color="#e9c46a", label="Improvement by round 5 (ΔAccuracy)")
    for index, metric in enumerate(ordered):
        ax.text(index, metric["passk_pct"] + 1.5, f'{metric["passk_pct"]:.0f}%',
                ha="center", va="bottom", fontsize=8)
    ax.set_xticks(positions, names, rotation=55, ha="right")
    ax.set_ylabel("Success rate (%)")
    ax.set_ylim(0, 112)
    ax.set_title("How much did feedback improve accuracy?")
    ax.grid(axis="y", alpha=0.25)
    ax.legend(loc="upper right")
    fig.tight_layout()
    fig.savefig(output_file, dpi=180)
    plt.close(fig)


def plot_feedback_outcomes(metrics: list[dict], output_file: Path) -> None:
    import matplotlib.pyplot as plt

    ordered = sorted(metrics, key=lambda metric: (metric["passk_count"], metric["recovered_count"]), reverse=True)
    names = [metric["model"] for metric in ordered]
    positions = list(range(len(ordered)))
    first = [metric["pass1_count"] for metric in ordered]
    recovered = [metric["recovered_count"] for metric in ordered]
    unsuccessful = [metric["unsuccessful_correction_count"] for metric in ordered]
    fig, ax = plt.subplots(figsize=(12.5, 7.2))
    ax.bar(positions, first, color="#2a9d8f", label="Passed at round 1")
    ax.bar(positions, recovered, bottom=first, color="#e9c46a", label="Recovered after feedback")
    bottoms = [a + b for a, b in zip(first, recovered)]
    ax.bar(positions, unsuccessful, bottom=bottoms, color="#e76f51", label="Unsuccessful within K")
    ax.set_xticks(positions, names, rotation=55, ha="right")
    ax.set_ylabel("Cases (out of 10)")
    ax.set_ylim(0, 10.8)
    ax.set_title("Where each model's final successes came from")
    ax.grid(axis="y", alpha=0.25)
    ax.legend(loc="lower right")
    fig.tight_layout()
    fig.savefig(output_file, dpi=180)
    plt.close(fig)


def markdown_table(headers: list[str], rows: list[list[object]]) -> str:
    def clean(value: object) -> str:
        return str(value).replace("|", "\\|").replace("\n", " ")
    lines = ["| " + " | ".join(headers) + " |", "|" + "---|" * len(headers)]
    lines.extend("| " + " | ".join(clean(value) for value in row) + " |" for row in rows)
    return "\n".join(lines)


def fmt_pct(value: float) -> str:
    return f"{value:.0f}%"


def fmt_rate(value: float | None) -> str:
    return "N/A" if value is None else f"{value:.0%}"


def fmt_rate_count(value: float | None, numerator: int, denominator: int) -> str:
    return "N/A" if value is None else f"{value:.0%} ({numerator}/{denominator})"


def fmt_cases(items: list[str]) -> str:
    return ", ".join(items) if items else "—"


def model_evidence(metric: dict) -> tuple[str, str]:
    strength = (
        f'BTSR@K {metric["btsrk"]:.3f}; Pass@K {fmt_pct(metric["passk_pct"])}; '
        f'{metric["response_seconds_problem"]:.1f}s/problem'
    )
    weaknesses = []
    if metric["false_unsolvable"]:
        weaknesses.append(f'{metric["false_unsolvable"]}/7 false UNSOLVABLE')
    if metric["unsuccessful_correction_count"]:
        weaknesses.append(f'{metric["unsuccessful_correction_count"]}/10 unsuccessful')
    if metric["syntax_valid_pct"] < 100:
        weaknesses.append(f'syntax {fmt_pct(metric["syntax_valid_pct"])}')
    if metric["new_violation_cases"]:
        weaknesses.append(f'new violations in {len(metric["new_violation_cases"])} cases')
    weakness = "; ".join(weaknesses) or "No final failures in this sample"
    return strength, weakness


def feedback_behavior(metric: dict) -> str:
    def counted(items: list[str], singular: str, plural: str) -> str:
        count = len(items)
        return f"{count} {singular if count == 1 else plural}"

    parts = []
    if metric["logical_correction_cases"]:
        parts.append(counted(metric["logical_correction_cases"], "logical correction", "logical corrections"))
    if metric["successful_syntax_recovery_cases"]:
        parts.append(counted(metric["successful_syntax_recovery_cases"], "successful syntax recovery", "successful syntax recoveries"))
    if metric["unsolvable_recovery_cases"]:
        parts.append(counted(metric["unsolvable_recovery_cases"], "correct UNSOLVABLE recovery", "correct UNSOLVABLE recoveries"))
    if not parts:
        opportunities = metric["n_cases"] - metric["pass1_count"]
        parts.append("no observed recovery" if opportunities else "no first-round failures")
    return "; ".join(parts)


def reliability_issue(metric: dict) -> str:
    issues = []
    if metric["false_unsolvable"]:
        issues.append(f'{metric["false_unsolvable"]}/7 false UNSOLVABLE')
    if metric["persistent_failure_cases"]:
        count = len(metric["persistent_failure_cases"])
        issues.append(f'{count} persistent-failure {"case" if count == 1 else "cases"}')
    if metric["successful_syntax_recovery_cases"]:
        issues.append("intermediate syntax instability")
    if metric["new_violation_cases"]:
        count = len(metric["new_violation_cases"])
        issues.append(f'new violations in {count} {"case" if count == 1 else "cases"}')
    return "; ".join(issues) or "No final failure observed in this sample"


def write_report(experiment: dict, metrics: list[dict], runs: dict, output_file: Path) -> None:
    frontier = pareto_frontier(metrics)
    by_model = {metric["model"]: metric for metric in metrics}
    sensitivity = threshold_sensitivity(metrics)
    loco = leave_one_case_out(experiment, metrics, runs)
    distances = within_class_distances(metrics)

    performance_rows, feedback_rows, reliability_rows = [], [], []
    violation_rows, difficulty_rows, classification_rows, feature_rows = [], [], [], []
    for metric in metrics:
        performance_rows.append([
            metric["model"], metric["size_label"], fmt_pct(metric["pass1_pct"]), fmt_pct(metric["passk_pct"]),
            f'{metric["delta_accuracy_pp"]:+.0f} pp',
            f'{metric["solvable_solved"]}/7', f'{metric["unsolvable_identified"]}/3',
            f'{metric["btsr1"]:.3f}', f'{metric["btsrk"]:.3f}', f'{metric["delta_btsr"]:+.3f}',
            f'{metric["avg_total_rounds"]:.1f}', f'{metric["response_seconds_problem"]:.1f}s', f'{metric["total_tokens"]:,}',
        ])
        feedback_rows.append([
            metric["model"], metric["category"], f'{metric["btsr1"]:.3f}', f'{metric["btsrk"]:.3f}',
            f'{metric["delta_btsr"]:+.3f}', metric["recovered_count"], fmt_pct(metric["feedback_recovery_rate_pct"]),
            fmt_cases(metric["logical_correction_cases"]),
            fmt_cases(metric["successful_syntax_recovery_cases"]), reliability_issue(metric),
        ])
        reliability_rows.append([
            metric["model"], metric["unsolved"], metric["false_unsolvable"],
            fmt_pct(metric["false_unsolvable_rate_pct"]),
            f'{metric["syntax_valid_count"]}/{metric["syntax_valid_total"]} ({fmt_pct(metric["syntax_valid_pct"])})',
        ])
        violation_rows.append([
            metric["model"], metric["n_violations_total"], metric["fixed_violations_total"],
            metric["new_violations_total"], len(metric["new_violation_cases"]),
            len(metric["persistent_failure_cases"]),
            ", ".join(f"{rule}×{count}" for rule, count in metric["top_rules"]) or "—",
        ])
        difficulty_rows.append([
            metric["model"],
            *[f'{metric["difficulty"][difficulty][0]}/{metric["difficulty"][difficulty][1]}' for difficulty in DIFFICULTIES],
        ])
        classification_rows.append([
            metric["model"], metric["size_label"], fmt_pct(metric["pass1_pct"]), fmt_pct(metric["passk_pct"]),
            f'{metric["solvable_solved"]}/7 ({pct(metric["solvable_solved"], 7):.0f}%)',
            f'{metric["unsolvable_identified"]}/3 ({pct(metric["unsolvable_identified"], 3):.0f}%)',
            f'{metric["btsr1"]:.3f}', f'{metric["btsrk"]:.3f}', f'{metric["delta_btsr"]:+.3f}',
            f'{metric["response_seconds_problem"]:.2f}s',
            "Yes" if metric["pareto_efficient"] else "No", metric["category"], metric["category_explanation"],
        ])
        feature_rows.append([
            metric["category"], metric["model"], metric["size_label"], f'{metric["btsr1"]:.3f}',
            f'{metric["delta_btsr"]:+.3f}',
            fmt_rate_count(metric["feedback_recovery_rate"], metric["recovered_count"], metric["initial_failure_opportunities"]),
            fmt_rate_count(metric["logical_correction_rate"], len(metric["logical_correction_cases"]), metric["logical_correction_opportunities"]),
            fmt_rate_count(metric["successful_syntax_recovery_rate"], len(metric["successful_syntax_recovery_cases"]), metric["syntax_recovery_opportunities"]),
            fmt_rate(metric["false_unsolvable_rate"]), fmt_rate(metric["syntax_valid_rate"]),
            fmt_rate_count(metric["persistent_failure_rate"], len(metric["persistent_failure_cases"]), metric["initial_failure_opportunities"]),
            fmt_rate_count(metric["new_violation_round_rate"], metric["new_violation_rounds"], metric["feedback_rounds"]),
        ])
    feature_rows.sort(key=lambda row: (row[0], row[1]))

    category_selection_rows = []
    for category in CATEGORY_LABELS:
        category_metrics = [metric for metric in metrics if metric["category"] == category]
        pairs = distances[category]
        best = pairs[0]
        runner = pairs[1] if len(pairs) > 1 else None
        left, right = (by_model[name] for name in best["models"])
        contributions = behavior_distance_contributions(left, right)
        main_differences = ", ".join(
            f'{BEHAVIOR_FEATURE_LABELS[name]} ({value:.3f})' for name, value in contributions[:3]
        )
        selected_names = set(best["models"])
        excluded = [metric["model"] for metric in category_metrics if metric["model"] not in selected_names]
        category_selection_rows.append([
            category,
            ", ".join(metric["model"] for metric in category_metrics),
            " + ".join(best["models"]),
            f'{best["distance"]:.3f} ({best["coverage"]:.0%} feature weight)',
            (f'{" + ".join(runner["models"])}: {runner["distance"]:.3f}' if runner else "N/A"),
            ", ".join(excluded) or "None",
            f'Maximum within-class distance. Largest contributions: {main_differences}.',
        ])

    comparison_specs = [
        ("qwen3.8-27b", "qwen3.8-27b-thinking", "Capability / configuration",
         "Same 27B size label; `-thinking` suffix differs."),
        ("minicpm5-2b", "qwen3.8-flash-next", "Capability / feedback response",
         "Different families; flash size is not recorded."),
        ("qwen3.8-27b", "qwen3.6-36b", "Size comparison",
         "Same family and no configuration suffix; version and size labels differ."),
        ("qwen3.8-27b-thinking", "qwen3.5-122b-thinking", "Size comparison",
         "Same family and `-thinking` suffix; version and size labels differ."),
        ("minicpm5-2b", "gemma4-26b-thinking", "Size + capability (exploratory)",
         "Different families and configuration labels; larger-labelled model leads initially."),
    ]
    comparison_pair_rows = []
    for left_name, right_name, objective, configuration in comparison_specs:
        left, right = by_model[left_name], by_model[right_name]
        assert left["selected"] and right["selected"]
        comparison_pair_rows.append([
            f'{left_name} vs {right_name}',
            f'{left["size_label"]} vs {right["size_label"]}',
            f'{left["btsr1"]:.3f} vs {right["btsr1"]:.3f}',
            f'{left["delta_btsr"]:+.3f} vs {right["delta_btsr"]:+.3f}',
            configuration, objective,
        ])

    sensitivity_rows = []
    for row in sensitivity:
        movers = ", ".join(row["movers"]) or "None"
        sensitivity_rows.append([
            f'{row["threshold"]:.2f}' + (" (primary)" if row["threshold"] == PRIMARY_HIGH_THRESHOLD else ""),
            *[row["counts"].get(category, 0) for category in CATEGORY_LABELS], movers,
        ])
    loco_rows = [[
        metric["model"], metric["category"], loco[metric["model"]]["changes"],
        ", ".join(loco[metric["model"]]["changed_cases"]) or "None",
    ] for metric in metrics]
    selected_models = [metric["model"] for metric in metrics if metric["selected"]]
    selected_threshold_movers = sorted({
        model for row in sensitivity for model in row["movers"] if model in selected_models
    })
    selected_loco_movers = [model for model in selected_models if loco[model]["changes"]]

    report = f"""# Baseline Model Comparison & Representative Model Selection

## 1. Objective and Baseline Setup

This report refines the comparison of all 14 variants in `{experiment["experiment_id"]}`. It first classifies models by final balanced task performance and LLM latency, then uses feedback behavior, reliability, size labels, and family contrasts to recommend a smaller set for future experiments. The research goal is to test whether iterative logical feedback helps initially weaker models and whether it can narrow performance gaps between smaller- and larger-labelled models.

The baseline contains 10 problems (7 solvable, 3 unsolvable), up to five sequential feedback rounds, temperature 0.7, detailed feedback, and no precheck. This analysis uses the existing logs only: **no inference was rerun and no source result or ground-truth file was changed**. With one trajectory per model–case pair and only ten cases, the classification is exploratory rather than statistically validated.

## 2. Evaluation Framework and Classification Methodology

### 2.1 Existing metrics and timing boundary

The repository's original terminology is retained: Pass@1, Pass@K (K=5), ΔAccuracy, Solvable solved, Unsolvable identified, Unsolved, Gave up on solvable, total_rounds, Syntax validity, tokens, and response time. Pass@K means success within up to five sequential feedback rounds, not conventional independent-sample pass@k.

`stats.jsonl` contains 309 round records and complete coverage of 14 × 10 model–case pairs. First-round success is reconstructed directly from `expected_solvable` with the logged `conforms` and `unsolvable` checker fields. Final success uses the existing `solved` and `unsolvable_correct` outcomes. There are no `checker_mismatch` outcomes.

Response time is LLM-only time. Average response time per problem sums every attempted round for a model and divides by ten. The historical logs do not contain `problem_seconds`, so per-problem end-to-end time cannot be recovered. The 6,888.3-second experiment duration is consistent with the monotonic timer and model batch times; the local timestamps cross the Europe/Berlin daylight-saving rollback.

### 2.2 Derived Metric: Balanced Task Success Rate

Because Pass@K weights the seven solvable and three unsolvable cases by their observed frequency, this report adds a project-specific macro average:

`BTSR = 0.5 × (S / N_s + U / N_u)`

Here `S` is correctly solved solvable cases and `U` is correctly identified unsolvable cases. BTSR@1 uses first-round outcomes, BTSR@K uses the final outcome within K=5, and `Delta BTSR = BTSR@K − BTSR@1`. An incorrect `UNSOLVABLE` on a solvable case is a failure. BTSR is inspired by macro-averaging, but this task-specific definition and its thresholds are project choices rather than universal standards.

### 2.3 Pareto rule and mutually exclusive categories

Pareto membership is computed against all 14 models using full-precision values. The objectives are to maximize BTSR@K and minimize average total LLM response time per problem. A model is dominated if another is no worse on both objectives and strictly better on at least one. Tokens and rounds remain supporting evidence; they are not silently included in the frontier.

| Category | Reproducible rule | Interpretation |
|---|---|---|
| **A** | BTSR@K ≥ 0.75 and globally Pareto-efficient | High performance with a favorable BTSR–latency trade-off |
| **B** | BTSR@K ≥ 0.75 and Pareto-dominated | High performance, but a better BTSR–latency option exists |
| **C** | 0.50 ≤ BTSR@K < 0.75 | Intermediate or trivial-baseline-level performance |
| **D** | BTSR@K < 0.50 | Below the always-`UNSOLVABLE` reference |

The 0.75 boundary is an intentionally inclusive operational target for this exploratory study, not a validated cutoff. The 0.50 boundary has a concrete task interpretation: always answering `UNSOLVABLE` yields S=0 and U=N_u, hence BTSR=0.50. Category C therefore does not by itself imply useful solution generation. Feedback responsiveness is deliberately separate from A/B/C/D because the categories describe final performance and efficiency, not the mechanism by which a model got there.

## 3. Model Performance Comparison

{markdown_table(
        ["Model", "Size", "Pass@1", "Pass@K", "ΔAccuracy", "Solvable solved", "Unsolvable identified", "BTSR@1*", "BTSR@K*", "Delta BTSR*", "Avg. rounds", "Avg. response/problem", "Total tokens"],
        performance_rows,
    )}

*Derived Metrics.* BTSR makes the outcome composition visible. For example, `gemma4-12b` reaches Pass@K {fmt_pct(by_model["gemma4-12b"]["passk_pct"])} but BTSR@K {by_model["gemma4-12b"]["btsrk"]:.3f} because it solved {by_model["gemma4-12b"]["solvable_solved"]}/7 solvable cases. In contrast, the three perfect final models have BTSR@K 1.000, but their latency and feedback trajectories differ substantially.

### Performance by difficulty (final success within K; successes / cases)

{markdown_table(["Model", "Easy", "Medium", "Hard"], difficulty_rows)}

These are final outcomes after **up to five rounds**, not results from a mandatory fifth round.

## 4. Performance–Efficiency Trade-offs

![BTSR@K vs response time](btsrk_vs_response_time.png)

The global BTSR–latency Pareto frontier contains {", ".join(sorted(frontier))}. The red outline and dashed line show the frontier. Dominated models may still be selected when they provide a distinctive size, family, configuration, or feedback comparison.

![Feedback improvement](feedback_improvement.png)

The original Pass@1/Pass@K figure is retained for continuity. High final performance is not equivalent to efficiency: `qwen3.8-27b-thinking` used {by_model["qwen3.8-27b-thinking"]["response_seconds_total"]:.1f} LLM-seconds and {by_model["qwen3.8-27b-thinking"]["total_tokens"]:,} tokens, versus {by_model["gemma4-26b-thinking"]["response_seconds_total"]:.1f} seconds and {by_model["gemma4-26b-thinking"]["total_tokens"]:,} tokens for `gemma4-26b-thinking`. Time and tokens are operational metrics, not direct measures of price or energy.

## 5. Feedback Effectiveness and Failure Patterns

Feedback evidence informs representative selection but does not define a fifth category. Two models with the same primary category may have very different correction paths.

![Derived feedback outcomes](feedback_outcomes.png)

{markdown_table(
        ["Model", "Category", "BTSR@1", "BTSR@K", "Delta BTSR", "Recovered", "Recovery rate*", "Logical corrections", "Successful syntax recoveries", "Main failure pattern"],
        feedback_rows,
    )}

Feedback Recovery Rate, detailed in the CSV, divides successful post-round-one recoveries by first-round failures. Successful syntax recovery here requires an invalid first Turtle answer, a later parseable answer, and eventual task success. Logical correction requires a parseable but constraint-violating first solution followed by a valid solution. Correct `UNSOLVABLE` recovery is recorded separately in the CSV. These descriptors can overlap for the same case, so their counts should not be added. Zero recovery is descriptive only: it may reflect premature termination, persistent failure, or few recovery opportunities.

### Output reliability

{markdown_table(["Model", "Unsolved", "Gave up on solvable", "False UNSOLVABLE Rate*", "Syntax validity"], reliability_rows)}

### Violation patterns

{markdown_table(
        ["Model", "Σ n_violations", "Σ fixed", "Σ new", "Cases with new violations*", "Persistent failure cases*", "Top rules"],
        violation_rows,
    )}

Violation totals grow with the number of rounds and must be read with success and round counts. The clearest distinct patterns are premature `UNSOLVABLE` responses (`gemma4-12b`, `maki-chat`, `minicpm5-2b`), persistent logical violations despite valid syntax (`llama-3.3-70b`), and successful but syntax-unstable recovery (`gemma4-26b-thinking`). Fixed violations alone are not proof of successful feedback because new violations can be introduced in the same trajectory.

## 6. Quantitative Model Classification

![Category distribution](category_distribution.png)

{markdown_table(
        ["Model", "Size", "Pass@1", "Pass@K", "Solvable rate", "Unsolvable rate", "BTSR@1", "BTSR@K", "Delta", "LLM s/problem", "Pareto", "Category", "Rule trace"],
        classification_rows,
    )}

The result is {Counter(metric["category"] for metric in metrics).get("A", 0)} A, {Counter(metric["category"] for metric in metrics).get("B", 0)} B, {Counter(metric["category"] for metric in metrics).get("C", 0)} C, and {Counter(metric["category"] for metric in metrics).get("D", 0)} D, matching the expected 2/3/6/3 sanity check without hardcoding those counts.

This replaces the old overlapping behavioral profiles. The main visible changes are: `qwen3.8-27b` is now unambiguously A; `qwen3.6-36b-thinking` moves from A to B because it is globally Pareto-dominated; `gemma4-26b-thinking` becomes B rather than B/C; several former C/D or D behavioral labels become C because their BTSR meets the explicit 0.50 reference. Feedback labels such as "responsive" are now reported only in Section 5.

## 7. Representative Model Selection

The A/B/C/D assignments remain unchanged. Selection now uses a reproducible two-stage procedure.

1. Select the two models with the largest behavioral distance within each category.
2. Require the resulting set to contain at least one smaller–larger comparison from the same family and the same alias-configuration class. Then document the capability and size pairs that the set supports. If the provisional set failed this condition, a swap would need to be reported explicitly. No swap was needed for this baseline.

### 7.1 Behavioral feature matrix

All distance inputs are rates on a 0–1 scale. Feedback recovery uses first-round failures as its denominator. Logical correction uses initially parseable, logically invalid solvable answers as opportunities. Successful syntax recovery uses initially invalid Turtle answers as opportunities. Persistent failure also uses first-round failures. Newly introduced violations use feedback rounds after round 1. A zero denominator is shown as **N/A**, not zero.

{markdown_table(
        ["Cat.", "Model", "Size", "BTSR@1", "Delta BTSR", "Recovery*", "Logical correction*", "Syntax recovery*", "False UNSOLVABLE", "Syntax validity", "Persistent failure*", "New-violation rounds*"],
        feature_rows,
    )}

The comparison uses normalized weighted Manhattan distance. The feature weights are grouped to limit double-counting:

- Initial capability: BTSR@1, weight 1.0.
- Feedback outcome: Delta BTSR and Feedback Recovery Rate, weight 0.5 each.
- Correction mode: logical and successful syntax correction rates, weight 0.5 each.
- Reliability: false `UNSOLVABLE`, syntax validity, persistent failure, and new-violation-round rates, weight 0.25 each.

The weights sum to 1.0 within each of the four concepts. For a pair with an N/A feature, that feature is omitted and the available weights are renormalized. The reported coverage is the share of the total feature weight available for that comparison. Distance ranges from 0 (identical on available features) to 1 (maximally different).

### 7.2 Within-class selection evidence

{markdown_table(
        ["Category", "Candidates", "Selected pair", "Distance", "Next pair", "Not selected", "Evidence"],
        category_selection_rows,
    )}

**Recommended shortlist ({len(selected_models)}):** {", ".join(f'`{model}`' for model in selected_models)}.

This changes two models from the previous recommendation. `qwen3.8-27b` replaces `qwen3.6-36b-thinking` because both A models are required by the two-per-category rule, while the B maximum-distance pair is `gemma4-26b-thinking` plus `qwen3.5-122b-thinking`. `ministral-3-14b` replaces `llama-3.3-70b` because its pairing with `qwen3.6-36b` has greater within-D behavioral distance (0.257 versus 0.100 for the Llama–Qwen pair).

The choices are not mathematically unique research designs. Two useful alternatives remain:

- Select `qwen3.6-36b-thinking` instead of one B model when the same-size `qwen3.6-36b` configuration comparison is more important than maximum B diversity. The best B pair containing it has distance 0.144, compared with 0.216 for the selected B pair.
- Select `llama-3.3-70b` instead of one D model when Llama-family coverage and its persistent-logical-failure pattern are priorities. The strongest D pair containing Llama has distance 0.200, compared with 0.257 for the selected D pair.

### 7.3 Comparison Pair Matrix

{markdown_table(
        ["Pair", "Size labels", "BTSR@1", "Delta BTSR", "Configuration differences", "Research objective"],
        comparison_pair_rows,
    )}

The first two pairs target whether initially weaker models improve more under feedback. The next two are the closest available size comparisons: both stay within Qwen and match the alias suffix, but the model-version aliases differ. In addition, the larger-labelled Qwen model does not lead at round 1 in either pair, so these pairs cannot directly test whether feedback closes an initial larger-model advantage. The final 2B–26B pair has such an initial gap, but family and configuration differ. The baseline therefore contains no sufficiently controlled size comparison for a causal parameter-count claim.

## 8. Sensitivity, Limitations, and Research Implications

### 8.1 High-threshold sensitivity

{markdown_table(["High threshold", "A", "B", "C", "D", "Changed vs 0.75"], sensitivity_rows)}

The high-performance candidate set is stable at 0.70 and 0.75. At 0.80 and 0.85, `qwen3.8-27b` moves from A to C because its BTSR@K is {by_model["qwen3.8-27b"]["btsrk"]:.3f}; the perfect and {by_model["qwen3.5-122b-thinking"]["btsrk"]:.3f}-BTSR models remain high-performing. Shortlist members affected by these threshold scenarios: {", ".join(selected_threshold_movers) if selected_threshold_movers else "none"}. Thus the recommendation is not mechanically dependent on whether the high cutoff is 0.70–0.85, although category A's membership is.

### 8.2 Leave-one-case-out sensitivity

{markdown_table(["Model", "Primary category", "Changed in /10 omissions", "Case omitted → category"], loco_rows)}

This analysis removes each problem in turn, recalculates the solvable/unsolvable denominators, remaining-case mean LLM time, global Pareto frontier, and category assignment. It is a sensitivity check, not a confidence interval or independent test. Selected models with at least one category change: {", ".join(selected_loco_movers) if selected_loco_movers else "none"}. Instability is expected with ten cases and should be considered when finalizing the experimental budget.

### 8.3 Connection to the next experiments

For **whether feedback helps initially weaker models**, compare BTSR@1, BTSR@K, Delta BTSR, ΔAccuracy, logical correction, and failure mechanisms across the selected capability levels. Models were not selected only because they already showed large gains; the set also includes limited-improvement and persistent-failure cases, reducing selection bias toward feedback success.

For **whether feedback narrows a smaller–larger performance gap**, define `G_1 = Performance_large@1 − Performance_small@1`, `G_K = Performance_large@K − Performance_small@K`, and `Delta_G = G_1 − G_K`. When the larger model initially leads, positive Delta_G means the smaller model improved more relative to it. Report absolute gaps and each model's improvement as well; gap reduction alone does not prove useful small-model improvement. The selected set includes 2B, 14B, 26B, 27B, 36B, and 122B service-alias labels. The Qwen pairs in Section 7.3 are the closest available size comparisons, but their larger-labelled member does not start ahead and their version aliases differ. The 2B–26B pair starts with a larger-model lead but crosses families and configurations. These are exploratory contrasts, not controlled size-effect estimates.

Round 1 already includes logical constraints in the prompt. Therefore BTSR@1-to-BTSR@K change measures **iterative feedback**, not the isolated effect of constraint injection. That causal question needs a no-constraint or alternative-feedback control.

### 8.4 Limitations

- Ten cases and one trajectory per model–case pair cannot validate the thresholds or establish stable rankings. The leave-one-out results quantify sensitivity but do not replace replication or held-out evaluation.
- The same baseline informed selection, so future feedback claims should be retested on additional or held-out cases rather than treated as confirmatory evidence.
- Size values are service-alias labels. Exact checkpoints, active parameters, quantisation, hardware, and server load are not logged; family, training, size, and configuration are confounded. Reasoning mode is not used as an analysis column because it was not consistently verified.
- The historical baseline lacks per-problem end-to-end timing. Future runs should retain both `llm_seconds` and `problem_seconds` from the corrected pipeline.
- Reproduce all outputs with `python loop_pipeline/analysis/2026-10-25_0118_baseline_model_comparison/analyze_baseline.py`. Add `--no-plots` only when Matplotlib is unavailable.
"""
    output_file.write_text(report, encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--experiment", type=Path, default=DEFAULT_EXPERIMENT)
    parser.add_argument("--output-dir", type=Path, default=HERE)
    parser.add_argument("--no-plots", action="store_true")
    args = parser.parse_args()

    args.output_dir.mkdir(parents=True, exist_ok=True)
    experiment, metrics, runs = build_analysis(args.experiment)
    write_csv(metrics, args.output_dir / "model_comparison.csv")
    if not args.no_plots:
        plot_tradeoff(metrics, args.output_dir / "btsrk_vs_response_time.png")
        plot_categories(metrics, args.output_dir / "category_distribution.png")
        plot_feedback(metrics, args.output_dir / "feedback_improvement.png")
        plot_feedback_outcomes(metrics, args.output_dir / "feedback_outcomes.png")
    write_report(experiment, metrics, runs, args.output_dir / "model_comparison.md")
    print(f"Wrote model comparison outputs to {args.output_dir}")


if __name__ == "__main__":
    main()
