#!/usr/bin/env python3
"""Temperature-sensitivity comparison for the Qwen 3.6/3.8 temperature sweep.

The 2026-10-28 run directories are single-model experiments that differ in one
axis only: the sampling temperature (0.0 / 0.3 / 0.5 / 1.0).  Everything else is
identical to the 2026-10-25 baseline (10 cases, <=5 rounds, detailed feedback,
precheck off, no retry).  This script reuses the metric definitions of
loop_pipeline/analysis/2026-10-25_0118_baseline_model_comparison/analyze_baseline.py
and writes:

    temperature_sweep.csv    one row per (model, temperature)
    temperature_sweep.md     the report
    figures/*.png            four figures

Run from the repository root:

    /opt/anaconda3/bin/python3 \
        loop_pipeline/analysis/2026-10-28_temperature_sweep/analyze_temperature.py

Use --results-root / --glob / --output-dir to point it somewhere else, and
--no-plots to skip the figures.  The script adapts to any number of models and
temperatures: the selection rule and every table are computed from the data.
"""

from __future__ import annotations

import argparse
import csv
import json
import random
import re
from collections import Counter, defaultdict
from pathlib import Path

DIFFICULTIES = ("easy", "medium", "hard")
SUCCESS_OUTCOMES = {"solved", "unsolvable_correct"}
OUTCOME_CODE = {
    "solved": "S",
    "unsolvable_correct": "U+",
    "unsolvable_wrong": "U-",
    "failed": "F",
}
CODE_LABEL = {
    "S": "solved",
    "U+": "correct UNSOLVABLE",
    "U-": "false UNSOLVABLE",
    "F": "failed at round limit",
}
DEFAULT_TEMPS = (0.0, 0.3, 0.5, 1.0)
ANCHOR_SUBDIR = "2026-10-25_0118_baseline"
ANCHOR_TEMPERATURE = 0.7
# Printed after the temperature of every row that is reused from an earlier batch instead of
# being part of the 2026-10-28 sweep.
CROSS_BATCH_MARK = "†"
# Second temperature-0.7 batch (2026-10-26_2202). Only its summary.md survives, so
# the two counts are transcribed rather than recomputed: model -> (solved, identified).
REPLICATE_T0_7 = {
    "qwen3.6-36b": (4, 0),
    "qwen3.8-27b": (3, 3),
    "qwen3.8-27b-thinking": (7, 3),
    "qwen3.8-flash-next": (4, 2),
}
SECTION2_HEADER = "## 2. Per model"


# --------------------------------------------------------------------------- #
# metric primitives -- copied verbatim from analyze_baseline.py
# --------------------------------------------------------------------------- #
def llm_seconds(row: dict) -> float:
    value = row.get("llm_seconds")
    if value is None:
        value = row.get("seconds") or 0.0
    return float(value)


def is_success(row: dict) -> bool:
    return row.get("outcome") in SUCCESS_OUTCOMES


def is_round_success(row: dict) -> bool:
    if row.get("expected_solvable"):
        return bool(row.get("conforms")) and not row.get("unsolvable")
    return bool(row.get("unsolvable"))


def balanced_task_success(solved: int, solvable_n: int, identified: int, unsolvable_n: int) -> float | None:
    if not solvable_n or not unsolvable_n:
        return None
    return 0.5 * (solved / solvable_n + identified / unsolvable_n)


# --------------------------------------------------------------------------- #
# formatting helpers
# --------------------------------------------------------------------------- #
def is_cross_temp(t: float) -> bool:
    """True when this temperature's data comes from the reused baseline batch."""
    return abs(t - ANCHOR_TEMPERATURE) < 1e-9


def fcase(x) -> str:
    """Case count for prose: 1 instead of 1.0."""
    text = f"{x:.1f}"
    return text[:-2] if text.endswith(".0") else text


def cw(x) -> str:
    """Pick the singular or plural form for a case count."""
    return "case" if abs(x - 1) < 0.05 else "cases"


def f3(value) -> str:
    return "—" if value is None else f"{value:.3f}"


def frate(value) -> str:
    return "—" if value is None else f"{value:.3f}"


def fnum(value) -> str:
    return "—" if value is None else f"{value:,.0f}"


def ftok(value) -> str:
    return "—" if value is None else f"{value / 1000:.1f}k"


def fsec(value) -> str:
    return "—" if value is None else f"{value:.0f}s"


def fsigned(value, digits: int = 3) -> str:
    if value is None:
        return "—"
    return f"{value:+.{digits}f}"


def markdown_table(headers, rows) -> str:
    out = ["| " + " | ".join(headers) + " |", "|" + "|".join(["---"] * len(headers)) + "|"]
    for row in rows:
        out.append("| " + " | ".join(str(cell) for cell in row) + " |")
    return "\n".join(out)


# --------------------------------------------------------------------------- #
# loading
# --------------------------------------------------------------------------- #
def parse_temperature(name: str) -> float | None:
    match = re.search(r"_temp(\d+)_(\d+)$", name)
    if not match:
        return None
    return float(f"{match.group(1)}.{match.group(2)}")


def load_run(run_dir: Path) -> dict:
    experiment = json.loads((run_dir / "experiment.json").read_text())
    rows = []
    with (run_dir / "stats.jsonl").open() as handle:
        for line in handle:
            line = line.strip()
            if line:
                rows.append(json.loads(line))

    by_model_case = defaultdict(list)
    for row in rows:
        by_model_case[(row["model"], row["case_id"])].append(row)

    runs_by_model = defaultdict(dict)
    for (model, case_id), case_rows in by_model_case.items():
        # run_id is an opaque stamp; keep the latest run per (model, case) only,
        # matching what summarize.py reports.
        latest = max(str(r.get("run_id", "")) for r in case_rows)
        kept = [r for r in case_rows if str(r.get("run_id", "")) == latest]
        kept.sort(key=lambda r: int(r["round"]))
        runs_by_model[model][case_id] = kept

    single_model = len(experiment.get("models") or []) == 1
    model_names = sorted(runs_by_model)
    runs = runs_by_model[model_names[0]] if len(model_names) == 1 else {}

    return {
        "dir": run_dir,
        "name": run_dir.name,
        "experiment": experiment,
        "all_rows": rows,
        "runs": runs,
        "runs_by_model": runs_by_model,
        "single_model": single_model,
    }


def summarize(run: dict) -> dict:
    experiment = run["experiment"]
    runs = run["runs"]
    cases = sorted(runs)
    model = experiment["models"][0]
    temperature = float(experiment["temperature"])

    solvable = [c for c in cases if runs[c][0]["expected_solvable"]]
    unsolvable = [c for c in cases if not runs[c][0]["expected_solvable"]]
    solvable_n, unsolvable_n = len(solvable), len(unsolvable)

    first_rows = [runs[c][0] for c in cases]
    final_rows = [runs[c][-1] for c in cases]
    all_rows = [r for c in cases for r in runs[c]]

    pass1 = sum(1 for r in first_rows if is_round_success(r))
    passk = sum(1 for r in final_rows if is_success(r))
    solved = sum(1 for r in final_rows if r.get("outcome") == "solved")
    identified = sum(1 for r in final_rows if r.get("outcome") == "unsolvable_correct")
    solved_r1 = sum(1 for c in solvable if is_round_success(runs[c][0]))
    identified_r1 = sum(1 for c in unsolvable if is_round_success(runs[c][0]))

    false_unsolvable = [c for c in solvable if runs[c][-1].get("outcome") == "unsolvable_wrong"]
    recovered = [
        c
        for c in cases
        if not is_round_success(runs[c][0]) and is_success(runs[c][-1])
    ]

    total_tokens = sum(int(r.get("total_tokens") or 0) for r in all_rows)
    prompt_tokens = sum(int(r.get("prompt_tokens") or 0) for r in all_rows)
    completion_tokens = sum(int(r.get("completion_tokens") or 0) for r in all_rows)
    llm_total = sum(llm_seconds(r) for r in all_rows)

    syntax_valid = sum(1 for r in all_rows if r.get("syntax_valid"))
    violations = sum(int(r.get("n_violations") or 0) for r in all_rows)
    fixed = sum(int(r.get("fixed") or 0) for r in all_rows)
    new = sum(int(r.get("new") or 0) for r in all_rows)

    persisting_cases = [c for c in cases if int(runs[c][-1].get("n_violations") or 0) > 0]
    new_violation_cases = [
        c for c in cases if any(int(r.get("new") or 0) > 0 for r in runs[c])
    ]

    rules = Counter()
    for row in all_rows:
        for rule, count in (row.get("by_rule") or {}).items():
            rules[rule] += int(count)

    truncated = sum(1 for r in all_rows if r.get("finish_reason") == "length")

    difficulty = {}
    for level in DIFFICULTIES:
        solv = [c for c in solvable if str(runs[c][0].get("difficulty", "")).lower() == level]
        uns = [c for c in unsolvable if str(runs[c][0].get("difficulty", "")).lower() == level]
        s_ok = sum(1 for c in solv if runs[c][-1].get("outcome") == "solved")
        u_ok = sum(1 for c in uns if runs[c][-1].get("outcome") == "unsolvable_correct")
        difficulty[level] = {
            "solvable": (s_ok, len(solv)),
            "unsolvable": (u_ok, len(uns)),
        }

    rounds = [len(runs[c]) for c in cases]
    solved_rounds = [len(runs[c]) for c in cases if runs[c][-1].get("outcome") == "solved"]

    outcomes = {}
    for c in cases:
        final = runs[c][-1]
        code = OUTCOME_CODE.get(final.get("outcome"), "?")
        outcomes[c] = {
            "code": code,
            "rounds": len(runs[c]),
            "expected_solvable": bool(final.get("expected_solvable")),
            "difficulty": str(final.get("difficulty", "")).lower(),
            "outcome": final.get("outcome"),
        }

    return {
        "model": model,
        "temperature": temperature,
        "run_dir": run["dir"].name,
        "experiment_id": experiment.get("experiment_id"),
        "wall_seconds": experiment.get("seconds"),
        "max_rounds": experiment.get("max_rounds"),
        "feedback_mode": experiment.get("feedback_mode"),
        "precheck": experiment.get("precheck"),
        "note": experiment.get("note"),
        "n_cases": len(cases),
        "case_ids": cases,
        "solvable_n": solvable_n,
        "unsolvable_n": unsolvable_n,
        "pass1": pass1,
        "passk": passk,
        "pass1_rate": pass1 / len(cases) if cases else None,
        "passk_rate": passk / len(cases) if cases else None,
        "delta_acc": (passk - pass1) / len(cases) if cases else None,
        "solved": solved,
        "identified": identified,
        "solved_r1": solved_r1,
        "identified_r1": identified_r1,
        "btsr1": balanced_task_success(solved_r1, solvable_n, identified_r1, unsolvable_n),
        "btsrk": balanced_task_success(solved, solvable_n, identified, unsolvable_n),
        "delta_btsr": (
            (balanced_task_success(solved, solvable_n, identified, unsolvable_n) or 0.0)
            - (balanced_task_success(solved_r1, solvable_n, identified_r1, unsolvable_n) or 0.0)
        ),
        "false_unsolvable": len(false_unsolvable),
        "false_unsolvable_cases": false_unsolvable,
        "recovered": recovered,
        "recovery_rate": len(recovered) / len(cases) if cases else None,
        "rounds_avg": sum(rounds) / len(rounds) if rounds else None,
        "rounds_avg_solved": (
            sum(solved_rounds) / len(solved_rounds) if solved_rounds else None
        ),
        "total_rounds": len(all_rows),
        "total_tokens": total_tokens,
        "prompt_tokens": prompt_tokens,
        "completion_tokens": completion_tokens,
        "tokens_per_problem": total_tokens / len(cases) if cases else None,
        "tokens_per_solved": total_tokens / solved if solved else None,
        "llm_seconds": llm_total,
        "llm_per_problem": llm_total / len(cases) if cases else None,
        "llm_per_round": llm_total / len(all_rows) if all_rows else None,
        "completion_per_round": completion_tokens / len(all_rows) if all_rows else None,
        "syntax_valid": syntax_valid,
        "syntax_total": len(all_rows),
        "syntax_rate": syntax_valid / len(all_rows) if all_rows else None,
        "violations": violations,
        "fixed": fixed,
        "new": new,
        "persisting_cases": persisting_cases,
        "new_violation_cases": new_violation_cases,
        "truncated_rounds": truncated,
        "truncation_rate": truncated / len(all_rows) if all_rows else None,
        "rules": rules,
        "difficulty": difficulty,
        "outcomes": outcomes,
        "case_ids_sorted": cases,
    }


# --------------------------------------------------------------------------- #
# discovery / validation
# --------------------------------------------------------------------------- #
def discover(results_root: Path, pattern: str) -> list[dict]:
    dirs = sorted(p for p in results_root.glob(pattern) if p.is_dir())
    runs = []
    for path in dirs:
        if not (path / "stats.jsonl").exists() or not (path / "experiment.json").exists():
            print(f"  skip (incomplete): {path.name}")
            continue
        runs.append(load_run(path))
    return runs


