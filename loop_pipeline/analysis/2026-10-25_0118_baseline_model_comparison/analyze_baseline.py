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

# The exact served checkpoints are not recorded in experiment.json. Size and
# reasoning mode therefore describe the experiment aliases, not independently
# verified architecture metadata.
MODEL_META = {
    "gemma4-12b": ("Gemma", "12B (alias)", 12.0, "Non-thinking"),
    "gemma4-26b-thinking": ("Gemma", "26B (alias)", 26.0, "Thinking"),
    "llama-3.3-70b": ("Llama", "70B (alias)", 70.0, "Non-thinking"),
    "maki-chat": ("MAKI", "Not recorded", None, "Non-thinking"),
    "minicpm5-2b": ("MiniCPM", "2B (alias)", 2.0, "Non-thinking"),
    "ministral-3-14b": ("Ministral", "14B (alias)", 14.0, "Non-thinking"),
    "qwen3.5-122b": ("Qwen", "122B (alias)", 122.0, "Non-thinking"),
    "qwen3.5-122b-thinking": ("Qwen", "122B (alias)", 122.0, "Thinking"),
    "qwen3.6-36b": ("Qwen", "36B (alias)", 36.0, "Non-thinking"),
    "qwen3.6-36b-thinking": ("Qwen", "36B (alias)", 36.0, "Thinking"),
    "qwen3.8-27b": ("Qwen", "27B (alias)", 27.0, "Non-thinking"),
    "qwen3.8-27b-short": ("Qwen", "27B (alias)", 27.0, "Short"),
    "qwen3.8-27b-thinking": ("Qwen", "27B (alias)", 27.0, "Thinking"),
    "qwen3.8-flash-next": ("Qwen", "Not recorded", None, "Non-thinking"),
}

CATEGORY_PROFILES = {
    "gemma4-12b": "C / D — Feedback-Responsive; Limited or Unreliable",
    "gemma4-26b-thinking": "B / C — Strong but Resource-Intensive; Feedback-Responsive",
    "llama-3.3-70b": "D — Limited or Unreliable; persistent violations",
    "maki-chat": "C / D — Feedback-Responsive; slow and unreliable",
    "minicpm5-2b": "D — Limited or Unreliable; frequent premature UNSOLVABLE",
    "ministral-3-14b": "C / D — Feedback-Responsive; low-latency but unreliable",
    "qwen3.5-122b": "D — Limited or Unreliable; resource-intensive",
    "qwen3.5-122b-thinking": "B — Strong but Resource-Intensive",
    "qwen3.6-36b": "D — Limited or Unreliable; mixed solvable performance",
    "qwen3.6-36b-thinking": "A — Strong & Efficient",
    "qwen3.8-27b": "A / C — Strong & Efficient; some feedback recovery",
    "qwen3.8-27b-short": "D — Limited or Unreliable; efficient but accuracy-limited",
    "qwen3.8-27b-thinking": "A — Strong & Efficient; best accuracy–latency combination",
    "qwen3.8-flash-next": "C — Feedback-Responsive at a higher round count",
}