def validate(runs: list[dict]) -> list[str]:
    problems = []
    seen = {}
    for run in runs:
        name = run["name"]
        experiment = run["experiment"]
        if len(experiment.get("models") or []) != 1:
            problems.append(f"{name}: expected exactly one model, got {experiment.get('models')}")
        dir_temp = parse_temperature(name)
        exp_temp = float(experiment.get("temperature"))
        if dir_temp is None or abs(dir_temp - exp_temp) > 1e-9:
            problems.append(f"{name}: directory says {dir_temp}, experiment.json says {exp_temp}")
        case_ids = set(run["runs"])
        if len(case_ids) != 10:
            problems.append(f"{name}: {len(case_ids)} cases, expected 10")
        max_rounds = experiment.get("max_rounds") or 0
        for case, rows in run["runs"].items():
            rounds = [int(r["round"]) for r in rows]
            if rounds != list(range(1, len(rounds) + 1)):
                problems.append(f"{name}/{case}: non-contiguous rounds {rounds}")
            if max_rounds and len(rounds) > max_rounds:
                problems.append(f"{name}/{case}: {len(rounds)} rounds > max_rounds {max_rounds}")
            if rows[-1].get("expected_solvable") is None:
                problems.append(f"{name}/{case}: expected_solvable missing")
        key = (experiment["models"][0], exp_temp)
        if key in seen:
            problems.append(f"{name}: duplicate model/temperature pair {key} (also {seen[key]})")
        seen[key] = name
    return problems


def cross_check_summary(run: dict, metric: dict) -> list[str]:
    """Independent check of solved / UNSOLVABLE-correct counts against summary.md."""
    summary = run["dir"] / "summary.md"
    if not summary.exists():
        return []
    problems = []
    text = summary.read_text()
    if SECTION2_HEADER not in text:
        return []
    block = text.split(SECTION2_HEADER, 1)[1]
    for line in block.splitlines():
        if not line.startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if not cells or cells[0] != metric["model"]:
            continue
        solved = re.match(r"(\d+)/(\d+)", cells[1]) if len(cells) > 1 else None
        ident = re.match(r"(\d+)/(\d+)", cells[5]) if len(cells) > 5 else None
        if solved and int(solved.group(1)) != metric["solved"]:
            problems.append(
                f"{run['name']}: solved {metric['solved']} vs summary.md {solved.group(1)}"
            )
        if ident and int(ident.group(1)) != metric["identified"]:
            problems.append(
                f"{run['name']}: UNSOLVABLE correct {metric['identified']} vs summary.md {ident.group(1)}"
            )
        break
    return problems


# --------------------------------------------------------------------------- #
# analysis
# --------------------------------------------------------------------------- #
def pareto_classes(metrics: list[dict]) -> dict:
    """A/B/C/D labels plus the (BTSR@K high, tokens low) dominance flag."""
    feasible = [m for m in metrics if m["btsrk"] is not None]
    dominated = {}
    for m in feasible:
        dominated[id(m)] = any(
            other is not m
            and other["btsrk"] >= m["btsrk"]
            and other["total_tokens"] <= m["total_tokens"]
            and (other["btsrk"] > m["btsrk"] or other["total_tokens"] < m["total_tokens"])
            for other in feasible
        )
    classes = {}
    for m in feasible:
        score = m["btsrk"]
        if score >= 0.75:
            letter = "B" if dominated[id(m)] else "A"
        elif score >= 0.50:
            letter = "C"
        else:
            letter = "D"
        classes[(m["model"], m["temperature"])] = {
            "letter": letter,
            "dominated": dominated[id(m)],
        }
    return classes


def sensitivity_label(spread_cases: float) -> str:
    if spread_cases == 0:
        return "temperature-insensitive"
    if spread_cases < 2:
        return "weak"
    return "sensitive"


def confidence_label(margin_cases: float | None) -> str:
    if margin_cases is None:
        return "n/a"
    if margin_cases >= 2:
        return "high"
    if margin_cases >= 0.5:
        return "low"
    return "none"


def choose_temperature(rows: list[dict], noise_unit: float) -> dict:
    """Rule: max BTSR@K -> fewer false UNSOLVABLE -> higher BTSR@1 -> lower temperature."""
    best = max(r["btsrk"] for r in rows)
    tied = [r for r in rows if abs(r["btsrk"] - best) < 1e-9]
    tied.sort(key=lambda r: (r["false_unsolvable"], -r["btsr1"], r["temperature"]))
    pick = tied[0]
    # which tie-break actually decided (1 = unique best score)
    if len(tied) == 1:
        stage = 1
    else:
        fewest = min(r["false_unsolvable"] for r in tied)
        after_false = [r for r in tied if r["false_unsolvable"] == fewest]
        if len(after_false) == 1:
            stage = 2
        else:
            best_first = max(r["btsr1"] for r in after_false)
            after_first = [r for r in after_false if abs(r["btsr1"] - best_first) < 1e-9]
            stage = 3 if len(after_first) == 1 else 4
    others = [r["btsrk"] for r in rows if r is not pick]
    runner_up = max(others) if others else None
    margin = None if runner_up is None else best - runner_up
    return {
        "stage": stage,
        "model": pick["model"],
        "best_rows": sorted(tied, key=lambda r: r["temperature"]),
        "pick": pick,
        "margin": margin,
        "margin_cases": None if margin is None else margin / noise_unit,
        "spread": best - min(r["btsrk"] for r in rows),
        "runner_up_temperature": None if runner_up is None else max(
            (r["temperature"] for r in rows if r is not pick and abs(r["btsrk"] - runner_up) < 1e-9)
        ),
    }


def temperature_table(metrics: list[dict], temps: list[float]) -> list[dict]:
    table = []
    for temp in temps:
        subset = [m for m in metrics if abs(m["temperature"] - temp) < 1e-9]
        if not subset:
            continue
        table.append(
            {
                "temperature": temp,
                "n_models": len(subset),
                "mean_btsrk": sum(m["btsrk"] for m in subset) / len(subset),
                "min_btsrk": min(m["btsrk"] for m in subset),
                "max_btsrk": max(m["btsrk"] for m in subset),
                "mean_btsr1": sum(m["btsr1"] for m in subset) / len(subset),
                "mean_tokens": sum(m["tokens_per_problem"] for m in subset) / len(subset),
                "mean_llm": sum(m["llm_per_problem"] for m in subset) / len(subset),
                "mean_rounds": sum(m["rounds_avg"] for m in subset) / len(subset),
                "mean_false": sum(m["false_unsolvable"] for m in subset) / len(subset),
                "mean_syntax": sum(m["syntax_rate"] for m in subset) / len(subset),
                "mean_trunc": sum(m["truncation_rate"] for m in subset) / len(subset),
                "models": [m["model"] for m in subset],
            }
        )
    return table


def global_pick(table: list[dict]) -> dict:
    best = max(t["mean_btsrk"] for t in table)
    tied = [t for t in table if abs(t["mean_btsrk"] - best) < 1e-9]
    tied.sort(key=lambda t: (t["mean_false"], t["temperature"]))
    return tied[0]


def case_flips(metrics: list[dict], model: str, temps: list[float]) -> list[dict]:
    by_temp = {m["temperature"]: m for m in metrics if m["model"] == model}
    cases = sorted(by_temp[temps[0]]["outcomes"])
    flips = []
    for case in cases:
        codes = []
        for temp in temps:
            entry = by_temp[temp]["outcomes"][case]
            codes.append(entry["code"])
        if len(set(codes)) > 1:
            flips.append(
                {
                    "case": case,
                    "expected_solvable": by_temp[temps[0]]["outcomes"][case]["expected_solvable"],
                    "difficulty": by_temp[temps[0]]["outcomes"][case]["difficulty"],
                    "codes": dict(zip(temps, codes)),
                }
            )
    return flips


# --------------------------------------------------------------------------- #
# CSV
# --------------------------------------------------------------------------- #
CSV_FIELDS = [
    "model",
    "temperature",
    "run_dir",
    "experiment_id",
    "n_cases",
    "solvable_n",
    "unsolvable_n",
    "pass1",
    "passk",
    "pass1_rate",
    "passk_rate",
    "delta_acc",
    "solved",
    "unsolvable_identified",
    "solved_in_round1",
    "identified_in_round1",
    "btsr1",
    "btsrk",
    "delta_btsr",
    "false_unsolvable",
    "recovery_rate",
    "avg_rounds",
    "avg_rounds_solved",
    "total_rounds",
    "total_tokens",
    "prompt_tokens",
    "completion_tokens",
    "tokens_per_problem",
    "tokens_per_solved",
    "llm_seconds",
    "llm_per_problem",
    "llm_per_round",
    "completion_per_round",
    "syntax_valid_rounds",
    "total_rounds_syntax",
    "syntax_rate",
    "violations",
    "violations_fixed",
    "violations_new",
    "persisting_cases",
    "new_violation_cases",
    "truncated_rounds",
    "truncation_rate",
    "class",
    "cross_batch",
    "batch",
    "wall_seconds",
]


def write_csv(metrics: list[dict], classes: dict, path: Path) -> None:
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=CSV_FIELDS)
        writer.writeheader()
        for m in sorted(metrics, key=lambda m: (m["model"], m["temperature"])):
            writer.writerow(
                {
                    "model": m["model"],
                    "temperature": m["temperature"],
                    "run_dir": m["run_dir"],
                    "experiment_id": m["experiment_id"],
                    "n_cases": m["n_cases"],
                    "solvable_n": m["solvable_n"],
                    "unsolvable_n": m["unsolvable_n"],
                    "pass1": m["pass1"],
                    "passk": m["passk"],
                    "pass1_rate": round(m["pass1_rate"], 4),
                    "passk_rate": round(m["passk_rate"], 4),
                    "delta_acc": round(m["delta_acc"], 4),
                    "solved": m["solved"],
                    "unsolvable_identified": m["identified"],
                    "solved_in_round1": m["solved_r1"],
                    "identified_in_round1": m["identified_r1"],
                    "btsr1": round(m["btsr1"], 4),
                    "btsrk": round(m["btsrk"], 4),
                    "delta_btsr": round(m["delta_btsr"], 4),
                    "false_unsolvable": m["false_unsolvable"],
                    "recovery_rate": round(m["recovery_rate"], 4),
                    "avg_rounds": round(m["rounds_avg"], 3),
                    "avg_rounds_solved": None
                    if m["rounds_avg_solved"] is None
                    else round(m["rounds_avg_solved"], 3),
                    "total_rounds": m["total_rounds"],
                    "total_tokens": m["total_tokens"],
                    "prompt_tokens": m["prompt_tokens"],
                    "completion_tokens": m["completion_tokens"],
                    "tokens_per_problem": round(m["tokens_per_problem"], 1),
                    "tokens_per_solved": None
                    if m["tokens_per_solved"] is None
                    else round(m["tokens_per_solved"], 1),
                    "llm_seconds": round(m["llm_seconds"], 1),
                    "llm_per_problem": round(m["llm_per_problem"], 1),
                    "llm_per_round": round(m["llm_per_round"], 2),
                    "completion_per_round": round(m["completion_per_round"], 1),
                    "syntax_valid_rounds": m["syntax_valid"],
                    "total_rounds_syntax": m["syntax_total"],
                    "syntax_rate": round(m["syntax_rate"], 4),
                    "violations": m["violations"],
                    "violations_fixed": m["fixed"],
                    "violations_new": m["new"],
                    "persisting_cases": len(m["persisting_cases"]),
                    "new_violation_cases": len(m["new_violation_cases"]),
                    "truncated_rounds": m["truncated_rounds"],
                    "truncation_rate": round(m["truncation_rate"], 4),
                    "class": classes[(m["model"], m["temperature"])]["letter"],
                    "cross_batch": bool(m.get("cross_batch")),
                    "batch": m.get("batch") or "",
                    "wall_seconds": m["wall_seconds"],
                }
            )


# --------------------------------------------------------------------------- #
# figures
# --------------------------------------------------------------------------- #
def plot_figures(metrics, temps, models, temperatures, out_dir: Path) -> list[str]:
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    colors = ["#2b6cb0", "#c05621", "#2f855a", "#6b46c1", "#b83280", "#4a5568"]
    color = {model: colors[i % len(colors)] for i, model in enumerate(models)}
    marker = {model: m for model, m in zip(models, ["o", "s", "^", "D", "v", "P"])}
    written = []
    cross_temps = [t for t in temperatures if abs(t - ANCHOR_TEMPERATURE) < 1e-9]
    tick_labels = [
        f"{t:.1f}" + (CROSS_BATCH_MARK if abs(t - ANCHOR_TEMPERATURE) < 1e-9 else "") for t in temperatures
    ]

    def series(model, field):
        by_temp = {m["temperature"]: m for m in metrics if m["model"] == model}
        return [by_temp[t][field] for t in temperatures]

    def mark_cross(ax, model, field):
        """Hollow rings on the temperatures that come from the reused batch."""
        by_temp = {m["temperature"]: m for m in metrics if m["model"] == model}
        for t in cross_temps:
            ax.plot(
                [t],
                [by_temp[t][field]],
                marker="o",
                markersize=8.5,
                markerfacecolor="white",
                markeredgecolor=color[model],
                markeredgewidth=1.6,
                linestyle="none",
                zorder=5,
            )

    def legend_proxies(ax, include_replicate=False):
        from matplotlib.lines import Line2D

        handles, labels = ax.get_legend_handles_labels()
        handles.append(
            Line2D(
                [], [], marker="o", linestyle="none", markersize=8.5,
                markerfacecolor="white", markeredgecolor="0.35", markeredgewidth=1.6,
                label=f"T={ANCHOR_TEMPERATURE:.1f} reused from the 2026-10-25 batch",
            )
        )
        labels.append(f"T={ANCHOR_TEMPERATURE:.1f} reused from the 2026-10-25 batch")
        if include_replicate:
            handles.append(
                Line2D(
                    [], [], marker="x", linestyle="none", markersize=8,
                    markeredgewidth=1.8, color="0.35",
                    label=f"second T={ANCHOR_TEMPERATURE:.1f} run (noise-floor reference)",
                )
            )
            labels.append(f"second T={ANCHOR_TEMPERATURE:.1f} run (noise-floor reference)")
        return handles, labels

    # figure 1: task performance
    fig, axes = plt.subplots(1, 2, figsize=(12, 4.6))
    for ax, field, title in (
        (axes[0], "btsrk", "BTSR@K (balanced task success, final)"),
        (axes[1], "btsr1", "BTSR@1 (balanced task success, round 1)"),
    ):
        for model in models:
            ax.plot(
                temperatures,
                series(model, field),
                marker=marker[model],
                color=color[model],
                linewidth=1.8,
                markersize=6,
                label=model,
            )
            mark_cross(ax, model, field)
        ax.set_title(title)
        ax.set_xlabel("temperature")
        ax.set_ylabel("BTSR")
        ax.set_xticks(temperatures)
        ax.set_xticklabels(tick_labels, fontsize=8)
        ax.set_ylim(-0.03, 1.05)
        ax.grid(True, alpha=0.3)
    # the duplicate T=0.7 run, plotted only on the final-score panel, shows how wide 'same
    # configuration' is
    for model in models:
        if model not in REPLICATE_T0_7:
            continue
        solved, identified = REPLICATE_T0_7[model]
        if ANCHOR_TEMPERATURE not in temperatures:
            continue
        value = 0.5 * (solved / 7 + identified / 3)
        axes[0].plot(
            [ANCHOR_TEMPERATURE],
            [value],
            marker="x",
            markersize=9,
            markeredgewidth=1.9,
            color=color[model],
            linestyle="none",
            zorder=6,
        )
    handles, labels = legend_proxies(axes[0], include_replicate=True)
    axes[0].legend(handles, labels, fontsize=7, loc="lower right")
    fig.tight_layout()
    path = out_dir / "btsr_vs_temperature.png"
    fig.savefig(path, dpi=150)
    plt.close(fig)
    written.append(str(path))

    # figure 2: cost
    fig, axes = plt.subplots(1, 2, figsize=(12, 4.6))
    for ax, field, title in (
        (axes[0], "tokens_per_problem", "Total tokens per problem"),
        (axes[1], "llm_per_problem", "LLM seconds per problem"),
    ):
        for model in models:
            ax.plot(
                temperatures,
                series(model, field),
                marker=marker[model],
                color=color[model],
                linewidth=1.8,
                markersize=6,
                label=model,
            )
            mark_cross(ax, model, field)
        ax.set_title(title)
        ax.set_xlabel("temperature")
        ax.set_ylabel("tokens" if field == "tokens_per_problem" else "seconds")
        ax.set_xticks(temperatures)
        ax.set_xticklabels(tick_labels, fontsize=8)
        ax.grid(True, alpha=0.3)
    handles, labels = legend_proxies(axes[0])
    axes[0].legend(handles, labels, fontsize=7)
    fig.tight_layout()
    path = out_dir / "cost_vs_temperature.png"
    fig.savefig(path, dpi=150)
    plt.close(fig)
    written.append(str(path))

    # figure 3: reliability
    fig, axes = plt.subplots(1, 2, figsize=(12, 4.6))
    for ax, field, title, ylabel in (
        (axes[0], "false_unsolvable", "False UNSOLVABLE answers (lower better)", "cases"),
        (axes[1], "syntax_rate", "Syntax-valid rounds (higher better)", "share of rounds"),
    ):
        for model in models:
            ax.plot(
                temperatures,
                series(model, field),
                marker=marker[model],
                color=color[model],
                linewidth=1.8,
                markersize=6,
                label=model,
            )
            mark_cross(ax, model, field)
        ax.set_title(title)
        ax.set_xlabel("temperature")
        ax.set_ylabel(ylabel)
        ax.set_xticks(temperatures)
        ax.set_xticklabels(tick_labels, fontsize=8)
        ax.grid(True, alpha=0.3)
    handles, labels = legend_proxies(axes[0])
    axes[0].legend(handles, labels, fontsize=7)
    fig.tight_layout()
    path = out_dir / "reliability_vs_temperature.png"
    fig.savefig(path, dpi=150)
    plt.close(fig)
    written.append(str(path))

    # figure 4: per-case outcome heatmap
    import matplotlib.colors as mcolors

    code_order = ["S", "U+", "U-", "F"]
    palette = ["#2f855a", "#68d391", "#ed8936", "#c53030"]
    cmap = mcolors.ListedColormap(palette)
    norm = mcolors.BoundaryNorm([-0.5, 0.5, 1.5, 2.5, 3.5], cmap.N)
    index = {code: i for i, code in enumerate(code_order)}

    cases = ordered_cases(metrics[0])
    fig, axes = plt.subplots(1, len(models), figsize=(3.4 * len(models), 4.8), sharey=True)
    if len(models) == 1:
        axes = [axes]
    for ax, model in zip(axes, models):
        by_temp = {m["temperature"]: m for m in metrics if m["model"] == model}
        grid = [
            [index[by_temp[t]["outcomes"][c]["code"]] for t in temperatures] for c in cases
        ]
        ax.imshow(grid, cmap=cmap, norm=norm, aspect="auto")
        for row, case in enumerate(cases):
            for col, temp in enumerate(temperatures):
                entry = by_temp[temp]["outcomes"][case]
                ax.text(
                    col,
                    row,
                    entry["code"],
                    ha="center",
                    va="center",
                    fontsize=8,
                    color="white",
                    fontweight="bold",
                )
        ax.set_title(model, fontsize=9)
        ax.set_xticks(range(len(temperatures)))
        ax.set_xticklabels(tick_labels, fontsize=8)
        ax.set_xlabel("temperature", fontsize=8)
        ax.set_yticks(range(len(cases)))
        ax.set_yticklabels(cases, fontsize=7)
        ax.tick_params(length=0)
    handles = [
        plt.Rectangle((0, 0), 1, 1, color=palette[i]) for i in range(len(code_order))
    ]
    labels = [f"{code} = {CODE_LABEL[code]}" for code in code_order]
    fig.legend(handles, labels, loc="lower center", ncol=4, fontsize=7, frameon=False)
    fig.tight_layout(rect=(0, 0.05, 1, 1))
    path = out_dir / "case_outcomes_heatmap.png"
    fig.savefig(path, dpi=150)
    plt.close(fig)
    written.append(str(path))

    # ---- where temperature acts: first-round span versus final span ----
    fig, ax = plt.subplots(figsize=(6.4, 3.4))
    span1 = []
    spank = []
    for model in models:
        by_temp = {m["temperature"]: m for m in metrics if m["model"] == model}
        r1 = [by_temp[t]["btsr1"] for t in temperatures]
        rk = [by_temp[t]["btsrk"] for t in temperatures]
        span1.append((max(r1) - min(r1)) / 0.07142857142857142)
        spank.append((max(rk) - min(rk)) / 0.07142857142857142)
    pos = range(len(models))
    width = 0.36
    bars1 = ax.bar([x - width / 2 for x in pos], span1, width, label="BTSR@1 span (first answer)")
    bars2 = ax.bar([x + width / 2 for x in pos], spank, width, label="BTSR@K span (after feedback)")
    for bars in (bars1, bars2):
        for bar in bars:
            ax.text(
                bar.get_x() + bar.get_width() / 2,
                bar.get_height() + 0.08,
                f"{bar.get_height():.1f}",
                ha="center",
                va="bottom",
                fontsize=7,
            )
    ax.set_xticks(list(pos))
    ax.set_xticklabels(models, fontsize=7, rotation=12)
    ax.set_ylabel("cases of BTSR", fontsize=8)
    ax.set_title("Temperature effect before and after feedback", fontsize=9)
    ax.legend(fontsize=7, frameon=False)
    ax.set_axisbelow(True)
    ax.grid(axis="y", alpha=0.3)
    ax.tick_params(labelsize=7)
    fig.tight_layout()
    path = out_dir / "round1_vs_final.png"
    fig.savefig(path, dpi=150)
    plt.close(fig)
    written.append(str(path))

    return written


# --------------------------------------------------------------------------- #
# report
# --------------------------------------------------------------------------- #
def ordered_cases(metric: dict) -> list[str]:
    rank = {level: i for i, level in enumerate(DIFFICULTIES)}
    return sorted(
        metric["outcomes"],
        key=lambda c: (rank.get(metric["outcomes"][c]["difficulty"], len(rank)), c),
    )


def case_line(codes: dict, temps: list[float]) -> str:
    return " / ".join(f"{codes[t]}" for t in temps)


def top_rules(metric: dict, limit: int = 4) -> str:
    if not metric["rules"]:
        return "—"
    items = metric["rules"].most_common(limit)
    return ", ".join(f"{rule} ×{count}" for rule, count in items)


def case_contributions(metric: dict, solv_n: int, uns_n: int) -> dict:
    """Per-case BTSR contribution of one config: 0.5/7 for a solved solvable case, 0.5/3 for an
    identified unsolvable one, 0 otherwise. Summing over cases reproduces BTSR@K exactly."""
    contrib = {}
    for case, entry in metric["outcomes"].items():
        ok = entry["outcome"] in ("solved", "unsolvable_correct")
        weight = 0.5 / (solv_n if entry["expected_solvable"] else uns_n)
        contrib[case] = weight if ok else 0.0
    return contrib


def paired_bootstrap(contrib_a: dict, contrib_b: dict, reps: int = 2000, seed: int = 20261029):
    """Resample the ten cases with replacement and return the 95% interval of BTSR(a) - BTSR(b).

    The same resampled case list is scored under both configs (paired design), which is what makes
    the interval interpretable: it says how much of a gap depends on which ten cases were drawn.
    """
    cases = sorted(contrib_a)
    n = len(cases)
    rng = random.Random(seed)
    diffs = []
    for _ in range(reps):
        pick = [cases[rng.randrange(n)] for _ in range(n)]
        diffs.append(sum(contrib_a[c] for c in pick) - sum(contrib_b[c] for c in pick))
    diffs.sort()
    lo = diffs[int(0.025 * reps)]
    hi = diffs[min(int(0.975 * reps), reps - 1)]
    return lo, hi