SHORTLIST = {
    "qwen3.8-27b-thinking": ("A", "The clearest high-accuracy, low-latency reference; useful for testing whether a compact thinking configuration keeps its lead."),
    "qwen3.6-36b-thinking": ("A", "Also reached 10/10, with a stronger first round but higher latency; provides a nearby size/version comparison."),
    "gemma4-26b-thinking": ("B / C", "Reached 10/10 and benefited substantially from feedback, but used far more time and tokens and was syntactically unstable between rounds."),
    "qwen3.5-122b-thinking": ("B", "A large thinking-labelled reference with strong Pass@1 but one of the highest total response times."),
    "qwen3.8-flash-next": ("C", "One of the largest ΔAccuracy gains; well suited to studying multi-round logical correction and newly introduced violations."),
    "gemma4-12b": ("C / D", "Feedback improved correct UNSOLVABLE recognition but also produced many false UNSOLVABLE answers, making it useful for studying harmful feedback outcomes."),
    "minicpm5-2b": ("D", "The smallest size label, no observed feedback gain, and frequent false UNSOLVABLE answers; a useful small-model lower-bound case."),
    "llama-3.3-70b": ("D", "Rarely gave up with UNSOLVABLE, but remained stuck on logical violations; represents a different and informative failure mode."),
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


def pct(numerator: float, denominator: float) -> float:
    return 100.0 * numerator / denominator if denominator else 0.0


def summarize_model(model: str, model_runs: dict[str, list[dict]], experiment: dict) -> dict:
    runs = list(model_runs.values())
    finals = [run[-1] for run in runs]
    all_rounds = [row for run in runs for row in run]
    solvable = [run for run in runs if run[0]["expected_solvable"]]
    unsolvable = [run for run in runs if not run[0]["expected_solvable"]]

    pass1_count = sum(is_success(run[-1]) and run[-1]["round"] == 1 for run in runs)
    passk_count = sum(is_success(row) for row in finals)
    solved_count = sum(row["outcome"] == "solved" for row in finals)
    unsolvable_count = sum(int(row.get("unsolvable_identified") or 0) for row in finals)
    false_unsolvable = sum(row["outcome"] == "unsolvable_wrong" for row in finals)
    recovered = sum(is_success(run[-1]) and run[-1]["round"] > 1 for run in runs)
    initially_incorrect = len(runs) - pass1_count

    syntax_recovery_cases = []
    logical_correction_cases = []
    new_violation_cases = []
    persistent_failure_cases = []
    for case_id, run in model_runs.items():
        if run[0].get("syntax_valid") == 0 and any(row.get("syntax_valid") == 1 for row in run[1:]):
            syntax_recovery_cases.append(case_id)
        if (
            len(run) > 1
            and run[0].get("syntax_valid") == 1
            and not run[0].get("unsolvable")
            and (run[0].get("n_violations") or 0) > 0
            and run[-1].get("outcome") == "solved"
        ):
            logical_correction_cases.append(case_id)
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

    family, size_label, size_b, reasoning_mode = MODEL_META[model]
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

    return {
        "model": model,
        "family": family,
        "size_label": size_label,
        "size_b": size_b,
        "reasoning_mode": reasoning_mode,
        "n_cases": len(runs),
        "solvable_n": len(solvable),
        "unsolvable_n": len(unsolvable),
        "pass1_count": pass1_count,
        "passk_count": passk_count,
        "pass1_pct": pct(pass1_count, len(runs)),
        "passk_pct": pct(passk_count, len(runs)),
        "delta_accuracy_pp": pct(passk_count - pass1_count, len(runs)),
        "solvable_solved": solved_count,
        "unsolvable_identified": unsolvable_count,
        "unsolved": sum(int(row.get("unsolved") or 0) for row in finals),
        "false_unsolvable": false_unsolvable,
        "false_unsolvable_rate_pct": pct(false_unsolvable, len(solvable)),
        "avg_total_rounds": mean(int(row["total_rounds"]) for row in finals),
        "total_rounds": sum(int(row["total_rounds"]) for row in finals),
        "avg_rounds_success": mean(row["round"] for row in finals if is_success(row)) if passk_count else None,
        "syntax_valid_count": syntax_valid_count,
        "syntax_valid_total": len(all_rounds),
        "syntax_valid_pct": pct(syntax_valid_count, len(all_rounds)),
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
        "syntax_recovery_cases": sorted(syntax_recovery_cases),
        "logical_correction_cases": sorted(logical_correction_cases),
        "unsuccessful_correction_count": len(runs) - passk_count,
        "new_violation_cases": sorted(new_violation_cases),
        "persistent_failure_cases": sorted(persistent_failure_cases),
        "fixed_violations_total": fixed_total,
        "new_violations_total": new_total,
        "persisting_violations_total": persisting_total,
        "n_violations_total": violations_total,
        "top_rules": rule_counts.most_common(3),
        "difficulty": difficulty,
        "profile": CATEGORY_PROFILES[model],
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
    assert all(metric["total_rounds"] == metric["syntax_valid_total"] for metric in metrics)
    assert all(row.get("seconds") is not None for row in rows)
    assert all(row.get("total_tokens") is not None for row in rows)
    assert all(row.get("syntax_valid") is not None for row in rows)
    assert not any(row.get("outcome") == "checker_mismatch" for row in rows)
    logged_llm = sum(float(value.get("llm_seconds", 0.0)) for value in experiment["model_times"].values())
    derived_llm = sum(metric["response_seconds_total"] for metric in metrics)
    assert math.isclose(logged_llm, derived_llm, abs_tol=0.15), (logged_llm, derived_llm)


def pareto_frontier(metrics: list[dict]) -> set[str]:
    """Maximise Pass@K and minimise average LLM response time per problem."""
    frontier = set()
    for candidate in metrics:
        dominated = any(
            other["response_seconds_problem"] <= candidate["response_seconds_problem"]
            and other["passk_pct"] >= candidate["passk_pct"]
            and (
                other["response_seconds_problem"] < candidate["response_seconds_problem"]
                or other["passk_pct"] > candidate["passk_pct"]
            )
            for other in metrics
        )
        if not dominated:
            frontier.add(candidate["model"])
    return frontier


def write_csv(metrics: list[dict], output_file: Path) -> None:
    columns = [
        "Model", "Family", "Size", "Size basis", "Reasoning Mode",
        "Pass@1 (%)", "Pass@K (%)", "ΔAccuracy (pp)", "Solvable solved",
        "Unsolvable identified", "Unsolved", "Gave up on solvable",
        "total_rounds", "Avg. total_rounds", "Syntax validity (%)", "n_violations",
        "fixed_violations", "new_violations", "prompt_tokens",
        "completion_tokens", "total_tokens", "Response time total (s)",
        "Avg. response time/problem (s)", "Avg. response time/round (s)",
        "Derived: response time/successful case (s)",
        "Model batch wall-clock (s)", "Derived: False UNSOLVABLE Rate (%)",
        "Derived: Feedback Recovery Rate (%)", "Derived: syntax recovery cases",
        "Derived: logical correction cases", "Derived: unsuccessful correction cases",
        "Derived: cases with new violations", "Derived: persistent failure cases",
        "Category / behavioral profile",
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
                "Reasoning Mode": metric["reasoning_mode"],
                "Pass@1 (%)": f'{metric["pass1_pct"]:.1f}',
                "Pass@K (%)": f'{metric["passk_pct"]:.1f}',
                "ΔAccuracy (pp)": f'{metric["delta_accuracy_pp"]:.1f}',
                "Solvable solved": metric["solvable_solved"],
                "Unsolvable identified": metric["unsolvable_identified"],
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
                "Derived: logical correction cases": ";".join(metric["logical_correction_cases"]),
                "Derived: unsuccessful correction cases": metric["unsuccessful_correction_count"],
                "Derived: cases with new violations": len(metric["new_violation_cases"]),
                "Derived: persistent failure cases": ";".join(metric["persistent_failure_cases"]),
                "Category / behavioral profile": metric["profile"],
            })


def plot_tradeoff(metrics: list[dict], output_file: Path) -> None:
    import matplotlib.pyplot as plt

    colors = {
        "Gemma": "#e76f51", "Llama": "#6d597a", "MAKI": "#8d99ae",
        "MiniCPM": "#2a9d8f", "Ministral": "#f4a261", "Qwen": "#457b9d",
    }
    markers = {"Thinking": "^", "Non-thinking": "o", "Short": "s"}
    frontier = pareto_frontier(metrics)
    fig, ax = plt.subplots(figsize=(11.5, 7.2))
    for metric in metrics:
        size = 80 if metric["size_b"] is None else 55 + 12 * math.sqrt(metric["size_b"])
        edge = "#d00000" if metric["model"] in frontier else "white"
        linewidth = 2.3 if metric["model"] in frontier else 0.8
        ax.scatter(
            metric["response_seconds_problem"], metric["passk_pct"], s=size,
            marker=markers[metric["reasoning_mode"]], color=colors[metric["family"]],
            edgecolor=edge, linewidth=linewidth, alpha=0.9, zorder=3,
        )
        label = metric["model"]
        offsets = {
            "minicpm5-2b": (-58, 9),
            "qwen3.6-36b": (5, -16),
        }
        x_offset, y_offset = offsets.get(metric["model"], (5, 4))
        ax.annotate(label, (metric["response_seconds_problem"], metric["passk_pct"]),
                    xytext=(x_offset, y_offset), textcoords="offset points", fontsize=7.8)

    ordered = sorted((metric for metric in metrics if metric["model"] in frontier),
                     key=lambda metric: metric["response_seconds_problem"])
    ax.plot([m["response_seconds_problem"] for m in ordered], [m["passk_pct"] for m in ordered],
            color="#d00000", linestyle="--", linewidth=1.2, label="Pareto frontier")
    for mode, marker in markers.items():
        ax.scatter([], [], marker=marker, color="#777777", label=mode, s=65)
    ax.set_xscale("log")
    ax.set_xlabel("Average LLM response time per problem (seconds; log scale)")
    ax.set_ylabel("Pass@K (K=5)")
    ax.set_title("Accuracy–latency trade-off after up to five feedback rounds")
    ax.grid(True, alpha=0.25)
    ax.set_ylim(0, 106)
    ax.legend(loc="lower right", frameon=True, fontsize=8)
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


def fmt_cases(items: list[str]) -> str:
    return ", ".join(items) if items else "—"


def model_evidence(metric: dict) -> tuple[str, str]:
    strength = (
        f'Pass@K {fmt_pct(metric["passk_pct"])}; ΔAccuracy {metric["delta_accuracy_pp"]:+.0f} pp; '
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


def time_budget_table(metrics: list[dict], runs: dict[tuple[str, str], list[dict]]) -> list[list[object]]:
    """Observed successes achieved within representative per-problem LLM budgets."""
    by_model = {metric["model"]: metric for metric in metrics}
    selected = [
        "qwen3.8-27b-thinking", "qwen3.6-36b-thinking",
        "gemma4-26b-thinking", "qwen3.5-122b-thinking",
    ]
    budgets = [15.0, 45.0, 85.0, 136.0]
    rows = []
    for model in selected:
        attained = []
        for budget in budgets:
            count = 0
            for (run_model, _case), run in runs.items():
                if run_model != model:
                    continue
                cumulative = 0.0
                success_in_budget = False
                for row in run:
                    cumulative += llm_seconds(row)
                    if row.get("final") and is_success(row) and cumulative <= budget:
                        success_in_budget = True
                count += int(success_in_budget)
            attained.append(f"{count}/10")
        metric = by_model[model]
        rows.append([model, metric["size_label"], *attained, f'{metric["response_seconds_problem"]:.1f}'])
    return rows


def write_report(experiment: dict, metrics: list[dict], runs: dict, output_file: Path) -> None:
    frontier = pareto_frontier(metrics)
    by_model = {metric["model"]: metric for metric in metrics}
    main_rows = []
    for metric in metrics:
        main_rows.append([
            metric["model"], metric["size_label"], metric["reasoning_mode"],
            fmt_pct(metric["pass1_pct"]), fmt_pct(metric["passk_pct"]),
            f'{metric["delta_accuracy_pp"]:+.0f} pp',
            f'{metric["solvable_solved"]}/7', f'{metric["unsolvable_identified"]}/3',
            f'{metric["avg_total_rounds"]:.1f}', f'{metric["response_seconds_problem"]:.1f}s',
            f'{metric["total_tokens"]:,}',
        ])

    feedback_rows = []
    reliability_rows = []
    violation_rows = []
    difficulty_rows = []
    category_rows = []
    for metric in metrics:
        feedback_rows.append([
            metric["model"], metric["recovered_count"],
            fmt_pct(metric["feedback_recovery_rate_pct"]),
            fmt_cases(metric["syntax_recovery_cases"]),
            fmt_cases(metric["logical_correction_cases"]),
            metric["unsuccessful_correction_count"],
        ])
        reliability_rows.append([
            metric["model"], metric["unsolved"], metric["false_unsolvable"],
            fmt_pct(metric["false_unsolvable_rate_pct"]),
            f'{metric["syntax_valid_count"]}/{metric["syntax_valid_total"]} '
            f'({fmt_pct(metric["syntax_valid_pct"])})',
        ])
        violation_rows.append([
            metric["model"], metric["n_violations_total"],
            metric["fixed_violations_total"], metric["new_violations_total"],
            len(metric["new_violation_cases"]), len(metric["persistent_failure_cases"]),
            ", ".join(f"{rule}×{count}" for rule, count in metric["top_rules"]) or "—",
        ])
        difficulty_rows.append([
            metric["model"],
            *[f'{metric["difficulty"][difficulty][0]}/{metric["difficulty"][difficulty][1]}' for difficulty in DIFFICULTIES],
        ])
        strength, weakness = model_evidence(metric)
        category_rows.append([metric["model"], metric["profile"], strength, weakness])

    shortlist_rows = []
    for model, (category, reason) in SHORTLIST.items():
        metric = by_model[model]
        shortlist_rows.append([
            model, category,
            f'Pass@1 {fmt_pct(metric["pass1_pct"])}; Pass@K {fmt_pct(metric["passk_pct"])}; '
            f'Δ {metric["delta_accuracy_pp"]:+.0f} pp; {metric["response_seconds_problem"]:.1f}s/problem; '
            f'{metric["total_tokens"]:,} tokens',
            reason,
        ])

    report = f"""# Baseline Model Comparison & Stratified Model Selection

## 1. Objective and Baseline Setup

This report compares all 14 model variants in `{experiment["experiment_id"]}` and recommends a stratified shortlist for the next feedback-loop experiments. The baseline contains 10 problems—7 solvable and 3 unsolvable—with up to five rounds, temperature 0.7, detailed feedback, and precheck disabled. The analysis uses the existing logs only: **no model inference was rerun and no original result files were changed**.

The evidence is deliberately treated as preliminary. With only 10 problems and one trajectory per model–problem pair, a single case changes an accuracy rate by 10 percentage points. The categories and shortlist are therefore decision aids, not definitive rankings.

## 2. Evaluation Framework

### 2.1 Metric audit

The aggregation follows the team's implemented evaluation fields and reporting terminology. `answer_generation.py` defines the round-level and final fields, while `summarize.py` defines latest-run selection and timing aggregation.

- `stats.jsonl` contains 309 round records covering all 14 × 10 = 140 final runs. Every record has `seconds`, `prompt_tokens`, `completion_tokens`, `total_tokens`, and `syntax_valid`; there are no `checker_mismatch` outcomes.
- `Pass@1` is the share of the 10 cases solved in the first round, counting either a valid solution or a correct `UNSOLVABLE` answer.
- `Pass@K` is the share solved within K=5 sequential feedback rounds. It is not the conventional pass@k measure based on independent samples.
- `ΔAccuracy = Pass@K − Pass@1`.
- `Solvable solved`, `Unsolvable identified`, `Unsolved`, and `Gave up on solvable` are aggregated from ground truth and the final outcome fields.
- `Avg. total_rounds` is the mean final `total_rounds` across the 10 cases. `Syntax validity` is the share of all round records with `syntax_valid=1`. In the repository definition, parseable Turtle and an `UNSOLVABLE` response are syntax-valid; a Turtle parse failure is not.
- `Token consumption` sums `prompt_tokens`, `completion_tokens`, and `total_tokens` separately.
- `Response time` uses the per-round `seconds` field; newer logs expose the same value more explicitly as `llm_seconds`. Per-problem LLM time is the sum of all attempted rounds for that case.

### 2.2 Timing boundary

The baseline logs support **per-round LLM latency, per-problem LLM time, and total model LLM time**. They do not contain the newer `problem_seconds` field, so historical per-problem end-to-end runtime cannot be reconstructed. `experiment.json.model_times[*].seconds` is the wall-clock duration of each model's 10-problem batch. The reported 6,888.3 seconds is the elapsed time for the 14 sequential model batches, not a per-problem value.

The apparent mismatch between the experiment timestamps and 6,888.3 seconds comes from the Europe/Berlin daylight-saving rollback during the run. Naively subtracting the local timestamps gives about 3,288 seconds; the monotonic elapsed timer and the sum of model batch durations agree at roughly 6,888 seconds.

### 2.3 Derived Metrics

The following measures are labelled **Derived Metrics** because they are not part of the original nine statistics: False UNSOLVABLE Rate, Feedback Recovery Rate, syntax recovery cases, logical correction cases, cases with new violations, persistent failure cases, performance by difficulty, response time per successful case, and equal-time-budget success.

Syntax recovery means that the first answer was invalid Turtle and a later answer became parseable. Logical correction requires a parseable first answer with logical violations and a later valid solution to a solvable problem. These should not be conflated. In the CSV, response time per successful case is total model LLM response time divided by Pass@K successes; it describes batch-level successful throughput, not the mean over successful cases alone.

### 2.4 Behavioral categories and assignment rationale

The A–D categories are project-specific behavioral profiles for selecting a varied set of models. They are not model grades and do not represent universal size or quality bands.

| Category | Definition in this analysis | Evidence used for assignment | Role in the next experiments |
|---|---|---|---|
| **A — Strong & Efficient** | High final task performance combined with comparatively low LLM response time or token consumption in this baseline. | Pass@K and its outcome composition, the accuracy–latency Pareto comparison, total tokens, and final reliability. | An efficient high-performing reference. |
| **B — Strong but Resource-Intensive** | High Pass@K, but with substantially more response time or tokens than similarly accurate alternatives. | Pass@K, average response time per problem, total response time, total tokens, and average rounds. | A performance-oriented reference for asking whether smaller or faster models can match it. |
| **C — Feedback-Responsive** | A meaningful improvement from Pass@1 to Pass@K with observed recovery after feedback. | ΔAccuracy, Feedback Recovery Rate, recovery case traces, and whether recovery was syntactic or logical. | A direct test case for feedback-loop effectiveness. Syntax recovery alone is reported but is not treated as evidence of better logical reasoning. |
| **D — Limited or Unreliable** | Low final performance or unreliable behavior such as repeated violations, weak recovery, syntax failures, or false `UNSOLVABLE` answers. | Pass@K, Unsolved, Gave up on solvable, Syntax validity, persistent/new violations, and case-level failure patterns. | A contrasting case for failure analysis and for testing the limits of feedback. |

Assignments are comparative within this 14-model baseline rather than based on fixed numerical cutoffs. Task performance is checked separately for solvable and unsolvable cases so that correct `UNSOLVABLE` answers do not hide weak solution generation. Efficiency is judged relative to models with similar Pass@K, and reliability is used to break ties or flag misleading aggregate accuracy. Categories may overlap when a model serves more than one experimental role—for example, a model can be both resource-intensive and feedback-responsive.

## 3. Model Performance Comparison

{markdown_table(
        ["Model", "Size", "Reasoning Mode", "Pass@1", "Pass@K", "ΔAccuracy", "Solvable solved", "Unsolvable identified", "Avg. total_rounds", "Avg. response time/problem", "Total tokens"],
        main_rows,
    )}

Four findings stand out:

- `qwen3.8-27b-thinking`, `qwen3.6-36b-thinking`, and `gemma4-26b-thinking` all reached Pass@K 100%, but their average LLM times were {by_model["qwen3.8-27b-thinking"]["response_seconds_problem"]:.1f}, {by_model["qwen3.6-36b-thinking"]["response_seconds_problem"]:.1f}, and {by_model["gemma4-26b-thinking"]["response_seconds_problem"]:.1f} seconds per problem respectively.
- `qwen3.5-122b-thinking` had a strong Pass@1 of {fmt_pct(by_model["qwen3.5-122b-thinking"]["pass1_pct"])}, but still gave one false `UNSOLVABLE` answer and averaged {by_model["qwen3.5-122b-thinking"]["response_seconds_problem"]:.1f} seconds per problem.
- Among the non-thinking-labelled variants, `qwen3.8-27b` and `qwen3.8-flash-next` both reached Pass@K 70%. The former was much faster; the latter gained much more from feedback.
- Pass@K alone can be misleading when most successes come from the three unsolvable cases. `gemma4-12b` solved none of the seven solvable problems, while `minicpm5-2b` solved only one; both gave six false `UNSOLVABLE` answers.

### Performance by difficulty (successes / cases)

{markdown_table(["Model", "Easy", "Medium", "Hard"], difficulty_rows)}

## 4. Performance–Efficiency Trade-offs

![Pass@K vs response time](passk_vs_response_time.png)

The red outline and dashed line mark the two-dimensional Pareto frontier when the only objectives are higher Pass@K and lower average LLM response time per problem: {", ".join(sorted(frontier))}. Being outside this frontier does not make a model irrelevant. For example, `qwen3.6-36b-thinking` is dominated by the faster `qwen3.8-27b-thinking` in these two dimensions, but it still provides a useful version/size comparison and a higher Pass@1.

![Feedback improvement](feedback_improvement.png)

High accuracy did not imply similar efficiency. `qwen3.8-27b-thinking` used {by_model["qwen3.8-27b-thinking"]["total_tokens"]:,} tokens and {by_model["qwen3.8-27b-thinking"]["response_seconds_total"]:.1f} seconds to reach 10/10. `gemma4-26b-thinking` reached the same result with {by_model["gemma4-26b-thinking"]["total_tokens"]:,} tokens and {by_model["gemma4-26b-thinking"]["response_seconds_total"]:.1f} seconds. Response time and token consumption are reported as operational metrics only; they should not be treated as direct measures of financial cost or energy use.

## 5. Feedback Effectiveness and Failure Patterns

![Derived feedback outcomes](feedback_outcomes.png)

{markdown_table(
        ["Model", "Recovered after r1", "Feedback Recovery Rate*", "Syntax recovery cases*", "Logical correction cases*", "Unsuccessful within K*"],
        feedback_rows,
    )}

*Derived Metrics.* Feedback Recovery Rate uses first-round failures as its denominator. Both `qwen3.8-flash-next` and `gemma4-26b-thinking` recovered four cases. The former showed both syntax recovery and logical correction; all four recoveries for the latter began with invalid Turtle. Syntax recovery by itself is not evidence of improved logical reasoning.

### Output reliability

{markdown_table(
        ["Model", "Unsolved", "Gave up on solvable", "False UNSOLVABLE Rate*", "Syntax validity"],
        reliability_rows,
    )}

### Violation patterns

The `n_violations`, `fixed_violations`, and `new_violations` columns below are totals across all observed rounds for each model. Because they grow with the number of rounds, they should be read alongside Pass@K, total rounds, and the case-level patterns rather than in isolation.

{markdown_table(
        ["Model", "Σ n_violations", "Σ fixed_violations", "Σ new_violations", "Cases with new violations*", "Persistent failure cases*", "Top violation rules"],
        violation_rows,
    )}

The logs reveal several distinct failure modes:

- **Premature UNSOLVABLE:** `gemma4-12b`, `maki-chat`, and `minicpm5-2b` each gave false `UNSOLVABLE` answers on six of the seven solvable cases. Their correct identification of unsolvable cases should not be mistaken for general task-solving ability.
- **Persistent logical violations:** `llama-3.3-70b` used 43 rounds and maintained 100% Syntax validity, yet reached only Pass@K 20%. It is a clear example of syntactically stable output without effective logical correction.
- **New violations introduced during feedback:** several models fixed some violations while creating others. `fixed_violations` therefore cannot be interpreted as evidence of successful feedback on its own.
- **Syntax instability followed by success:** `gemma4-26b-thinking` finished at 10/10, but its round-level Syntax validity was only {fmt_pct(by_model["gemma4-26b-thinking"]["syntax_valid_pct"])}. Final accuracy alone hides that intermediate instability.

## 6. Behavioral Model Categorization

Applying the definitions in Section 2.4 gives the following profiles. Overlaps are retained where the observed behavior supports more than one experimental role.

{markdown_table(["Model", "Category / behavioral profile", "Supporting evidence", "Main weakness / trade-off"], category_rows)}

## 7. Stratified Model Selection Recommendation

The following eight variants form a balanced shortlist. Together they cover strong and weak performance, fast and slow inference, thinking and non-thinking labels, different size labels, and distinct failure mechanisms. The shortlist should be treated as a recommendation for team agreement.

{markdown_table(["Selected model", "Category", "Key metric evidence", "Why / future experiment"], shortlist_rows)}

The remaining models should not be treated as permanently eliminated on the basis of one small baseline. In particular, `qwen3.8-27b` is a useful efficient non-thinking alternative and would be the strongest ninth model if the next experiment can afford a same-family ablation.

## 8. Smaller vs Larger Model Comparison

### 8.1 Equal-round comparison

With the same K=5 limit, the 27B-labelled `qwen3.8-27b-thinking` reached 10/10. It matched the 36B-labelled `qwen3.6-36b-thinking` and 26B-labelled `gemma4-26b-thinking`, exceeded the 122B-labelled `qwen3.5-122b-thinking` at 9/10, and used less LLM time and fewer tokens than all three. This is preliminary evidence that a smaller model can match larger alternatives when iterative logical feedback is available.

The pattern is not universal. `minicpm5-2b` reached 4/10, `ministral-3-14b` reached 2/10, and `gemma4-12b` reached 3/10. Model version, architecture, training, serving implementation, and reasoning mode all vary at the same time, so parameter count alone cannot be treated as the cause of the observed differences.

### 8.2 Equal-time-budget comparison (Derived Metric)

The table below uses only observed cumulative `seconds` for each case. A case counts as successful if its successful final round was reached within the budget; no performance is extrapolated beyond observed rounds. The 15/45/85/136-second budgets are interpretable reference points spanning the representative models' observed average per-problem times, not proposed universal thresholds.

{markdown_table(
        ["Model", "Size", "≤15s", "≤45s", "≤85s", "≤136s", "Observed avg s/problem"],
        time_budget_table(metrics, runs),
    )}

Under this view, `qwen3.8-27b-thinking` had already completed most or all of its successful cases at lower time budgets. The larger thinking-labelled variants did not show a consistent final-accuracy benefit in exchange for their additional time. Since each model has only one observed trajectory per problem, this remains descriptive evidence rather than a claim of statistical significance or causal effect from model size.

## 9. Limitations and Next Steps

- The experiment has only 10 problems and one sample per model–problem pair. A single case shifts an accuracy rate by 10 percentage points, and no variance or confidence interval can be estimated.
- The service aliases do not record the exact checkpoint, quantisation, hardware, concurrency, or server load. Size comes from the alias; parameter counts for `maki-chat` and `qwen3.8-flash-next` are not recorded. These latency figures are not a controlled architecture benchmark.
- Thinking/non-thinking status is inferred from the configuration alias, and reasoning tokens were not logged separately. Token counts across model families may also reflect tokenizer differences.
- The historical baseline lacks per-problem end-to-end `problem_seconds`. Future experiments should use the corrected pipeline and retain both LLM-only time and end-to-end time.
- The next experiment should repeat the shortlist over multiple seeds with the same problem set, K, temperature, and feedback mode, then report both central tendency and spread. Useful follow-ups are no-feedback versus feedback, fixed-round, and fixed per-problem time-budget comparisons.
- Reproduce the outputs with `python loop_pipeline/analysis/2026-10-25_0118_baseline_model_comparison/analyze_baseline.py`. The CSV provides machine-readable aggregates, and the script recalculates them from the raw round records with data-integrity assertions.

### Model-characteristic source note

Parameter count is not used as a performance score. Because the experiment does not include a checkpoint manifest, most sizes in the tables are labels taken from the service aliases. Public family context can be checked against [Meta Llama](https://ai.meta.com/resources/models-and-libraries/llama-downloads/), [Mistral Ministral 3 14B](https://docs.mistral.ai/models/ministral-3-14b-25-12), [OpenBMB MiniCPM](https://github.com/OpenBMB/MiniCPM/), and [Google Gemma](https://ai.google.dev/gemma/docs/get_started). Those sources do not prove which exact checkpoints were deployed by the MAKI service. The repository also does not map the Qwen `3.5/3.6/3.8` aliases to independently verifiable public checkpoints, so no further claim is made about total versus active parameters.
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
        plot_tradeoff(metrics, args.output_dir / "passk_vs_response_time.png")
        plot_feedback(metrics, args.output_dir / "feedback_improvement.png")
        plot_feedback_outcomes(metrics, args.output_dir / "feedback_outcomes.png")
    write_report(experiment, metrics, runs, args.output_dir / "model_comparison.md")
    print(f"Wrote model comparison outputs to {args.output_dir}")


if __name__ == "__main__":
    main()