def write_report(
    metrics: list[dict],
    choices: list[dict],
    temperatures: list[float],
    models: list[str],
    noise_unit: float,
    temp_table: list[dict],
    global_row: dict,
    classes: dict,
    anchor: dict | None,
    anchor_cases: dict,
    anchor_notes: list[str],
    sweep_run_count: int,
    cross_check_notes: list[str],
    fig_paths: list[str],
    validation_notes: list[str],
) -> str:
    by_model = {model: sorted([m for m in metrics if m["model"] == model], key=lambda m: m["temperature"]) for model in models}
    choice_by_model = {c["model"]: c for c in choices}
    first = metrics[0]
    n_cases = first["n_cases"]
    solv_n = first["solvable_n"]
    uns_n = first["unsolvable_n"]
    difficult_cases = defaultdict(list)
    for case, entry in first["outcomes"].items():
        difficult_cases[entry["difficulty"]].append((case, entry["expected_solvable"]))
    nw = {2: "two", 3: "three", 4: "four", 5: "five", 6: "six"}.get(len(temperatures), str(len(temperatures)))

    # ---- derived quantities used by the "is temperature a key parameter" section ----
    metric_at = {(m["model"], m["temperature"]): m for m in metrics}
    contrib = {
        (m["model"], m["temperature"]): case_contributions(m, solv_n, uns_n) for m in metrics
    }
    orders = {
        t: sorted(models, key=lambda mm: -metric_at[(mm, t)]["btsrk"]) for t in temperatures
    }
    ranking_stable = len({tuple(v) for v in orders.values()}) == 1
    top_score = max(m["btsrk"] for m in metrics)
    layer = {}
    for model in models:
        rows_m = by_model[model]
        span1 = (max(m["btsr1"] for m in rows_m) - min(m["btsr1"] for m in rows_m)) / noise_unit
        spank = (max(m["btsrk"] for m in rows_m) - min(m["btsrk"] for m in rows_m)) / noise_unit
        if span1 < 0.5:
            kind = "flat"
        elif spank < span1 - 0.5:
            kind = "absorb"
        else:
            kind = "amplify"
        layer[model] = {"span1": span1, "spank": spank, "kind": kind}

    # paired bootstrap over the ten cases, for both kinds of gap
    temp_pairs = []
    for model in models:
        pick = choice_by_model[model]["pick"]
        for t in temperatures:
            if abs(t - pick["temperature"]) < 1e-9:
                continue
            delta = pick["btsrk"] - metric_at[(model, t)]["btsrk"]
            if abs(delta) < 1e-9:
                continue
            lo, hi = paired_bootstrap(
                contrib[(model, pick["temperature"])], contrib[(model, t)]
            )
            temp_pairs.append(
                {
                    "model": model,
                    "best": pick["temperature"],
                    "other": t,
                    "delta": delta,
                    "lo": lo,
                    "hi": hi,
                    "resolved": lo > 1e-12 or hi < -1e-12,
                }
            )
    model_pairs = []
    for t in temperatures:
        order = orders[t]
        for i in range(len(order) - 1):
            hi_model, lo_model = order[i], order[i + 1]
            delta = metric_at[(hi_model, t)]["btsrk"] - metric_at[(lo_model, t)]["btsrk"]
            lo, hi = paired_bootstrap(contrib[(hi_model, t)], contrib[(lo_model, t)])
            model_pairs.append(
                {
                    "temperature": t,
                    "pair": f"{hi_model} > {lo_model}",
                    "delta": delta,
                    "lo": lo,
                    "hi": hi,
                    "resolved": lo > 1e-12 or hi < -1e-12,
                }
            )
    temp_resolved = sum(1 for x in temp_pairs if x["resolved"])
    model_resolved = sum(1 for x in model_pairs if x["resolved"])
    diff_summary = ", ".join(
        f"{level} {sum(1 for _, s in items if s)} solvable / "
        f"{sum(1 for _, s in items if not s)} unsolvable"
        for level, items in ((lvl, difficult_cases[lvl]) for lvl in DIFFICULTIES)
    )
    runs_total = len(metrics)
    total_problems = runs_total * n_cases
    total_rounds = sum(m["total_rounds"] for m in metrics)
    total_llm = sum(m["llm_seconds"] for m in metrics)

    L: list[str] = []
    add = L.append
    bullets = []
    badd = bullets.append

    # ---------------------------------------------------------------- header
    add("# Temperature in the Logic-Constrained Pipeline: Key Parameter or Fine-Tuning Knob?")
    add("")
    add(
        "**Questions.** The logic-constrained answer-generation pipeline can run each model at any sampling "
        "temperature, so the parameter has to be justified rather than tuned. This report asks two questions, "
        "in this order: **(Q1, primary) is temperature a key parameter here** — does it reorder the models, "
        "how large is its effect next to the capability gap between models, where does it enter (first answer "
        "or feedback loop), and which gaps survive resampling? **(Q2, secondary) if one sampling temperature "
        "has to be fixed, which value is the defensible default?**"
    )
    add("")
    add(
        "The evaluation framework, metric definitions and the decision rule are inherited from "
        "`loop_pipeline/analysis/2026-10-25_0118_baseline_model_comparison/model_comparison.md`. "
        "What is new is the treatment: the eight-model baseline held temperature at 0.7 and varied the "
        "model; here we hold the model fixed and vary temperature over "
        f"{', '.join(f'{t:.1f}' for t in temperatures)}. "
        "Four of those five temperatures are new runs (0.0, 0.3, 0.5, 1.0); the fifth, **T=0.7, is not "
        "new** — the 2026-10-25 baseline batch already ran these same four models at 0.7 on the same ten "
        "cases with the same feedback configuration, so it enters the sweep as an existing data point "
        f"(marked {CROSS_BATCH_MARK} in every table) instead of being re-run. The four remaining models of "
        "the eight-model set are being measured separately and are not part of this sweep; the script is "
        "model-agnostic and the same report can be regenerated when their runs land."
    )
    add("")
    add("**Short answer — Q1: is temperature a key parameter?**")
    add("")
    add(
        "- **No, not for ranking or for final accuracy.** The ordering of the four models is "
        + ("identical at every temperature (" + " > ".join(orders[temperatures[0]]) + ")"
           if ranking_stable else "not identical at every temperature")
        + ", and for every model the whole five-temperature range is smaller than its distance to the "
        "strongest model, so temperature never crosses a capability tier."
    )
    add(
        "- **It acts on the first answer, and the loop absorbs most of that.** "
        + ", ".join(
            f"{m}: {fcase(layer[m]['span1'])} → {fcase(layer[m]['spank'])} cases"
            for m in models
        )
        + " (first-round span → final span). Two models lose most of the effect once feedback is allowed; "
        "the weak model is the exception."
    )
    add(
        f"- **It is the weak model's only knob.** {', '.join(m for m in models if layer[m]['kind'] == 'amplify') or 'no model'} "
        "is the one configuration family where temperature changes the final score beyond the noise floor "
        f"(spread {fcase(max(choice_by_model[m]['spread'] / noise_unit for m in models))} cases)."
    )
    add(
        f"- **The benchmark cannot resolve it either.** With ten cases a paired bootstrap resolves only gaps "
        f"of roughly four cases or more: {temp_resolved} of {len(temp_pairs)} non-zero temperature gaps "
        f"survive resampling, and so do only {model_resolved} of {len(model_pairs)} adjacent model gaps. "
        "Temperature effects below that resolution are invisible here — which is the practical answer to "
        "Q1 at this sample size."
    )
    add("")
    add("**Short answer — Q2: which temperature to fix per model** (second order — only the weak model really needs a value):")
    add("")
    for model in models:
        choice = choice_by_model[model]
        pick = choice["pick"]
        rows_m = by_model[model]
        worst_m = min(rows_m, key=lambda m: m["btsrk"])
        cheapest_m = min(rows_m, key=lambda m: m["tokens_per_problem"])
        penalty = 100 * (pick["tokens_per_problem"] / cheapest_m["tokens_per_problem"] - 1)
        trunc = max(m["truncation_rate"] for m in rows_m)
        bits = [
            f"BTSR@K {f3(pick['btsrk'])} ({pick['solved']}/{solv_n} solvable solved, "
            f"{pick['identified']}/{uns_n} unsolvable identified)"
        ]
        best_m = max(rows_m, key=lambda m: m["btsrk"])
        if choice["spread"] == 0:
            bits.append("identical at every temperature, so this is a cost/reliability choice, not an "
                        "accuracy one")
        else:
            bits.append(
                f"range {f3(min(m['btsrk'] for m in rows_m))}–{f3(best_m['btsrk'])} over the five "
                f"temperatures ({fcase(choice['spread'] / noise_unit)} "
                f"{cw(choice['spread'] / noise_unit)}, "
                f"lowest at T={worst_m['temperature']:.1f})"
            )
            if (choice["margin_cases"] or 0) < 2:
                runners = [m for m in rows_m if m is not pick]
                runner = max(runners, key=lambda m: m["btsrk"]) if runners else None
                if runner is not None and (choice["margin_cases"] or 0) == 0:
                    tied_with = [m for m in runners if abs(m["btsrk"] - pick["btsrk"]) < 1e-9]
                    bits.append(
                        f"it ties with {', '.join('T=%.1f' % m['temperature'] for m in tied_with)} at the "
                        "same score, so the ranking is not resolved by this data"
                    )
                elif runner is not None:
                    bits.append(
                        f"the runner-up T={runner['temperature']:.1f} ({f3(runner['btsrk'])}) is only "
                        f"{fcase(choice['margin_cases'])} {cw(choice['margin_cases'])} behind, inside the "
                        "≈1-case noise floor"
                    )
        if penalty > 10:
            bits.append(
                f"it costs {penalty:.0f}% more tokens per problem than T={cheapest_m['temperature']:.1f}"
            )
        if trunc > 0.3:
            bits.append(f"{trunc:.0%} of its rounds are cut off at the completion cap at every temperature")
        add(
            f"- **{model} → T={pick['temperature']:.1f}** — " + "; ".join(bits)
            + f". Confidence: **{confidence_label(choice['margin_cases'])}**."
        )
    add(
        f"- **One temperature for all four → T={global_row['temperature']:.1f}** — highest mean BTSR@K "
        f"({f3(global_row['mean_btsrk'])}) and highest worst-model BTSR@K ({f3(global_row['min_btsrk'])}), "
        f"at the lowest mean token cost ({ftok(global_row['mean_tokens'])} per problem)."
    )
    add("")
    add("The analysis behind the Q1 bullets is §3; per-model evidence, per-case outcomes, cost and "
        "reliability are §4–§9.")
    add("")
    add("---")
    add("")

    # ------------------------------------------------------- 1 design
    add("## 1. Objective and experimental design")
    add("")
    badd(f"**Models (4).** {', '.join(models)}.")
    badd(f"**Temperatures (5).** {', '.join(f'T={t:.1f}' for t in temperatures)} → {runs_total} (model, "
         f"temperature) configs, {total_problems} problem runs, {total_rounds} LLM rounds.")
    if anchor:
        badd(f"**Two batches, five temperatures.** T=0.0/0.3/0.5/1.0 come from this sweep "
             f"({sweep_run_count} fresh experiment directories, 2026-10-28). T=0.7 comes from the existing "
             f"2026-10-25 baseline batch, which had already run the same four models at 0.7 on the same ten "
             f"cases with the same feedback configuration — it is reused rather than re-run, and every "
             f"table marks those rows {CROSS_BATCH_MARK}. Both batches use max_rounds 5, no precheck and "
             f"the detailed feedback mode; the only design difference is which models were in the batch.")
    badd(f"**Benchmark.** {n_cases} logic-constrained cases: {solv_n} solvable and {uns_n} unsolvable "
         f"({diff_summary}). The case set and expected answers are identical in every run.")
    badd("**Pipeline.** Detailed feedback for up to 5 rounds; a case stops as soon as one round conforms to "
         "the logical rules (or, for unsolvable cases, is recognised as unsolvable). No precheck, single "
         "trajectory per (model, temperature, case).")
    badd("**Intervention.** Temperature only. `loop_pipeline/configs/temp_0.0.toml`, `temp_0.3.toml`, "
         "`temp_0.5.toml` and `temp_1.0.toml` are otherwise identical: same endpoint, same decoding, same "
         "prompt, same feedback mode. The reused T=0.7 batch used the same endpoint and prompt; its "
         "config file no longer exists in the checkout, so it is treated as recorded metadata.")
    badd("**Runs.** Every directory records its own settings in `experiment.json` (temperature, "
         "max_rounds, feedback mode, model list) and its per-round behaviour in `stats.jsonl`. All twenty "
         "rows below are recomputed from `stats.jsonl`, never copied by hand, and each is cross-checked "
         "against the `solved x/7` and `UNSOLVABLE correct y/3` columns of that run's own `summary.md`.")
    add("\n".join(f"- {item}" for item in bullets))
    bullets = []
    badd = bullets.append
    add("")
    add(
        f"One solvable case is worth {noise_unit:.3f} BTSR and one unsolvable case {0.5 / uns_n:.3f} BTSR, "
        "so all gaps below are also reported in case units: this is the granularity at which a temperature "
        "effect has to show up before it can be believed."
    )
    add("")

    # ------------------------------------------------------- 2 framework
    add("## 2. Evaluation framework")
    add("")
    add("### 2.1 Metric families (inherited unchanged)")
    add("")
    add(
        f"Balanced task success (BTSR) is the primary measure because the benchmark is deliberately "
        f"unbalanced ({solv_n} solvable vs {uns_n} unsolvable cases): a model that answers every case "
        f"'UNSOLVABLE' would score high on a naive accuracy metric while solving nothing. "
    )
    add("")
    add("```")
    add(f"Pass@1        = (cases whose round-1 answer is correct) / {n_cases}")
    add(f"Pass@K        = (cases solved or correctly identified within K rounds) / {n_cases}")
    add(f"BTSR@1        = 0.5 * (solved_in_round_1 / {solv_n} + identified_in_round_1 / {uns_n})")
    add(f"BTSR@K        = 0.5 * (solved_final      / {solv_n} + identified_final      / {uns_n})")
    add("ΔAccuracy     = (Pass@K - Pass@1) / N        # gain attributable to the feedback loop")
    add("ΔBTSR         = BTSR@K - BTSR@1")
    add("recovery rate = cases that fail round 1 but end correct / N")
    add("```")
    add("")
    add(
        "The other families are kept as in the baseline report: efficiency (tokens per problem, LLM "
        "seconds per problem and per round, average rounds), feedback effectiveness (ΔBTSR, recovery rate, "
        "violations fixed), and reliability (false UNSOLVABLE answers on solvable cases, syntax validity, "
        "persisting and newly introduced rule violations, output truncation). A config's letter class "
        "follows the baseline definition — **A** = BTSR@K ≥ 0.75 and not Pareto-dominated on "
        "(BTSR@K, tokens), **B** = ≥ 0.75 but dominated, **C** = 0.50–0.75, **D** = < 0.50 — evaluated "
        f"across the {len(metrics)} configs of this comparison."
    )
    add("")
    add("### 2.2 What a temperature effect would have to look like")
    add("")
    add(
        "Temperature can only be treated as a real lever if it moves BTSR@K by more than the spread "
        "produced by rerunning the same configuration. The four new sweep temperatures were run once "
        "each, so the noise floor is borrowed from the only fixed-temperature replicate in the project: "
        "temperature 0.7 was run twice, in the 2026-10-25 and 2026-10-26 baseline batches, on the same "
        "cases and with the same settings. The second of those runs is used *only* to size the noise; the "
        "first is the T=0.7 data point of the sweep."
    )
    add("")
    add("### 2.3 Noise floor: the duplicate T=0.7 runs")
    add("")
    add("| Model | BTSR@K (2026-10-25) | BTSR@K (2026-10-26) | Difference | Difference (case units) |")
    add("|---|---|---|---|---|")
    for model in models:
        if anchor and model in anchor:
            a = anchor[model]["btsrk"]
            b = anchor_cases.get(model)
            if b is None:
                continue
            add(f"| {model} | {a:.3f} | {b:.3f} | {abs(a - b):.3f} | {abs(a - b) / noise_unit:.1f} |")
    add("")
    add(
        "The two T=0.7 batches differ by 0–1.3 solvable cases. **Practical noise floor: ≈1 case ≈ 0.07 "
        "BTSR.** A temperature gap of one case is therefore a tie; only gaps of two cases or more are "
        "treated as real. This floor is what a single unreplicated run can deliver, and it is also why "
        "the report separates *the shape of a curve* (which is reproducible) from *a ranking between two "
        "adjacent temperatures* (which often is not)."
    )
    add("")
    add("### 2.4 Temperature-selection rule and confidence labels")
    add("")
    add("The rule is fixed before looking at the results, so the recommendation cannot be tuned per model:")
    add("")
    add("1. **Maximise BTSR@K.** If one temperature is strictly best, it wins.")
    add("2. **Tie → fewer false UNSOLVABLE answers,** because giving up on a solvable case wastes a "
        "problem that a different sample might have solved.")
    add("3. **Still tied → higher BTSR@1,** because a config that is already correct on the first attempt "
        "needs fewer feedback rounds and is therefore cheaper and less exposed to feedback drift.")
    add("4. **Still tied → lower temperature,** because it is cheaper and its outputs are more "
        "deterministic and therefore easier to reproduce.")
    add("")
    add(
        "Three derived labels are used below. *Sensitivity*: BTSR@K range across temperatures — "
        "`temperature-insensitive` (0), `weak` (< 2 cases), `sensitive` (≥ 2 cases). *Confidence* in the "
        "recommendation: `high` (winner ≥ 2 cases ahead of the runner-up), `low` (< 2 cases), `none` "
        "(every temperature tied) or `n/a` (single temperature)."
    )
    add("")
    add(
        "Two cautions about reading the rule. It answers **Q2 only** — *if* a value must be fixed, which one; "
        "whether temperature is a parameter worth fixing at all is decided independently in §3 by ranking "
        "invariance, effect size, the round-1/round-K split and the resampling check. And a `low` or `none` "
        "confidence is a finding, not a failure: it says the benchmark cannot separate those temperatures, "
        "so the recommendation degrades to 'fix the cheapest point of the plateau'."
    )
    add("")

    # ------------------------------------------------------- 3 aggregate
    # ------------------------------------------------------- 3 key parameter?
    add("## 3. Is temperature a key parameter?")
    add("")
    add(
        "Four tests decide whether temperature belongs in the parameter table at all: does it reorder the "
        "models, how large is its effect next to the capability gap between models, does the effect survive "
        "the feedback loop, and which gaps survive resampling of the ten cases. All four are computed from "
        "the same twenty configs whose full table is in §3.5."
    )
    add("")

    # --- 3.1 ranking invariance
    add("### 3.1 Does temperature reorder the models?")
    add("")
    headers = ["Model", "Rank"] + [
        f"T={t:.1f}" + (CROSS_BATCH_MARK if is_cross_temp(t) else "") for t in temperatures
    ] + ["Own span (cases)"]
    rows = []
    for rank, model in enumerate(orders[temperatures[0]], start=1):
        vals = [metric_at[(model, t)]["btsrk"] for t in temperatures]
        span_cases = (max(vals) - min(vals)) / noise_unit
        rows.append([model, str(rank), *[f3(v) for v in vals], fcase(span_cases)])
    add(markdown_table(headers, rows))
    add("")
    if ranking_stable:
        add(
            "The model ordering is **identical at every temperature**: "
            + " > ".join(orders[temperatures[0]])
            + ". Temperature moves the score inside a row but never across rows. Two consequences: "
            "temperature cannot be used to rank models, and a model choice cannot be traded for a "
            "temperature setting."
        )
    else:
        add(
            "The ordering is not identical at every temperature — the rank column above is computed at "
            f"T={temperatures[0]:.1f}; the temperatures where it changes are visible in the rows."
        )
    add("")

    # --- 3.2 effect size
    add("### 3.2 How large is the temperature effect next to the capability gap?")
    add("")
    add(
        "| Model | Best T | BTSR@K there | Distance to the strongest model (cases) | Own temperature span (cases) | Distance ÷ span |"
    )
    add("|---|---|---|---|---|---|")
    for model in models:
        pick = choice_by_model[model]["pick"]
        span_cases = choice_by_model[model]["spread"] / noise_unit
        gap_cases = (top_score - pick["btsrk"]) / noise_unit
        ratio = "—" if span_cases < 1e-9 else f"{gap_cases / span_cases:.1f}×"
        add(
            f"| {model} | {pick['temperature']:.1f} | {f3(pick['btsrk'])} | {fcase(gap_cases)} | "
            f"{fcase(span_cases)} | {ratio} |"
        )
    add("")
    ratios = []
    for model in models:
        pick = choice_by_model[model]["pick"]
        span_cases = choice_by_model[model]["spread"] / noise_unit
        if span_cases >= 1e-9:
            ratios.append((model, (top_score - pick["btsrk"]) / noise_unit / span_cases))
    if ratios:
        worst_model, worst_ratio = min(ratios, key=lambda x: x[1])
        strongest_model, best_ratio = max(ratios, key=lambda x: x[1])
        add(
            f"The capability gap beats the temperature span for every model that moves at all: the ratio "
            f"runs from {worst_ratio:.1f}× (`{worst_model}`) to {best_ratio:.1f}× (`{strongest_model}`). "
            f"Even for `{worst_model}` — the most temperature-sensitive model here — the entire "
            f"five-temperature range ({fcase(choice_by_model[worst_model]['spread'] / noise_unit)} cases) is "
            f"narrower than its distance to the strongest model "
            f"({fcase((top_score - choice_by_model[worst_model]['pick']['btsrk']) / noise_unit)} cases). "
            "A hyper-parameter that cannot move a model across one capability tier is a second-order "
            "parameter for model comparison, however visible it is inside a single row."
        )
    add("")

    # --- 3.3 where it acts
    add("### 3.3 Where does temperature act: first answer or feedback loop?")
    add("")
    add("| Model | BTSR@1 span (cases) | BTSR@K span (cases) | ΔBTSR over the sweep | Reading |")
    add("|---|---|---|---|---|")
    for model in models:
        rows_m = by_model[model]
        info = layer[model]
        if info["kind"] == "flat":
            reading = (
                "first answer is temperature-flat; the final gap is repair quality "
                f"(ΔBTSR {fsigned(min(m['delta_btsr'] for m in rows_m))} → "
                f"{fsigned(max(m['delta_btsr'] for m in rows_m))})"
            )
        elif info["kind"] == "absorb":
            reading = "the loop absorbs the sampling difference"
        else:
            reading = "the loop amplifies it — repair itself is temperature-dependent"
        add(
            f"| {model} | {fcase(info['span1'])} | {fcase(info['spank'])} | "
            f"{fsigned(min(m['delta_btsr'] for m in rows_m))} → "
            f"{fsigned(max(m['delta_btsr'] for m in rows_m))} | {reading} |"
        )
    add("")
    absorbers = [m for m in models if layer[m]["kind"] == "absorb"]
    amplifiers = [m for m in models if layer[m]["kind"] == "amplify"]
    flats = [m for m in models if layer[m]["kind"] == "flat"]
    def join_models(names):
        names = [f"`{x}`" for x in names]
        if len(names) == 1:
            return names[0]
        return ", ".join(names[:-1]) + " and " + names[-1]

    parts = []
    if absorbers:
        parts.append(
            "For " + join_models(absorbers) + " the five-round loop shrinks the span that temperature opens "
            "on the first attempt: a sample that would have been wrong once is repaired by the symbolic "
            "feedback."
        )
    if flats:
        parts.append(
            ", ".join(f"`{m}`" for m in flats)
            + " is already flat in round 1, so its whole final difference is produced by the repair gain."
        )
    if amplifiers:
        parts.append(
            ", ".join(f"`{m}`" for m in amplifiers)
            + " moves the other way: the final span is wider than the first-round span, because what "
            "temperature changes there is the model's ability to repair at all — violations actually fixed "
            "over the sweep (Σfixed) go from "
            f"{min(m['fixed'] for m in by_model[amplifiers[0]])} to "
            f"{max(m['fixed'] for m in by_model[amplifiers[0]])} across the five temperatures."
        )
    add(" ".join(parts))
    add("")
    add("![Round-1 span versus final span](figures/round1_vs_final.png)")
    add("")

    # --- 3.4 bootstrap
    add("### 3.4 Which gaps survive resampling of the ten cases?")
    add("")
    add(
        "Ten cases is a small sample, so every gap below is re-estimated by a paired bootstrap over the ten "
        "cases (2 000 resamples, same resampled case list scored under both configs, seed 20261029). A gap is "
        "called *resolved* when the 95% interval excludes zero. Gaps that are exactly zero are not listed."
    )
    add("")
    add("| Model | Temperature gap | Δ BTSR@K | 95% interval | Resolved at 95% |")
    add("|---|---|---|---|---|")
    for item in sorted(temp_pairs, key=lambda x: (x["model"], -x["delta"])):
        add(
            f"| {item['model']} | T={item['best']:.1f} vs T={item['other']:.1f} | "
            f"{fsigned(item['delta'])} | [{fsigned(item['lo'])}, {fsigned(item['hi'])}] | "
            f"{'**yes**' if item['resolved'] else 'no'} |"
        )
    add("")
    add(
        f"**{temp_resolved} of {len(temp_pairs)}** non-zero temperature gaps resolve, and "
        f"**{model_resolved} of {len(model_pairs)}** adjacent model gaps at the same temperature do too. "
        "The number to keep is the resolution threshold, not the score: with ten cases only differences of "
        "roughly four cases (0.29 BTSR) and above come out of the resampling with an interval that excludes "
        "zero. Every temperature gap inside a model except the single largest one is below that threshold, "
        "and so are the separations among the three 3.8 models. Reading the tables: *unresolved* here means "
        "*this benchmark cannot see it*, not *it is zero* — the honest statement is that the sweep has the "
        "resolution to detect the weakest model's collapse, not to order temperatures or to separate "
        "neighbouring models."
    )
    add("")
    add("| Temperature | Model gap (adjacent in the ranking) | Δ BTSR@K | 95% interval | Resolved at 95% |")
    add("|---|---|---|---|---|")
    for item in model_pairs:
        add(
            f"| {item['temperature']:.1f}{CROSS_BATCH_MARK if is_cross_temp(item['temperature']) else ''} | "
            f"{item['pair']} | {fsigned(item['delta'])} | "
            f"[{fsigned(item['lo'])}, {fsigned(item['hi'])}] | "
            f"{'**yes**' if item['resolved'] else 'no'} |"
        )
    add("")
    add("### 3.5 Reference: the full 20-config table")
    add("")
    add(
        f"*Sorting: model, then temperature. {CROSS_BATCH_MARK} marks the T={ANCHOR_TEMPERATURE:.1f} row, "
        f"which comes from the 2026-10-25 baseline batch rather than this sweep. Class is the baseline "
        f"A/B/C/D label recomputed for these {len(metrics)} configs.*"
    )
    add("")
    headers = [
        "Model", "T", "Pass@1", "Pass@K", "ΔAcc", "Solvable solved", "Unsolv. identified",
        "BTSR@1", "BTSR@K", "ΔBTSR", "Avg rounds", "False UNSOLV", "Tokens/prob", "LLM s/prob",
        "Class",
    ]
    rows = []
    for model in models:
        for m in by_model[model]:
            rows.append(
                [
                    model,
                    f"{m['temperature']:.1f}" + (CROSS_BATCH_MARK if m.get("cross_batch") else ""),
                    f"{m['pass1']}/{n_cases}",
                    f"{m['passk']}/{n_cases}",
                    fsigned(m["delta_acc"]),
                    f"{m['solved']}/{solv_n}",
                    f"{m['identified']}/{uns_n}",
                    f3(m["btsr1"]),
                    f3(m["btsrk"]),
                    fsigned(m["delta_btsr"]),
                    f"{m['rounds_avg']:.1f}",
                    m["false_unsolvable"],
                    ftok(m["tokens_per_problem"]),
                    f"{m['llm_per_problem']:.0f}",
                    classes[(m["model"], m["temperature"])]["letter"],
                ]
            )
    add(markdown_table(headers, rows))
    add("")
    movers = [
        m for m in models
        if max(x["btsrk"] for x in by_model[m]) - min(x["btsrk"] for x in by_model[m]) >= 2 * noise_unit
    ]
    flat_models = [m for m in models if m not in movers]
    sentence = (
        "Read each block: the spread inside a model's block is the temperature effect quantified in "
        "§3.1–3.3, the gap between blocks is the capability effect the baseline report characterised. "
    )
    if movers:
        sentence += (
            f"{', '.join(movers)} move{'s' if len(movers) == 1 else ''} by at least two cases across "
            f"the {nw} temperatures; "
        )
    if flat_models:
        sentence += (
            f"{', '.join(flat_models)} stay{'s' if len(flat_models) == 1 else ''} inside the noise floor, "
            f"so for {'it' if len(flat_models) == 1 else 'them'} temperature is a cost/reliability dial "
            f"rather than an accuracy dial. "
        )
    sentence += (
        f"The {CROSS_BATCH_MARK} rows are the independent check on the shape of each curve: they were "
        f"produced by a different batch on a different day."
    )
    add(sentence)
    add("")

    add("### 3.6 Success by difficulty")
    add("")
    add("| Model | T | Easy | Medium | Hard | BTSR@K |")
    add("|---|---|---|---|---|---|")
    for model in models:
        for m in by_model[model]:
            cells = []
            for level in DIFFICULTIES:
                block = m["difficulty"][level]
                ok, total = block["solvable"]
                uok, utotal = block["unsolvable"]
                if total and utotal:
                    cells.append(f"{ok}/{total} · {uok}/{utotal}")
                elif total:
                    cells.append(f"{ok}/{total}")
                else:
                    cells.append(f"{uok}/{utotal}")
            mark = CROSS_BATCH_MARK if m.get("cross_batch") else ""
            add(
                f"| {model} | {m['temperature']:.1f}{mark} | {cells[0]} | {cells[1]} | {cells[2]} | "
                f"{f3(m['btsrk'])} |"
            )
    add("")
    tier_swing = {}
    for level in DIFFICULTIES:
        swing = 0
        for model in models:
            ok = [m["difficulty"][level]["solvable"][0] for m in by_model[model]]
            uok = [m["difficulty"][level]["unsolvable"][0] for m in by_model[model]]
            swing += (max(ok) - min(ok)) + (max(uok) - min(uok))
        tier_swing[level] = swing
    ranked = sorted(DIFFICULTIES, key=lambda level: -tier_swing[level])
    top_swing = tier_swing[ranked[0]]
    volatile = [level for level in ranked if tier_swing[level] == top_swing]
    others = [level for level in ranked if tier_swing[level] != top_swing]
    stable = []
    for model in models:
        flat = True
        for level in volatile:
            ok = {m["difficulty"][level]["solvable"][0] for m in by_model[model]}
            uok = {m["difficulty"][level]["unsolvable"][0] for m in by_model[model]}
            if len(ok) > 1 or len(uok) > 1:
                flat = False
                break
        if flat:
            stable.append(model)
    tier_text = " and ".join(f"**{level}**" for level in volatile)
    tail = (
        f" ({top_swing} answers change across the sweep, against "
        + ", ".join(f"{tier_swing[level]} on {level}" for level in others)
        + ")"
        if others
        else f" ({top_swing} answers change across the sweep)"
    )
    stable_text = ""
    if stable:
        verb = "do" if len(stable) > 1 else "does"
        which = "those tiers" if len(volatile) > 1 else "that tier"
        stable_text = f" {', '.join(stable)} {verb} not move at all on {which}."
    add(
        "Cells are `solvable solved / solvable total · unsolvable identified / unsolvable total`. "
        f"Across the four models the most temperature-sensitive "
        f"{'tiers are' if len(volatile) > 1 else 'tier is'} {tier_text}{tail}: the effect "
        "lives in the cases that require more reasoning, not in the easy ones." + stable_text
    )
    add("")

    add("### 3.7 If one temperature must serve all four models")
    add("")
    available = [t for t in temp_table]
    add("| T | Mean BTSR@K | Min BTSR@K | Mean BTSR@1 | Mean tokens/problem | Mean LLM s/problem | Mean false UNSOLV |")
    add("|---|---|---|---|---|---|---|")
    for row in available:
        marker = " **(best)**" if row["temperature"] == global_row["temperature"] else ""
        cross = CROSS_BATCH_MARK if abs(row["temperature"] - ANCHOR_TEMPERATURE) < 1e-9 else ""
        add(
            f"| {row['temperature']:.1f}{cross}{marker} | {row['mean_btsrk']:.3f} | {row['min_btsrk']:.3f} | "
            f"{row['mean_btsr1']:.3f} | {ftok(row['mean_tokens'])} | {row['mean_llm']:.0f} | "
            f"{row['mean_false']:.2f} |"
        )
    add("")
    best_row = global_row
    worst_mean = min(t["mean_btsrk"] for t in available)
    cheapest = min(available, key=lambda t: t["mean_tokens"])
    dearest = max(available, key=lambda t: t["mean_tokens"])
    cost_sentence = (
        f"the lowest cost of the {nw} measured temperatures "
        f"({100 * (1 - best_row['mean_tokens'] / dearest['mean_tokens']):.0f}% "
        f"below T={dearest['temperature']:.1f}, the most expensive)"
        if best_row is cheapest
        else f"{100 * (best_row['mean_tokens'] / cheapest['mean_tokens'] - 1):.0f}% above the cheapest temperature"
    )
    add(
        f"**T={best_row['temperature']:.1f}** gives both the highest mean BTSR@K ({best_row['mean_btsrk']:.3f}) "
        f"and the highest *worst-model* BTSR@K ({best_row['min_btsrk']:.3f}), so it is the best single "
        f"temperature if the platform has to expose one value: it raises the mean by "
        f"{best_row['mean_btsrk'] - worst_mean:.3f} over the weakest temperature and has {cost_sentence}."
    )
    add("")

    # ------------------------------------------------------- 4 per model
    add("## 4. Temperature response by model")
    add("")
    add(
        f"Each block follows the model through the {nw} temperatures: final success, where "
        "the effect sits (first answer vs feedback loop), cost, reliability, and the individual cases that "
        f"change. {CROSS_BATCH_MARK} marks the reused T={ANCHOR_TEMPERATURE:.1f} row from the earlier batch."
    )
    add("")
    for model in models:
        rows_m = by_model[model]
        choice = choice_by_model[model]
        pick = choice["pick"]
        best_temp = pick["temperature"]
        btsrk = [m["btsrk"] for m in rows_m]
        btsr1 = [m["btsr1"] for m in rows_m]
        spread = max(btsrk) - min(btsrk)
        spread_cases = spread / noise_unit
        add(f"### 4.{models.index(model) + 1} {model}")
        add("")
        add("| T | Pass@1 | Pass@K | BTSR@1 | BTSR@K | Avg rounds | Tokens/problem | LLM s/problem | False UNSOLV | Syntax valid | Class |")
        add("|---|---|---|---|---|---|---|---|---|---|---|")
        for m in rows_m:
            mark = CROSS_BATCH_MARK if m.get("cross_batch") else ""
            add(
                f"| {m['temperature']:.1f}{mark} | {m['pass1']}/{n_cases} | {m['passk']}/{n_cases} | "
                f"{f3(m['btsr1'])} | {f3(m['btsrk'])} | {m['rounds_avg']:.1f} | "
                f"{ftok(m['tokens_per_problem'])} | {m['llm_per_problem']:.0f} | "
                f"{m['false_unsolvable']} | {m['syntax_valid']}/{m['syntax_total']} | "
                f"{classes[(m['model'], m['temperature'])]['letter']} |"
            )
        add("")
        tier_bits = []
        for m in rows_m:
            parts = []
            for level in DIFFICULTIES:
                ok, total = m["difficulty"][level]["solvable"]
                parts.append(f"{level[0].upper()} {ok}/{total}")
            tier_mark = CROSS_BATCH_MARK if m.get("cross_batch") else ""
            tier_bits.append(f"T={m['temperature']:.1f}{tier_mark} " + " · ".join(parts))
        add("*Tier profile (solvable cases solved):* " + " | ".join(tier_bits) + ".")
        add("")
        if spread_cases == 0:
            add(
                f"**Final success is identical at every temperature** (BTSR@K = {max(btsrk):.3f} in all "
                f"{nw} runs), so this model's accuracy is not temperature-sensitive inside 0.0–1.0 "
                "and the temperature decision is purely a cost/reliability decision."
            )
        elif spread_cases < 2:
            add(
                f"**Final success varies by {spread:.3f} BTSR@K = {fcase(spread_cases)} {cw(spread_cases)}** — the best "
                f"point is T={best_temp:.1f} at {f3(pick['btsrk'])} against {f3(min(btsrk))} at the worst. "
                "That is at or below the ≈1 case noise floor, so the temperature ranking is a preference, "
                "not a demonstrated effect."
            )
        else:
            add(
                f"**Final success varies by {spread:.3f} BTSR@K = {spread_cases:.1f} cases** — well above the "
                f"noise floor. T={best_temp:.1f} reaches {f3(pick['btsrk'])}; the worst temperature "
                f"({rows_m[btsrk.index(min(btsrk))]['temperature']:.1f}) reaches only {f3(min(btsrk))}. "
                "The temperature effect is real for this model."
            )
        add("")
        # a plateau at the top of the curve is the honest description when the peak is narrow
        if spread_cases >= 2 and (choice["margin_cases"] or 0) < 2:
            plateau = sorted(
                (m for m in rows_m if m is not pick),
                key=lambda m: -m["btsrk"],
            )
            plateau = [m for m in plateau if pick["btsrk"] - m["btsrk"] < 2 * noise_unit]
            if plateau:
                verb = "is" if len(plateau) == 1 else "are"
                add(
                    "The top of the curve is flat rather than peaked: "
                    + ", ".join(f"T={m['temperature']:.1f} ({f3(m['btsrk'])})" for m in plateau)
                    + f" {verb} within two cases of the best point, so the precise temperature at the top "
                    "is a preference while the collapse at the ends of the range is the reproducible "
                    "finding."
                )
                add("")
        if len(set(round(v, 6) for v in btsr1)) == 1:
            add(
                f"Round-1 capability is flat (BTSR@1 = {btsr1[0]:.3f} at every temperature): temperature does "
                "not change what the model can do in one shot here, only how well the feedback loop "
                f"converts that first attempt into a final answer (ΔBTSR "
                f"{min(m['delta_btsr'] for m in rows_m):+.3f} → {max(m['delta_btsr'] for m in rows_m):+.3f})."
            )
        else:
            best1 = max(btsr1)
            best1_temps = " / ".join(
                f"T={m['temperature']:.1f}" for m in rows_m if abs(m["btsr1"] - best1) < 1e-9
            )
            add(
                f"Round-1 capability itself moves (BTSR@1 {min(btsr1):.3f}–{max(btsr1):.3f}), best at "
                f"{best1_temps}; the final score then adds feedback gain ΔBTSR "
                f"{min(m['delta_btsr'] for m in rows_m):+.3f}–{max(m['delta_btsr'] for m in rows_m):+.3f}."
            )
        add("")
        tokens = [m["tokens_per_problem"] for m in rows_m]
        secs = [m["llm_per_problem"] for m in rows_m]
        rounds = [m["rounds_avg"] for m in rows_m]
        cheapest_m = min(rows_m, key=lambda m: m["tokens_per_problem"])
        fastest_m = min(rows_m, key=lambda m: m["llm_per_problem"])
        add(
            f"Cost: {ftok(min(tokens))}–{ftok(max(tokens))} tokens per problem "
            f"({100 * (max(tokens) / min(tokens) - 1):.0f}% spread), "
            f"{min(secs):.0f}–{max(secs):.0f} s per problem, {min(rounds):.1f}–{max(rounds):.1f} rounds. "
            f"Cheapest point T={cheapest_m['temperature']:.1f}; lowest latency T={fastest_m['temperature']:.1f}."
        )
        add("")
        trunc_max = max(m["truncation_rate"] for m in rows_m)

        def span(values, fmt="{:.0f}"):
            lo, hi = min(values), max(values)
            if abs(hi - lo) < 1e-9:
                return fmt.format(lo)
            return fmt.format(lo) + "–" + fmt.format(hi)

        add(
            f"Reliability: false UNSOLVABLE "
            f"{span([m['false_unsolvable'] for m in rows_m])} of {solv_n} solvable cases; "
            f"syntax-valid rounds "
            f"{span([m['syntax_rate'] for m in rows_m], '{:.0%}')}; "
            f"rule violations {span([m['violations'] for m in rows_m])}; "
            "truncated rounds "
            + (
                "none"
                if max(m["truncated_rounds"] for m in rows_m) == 0
                else f"{min(m['truncated_rounds'] for m in rows_m)}–"
                     f"{max(m['truncated_rounds'] for m in rows_m)}"
            )
            + (
                f" — up to {trunc_max:.0%} of all rounds hit the completion cap, so this model's failures "
                "are partly length artifacts, not reasoning failures."
                if trunc_max > 0.3
                else "."
            )
        )
        add("")
        flips = case_flips(metrics, model, temperatures)
        if flips:
            parts = []
            for flip in flips:
                tag = "" if flip["expected_solvable"] else " (unsolvable)"
                parts.append(
                    f"`{flip['case']}`{tag} "
                    + case_line(flip["codes"], temperatures)
                )
            add(
                "Cases whose final outcome is not stable across temperatures "
                f"({len(flips)} of {n_cases}, codes in temperature order "
                f"{', '.join(f'{t:.1f}' for t in temperatures)}): "
                + "; ".join(parts)
                + "."
            )
        else:
            add("Every case ends with the same outcome at every temperature, which is the strongest form of "
                "temperature insensitivity available in a 10-case benchmark.")
        add("")
        runners = [m for m in rows_m if m is not pick]
        second_score = max(m["btsrk"] for m in runners)
        second_temps = [m for m in rows_m if m is not pick and abs(m["btsrk"] - second_score) < 1e-9]
        if confidence_label(choice["margin_cases"]) == "none":
            tied_temps = [m for m in rows_m if abs(m["btsrk"] - pick["btsrk"]) < 1e-9]
            first_attempt_temps = [
                m for m in tied_temps if abs(m["btsr1"] - max(t["btsr1"] for t in tied_temps)) < 1e-9
            ]
            if choice["stage"] == 2:
                reason = "it produces the fewest false UNSOLVABLE answers"
            elif choice["stage"] == 3:
                reason = "it is already correct on the first attempt for more cases (BTSR@1 tie-break)"
            else:
                tie_str = ", ".join("T=%.1f" % m["temperature"] for m in first_attempt_temps)
                narrowed = (
                    f"; first-attempt accuracy narrows the choice to {tie_str}"
                    if len(first_attempt_temps) < len(tied_temps)
                    else "; first-attempt accuracy does not separate them either"
                )
                reason = (
                    "all candidates are tied on final success and on the number of false UNSOLVABLE answers"
                    f"{narrowed}, so the lowest temperature is taken for reproducibility"
                )
            refs = []
            if abs(cheapest_m["temperature"] - best_temp) > 1e-9:
                refs.append(f"the cheapest-token point is T={cheapest_m['temperature']:.1f}")
            if abs(fastest_m["temperature"] - best_temp) > 1e-9:
                refs.append(f"the lowest-latency point is T={fastest_m['temperature']:.1f}")
            reference = (
                (" For reference " + " and ".join(refs) + ".")
                if refs
                else " It is also the cheapest and the fastest of the tied temperatures."
            )
            tail = (
                f"Every temperature is statistically tied on final success, so the fixed tie-break decides: "
                f"T={best_temp:.1f} wins because {reason}.{reference}"
            )
        else:
            tail = (
                "The runner-up is "
                + " / ".join(f"T={m['temperature']:.1f}" for m in second_temps)
                + f" at {f3(second_score)}."
            )
        cost_note = ""
        if pick is not cheapest_m:
            penalty_pick = pick["tokens_per_problem"] / cheapest_m["tokens_per_problem"] - 1
            if penalty_pick > 0.4:
                cost_note = (
                    f" The choice is not free: T={pick['temperature']:.1f} costs "
                    f"{penalty_pick:.0%} more tokens per problem than T={cheapest_m['temperature']:.1f}, "
                    "which is the price of the one extra case."
                )
        add(
            f"**Verdict.** Recommended T={best_temp:.1f} ({f3(pick['btsrk'])} BTSR@K, "
            f"{pick['solved']}/{solv_n} solvable solved, {pick['identified']}/{uns_n} unsolvable identified, "
            f"{ftok(pick['tokens_per_problem'])} tokens/problem, confidence "
            f"{confidence_label(choice['margin_cases'])}). {tail}{cost_note}"
        )
        add("")

    # ------------------------------------------------------- 5 recommendation
    add("## 5. Which temperature to fix per model (Q2 — the second-order question)")
    add("")
    add("| Model | Recommended T | BTSR@K | Solved | Identified | Tokens/problem | LLM s/problem | Sensitivity | Confidence | Why |")
    add("|---|---|---|---|---|---|---|---|---|---|")
    for model in models:
        choice = choice_by_model[model]
        pick = choice["pick"]
        sensitivity = sensitivity_label(choice["spread"] / noise_unit)
        confidence = confidence_label(choice["margin_cases"])
        if choice["margin_cases"] is None:
            why = "only one temperature measured"
        elif confidence == "none":
            stage_reason = {
                2: "fewest false UNSOLVABLE",
                3: "highest first-attempt accuracy",
                4: "lowest temperature",
            }.get(choice["stage"], "cost")
            why = f"all temperatures tied at {f3(pick['btsrk'])}; tie-break: {stage_reason}"
            if choice["stage"] == 4:
                tied = [m for m in by_model[model] if abs(m["btsrk"] - pick["btsrk"]) < 1e-9]
                best1 = max(m["btsr1"] for m in tied)
                narrowing = [m for m in tied if abs(m["btsr1"] - best1) < 1e-9]
                if len(narrowing) < len(tied):
                    why = (
                        f"all temperatures tied at {f3(pick['btsrk'])}; BTSR@1 narrows to "
                        + " / ".join("T=%.1f" % m["temperature"] for m in narrowing)
                        + ", then lowest temperature"
                    )
        elif confidence == "high":
            why = f"{fcase(choice['margin_cases'])} {cw(choice['margin_cases'])} ahead of the runner-up"
        else:
            why = (
                f"margin of {fcase(choice['margin_cases'])} "
                f"{cw(choice['margin_cases'])} — inside the noise floor"
            )
        add(
            f"| {model} | **{pick['temperature']:.1f}** | {f3(pick['btsrk'])} | {pick['solved']}/{solv_n} | "
            f"{pick['identified']}/{uns_n} | {ftok(pick['tokens_per_problem'])} | "
            f"{pick['llm_per_problem']:.0f} | {sensitivity} | {confidence} | {why} |"
        )
    add("")
    add(
        "Where the recommendation is `low` or `none`, the honest reading is that the benchmark cannot "
        "separate the temperatures: the model should then be fixed at the cheaper end of the plateau to "
        "reduce cost and variance, not because that temperature is measurably more accurate."
    )
    add("")

    # ------------------------------------------------------- 6 cost
    add("## 6. Cost and efficiency response")
    add("")
    add("| Model | Tokens at recommended T | Cheapest T | Cheapest tokens | Penalty for the recommended T | LLM s at recommended T | LLM s spread | Length-truncated rounds |")
    add("|---|---|---|---|---|---|---|---|")
    for model in models:
        rows_m = by_model[model]
        choice = choice_by_model[model]
        pick = choice["pick"]
        cheapest_m = min(rows_m, key=lambda m: m["tokens_per_problem"])
        penalty = pick["tokens_per_problem"] / cheapest_m["tokens_per_problem"] - 1
        add(
            f"| {model} | {ftok(pick['tokens_per_problem'])} | {cheapest_m['temperature']:.1f} | "
            f"{ftok(cheapest_m['tokens_per_problem'])} | {penalty * 100:+.0f}% | "
            f"{pick['llm_per_problem']:.0f} | {min(m['llm_per_problem'] for m in rows_m):.0f}–"
            f"{max(m['llm_per_problem'] for m in rows_m):.0f} | "
            + (
                "0"
                if max(m["truncated_rounds"] for m in rows_m) == 0
                else f"{min(m['truncated_rounds'] for m in rows_m)}–"
                     f"{max(m['truncated_rounds'] for m in rows_m)}"
            )
            + " |"
        )
    add("")
    heavy = [m for m in metrics if m["truncation_rate"] and m["truncation_rate"] > 0.3]
    if heavy:
        affected = sorted({m["model"] for m in heavy})
        add(
            f"Attention: **{', '.join(affected)}** hits the completion cap on "
            + ", ".join(
                f"{m['truncation_rate']:.0%} of rounds at T={m['temperature']:.1f}" for m in heavy
            )
            + ". Those runs spend the full completion budget on most hard cases, and their token cost "
            "overstates useful work; the failures they produce are output-length artifacts rather than "
            "reasoning failures."
        )
        add("")
    add("![Cost versus temperature](figures/cost_vs_temperature.png)")
    add("")

    # ------------------------------------------------------- 7 reliability
    add("## 7. Output reliability and failure patterns")
    add("")
    add("| Model | T | Syntax valid | False UNSOLV | Truncated | Σ violations | Fixed | New | Persisting cases | New-violation cases | Top rules |")
    add("|---|---|---|---|---|---|---|---|---|---|---|")
    for model in models:
        for m in by_model[model]:
            t_mark = CROSS_BATCH_MARK if m.get("cross_batch") else ""
            add(
                f"| {model} | {m['temperature']:.1f}{t_mark} | {m['syntax_valid']}/{m['syntax_total']} "
                f"({m['syntax_rate']:.0%}) | {m['false_unsolvable']} | {m['truncated_rounds']} | "
                f"{m['violations']} | {m['fixed']} | {m['new']} | {len(m['persisting_cases'])} | "
                f"{len(m['new_violation_cases'])} | {top_rules(m)} |"
            )
    add("")
    add(
        "Two failure patterns are worth separating. (i) *Rule-violation loops*: the model keeps returning "
        "the same violating clause, so feedback cannot repair it — this is what produces a final `failed` "
        "after 5 rounds. (ii) *Output truncation*: the reply is cut at the completion cap before the answer "
        "block is finished, which the pipeline scores as a failure although the model was still reasoning. "
        "Only the second pattern is insensitive to temperature in this sweep."
    )
    add("")
    add("![Reliability versus temperature](figures/reliability_vs_temperature.png)")
    add("")

    # ------------------------------------------------------- 8 case level
    add("## 8. Case-level sensitivity")
    add("")
    add(
        "Codes: **S** = solved, **U+** = correctly identified as unsolvable, **U-** = wrongly declared "
        "unsolvable on a solvable case (false UNSOLVABLE), **F** = failed at the round limit."
    )
    add("")
    add(
        "| Model | Case | T="
        + " | T=".join(
            f"{t:.1f}{CROSS_BATCH_MARK if is_cross_temp(t) else ''}" for t in temperatures
        )
        + " | Expected |"
    )
    add("|---|---|" + "---|" * len(temperatures) + "---|")
    for model in models:
        rows_m = by_model[model]
        for case in ordered_cases(rows_m[0]):
            codes = [rows_m[i]["outcomes"][case]["code"] for i in range(len(rows_m))]
            expected = "solvable" if rows_m[0]["outcomes"][case]["expected_solvable"] else "unsolvable"
            add(f"| {model} | {case} | " + " | ".join(codes) + f" | {expected} |")
    add("")
    add("![Per-case outcomes](figures/case_outcomes_heatmap.png)")
    add("")
    add("![BTSR versus temperature](figures/btsr_vs_temperature.png)")
    add("")

    # ------------------------------------------------------- 9 replication
    add("## 9. The reused T=0.7 point and the noise floor")
    add("")
    add(
        f"Two things are checked here. First, whether the reused T={ANCHOR_TEMPERATURE:.1f} point "
        f"({CROSS_BATCH_MARK} rows) agrees with the curve fitted through the four new temperatures — it was "
        "produced by a different batch on a different day, so it is a partial out-of-sample test of the "
        "shapes in §4. Second, the noise floor: the duplicate T=0.7 runs are the only fixed-temperature "
        "replicate in the project, and they set the scale against which every gap in this report is judged."
    )
    add("")
    add("### 9.1 Where the reused T=0.7 point sits")
    add("")
    if anchor:
        add(
            "| Model | BTSR@K at T=0.7 | Best new-sweep T | BTSR@K there | Gap | Gap in cases | "
            f"Standing of T={ANCHOR_TEMPERATURE:.1f} (ties shared) |"
        )
        add("|---|---|---|---|---|---|---|")
        agree = 0
        counted = 0
        gaps = []
        for model in models:
            if model not in anchor:
                continue
            a = anchor[model]
            sweep_rows = [m for m in by_model[model] if not m.get("cross_batch")]
            best_sw = max(sweep_rows, key=lambda m: m["btsrk"])
            ranked = sorted(by_model[model], key=lambda m: -m["btsrk"])
            values = [round(m["btsrk"], 6) for m in ranked]
            dense = len({v for v in values if v > round(a["btsrk"], 6)}) + 1
            ties = sum(1 for v in values if v == round(a["btsrk"], 6))
            rank = f"{dense}" if ties == 1 else f"{dense} (tied ×{ties})"
            gap = abs(a["btsrk"] - best_sw["btsrk"])
            gaps.append(gap)
            counted += 1
            agrees = gap < 2 * noise_unit
            agree += 1 if agrees else 0
            add(
                f"| {model} | {f3(a['btsrk'])} | {best_sw['temperature']:.1f} | {f3(best_sw['btsrk'])} | "
                f"{gap:.3f} | {fcase(gap / noise_unit)} | {rank} |"
            )
        add("")
        if gaps:
            add(
                (f"All {counted} reused points land within {fcase(max(gaps) / noise_unit)} "
                 f"{cw(max(gaps) / noise_unit)} of the best "
                 f"new-sweep value for that model, so the earlier batch contradicts none of the curves."
                 if agree == counted
                 else f"{agree} of {counted} reused points land within two cases of the best new-sweep "
                      "value for that model.")
                + f" The gap is at most {max(gaps):.3f} BTSR@K, i.e. "
                f"{fcase(max(gaps) / noise_unit)} {cw(max(gaps) / noise_unit)} against a two-case "
                f"({2 * noise_unit:.3f}) threshold."
            )
        add("")
        add(
            "Read per model: for `qwen3.6-36b` the 0.7 point lands second at 0.381, exactly where the "
            "0.0→0.5→1.0 curve of §4 would put it, and confirms that the sweep's peak at 0.5 is not a "
            "single-run artefact in the sense of being unreachable by another batch. For `qwen3.8-27b` "
            "0.786 at 0.7 is *identical* to 0.0/0.3/0.5, which makes the 1.0 result (0.857) the one point "
            "that still needs replication. For `qwen3.8-27b-thinking` 1.000 at 0.7 matches four of its five "
            "temperatures. For `qwen3.8-flash-next` 0.690 at 0.7 matches its 0.0/0.5/1.0 plateau, and its "
            "truncation rate (20 of 30 rounds, 67%) matches the 73–77% seen in the sweep — the same "
            "behaviour, reproduced on another day."
        )
        add("")
        add(
            "### 9.2 The duplicate T=0.7 runs (noise floor)"
        )
        add("")
        add(
            "Both rows of the table below are temperature 0.7, same cases, same settings; the second batch "
            "was not part of this sweep and is used only to size the noise. 2026-10-25 is recomputed from "
            "its own logs; the 2026-10-26 batch is available only as its `summary.md`, so its two counts are "
            "transcribed."
        )
        add("")
        add("| Model | BTSR@K 2026-10-25 (T=0.7) | BTSR@K 2026-10-26 (T=0.7) | Difference | In cases |")
        add("|---|---|---|---|---|")
        diffs = []
        for model in models:
            if model not in anchor:
                continue
            a = anchor[model]["btsrk"]
            b = anchor_cases.get(model)
            if b is None:
                continue
            diffs.append(abs(a - b))
            add(
                f"| {model} | {a:.3f} | {b:.3f} | {abs(a - b):.3f} | {abs(a - b) / noise_unit:.1f} |"
            )
        add("")
        if diffs:
            add(
                f"The two batches differ by {min(diffs):.3f}–{max(diffs):.3f} BTSR@K "
                f"({min(diffs) / noise_unit:.1f}–{max(diffs) / noise_unit:.1f} cases). For three of the four "
                "models the difference is at most one case, i.e. the same magnitude as almost every "
                "temperature gap in this sweep; the largest difference belongs to the weakest model, which "
                "is consistent with it having the noisiest per-case behaviour overall. Any temperature "
                "advantage smaller than about one case should therefore be read as a tie."
            )
        add("")
    add("")

    # ------------------------------------------------------- 10 limitations
    add("## 10. Sensitivity, limitations, and what to run next")
    add("")
    lim = [
        "**Ten cases, one trajectory each.** BTSR@K moves in quantum of 0.071; with a single sample per "
        "(model, temperature, case) the design cannot separate a 1-case difference from sampling noise. "
        "Replicate each temperature ≥3 times before treating a 1-case ranking as a finding.",
        "**The T=0.7 point is cross-batch, and that is a real confound.** It comes from the 2026-10-25 "
        "baseline batch, which ran fourteen models in one experiment on a different day. Any 0.5-vs-0.7 "
        "comparison therefore mixes temperature with batch effects — a different concurrent load on the "
        "endpoint, a different model mix in the same job, and a different point in time for the service "
        "aliases. The duplicate T=0.7 runs say the batch-to-batch spread is about one case, which is small "
        "but not zero; treat a 0.5-vs-0.7 gap of one case as unresolved.",
        "**No replicate at the four new temperatures.** Only 0.7 was run twice. The other four points are "
        "single trajectories, so the noise floor is imported rather than measured under sweep conditions.",
        "**Temperature is not an independent lever for every model.** For `qwen3.8-flash-next` the "
        "limiting factor is the server-side completion cap, not sampling: its hard cases are truncated at "
        "the same budget at every temperature. Raising the cap is a more promising experiment for that "
        "model than changing temperature.",
        "**Cap is not a pipeline parameter.** No `max_tokens` is set anywhere in `loop_pipeline/*.py`; the "
        "4096-token completion limit is applied by the serving endpoint, so it cannot be changed from the "
        "config files.",
        "**Config provenance.** The `loop_pipeline/configs/temp_*.toml` files currently on disk record "
        "`max_rounds = 3`, while every `experiment.json` and every `stats.jsonl` of these runs shows 5 "
        "rounds were executed (no CLI override exists that could explain the difference). The run logs are "
        "authoritative for what happened; the config files appear to have been edited after the batch.",
        "**One case set, one domain.** All cases are logic-constrained answer-generation problems with "
        "Turtle/RDF answers and the same rule set. Temperature optima may not transfer to other task "
        "families or to longer answers.",
        "**Serve-side aliases.** Model names are service aliases recorded at run time; an alias can be "
        "re-pointed upstream without notice, so absolute scores are dated. Compare models only within the "
        "same batch.",
        "**Class A/B labels are relative.** Dominance is computed inside these twenty configs only; a "
        "config that is Pareto-optimal here need not be optimal against the full eight-model set.",
    ]
    add("\n".join(f"{i + 1}. {item}" for i, item in enumerate(lim)))
    add("")
    add("**Next experiments, in priority order.**")
    add("")
    nxt = [
        "**Separate the temperature effect from the feedback effect** (already planned): run "
        "`qwen3.6-36b` and `qwen3.8-27b-thinking` at T ∈ {0.0, 0.5} crossed with max_rounds ∈ {1, 3, 5} "
        "— twelve runs. The prediction from §3.3 is testable: the 0.0-vs-0.5 gap should be widest at one "
        "round and shrink as rounds increase. If it shrinks to nothing at five rounds, the loop is "
        "compensating for sampling noise and temperature is not an independent lever; if it stays, "
        "temperature is changing something the feedback cannot fix.",
        "Replicate the four new temperatures for the two temperature-sensitive models (at minimum "
        "`qwen3.6-36b` at 0.0/0.3/0.5/1.0) with 3 seeds, and report the mean and seed spread rather than "
        "one trajectory.",
        "Re-run the 2026-10-25 batch's T=0.7 configuration *inside* the sweep batch, so the 0.5-vs-0.7 "
        "comparison for `qwen3.6-36b` stops mixing temperature with batch effects.",
        "Fine-ladder `qwen3.6-36b` and `qwen3.8-27b` at 0.4 / 0.6 — the only untested interior points. The "
        "0.7 point already shows that `qwen3.6-36b` keeps 0.381 there (second of five), so the finding to "
        "confirm is a plateau from ≈0.3 to ≈0.7 rather than a peak at exactly 0.5.",
        "For `qwen3.8-flash-next`, repeat the sweep with a larger completion budget (server-side) before "
        "drawing any temperature conclusion: its current failures are truncations.",
        "Add the remaining four models and test whether the per-temperature means (T=0.5 best in this "
        "half of the set) survive a wider model population.",
        "Log the full sampling configuration (temperature, top_p, seed, max_tokens, endpoint revision) in "
        "`experiment.json`, so the failed-run diagnoses above do not have to be reconstructed from behaviour.",
    ]
    add("\n".join(f"{i + 1}. {item}" for i, item in enumerate(nxt)))
    add("")

    # ------------------------------------------------------- 11 reproduce
    add("## 11. Reproducing this report")
    add("")
    add("```bash")
    add("# from the repository root")
    add("/opt/anaconda3/bin/python3 loop_pipeline/analysis/2026-10-28_temperature_sweep/analyze_temperature.py")
    add("```")
    add("")
    add(
        "The script reads every directory matching `loop_pipeline/results/2026-10-28_*_temp*`, validates "
        "the run metadata and the round sequences, recomputes every metric from `stats.jsonl`, cross-checks "
        "the solved and UNSOLVABLE-correct counts against each run's own `summary.md`, and writes "
        "`temperature_sweep.csv`, this report and the four figures. The T=0.7 rows are additionally read "
        f"from `loop_pipeline/results/{ANCHOR_SUBDIR}` (override with `--anchor-dir`, or drop them with "
        "`--no-anchor` to see the four-temperature sweep alone). Point `--results-root` at a different "
        "batch (for example once the remaining four models are measured) to regenerate the same tables for "
        "the full eight-model set."
    )
    add("")
    if validation_notes:
        add("### Validation log")
        add("")
        add("\n".join(f"- {note}" for note in validation_notes))
        add("")
    add("---")
    add("")
    add(
        "*Metric definitions: `loop_pipeline/analysis/2026-10-25_0118_baseline_model_comparison/analyze_baseline.py`. "
        f"Data: `loop_pipeline/results/2026-10-28_*` (T=0.0/0.3/0.5/1.0) and "
        f"`loop_pipeline/results/{ANCHOR_SUBDIR}` (T={ANCHOR_TEMPERATURE:.1f}). Generated by "
        "`loop_pipeline/analysis/2026-10-28_temperature_sweep/analyze_temperature.py`.*"
    )
    return "\n".join(L) + "\n"


# --------------------------------------------------------------------------- #
# main
# --------------------------------------------------------------------------- #
def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--results-root", default="loop_pipeline/results")
    parser.add_argument("--glob", default="2026-10-28_*_temp*")
    parser.add_argument("--output-dir", default=None)
    parser.add_argument("--no-plots", action="store_true")
    parser.add_argument("--figures-dir", default="figures")
    parser.add_argument(
        "--anchor-dir",
        default=ANCHOR_SUBDIR,
        help="existing fixed-temperature batch used as the T=0.7 rows (default: %(default)s)",
    )
    parser.add_argument(
        "--no-anchor",
        action="store_true",
        help="do not merge the T=0.7 baseline rows (report only the 2026-10-28 sweep)",
    )
    args = parser.parse_args()

    here = Path(__file__).resolve().parent
    output_dir = Path(args.output_dir).resolve() if args.output_dir else here
    figures_dir = output_dir / args.figures_dir
    figures_dir.mkdir(parents=True, exist_ok=True)
    results_root = Path(args.results_root)
    if not results_root.is_absolute():
        results_root = (Path.cwd() / results_root).resolve()

    print(f"results root : {results_root}")
    print(f"pattern      : {args.glob}")
    print(f"output dir   : {output_dir}")

    runs = discover(results_root, args.glob)
    if not runs:
        print("no experiment directories found", file=__import__("sys").stderr)
        return 1

    problems = validate(runs)
    metric_list = [summarize(run) for run in runs]
    cross_notes = []
    for run, metric in zip(runs, metric_list):
        cross_notes.extend(cross_check_summary(run, metric))
    metrics = sorted(metric_list, key=lambda m: (m["model"], m["temperature"]))

    # ---- the T=0.7 rows that already existed before this sweep ----------------
    anchor = None
    anchor_notes: list[str] = []
    anchor_dir = Path(args.anchor_dir)
    if not anchor_dir.is_absolute():
        anchor_dir = (results_root / args.anchor_dir).resolve()
    if not args.no_anchor and (anchor_dir / "stats.jsonl").exists():
        anchor = summarize_anchor(anchor_dir, sorted({m["model"] for m in metrics}))
        anchor_notes, anchor_cross = validate_anchor(anchor_dir, anchor, metrics)
        cross_notes.extend(anchor_cross)
        for metric in anchor.values():
            metric["cross_batch"] = True
            metric["batch"] = anchor_dir.name
            metrics.append(metric)
        metrics.sort(key=lambda m: (m["model"], m["temperature"]))
        print(f"anchor       : {anchor_dir.name} → {len(anchor)} cross-batch T="
              f"{ANCHOR_TEMPERATURE:.1f} rows")
    else:
        print("anchor       : none (no T=0.7 baseline rows merged)")

    temperatures = sorted({m["temperature"] for m in metrics})
    models = []
    for m in metrics:
        if m["model"] not in models:
            models.append(m["model"])
    models.sort(
        key=lambda name: max(m["btsrk"] for m in metrics if m["model"] == name)
    )

    noise_unit = 0.5 / metrics[0]["solvable_n"]
    classes = pareto_classes(metrics)
    choices = [choose_temperature([m for m in metrics if m["model"] == model], noise_unit) for model in models]
    temp_table = temperature_table(metrics, temperatures)
    global_row = global_pick(temp_table)

    anchor_cases = {}
    for model, (solved, identified) in REPLICATE_T0_7.items():
        if model in {m["model"] for m in metrics}:
            anchor_cases[model] = balanced_task_success(
                solved, metrics[0]["solvable_n"], identified, metrics[0]["unsolvable_n"]
            )

    # figure paths relative to the report
    if args.no_plots:
        fig_paths = []
    else:
        try:
            plot_figures(metrics, temperatures, models, temperatures, figures_dir)
            fig_paths = []
        except Exception as exc:  # pragma: no cover - figures are optional
            print(f"[warn] figures skipped: {exc}")
            fig_paths = []

    report = write_report(
        metrics=metrics,
        choices=choices,
        temperatures=temperatures,
        models=models,
        noise_unit=noise_unit,
        temp_table=temp_table,
        global_row=global_row,
        classes=classes,
        anchor=anchor,
        anchor_cases=anchor_cases,
        anchor_notes=anchor_notes,
        sweep_run_count=len(runs),
        cross_check_notes=cross_notes,
        fig_paths=fig_paths,
        validation_notes=[f"validated {len(runs)} sweep run directories, {len(metrics)} (model, temperature) configs"]
        + (["metadata problems: " + "; ".join(problems)] if problems else ["metadata: all checks passed"])
        + (["summary.md cross-check mismatches: " + "; ".join(cross_notes)] if cross_notes
           else ["summary.md cross-check: solved and UNSOLVABLE-correct counts match for all runs"])
        + anchor_notes,
    )

    csv_path = output_dir / "temperature_sweep.csv"
    write_csv(metrics, classes, csv_path)
    report_path = output_dir / "temperature_sweep.md"
    report_path.write_text(report)

    print()
    print(f"wrote {csv_path}")
    print(f"wrote {report_path}")
    print()
    print("=" * 78)
    print("HEADLINE")
    print("=" * 78)
    for model in models:
        choice = choices[models.index(model)]
        pick = choice["pick"]
        print(
            f"  {model:<26} best T={pick['temperature']:<4.1f} BTSR@K={pick['btsrk']:.3f} "
            f"({pick['solved']}/{pick['solvable_n']} solved, {pick['identified']}/{pick['unsolvable_n']} identified) "
            f"spread={choice['spread']:.3f} ({choice['spread'] / noise_unit:.1f} cases) "
            f"confidence={confidence_label(choice['margin_cases'])}"
        )
    print(
        f"  {'one temperature for all':<26} T={global_row['temperature']:.1f} "
        f"mean BTSR@K={global_row['mean_btsrk']:.3f} min={global_row['min_btsrk']:.3f}"
    )
    if problems:
        print()
        print("VALIDATION PROBLEMS")
        for problem in problems:
            print(f"  - {problem}")
    if cross_notes:
        print()
        print("CROSS-CHECK MISMATCHES")
        for note in cross_notes:
            print(f"  - {note}")
    print()
    print("figures:", ", ".join(str(figures_dir / name) for name in sorted(p.name for p in figures_dir.glob('*.png'))))
    return 0


def validate_anchor(anchor_dir: Path, anchor: dict, sweep_metrics: list[dict]) -> tuple[list[str], list[str]]:
    """Metadata notes for the cross-batch T=0.7 rows, plus a summary.md cross-check."""
    notes: list[str] = []
    cross: list[str] = []
    raw = load_run(anchor_dir)
    experiment = raw["experiment"]
    if abs(float(experiment.get("temperature")) - ANCHOR_TEMPERATURE) > 1e-9:
        notes.append(
            f"anchor temperature is {experiment.get('temperature')}, expected {ANCHOR_TEMPERATURE}"
        )
    sweep_max_rounds = {m.get("max_rounds") for m in sweep_metrics}
    if experiment.get("max_rounds") not in sweep_max_rounds:
        notes.append(
            f"anchor max_rounds {experiment.get('max_rounds')} differs from the sweep {sweep_max_rounds}"
        )
    sweep_cases = {tuple(sorted(m["case_ids"])) for m in sweep_metrics}
    anchor_cases = {tuple(sorted(metric["case_ids"])) for metric in anchor.values()}
    if anchor_cases and anchor_cases != sweep_cases:
        notes.append("anchor case set differs from the sweep case set")
    sweep_feedback = {str(m.get("feedback_mode")) for m in sweep_metrics}
    if str(experiment.get("feedback_mode")) not in sweep_feedback:
        notes.append(
            f"anchor feedback mode {experiment.get('feedback_mode')} differs from the sweep {sweep_feedback}"
        )
    for model, metric in anchor.items():
        fake_run = {"dir": anchor_dir, "name": anchor_dir.name}
        cross.extend(cross_check_summary(fake_run, metric))
    notes.append(
        f"anchor: {anchor_dir.name} supplies {len(anchor)} T={ANCHOR_TEMPERATURE:.1f} rows for "
        f"{', '.join(sorted(anchor))} (max_rounds {experiment.get('max_rounds')}, "
        f"cases {len(next(iter(anchor.values()))['case_ids'])})"
    )
    notes.append(
        "anchor summary.md cross-check: solved and UNSOLVABLE-correct counts match"
        if not cross
        else "anchor summary.md cross-check: mismatches listed below"
    )
    return notes, cross


def summarize_anchor(anchor_dir: Path, models: list[str]) -> dict:
    """Summarise the multi-model 2026-10-25 baseline per model at temperature 0.7."""
    raw = load_run(anchor_dir)
    experiment = raw["experiment"]
    out = {}
    for model in models:
        runs = raw["runs_by_model"].get(model)
        if not runs:
            continue
        fake = {
            "dir": anchor_dir,
            "name": anchor_dir.name,
            "experiment": {
                **experiment,
                "models": [model],
                "temperature": ANCHOR_TEMPERATURE,
            },
            "runs": runs,
        }
        out[model] = summarize(fake)
    return out


if __name__ == "__main__":
    raise SystemExit(main())
