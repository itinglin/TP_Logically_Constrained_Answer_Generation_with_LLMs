

#!/usr/bin/env python3
"""Analysis of experiment E4 (time-matched feedback loop, see README.md in this folder).

Reads all result folders of one E4 group (loop_pipeline/results/*_e4_b{block}_{condition}/) and writes

    loop_pipeline/analysis/{group_id}_time_budget/
        report.md                 tables and figures with short explanations
        e4_runs.csv               one row per block x problem x challenger x feedback mode
        e4_conditions.csv         one row per challenger x feedback mode (pooled over blocks)
        e4_corrections.csv        logical correction / syntax recovery per challenger x mode (main focus)
        e4_correction_effects.csv detailed - minimal for both correction rates
        e4_rules.csv              which rules were violated in round 1 and corrected
        e4_mode_effects.csv       BTSR difference between the feedback modes
        e4_difficulty.csv         success per difficulty
        e4_anytime.csv            BTSR when only a fraction of the reference time is allowed
        e4_checker_value.csv      blind (no checker) vs minimal / detailed: value of the checker signal
        e4_btsr_vs_reference.png  e4_correction_rates.png  e4_anytime_curve.png  e4_outcome_types.png

The source result folders are only read. Task-level metrics (BTSR, recovery, logical correction,
syntax recovery, false UNSOLVABLE, persistent failure, new-violation rounds) are computed with the
functions of Liu Xi's baseline analysis (analyze_baseline.py), so E4 and the baseline model analysis use
exactly the same definitions.

Blind runs (no checker inside the loop, see e4_time_budget.py) are scored on the answer in hand at the
deadline: the last round that finished within the budget. Two offline selections are added for them:
majority vote over the placements of those rounds (no checker needed, only a Turtle parser) and the
oracle best-of-k (success if any of those rounds was valid, i.e. what a checker could have selected).

Run from the repository root:
    python loop_pipeline/experiments/e4_analysis.py                     # latest E4 group
    python loop_pipeline/experiments/e4_analysis.py --group 2026-10-28_1500_e4 [--no-plots]
"""

from __future__ import annotations

import argparse
import csv
import importlib.util
import json
import random
import re
import statistics
import sys
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
LOOP_PIPELINE = HERE.parent
ROOT = LOOP_PIPELINE.parent
for path in (LOOP_PIPELINE, ROOT):
    if str(path) not in sys.path:
        sys.path.append(str(path))

from loop_pipeline.summarize import group_runs, load_rows  # noqa: E402

RESULTS_DIR = LOOP_PIPELINE / "results"
ANALYSIS_DIR = LOOP_PIPELINE / "analysis"
LIU_XI_ANALYSIS = ANALYSIS_DIR / "2026-10-25_0118_baseline_model_comparison" / "analyze_baseline.py"
DIFFICULTIES = ("Easy", "Medium", "Hard")
MODE_ORDER = ("detailed", "raw", "minimal", "blind")
MODE_LABELS = {"detailed": "detailed (Ours)", "raw": "raw pySHACL (B2)", "minimal": "minimal (retry only)",
               "blind": "blind (no checker)"}
MODE_PAIRS = (("detailed", "minimal"), ("raw", "minimal"), ("detailed", "raw"),
              ("minimal", "blind"), ("detailed", "blind"))   # x - blind = value of the checker signal
CHECKER_FREE_MODES = ("blind",)
# Model groups of the baseline model-group analysis (round-1 vs final solvable rate, unsolvable identified).
# They replace the earlier A-D categorization in all reports; models not listed are shown without a group.
MODEL_GROUPS = {
    "qwen3.8-27b-thinking": "Benchmark", "qwen3.8-27b-short": "Benchmark", "qwen3.6-36b-thinking": "Benchmark",
    "qwen3.5-122b-thinking": "Benchmark",
    "maki-chat": "Improvable", "qwen3.8-27b": "Improvable", "gemma4-12b": "Improvable", "qwen3.5-122b": "Improvable",
    "gemma4-26b-thinking": "Improvable",
    "qwen3.6-36b": "Weaker", "qwen3.8-flash-next": "Weaker", "minicpm5-2b": "Weaker", "ministral-3-14b": "Weaker",
    "llama-3.3-70b": "Weaker",
}


def model_group(model):
    return MODEL_GROUPS.get(model)


def model_label(model, group=None):
    """`model` (group) for the report tables; just `model` if the model has no group."""
    group = group or model_group(model)
    return f"`{model}` ({group})" if group else f"`{model}`"   # the checker neither stops the loop nor selects the answer
# Rescoring: an answer that the checker counted as invalid Turtle, but whose final answer is an UNSOLVABLE-like word
# (UNSATISFIABLE, misspellings such as UNSOVABLE / UNSOVLABLE / UN SOLVABLE / UNUSOLVABLE) is treated as an
# UNSOLVABLE answer. The loop would have ended there (Rule 8), so the run is cut at that round.
# Where the word is looked for depends on the output format of the run (row "prompt_version"):
#   final answer format (final_answer_v1, all E4 groups since 2026-11): the last non-empty line, alone
#   older format: the first word of the answer (optionally inside an opening ```turtle fence)
FENCE = "`" * 3
VARIANT_WORD = r"(UN\s?U?S[A-Z]*?(?:ABLE|IBLE)|INSOLVABLE|INFEASIBLE)"
UNSOLVABLE_VARIANT = re.compile(r"^\W*(?:" + FENCE + r"[A-Za-z]*\s*)?\W*" + VARIANT_WORD + r"\b", flags=re.IGNORECASE)
UNSOLVABLE_VARIANT_LINE = re.compile(VARIANT_WORD, flags=re.IGNORECASE)   # must cover the whole last line
FENCE_ONLY_LINE = re.compile(r"`{3,}[\w+-]*")
SCORINGS = ("original", "rescored")
ANYTIME_FRACTIONS = tuple(round(0.05 * i, 2) for i in range(1, 21))
BOOTSTRAP_RESAMPLES = 2000
BOOTSTRAP_SEED = 0

# Chart colors: validated categorical slots 1-3 (feedback modes) and 1-5 (outcome types) of the
# dataviz reference palette; the reference model is drawn in neutral ink, never in a series color.
SURFACE = "#fcfcfb"
TEXT_PRIMARY = "#0b0b0b"
TEXT_SECONDARY = "#52514e"
GRID = "#e4e3df"
REFERENCE_INK = "#52514e"
MODE_COLORS = {"detailed": "#2a78d6", "raw": "#eb6834", "minimal": "#1baf7a", "blind": "#eda100"}
MODE_LINESTYLES = {"detailed": "-", "raw": (0, (5, 2)), "minimal": (0, (1, 1.5)), "blind": (0, (4, 1.5, 1, 1.5))}   # second channel besides color
OUTCOME_TYPES = (
    ("round1_success", "correct in round 1", "#2a78d6"),
    ("logical_correction", "recovered: logical correction", "#eb6834"),
    ("other_recovery", "recovered: syntax / UNSOLVABLE", "#1baf7a"),
    ("false_unsolvable", "failed: false UNSOLVABLE", "#eda100"),
    ("not_converged", "failed: not converged", "#e87ba4"),
)


# ---------------------------------------------------------------- shared metric definitions

def load_liu_xi_metrics(path=LIU_XI_ANALYSIS):
    """Import analyze_baseline.py by path (its folder name is not a valid module name)."""
    if not Path(path).is_file():
        raise SystemExit(f"Liu Xi's baseline analysis not found: {path}\n"
                         "E4 reuses its metric definitions (BTSR, recovery, logical correction, ...).")
    spec = importlib.util.spec_from_file_location("liu_xi_baseline_metrics", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


LX = load_liu_xi_metrics()


def btsr(solved, solvable_n, identified, unsolvable_n):
    return LX.balanced_task_success(solved, solvable_n, identified, unsolvable_n)


# ---------------------------------------------------------------- loading

def find_groups(results_dir):
    groups = defaultdict(list)
    for exp_file in sorted(Path(results_dir).glob("*/experiment.json")):
        try:
            experiment = json.loads(exp_file.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            continue
        e4 = experiment.get("e4") or {}
        if e4.get("group_id"):
            groups[e4["group_id"]].append((exp_file.parent, experiment))
    return groups


def complete(run):
    return bool(run) and run[-1].get("final") and run[-1].get("outcome") is not None


def unsolvable_variant(text, final_answer=False):
    """The UNSOLVABLE-like word of an answer (e.g. "UNSATISFIABLE"), or None.

    final_answer=False: the first word of the answer (older output format).
    final_answer=True:  the last non-empty line, which must be the word alone (Markdown emphasis, backticks,
                        a trailing period and fence-only lines are ignored), as in loop_checker.claims_unsolvable.
                        "The problem is UNSATISFIABLE" or "UNSATISFIABLE: reason" is not a final answer.
    """
    if not final_answer:
        match = UNSOLVABLE_VARIANT.match(text or "")
        return match.group(1).upper() if match else None
    lines = [line.strip() for line in (text or "").splitlines()]
    lines = [line for line in lines if line and not FENCE_ONLY_LINE.fullmatch(line)]
    if not lines:
        return None
    word = lines[-1].strip("*_` \t").rstrip(".").strip("*_` \t")
    return word.upper() if UNSOLVABLE_VARIANT_LINE.fullmatch(word) else None


def uses_final_answer_format(row):
    return str(row.get("prompt_version") or "").startswith("final_answer")


def rescore_rounds(rounds, answers_dir):
    """Cut a run at the first round whose 'invalid Turtle' answer is an UNSOLVABLE variant (see SCORINGS).

    Returns (rounds, variant word or None). The new final row is what the checker would have logged for an
    UNSOLVABLE answer: syntax valid, no violations, outcome unsolvable_correct / unsolvable_wrong.
    """
    for index, row in enumerate(rounds):
        if row.get("syntax_valid") != 0 or not row.get("answer_file"):
            continue
        answer_file = Path(answers_dir) / row["answer_file"]
        if not answer_file.is_file():
            continue
        word = unsolvable_variant(answer_file.read_text(encoding="utf-8", errors="replace"),
                                  final_answer=uses_final_answer_format(row))
        if word is None:
            continue
        solvable = row["expected_solvable"]
        previous = rounds[index - 1] if index else None
        new = dict(row, conforms=False, unsolvable=True, syntax_valid=1, n_violations=0, by_rule={}, by_source={},
                   final=True, outcome="unsolvable_wrong" if solvable else "unsolvable_correct",
                   total_rounds=row["round"], unsolvable_identified=None if solvable else 1,
                   unsolved=1 if solvable else None, stopped_by_budget=False,
                   problem_seconds=row.get("elapsed_seconds") or row.get("problem_seconds"),
                   rescored_from=word)
        if previous is not None:
            new.update(fixed=previous.get("n_violations") or 0, persisting=0, new=0,
                       fixed_violations=[], new_violations=[])
        return rounds[:index] + [new], word
    return rounds, None


def mark_truncated(rounds, answers_dir):
    """Mark rounds whose reply hit the output-token limit and came back empty as "no answer".

    The checker parses an empty reply as an empty (valid) Turtle graph and reports every book, shelf and
    :ParentTopic link as missing, so such a round looks like a parseable answer with rule violations
    (a logical-correction opportunity). It is a truncation: the row becomes syntax-invalid without
    violations. The outcome does not change (the round was a failure either way).

    Returns (rounds, number of marked rounds).
    """
    marked, out = 0, []
    for row in rounds:
        if row.get("finish_reason") == "length" and not row.get("conforms") and not row.get("unsolvable"):
            path = Path(answers_dir) / (row.get("answer_file") or "")
            if row.get("answer_file") and path.is_file() and not path.read_text(encoding="utf-8",
                                                                                 errors="replace").strip():
                row = dict(row, syntax_valid=0, n_violations=None, by_rule={}, by_source={}, violations=[],
                           truncated_empty=True)
                marked += 1
        out.append(row)
    return out, marked


def round_success(row):
    """Task success of one round (any round, also a non-final one)."""
    return LX.is_round_success(row)


def deadline_rounds(rounds):
    """Blind runs: keep the rounds that finished within the budget; the last of them is the scored answer.

    Without a checker the loop only stops on UNSOLVABLE, max_rounds or the budget. The round that used up
    the budget usually finished after it, so the answer in hand at the deadline is the last round that
    finished in time. If even round 1 was late, round 1 is kept: it then fails the strict budget check.
    """
    first = rounds[0]
    budget = first.get("time_budget_s")
    if budget is None:
        return rounds
    basis = first.get("time_budget_basis") or "problem"
    kept = [r for r in rounds if used_time(r, basis) <= budget + 1e-9] or rounds[:1]
    if len(kept) == len(rounds):
        return rounds
    last = dict(kept[-1])
    outcome = last.get("round_outcome")
    solvable = last["expected_solvable"]
    last.update(final=True, outcome=outcome, total_rounds=last["round"], stopped_by_budget=True,
                stop_reason="time_budget", deadline_cut=True,
                problem_seconds=used_time(last, "problem"),
                unsolvable_identified=None if solvable else int(outcome == "unsolvable_correct"),
                unsolved=int(outcome != "solved") if solvable else None)
    return kept[:-1] + [last]


def answer_key(row, answers_dir):
    """Checker-free identity of an answer for the majority vote.

    "UNSOLVABLE" for an UNSOLVABLE answer, else the set of (book, shelf) placements (ex:storedOn) of the
    parsed Turtle; None if the answer cannot be parsed or places no book. Only a Turtle parser is used,
    no SHACL shapes and no problem facts.
    """
    if row.get("unsolvable"):
        return "UNSOLVABLE"
    path = Path(answers_dir) / (row.get("answer_file") or "")
    if not row.get("answer_file") or not path.is_file():
        return None
    from loop_pipeline.loop_checker import EX, extract_turtle, is_unsolvable_answer, parse_turtle, short
    text = path.read_text(encoding="utf-8", errors="replace")
    if is_unsolvable_answer(text):
        return "UNSOLVABLE"
    try:
        graph = parse_turtle(extract_turtle(text))
    except Exception:
        return None
    placements = frozenset((short(book), short(shelf)) for book, shelf in graph.subject_objects(EX.storedOn))
    return placements or None


def majority_success(rounds, answers_dir):
    """Success of the most frequent answer among the rounds (ties: the most recent answer wins)."""
    keyed = [(answer_key(r, answers_dir), r) for r in rounds]
    keyed = [(k, r) for k, r in keyed if k is not None]
    if not keyed:
        return False
    counts = defaultdict(int)
    for key, _ in keyed:
        counts[key] += 1
    best = max(counts.values())
    latest = next(r for k, r in reversed(keyed) if counts[k] == best)
    return round_success(latest)


def load_group(results_dir, group_id, scoring="original"):
    """{"reference": {(block, case): final row}, "challenger": {(block, mode, model, case): rounds}, ...}

    scoring = "original" (the checker's outcomes) or "rescored" (UNSOLVABLE variants accepted, see SCORINGS).
    """
    groups = find_groups(results_dir)
    if group_id is None:
        if not groups:
            raise SystemExit(f"No E4 result folders in {results_dir}")
        group_id = max(groups)
    if group_id not in groups:
        raise SystemExit(f"E4 group {group_id} not found. Known groups: {', '.join(sorted(groups)) or '-'}")
    data = {"group_id": group_id, "scoring": scoring, "folders": [], "reference": {}, "challenger": {},
            "incomplete": [], "errors": {}, "rescored": [], "truncated": [], "answers_dir": {}}
    for folder, experiment in groups[group_id]:
        e4 = experiment["e4"]
        data["folders"].append({"dir": folder, "experiment": experiment})
        for key, error in (experiment.get("errors") or {}).items():
            data["errors"][f"b{e4['block']}/{e4['condition']}/{key}"] = error
        stats_file = folder / "stats.jsonl"
        if not stats_file.is_file():
            continue
        for (model, case), rounds in group_runs(load_rows(stats_file)).items():
            if not complete(rounds):
                data["incomplete"].append(f"b{e4['block']}/{e4['condition']}/{model}/{case}")
                continue
            key = (e4["block"], e4["condition"], model, case)
            rounds, marked = mark_truncated(rounds, folder / "answers")
            if marked:
                data["truncated"].append({"block": e4["block"], "condition": e4["condition"], "model": model,
                                          "case_id": case, "rounds": marked})
            if e4["condition"] in CHECKER_FREE_MODES:
                rounds = deadline_rounds(rounds)
            data["answers_dir"][key] = folder / "answers"
            if scoring == "rescored":
                rounds, word = rescore_rounds(rounds, folder / "answers")
                if word:
                    data["rescored"].append({"block": e4["block"], "condition": e4["condition"], "model": model,
                                             "case_id": case, "round": rounds[-1]["round"], "word": word,
                                             "outcome": rounds[-1]["outcome"]})
            if e4["role"] == "reference":
                data["reference"][(e4["block"], case)] = rounds[-1]
            else:
                data["challenger"][(e4["block"], e4["condition"], model, case)] = rounds
    first = data["folders"][0]["experiment"]
    data["settings"] = first["e4"]
    data["case_ids"] = first["case_ids"]
    data["blocks"] = sorted({f["experiment"]["e4"]["block"] for f in data["folders"]})
    data["block_status"] = {f["experiment"]["e4"]["block"]: f["experiment"]["e4"].get("status")
                            for f in data["folders"] if f["experiment"]["e4"]["role"] == "reference"}
    return data


# ---------------------------------------------------------------- run level

def used_time(row, basis):
    """Time at the end of this round on the budget's basis (end-to-end or LLM-only)."""
    value = row.get("elapsed_seconds") if basis == "problem" else row.get("llm_seconds_total")
    if value is None:   # rows written before the elapsed fields existed
        value = row.get("problem_seconds") if basis == "problem" else LX.llm_seconds(row)
    return float(value or 0.0)


def outcome_type(rounds):
    """Mutually exclusive outcome type of one run (for the stacked chart)."""
    first, last = rounds[0], rounds[-1]
    if LX.is_round_success(first):
        return "round1_success"
    if LX.is_success(last):
        if (first.get("syntax_valid") == 1 and not first.get("unsolvable")
                and (first.get("n_violations") or 0) > 0 and last.get("outcome") == "solved"):
            return "logical_correction"
        return "other_recovery"
    if last.get("outcome") == "unsolvable_wrong":
        return "false_unsolvable"
    return "not_converged"


def correction_fields(rounds, success_budget):
    """Logical correction and syntax recovery of one run, with Liu Xi's definitions.

    logical correction: solvable problem, round 1 parseable Turtle (not UNSOLVABLE) with >= 1 rule
                        violation, and a later valid solution
    syntax recovery:    round 1 not parseable, a later parseable answer, and final task success
    The *_within_budget fields also require that the successful round finished within the budget.
    """
    first, last = rounds[0], rounds[-1]
    lc_opportunity = bool(first["expected_solvable"] and first.get("syntax_valid") == 1
                          and not first.get("unsolvable") and (first.get("n_violations") or 0) > 0)
    lc_success = lc_opportunity and len(rounds) > 1 and last.get("outcome") == "solved"
    sr_opportunity = first.get("syntax_valid") == 0
    parseable_later = sr_opportunity and any(r.get("syntax_valid") == 1 for r in rounds[1:])
    sr_success = parseable_later and LX.is_success(last)
    last_parseable = last.get("syntax_valid") == 1 and not last.get("unsolvable")
    partial = (lc_opportunity and not lc_success and last_parseable
               and (last.get("n_violations") or 0) < (first.get("n_violations") or 0))
    return {
        "lc_opportunity": lc_opportunity, "lc_success": lc_success, "lc_within_budget": lc_success and success_budget,
        "lc_partial_progress": partial,
        "lc_gave_up": lc_opportunity and last.get("outcome") == "unsolvable_wrong",
        "sr_opportunity": sr_opportunity, "sr_parseable_later": parseable_later, "sr_success": sr_success,
        "sr_within_budget": sr_success and success_budget,
        "correction_round": len(rounds) if (lc_success or sr_success) else None,
        "violations_round1": first.get("n_violations"),
        "violations_final": last.get("n_violations") if last_parseable else None,
        "rules_round1": ";".join(sorted((first.get("by_rule") or {}).keys())),
    }


def rate(numerator, denominator):
    return numerator / denominator if denominator else None


def correction_rows(runs):
    """Per challenger x mode: logical correction and syntax recovery, pooled over blocks."""
    by_condition = defaultdict(list)
    for row in runs:
        by_condition[(row["model"], row["feedback_mode"])].append(row)
    out = []
    for (model, mode), rows in by_condition.items():
        lc = [r for r in rows if r["lc_opportunity"]]
        sr = [r for r in rows if r["sr_opportunity"]]
        lc_rounds = [r["correction_round"] for r in lc if r["lc_success"]]
        sr_rounds = [r["correction_round"] for r in sr if r["sr_success"]]
        out.append({
            "model": model, "group": rows[0]["group"], "feedback_mode": mode, "runs": len(rows),
            "lc_opportunities": len(lc), "lc_successes": sum(r["lc_success"] for r in lc),
            "lc_within_budget": sum(r["lc_within_budget"] for r in lc),
            "lc_rate": rate(sum(r["lc_success"] for r in lc), len(lc)),
            "lc_rate_within_budget": rate(sum(r["lc_within_budget"] for r in lc), len(lc)),
            "lc_partial_progress": sum(r["lc_partial_progress"] for r in lc),
            "lc_gave_up": sum(r["lc_gave_up"] for r in lc),
            "lc_median_round": statistics.median(lc_rounds) if lc_rounds else None,
            "sr_opportunities": len(sr), "sr_parseable_later": sum(r["sr_parseable_later"] for r in sr),
            "sr_successes": sum(r["sr_success"] for r in sr), "sr_within_budget": sum(r["sr_within_budget"] for r in sr),
            "sr_rate": rate(sum(r["sr_success"] for r in sr), len(sr)),
            "sr_rate_within_budget": rate(sum(r["sr_within_budget"] for r in sr), len(sr)),
            "sr_median_round": statistics.median(sr_rounds) if sr_rounds else None,
        })
    model_order = {m: i for i, m in enumerate(dict.fromkeys(r["model"] for r in runs))}
    return sorted(out, key=lambda c: (model_order[c["model"]], MODE_ORDER.index(c["feedback_mode"])
                                      if c["feedback_mode"] in MODE_ORDER else 9))


def correction_effect_rows(corrections):
    """detailed - minimal (and any other mode pair present) for both correction rates."""
    by_key = {(c["model"], c["feedback_mode"]): c for c in corrections}
    out = []
    for model in dict.fromkeys(c["model"] for c in corrections):
        for left, right in MODE_PAIRS:
            a, b = by_key.get((model, left)), by_key.get((model, right))
            if a is None or b is None:
                continue
            diff = lambda key: None if a[key] is None or b[key] is None else a[key] - b[key]  # noqa: E731
            out.append({"model": model, "comparison": f"{left} - {right}",
                        "lc_rate_difference": diff("lc_rate_within_budget"),
                        "lc_counts": f"{a['lc_within_budget']}/{a['lc_opportunities']} vs "
                                     f"{b['lc_within_budget']}/{b['lc_opportunities']}",
                        "sr_rate_difference": diff("sr_rate_within_budget"),
                        "sr_counts": f"{a['sr_within_budget']}/{a['sr_opportunities']} vs "
                                     f"{b['sr_within_budget']}/{b['sr_opportunities']}"})
    return out


def rule_rows(runs):
    """Per mode and rule: logical-correction opportunities whose round 1 violated the rule, and how many
    of them ended with a valid solution within the budget (pooled over challengers and blocks)."""
    counts = defaultdict(lambda: [0, 0])
    for row in runs:
        if not row["lc_opportunity"]:
            continue
        for rule in filter(None, row["rules_round1"].split(";")):
            for model in (row["model"], "all challengers"):
                cell = counts[(row["feedback_mode"], model, rule)]
                cell[0] += 1
                cell[1] += int(row["lc_within_budget"])
    return [{"feedback_mode": mode, "model": model, "rule": rule, "opportunities": n, "corrected_within_budget": k,
             "rate": rate(k, n)}
            for (mode, model, rule), (n, k) in sorted(counts.items(), key=lambda item: (
                MODE_ORDER.index(item[0][0]) if item[0][0] in MODE_ORDER else 9, item[0][1] != "all challengers",
                item[0][1], _rule_number(item[0][2])))]


def _rule_number(rule):
    digits = "".join(ch for ch in rule if ch.isdigit())
    return (0, int(digits)) if digits else (1, rule)


def run_rows(data):
    """One row per block x problem x challenger x mode, in the design order of models, modes and cases."""
    model_order = {m: i for i, m in enumerate(data["settings"].get("challenger_models", []))}
    case_order = {c: i for i, c in enumerate(data["case_ids"])}
    keys = sorted(data["challenger"], key=lambda k: (k[0], MODE_ORDER.index(k[1]) if k[1] in MODE_ORDER else 9,
                                                     model_order.get(k[2], 99), k[2], case_order.get(k[3], 99)))
    rows = []
    for block, mode, model, case in keys:
        rounds = data["challenger"][(block, mode, model, case)]
        reference = data["reference"].get((block, case))
        if reference is None:
            continue
        first, last = rounds[0], rounds[-1]
        basis = first.get("time_budget_basis") or data["settings"].get("time_budget_basis") or "problem"
        budget = first.get("time_budget_s")
        success_k = LX.is_success(last)
        finish = used_time(last, basis)
        success_budget = success_k and (budget is None or finish <= budget + 1e-9)
        reference_e2e = reference.get("problem_seconds") or LX.llm_seconds(reference)
        e2e = last.get("problem_seconds") or used_time(last, "problem")
        correction = correction_fields(rounds, success_budget)
        if mode in CHECKER_FREE_MODES:
            # rounds were already cut at the deadline (deadline_rounds), so all of them count
            in_time = [r for r in rounds if budget is None or used_time(r, basis) <= budget + 1e-9]
            oracle = any(round_success(r) for r in in_time)
            majority = majority_success(in_time, data["answers_dir"][(block, mode, model, case)])
            valid_rounds = sum(round_success(r) for r in in_time)
        else:   # the checker stops the loop at the first valid answer, so it already selects that answer
            oracle, majority, valid_rounds = success_budget, None, None
        rows.append({
            "block": block, "case_id": case, "difficulty": first["difficulty"],
            "expected_solvable": bool(first["expected_solvable"]), "model": model,
            "group": model_group(model), "feedback_mode": mode,
            "rounds": len(rounds), "outcome": last["outcome"], "outcome_type": outcome_type(rounds),
            "success_round1": LX.is_round_success(first), "success_within_k": success_k,
            "success_within_budget": success_budget, "stopped_by_budget": bool(last.get("stopped_by_budget")),
            "budget_s": budget, "budget_basis": basis, "finish_s": round(finish, 2),
            "problem_seconds": e2e, "llm_seconds": round(sum(LX.llm_seconds(r) for r in rounds), 2),
            "completion_tokens": sum(int(r.get("completion_tokens") or 0) for r in rounds),
            "reference_success": LX.is_success(reference), "reference_outcome": reference["outcome"],
            "reference_problem_seconds": reference_e2e,
            "reference_completion_tokens": int(reference.get("completion_tokens") or 0),
            "time_ratio": round(e2e / reference_e2e, 4) if reference_e2e else None,
            **correction,
            "checker_in_loop": mode not in CHECKER_FREE_MODES,
            "oracle_within_budget": oracle,          # any round within the budget was valid (best-of-k)
            "majority_within_budget": majority,      # blind only: majority vote over those rounds
            "lost_correct": bool(oracle and not success_budget),   # a valid answer existed but was not kept
            "valid_rounds_within_budget": valid_rounds,
            "_rounds": rounds,
        })
    return rows


# ---------------------------------------------------------------- aggregation

def balanced(rows, success_key):
    solvable = [r for r in rows if r["expected_solvable"]]
    unsolvable = [r for r in rows if not r["expected_solvable"]]
    if not solvable or not unsolvable:
        return None
    return btsr(sum(r[success_key] for r in solvable), len(solvable),
                sum(r[success_key] for r in unsolvable), len(unsolvable))


def stratified_bootstrap(rows, statistic, resamples=BOOTSTRAP_RESAMPLES, seed=BOOTSTRAP_SEED):
    """95% percentile interval; problems are resampled within solvable / unsolvable (all blocks of a
    problem stay together), so every resample has both kinds of cases."""
    by_case = defaultdict(list)
    for row in rows:
        by_case[row["case_id"]].append(row)
    solvable = sorted(c for c, rs in by_case.items() if rs[0]["expected_solvable"])
    unsolvable = sorted(c for c, rs in by_case.items() if not rs[0]["expected_solvable"])
    if not solvable or not unsolvable:
        return None, None
    rng = random.Random(seed)
    values = []
    for _ in range(resamples):
        sample = [rng.choice(solvable) for _ in solvable] + [rng.choice(unsolvable) for _ in unsolvable]
        # _draw keeps two draws of the same problem apart (the reference rows are de-duplicated per draw)
        value = statistic([dict(row, _draw=k) for k, case in enumerate(sample) for row in by_case[case]])
        if value is not None:
            values.append(value)
    if not values:
        return None, None
    values.sort()
    return values[int(0.025 * (len(values) - 1))], values[int(0.975 * (len(values) - 1))]


def reference_rows(rows):
    """One row per (block, case) with the reference success, for the pairs that a condition covers."""
    seen = {}
    for row in rows:
        seen[(row.get("_draw"), row["block"], row["case_id"])] = {"case_id": row["case_id"], "block": row["block"],
                                                 "expected_solvable": row["expected_solvable"],
                                                 "difficulty": row["difficulty"],
                                                 "success": row["reference_success"]}
    return list(seen.values())


def pooled_liu_xi_metrics(rows):
    """Liu Xi's summarize_model() over all blocks: every block x problem counts as one case."""
    model = rows[0]["model"]
    LX.MODEL_META.setdefault(model, ("Unknown", "Not recorded", None))
    pseudo = {f"b{r['block']}:{r['case_id']}": r["_rounds"] for r in rows}
    return LX.summarize_model(model, pseudo, {"model_times": {}})


def condition_rows(runs):
    by_condition = defaultdict(list)
    for row in runs:
        by_condition[(row["model"], row["feedback_mode"])].append(row)
    models = list(dict.fromkeys(r["model"] for r in runs))
    out = []
    for model in models:
        for mode in [m for m in MODE_ORDER if (model, m) in by_condition]:
            rows = by_condition[(model, mode)]
            ref = reference_rows(rows)
            lx = pooled_liu_xi_metrics(rows)
            btsr_ref = balanced(ref, "success")
            btsr1 = balanced(rows, "success_round1")
            btsr_budget = balanced(rows, "success_within_budget")
            btsr_k = balanced(rows, "success_within_k")
            g1 = btsr_ref - btsr1
            gb = btsr_ref - btsr_budget
            paired = {(r["block"], r["case_id"]): r for r in rows}
            wins = sum(r["success_within_budget"] and not r["reference_success"] for r in paired.values())
            losses = sum(r["reference_success"] and not r["success_within_budget"] for r in paired.values())
            diff_low, diff_high = stratified_bootstrap(
                rows, lambda sample: _diff_vs_reference(sample))
            ratios = [r["time_ratio"] for r in rows if r["time_ratio"] is not None]
            ref_tokens = sum(r["reference_completion_tokens"] for r in {(x["block"], x["case_id"]): x
                                                                         for x in rows}.values())
            out.append({
                "model": model, "group": rows[0]["group"], "feedback_mode": mode,
                "runs": len(rows), "blocks": len({r["block"] for r in rows}),
                "btsr_reference": btsr_ref, "btsr1": btsr1, "btsr_within_k": btsr_k,
                "btsr_within_budget": btsr_budget,
                "accuracy_gain": btsr_budget - btsr1,          # = Delta_G, because the reference has one round
                "gap_round1": g1, "gap_budget": gb,
                "gap_closed": (g1 - gb) / g1 if g1 > 0 else None,
                "matched_reference": gb <= 1e-9,
                "diff_vs_reference": btsr_budget - btsr_ref,
                "diff_vs_reference_ci_low": diff_low, "diff_vs_reference_ci_high": diff_high,
                "wins": wins, "ties": len(paired) - wins - losses, "losses": losses,
                "solvable_solved": sum(r["success_within_budget"] for r in rows if r["expected_solvable"]),
                "solvable_n": sum(r["expected_solvable"] for r in rows),
                "unsolvable_identified": sum(r["success_within_budget"] for r in rows if not r["expected_solvable"]),
                "unsolvable_n": sum(not r["expected_solvable"] for r in rows),
                "reference_solvable_solved": sum(r["success"] for r in ref if r["expected_solvable"]),
                "reference_unsolvable_identified": sum(r["success"] for r in ref if not r["expected_solvable"]),
                "reference_pairs": len(ref),
                "mean_rounds": statistics.mean(r["rounds"] for r in rows),
                "mrtc": float(lx["avg_rounds_success"]) if lx["avg_rounds_success"] is not None else None,
                "non_convergence_rate": sum(r["outcome"] == "failed" for r in rows) / len(rows),
                "stopped_by_budget": sum(r["stopped_by_budget"] for r in rows),
                "late_successes": sum(r["success_within_k"] and not r["success_within_budget"] for r in rows),
                "median_time_ratio": statistics.median(ratios) if ratios else None,
                "mean_problem_seconds": statistics.mean(r["problem_seconds"] for r in rows),
                "token_ratio": (sum(r["completion_tokens"] for r in rows) / ref_tokens) if ref_tokens else None,
                "feedback_recovery_rate": lx["feedback_recovery_rate"],
                "recovered": lx["recovered_count"], "initial_failures": lx["initial_failure_opportunities"],
                "logical_corrections": len(lx["logical_correction_cases"]),
                "logical_correction_opportunities": lx["logical_correction_opportunities"],
                "logical_correction_rate": lx["logical_correction_rate"],
                "syntax_recoveries": len(lx["successful_syntax_recovery_cases"]),
                "syntax_recovery_opportunities": lx["syntax_recovery_opportunities"],
                "syntax_recovery_rate": lx["successful_syntax_recovery_rate"],
                "false_unsolvable_rate": lx["false_unsolvable_rate"],
                "persistent_failure_rate": lx["persistent_failure_rate"],
                "feedback_rounds": lx["feedback_rounds"],
                "new_violation_rounds": lx["new_violation_rounds"],
                "new_violation_round_rate": lx["new_violation_round_rate"],
                "syntax_valid_rate": lx["syntax_valid_rate"],
            })
    return out


def _diff_vs_reference(sample):
    challenger = balanced(sample, "success_within_budget")
    reference = balanced(reference_rows(sample), "success")
    return None if challenger is None or reference is None else challenger - reference


def mode_effect_rows(runs):
    by_condition = defaultdict(list)
    for row in runs:
        by_condition[(row["model"], row["feedback_mode"])].append(row)
    out = []
    for model in dict.fromkeys(r["model"] for r in runs):
        for left, right in MODE_PAIRS:
            if (model, left) not in by_condition or (model, right) not in by_condition:
                continue
            keys = ({(r["block"], r["case_id"]) for r in by_condition[(model, left)]}
                    & {(r["block"], r["case_id"]) for r in by_condition[(model, right)]})
            rows = [dict(r, _side=side) for side in (left, right) for r in by_condition[(model, side)]
                    if (r["block"], r["case_id"]) in keys]

            def effect(sample, key="success_within_budget"):
                a = balanced([r for r in sample if r["_side"] == left], key)
                b = balanced([r for r in sample if r["_side"] == right], key)
                return None if a is None or b is None else a - b

            low, high = stratified_bootstrap(rows, effect)
            out.append({"model": model, "group": rows[0]["group"] if rows else None,
                        "comparison": f"{left} - {right}", "pairs": len(keys),
                        "btsr_budget_difference": effect(rows), "ci_low": low, "ci_high": high,
                        "round1_difference": effect(rows, "success_round1")})
    return out


def difficulty_rows(runs):
    out = []
    groups = defaultdict(list)
    for row in runs:
        groups[(row["model"], row["feedback_mode"], row["difficulty"])].append(row)
    reference = defaultdict(dict)
    for row in runs:
        reference[row["difficulty"]][(row["block"], row["case_id"])] = row["reference_success"]
    for difficulty in DIFFICULTIES:
        if reference[difficulty]:
            values = reference[difficulty].values()
            out.append({"model": "reference", "feedback_mode": "-", "difficulty": difficulty,
                        "successes": sum(values), "runs": len(values)})
    for (model, mode, difficulty), rows in groups.items():
        out.append({"model": model, "feedback_mode": mode, "difficulty": difficulty,
                    "successes": sum(r["success_within_budget"] for r in rows), "runs": len(rows)})
    order = {d: i for i, d in enumerate(DIFFICULTIES)}
    return sorted(out, key=lambda r: (r["model"] != "reference", r["model"], MODE_ORDER.index(r["feedback_mode"])
                                      if r["feedback_mode"] in MODE_ORDER else -1, order[r["difficulty"]]))


def _answer_at(row, fraction):
    if row["budget_s"] is None:
        return False
    done = [r for r in row["_rounds"] if used_time(r, row["budget_basis"]) <= fraction * row["budget_s"] + 1e-9]
    return bool(done) and round_success(done[-1])


def checker_value_rows(runs, effects):
    """Per challenger: blind (no checker) next to minimal / detailed, with the selection metrics."""
    by_condition = defaultdict(list)
    for row in runs:
        by_condition[(row["model"], row["feedback_mode"])].append(row)
    effect = {(e["model"], e["comparison"]): e for e in effects}
    out = []
    for model in dict.fromkeys(r["model"] for r in runs):
        blind = by_condition.get((model, "blind"))
        if not blind:
            continue
        solvable = [r for r in blind if r["expected_solvable"]]
        row = {"model": model, "group": blind[0]["group"], "runs": len(blind),
               "btsr_reference": balanced(reference_rows(blind), "success"),
               "btsr_blind_last": balanced(blind, "success_within_budget"),
               "btsr_blind_majority": balanced(blind, "majority_within_budget"),
               "btsr_blind_oracle": balanced(blind, "oracle_within_budget"),
               "btsr_minimal": balanced(by_condition.get((model, "minimal"), []), "success_within_budget"),
               "btsr_detailed": balanced(by_condition.get((model, "detailed"), []), "success_within_budget"),
               "lost_correct": sum(r["lost_correct"] for r in blind),
               "lost_correct_solvable": sum(r["lost_correct"] for r in solvable),
               "oracle_successes": sum(r["oracle_within_budget"] for r in blind),
               "solvable_solved_last": sum(r["success_within_budget"] for r in solvable),
               "solvable_solved_oracle": sum(r["oracle_within_budget"] for r in solvable),
               "solvable_n": len(solvable),
               "mean_rounds": statistics.mean(r["rounds"] for r in blind)}
        for other in ("minimal", "detailed"):
            e = effect.get((model, f"{other} - blind"))
            row[f"{other}_minus_blind"] = e["btsr_budget_difference"] if e else None
            row[f"{other}_minus_blind_ci_low"] = e["ci_low"] if e else None
            row[f"{other}_minus_blind_ci_high"] = e["ci_high"] if e else None
        out.append(row)
    return out


def checker_value_lines(checker):
    """Report section: is the checker needed, or is retrying enough?"""
    if not checker:
        return []
    signed = lambda v: "N/A" if v is None else f"{v:+.3f}"  # noqa: E731
    lines = ["### 2.2 Checker value: blind retry without a checker", "",
             "`blind` sends the same neutral self-review instruction every round and never calls the checker in the "
             "loop, so nothing tells the model whether an answer is valid and nothing selects an answer. The run is "
             "scored on the answer in hand at the deadline (last round finished within the reference time). "
             "*Majority* votes over the book placements of those rounds (Turtle parser only, no SHACL). "
             "*Oracle* counts a success if any of those rounds was valid: what a checker could have selected. "
             "**minimal - blind** isolates the checker signal (stop + keep the valid answer) from the extra rounds; "
             "**oracle - last** is the selection value; *lost correct* = runs with a valid answer that the model "
             "later overwrote.", ""]
    rows = [[model_label(c["model"], c["group"]), fmt(c["btsr_reference"]), fmt(c["btsr_blind_last"]),
             fmt(c["btsr_blind_majority"]), fmt(c["btsr_blind_oracle"]), fmt(c["btsr_minimal"]),
             fmt(c["btsr_detailed"]),
             f"{signed(c['minimal_minus_blind'])} {fmt_ci(c['minimal_minus_blind_ci_low'], c['minimal_minus_blind_ci_high'])}",
             signed(None if c["btsr_blind_oracle"] is None or c["btsr_blind_last"] is None
                    else c["btsr_blind_oracle"] - c["btsr_blind_last"]),
             f"{c['lost_correct']}/{c['runs']}",
             f"{c['solvable_solved_last']} / {c['solvable_solved_oracle']} of {c['solvable_n']}",
             fmt(c["mean_rounds"], 2)] for c in checker]
    lines += [table(["Challenger", "BTSR ref", "Blind (last)", "Blind (majority)", "Blind (oracle)", "Minimal",
                     "Detailed", "Minimal - blind (95% CI)", "Oracle - last", "Lost correct",
                     "Solvable solved: last / oracle", "Mean rounds"], rows), "",
              "Reading: if minimal clearly beats blind, the checker signal matters even without any explanation, "
              "so a checker is needed wherever no ground truth exists (the case for generating SHACL shapes "
              "automatically). If blind (majority) is as good as minimal, plain resampling would suffice.", ""]
    return lines


def anytime_rows(runs):
    out = []
    by_condition = defaultdict(list)
    for row in runs:
        by_condition[(row["model"], row["feedback_mode"])].append(row)
    for (model, mode), rows in by_condition.items():
        for fraction in ANYTIME_FRACTIONS:
            if mode in CHECKER_FREE_MODES:   # the answer in hand at that time: the last round finished by then
                marked = [dict(r, _ok=_answer_at(r, fraction)) for r in rows]
            else:
                marked = [dict(r, _ok=r["success_within_k"] and r["budget_s"] is not None
                               and r["finish_s"] <= fraction * r["budget_s"] + 1e-9) for r in rows]
            out.append({"model": model, "feedback_mode": mode, "fraction_of_reference_time": fraction,
                        "btsr": balanced(marked, "_ok")})
    return out


# ---------------------------------------------------------------- output

def fmt(value, digits=3):
    if value is None:
        return "N/A"
    if isinstance(value, bool):
        return "yes" if value else "no"
    if isinstance(value, float):
        return f"{value:.{digits}f}"
    return str(value)


def fmt_pct(value):
    return "N/A" if value is None else f"{100 * value:.0f}%"


def fmt_ci(low, high):
    return "N/A" if low is None else f"[{low:+.3f}, {high:+.3f}]"


def table(headers, rows):
    lines = ["| " + " | ".join(headers) + " |", "|" + "---|" * len(headers)]
    lines += ["| " + " | ".join(str(c) for c in row) + " |" for row in rows]
    return "\n".join(lines)


def write_csv(rows, path):
    rows = [{k: v for k, v in r.items() if not k.startswith("_")} for r in rows]
    if not rows:
        path.write_text("", encoding="utf-8")
        return
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def _style_axes(ax):
    ax.set_facecolor(SURFACE)
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    for side in ("left", "bottom"):
        ax.spines[side].set_color(GRID)
    ax.tick_params(colors=TEXT_SECONDARY, labelsize=9)
    ax.yaxis.grid(True, color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)


def plot_btsr(conditions, path, title_suffix=""):
    import matplotlib.pyplot as plt
    models = list(dict.fromkeys(c["model"] for c in conditions))
    modes = [m for m in MODE_ORDER if any(c["feedback_mode"] == m for c in conditions)]
    by_key = {(c["model"], c["feedback_mode"]): c for c in conditions}
    fig, ax = plt.subplots(figsize=(10, 5.2), facecolor=SURFACE)
    _style_axes(ax)
    width = 0.8 / len(modes)
    for i, mode in enumerate(modes):
        xs, ys, r1 = [], [], []
        for j, model in enumerate(models):
            c = by_key.get((model, mode))
            if c is None:
                continue
            xs.append(j - 0.4 + width * (i + 0.5))
            ys.append(c["btsr_within_budget"])
            r1.append(c["btsr1"])
        ax.bar(xs, ys, width=width, color=MODE_COLORS[mode], edgecolor=SURFACE, linewidth=2,
               label=f"{MODE_LABELS[mode]}: BTSR within budget", zorder=3)
        ax.scatter(xs, r1, marker="_", s=260, color=TEXT_PRIMARY, linewidths=2, zorder=4,
                   label="BTSR in round 1 (no feedback)" if i == 0 else None)
        for x, y in zip(xs, ys):
            ax.text(x, y + 0.015, f"{y:.2f}", ha="center", va="bottom", fontsize=8, color=TEXT_SECONDARY)
    reference = statistics.mean(c["btsr_reference"] for c in conditions)
    ax.axhline(reference, color=REFERENCE_INK, linestyle="--", linewidth=1.5, zorder=2)
    ax.axhline(0.5, color=TEXT_SECONDARY, linestyle=":", linewidth=1.0, zorder=1)
    # line labels sit right of the plot area, so they never collide with bar values
    labels = [(reference, f"reference\n{reference:.2f} (1 round)", TEXT_PRIMARY),
              (0.5, "always-UNSOLVABLE\nlevel 0.50", TEXT_SECONDARY)]
    if abs(reference - 0.5) < 0.08:
        labels[1] = (0.5 - 0.08, labels[1][1], labels[1][2])
    for y, text, color in labels:
        ax.text(1.01, y, text, transform=ax.get_yaxis_transform(), ha="left", va="center", fontsize=8.5,
                color=color)
    groups = {c["model"]: c["group"] for c in conditions}
    ax.set_xticks(range(len(models)), [f"{m}\n({groups[m]})" if groups[m] else m for m in models], color=TEXT_PRIMARY)
    ax.set_ylim(0, 1.08)
    ax.set_ylabel("BTSR (balanced task success rate)", color=TEXT_PRIMARY)
    ax.set_title("Challengers within the reference model's time vs the reference's single answer" + title_suffix,
                 color=TEXT_PRIMARY, fontsize=11, loc="left")
    ax.legend(frameon=False, fontsize=8, loc="upper left", bbox_to_anchor=(0, -0.13), ncol=2)
    fig.tight_layout(rect=(0, 0, 0.86, 1))
    fig.savefig(path, dpi=160, facecolor=SURFACE)
    plt.close(fig)


def plot_anytime(anytime, conditions, path):
    import matplotlib.pyplot as plt
    models = list(dict.fromkeys(c["model"] for c in conditions))
    reference = {c["model"]: c["btsr_reference"] for c in conditions}
    columns = min(len(models), 2)
    rows_n = (len(models) + columns - 1) // columns
    fig, axes = plt.subplots(rows_n, columns, figsize=(5.2 * columns, 3.4 * rows_n), facecolor=SURFACE,
                             squeeze=False, sharey=True)
    for index, model in enumerate(models):
        ax = axes[index // columns][index % columns]
        _style_axes(ax)
        for mode in MODE_ORDER:
            points = [(r["fraction_of_reference_time"], r["btsr"]) for r in anytime
                      if r["model"] == model and r["feedback_mode"] == mode and r["btsr"] is not None]
            if points:
                ax.plot([0] + [p[0] for p in points], [0] + [p[1] for p in points], color=MODE_COLORS[mode],
                        linestyle=MODE_LINESTYLES[mode], linewidth=2, label=MODE_LABELS[mode],
                        drawstyle="steps-post")
        ax.axhline(reference[model], color=REFERENCE_INK, linewidth=1.2, alpha=0.9,
                   label="reference single answer (uses 100% of the time)")
        ax.set_title(model, fontsize=10, color=TEXT_PRIMARY, loc="left")
        ax.set_xlim(0, 1)
        ax.set_ylim(0, 1.05)
        ax.set_xlabel("allowed fraction of the reference model's time", fontsize=8.5, color=TEXT_SECONDARY)
        if index % columns == 0:
            ax.set_ylabel("BTSR", color=TEXT_PRIMARY)
    for index in range(len(models), rows_n * columns):
        axes[index // columns][index % columns].axis("off")
    handles, labels = axes[0][0].get_legend_handles_labels()
    fig.legend(handles, labels, frameon=False, fontsize=8.5, loc="lower center", ncol=len(labels))
    fig.suptitle("Anytime curve: BTSR if the loop had to stop at a fraction of the reference time",
                 fontsize=11, color=TEXT_PRIMARY, x=0.01, ha="left")
    fig.tight_layout(rect=(0, 0.06, 1, 0.95))
    fig.savefig(path, dpi=160, facecolor=SURFACE)
    plt.close(fig)


def plot_corrections(corrections, path):
    """Logical correction and syntax recovery rates (within budget) per challenger and mode."""
    import matplotlib.pyplot as plt
    models = list(dict.fromkeys(c["model"] for c in corrections))
    modes = [m for m in MODE_ORDER if any(c["feedback_mode"] == m for c in corrections)]
    by_key = {(c["model"], c["feedback_mode"]): c for c in corrections}
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.6), facecolor=SURFACE, sharey=True)
    panels = (("lc", "Logical correction (rule violation -> valid solution)"),
              ("sr", "Syntax recovery (invalid Turtle -> success)"))
    width = 0.8 / len(modes)
    for ax, (prefix, title) in zip(axes, panels):
        _style_axes(ax)
        for i, mode in enumerate(modes):
            for j, model in enumerate(models):
                c = by_key.get((model, mode))
                if c is None:
                    continue
                x = j - 0.4 + width * (i + 0.5)
                n, k = c[f"{prefix}_opportunities"], c[f"{prefix}_within_budget"]
                value = k / n if n else 0.0
                ax.bar(x, value, width=width, color=MODE_COLORS[mode], edgecolor=SURFACE, linewidth=2, zorder=3,
                       label=MODE_LABELS[mode] if j == 0 else None)
                ax.text(x, value + 0.02, f"{k}/{n}" if n else "n/a", ha="center", va="bottom", fontsize=8,
                        color=TEXT_SECONDARY)
        ax.set_xticks(range(len(models)), models, fontsize=8.5, color=TEXT_PRIMARY, rotation=12)
        ax.set_ylim(0, 1.12)
        ax.set_title(title, fontsize=10, color=TEXT_PRIMARY, loc="left")
    axes[0].set_ylabel("share of opportunities (within budget)", color=TEXT_PRIMARY)
    handles, labels = axes[0].get_legend_handles_labels()
    fig.legend(handles, labels, frameon=False, fontsize=8.5, loc="lower center", ncol=len(labels))
    fig.suptitle("Corrections after feedback (labels: corrected / opportunities)", fontsize=11, color=TEXT_PRIMARY,
                 x=0.01, ha="left")
    fig.tight_layout(rect=(0, 0.07, 1, 0.94))
    fig.savefig(path, dpi=160, facecolor=SURFACE)
    plt.close(fig)


def plot_outcomes(runs, conditions, path):
    import matplotlib.pyplot as plt
    labels, shares = [], []
    for c in conditions:
        rows = [r for r in runs if r["model"] == c["model"] and r["feedback_mode"] == c["feedback_mode"]]
        labels.append(f"{c['model']} - {c['feedback_mode']}")
        shares.append({key: sum(r["outcome_type"] == key for r in rows) / len(rows) for key, _, _ in OUTCOME_TYPES})
    fig, ax = plt.subplots(figsize=(10, 0.42 * len(labels) + 1.6), facecolor=SURFACE)
    _style_axes(ax)
    ax.yaxis.grid(False)
    ax.xaxis.grid(True, color=GRID, linewidth=0.8)
    y = list(range(len(labels)))[::-1]
    left = [0.0] * len(labels)
    for key, label, color in OUTCOME_TYPES:
        values = [s[key] for s in shares]
        ax.barh(y, values, left=left, color=color, edgecolor=SURFACE, linewidth=2, height=0.7, label=label)
        for yi, l, v in zip(y, left, values):
            if v >= 0.08:
                ax.text(l + v / 2, yi, f"{100 * v:.0f}%", ha="center", va="center", fontsize=7.5, color=TEXT_PRIMARY)
        left = [l + v for l, v in zip(left, values)]
    ax.set_yticks(y, labels, fontsize=8.5, color=TEXT_PRIMARY)
    ax.set_xlim(0, 1)
    ax.set_xlabel("share of runs (block x problem)", color=TEXT_SECONDARY, fontsize=9)
    ax.set_title("How each run ended (loop result, up to 5 rounds)", color=TEXT_PRIMARY, fontsize=11, loc="left")
    ax.legend(frameon=False, fontsize=8, loc="upper left", bbox_to_anchor=(0, -0.08 - 0.6 / len(labels)), ncol=3)
    fig.tight_layout()
    fig.savefig(path, dpi=160, facecolor=SURFACE)
    plt.close(fig)


def scoring_check_lines(conditions, corrections, rescored, plots):
    """Section 2.1: original checker scoring next to the rescoring that accepts UNSOLVABLE variants."""
    new_conditions = {(c["model"], c["feedback_mode"]): c for c in rescored["conditions"]}
    new_corrections = {(c["model"], c["feedback_mode"]): c for c in rescored["corrections"]}
    events = rescored["data"]["rescored"]
    words = defaultdict(int)
    for event in events:
        words[event["word"]] += 1
    count = lambda model, condition: sum(1 for e in events if e["model"] == model and e["condition"] == condition)  # noqa: E731
    reference_events = [e for e in events if e["condition"] == "reference"]
    lines = ["### 2.1 Scoring check: original vs rescored", "",
             "The checker counts an answer as UNSOLVABLE only if it starts with the word `UNSOLVABLE`. Some models "
             "write `UNSATISFIABLE`, misspell the word (`UNSOVABLE`, `UNSOVLABLE`, ...) or put it inside an opening "
             "`` " + FENCE + "turtle `` code fence; those answers were counted as invalid Turtle and the loop "
             "continued. *Rescored* treats them as UNSOLVABLE answers and cuts the run at that round, which is "
             "exactly where the loop would have stopped (Rule 8), so no rerun is needed. The main tables of this "
             "report use the original scoring; `*_rescored.csv` hold the rescored tables, `e4_rescored_rounds.csv` "
             "lists every rescored run.", "",
             f"Rescored runs: {len(events)} (reference: {len(reference_events)}). Words: "
             + (", ".join(f"`{w}` x{n}" for w, n in sorted(words.items(), key=lambda kv: -kv[1])) or "none") + ".", ""]
    rows = []
    for c in conditions:
        key = (c["model"], c["feedback_mode"])
        n, k = new_conditions.get(key), new_corrections.get(key)
        old_k = next((x for x in corrections if (x["model"], x["feedback_mode"]) == key), None)
        if n is None or k is None or old_k is None:
            continue
        arrow = lambda a, b: f"{a} -> {b}" if a != b else f"{a}"  # noqa: E731
        rows.append([f"`{c['model']}`", c["feedback_mode"], count(c["model"], c["feedback_mode"]),
                     arrow(fmt(c["btsr_reference"]), fmt(n["btsr_reference"])),
                     arrow(fmt(c["btsr_within_budget"]), fmt(n["btsr_within_budget"])),
                     arrow(fmt(c["gap_budget"]), fmt(n["gap_budget"])),
                     arrow(f"{c['solvable_solved']}/{c['solvable_n']}", f"{n['solvable_solved']}/{n['solvable_n']}"),
                     arrow(f"{c['unsolvable_identified']}/{c['unsolvable_n']}",
                           f"{n['unsolvable_identified']}/{n['unsolvable_n']}"),
                     arrow(f"{old_k['lc_within_budget']}/{old_k['lc_opportunities']}",
                           f"{k['lc_within_budget']}/{k['lc_opportunities']}"),
                     arrow(f"{old_k['sr_within_budget']}/{old_k['sr_opportunities']}",
                           f"{k['sr_within_budget']}/{k['sr_opportunities']}")])
    lines += [table(["Challenger", "Mode", "Rescored runs", "BTSR ref", "BTSR within budget", "Gap left",
                     "Solvable solved", "Unsolvable identified", "Logical correction", "Syntax recovery"], rows), ""]
    if plots:
        lines += ["![BTSR vs reference, rescored](e4_btsr_vs_reference_rescored.png)", ""]
    return lines


def write_report(data, runs, conditions, effects, difficulty, corrections, correction_effects, rules, out_dir,
                 plots, rescored=None, checker=None):
    s = data["settings"]
    lines = [f"# E4 - Time-matched feedback loop ({data['group_id']})", "",
             "Can a smaller model with the logic-constrained feedback loop match the single answer of "
             "`qwen3.5-122b-thinking` within the time that model needs for the same problem?", "",
             "## 1. Setup and data completeness", "",
             f"- Reference: {model_label(s['reference_model'])}, 1 round, request timeout {s['reference_timeout_s']} s",
             "- Challengers (model group): " + ", ".join(model_label(m) for m in s["challenger_models"]),
             f"- Feedback modes: {', '.join(m for m in MODE_ORDER if any(r['feedback_mode'] == m for r in runs))}; "
             f"at most {s['max_rounds']} rounds; budget = "
             f"reference {s['time_budget_basis']} time on the same problem in the same block",
             f"- Held-out cases ({len(data['case_ids'])}, seed {s['case_seed']}): {', '.join(data['case_ids'])}",
             "- Blocks: " + ", ".join(f"{b} ({data['block_status'].get(b)})" for b in data["blocks"]),
             f"- Challenger runs analysed: {len(runs)}; reference runs: {len(data['reference'])}; "
             f"incomplete runs left out: {len(data['incomplete'])}; logged errors: {len(data['errors'])}", ""]
    if data["errors"]:
        lines += ["Errors:", ""] + [f"- {k}: {v}" for k, v in sorted(data["errors"].items())] + [""]
    if data["truncated"]:
        per = defaultdict(lambda: [0, 0])
        for t in data["truncated"]:
            per[(t["model"], t["condition"])][0] += t["rounds"]
            per[(t["model"], t["condition"])][1] += 1
        lines += ["**Truncated empty replies.** These rounds hit the output-token limit (`finish_reason = length`) "
                  "and returned no text. The checker reads an empty reply as an empty graph and reports every "
                  "book, shelf and `:ParentTopic` link as missing; this analysis counts such a round as *no "
                  "parseable answer* instead (syntax-invalid, no rule violations). Outcomes are unchanged, but "
                  "these runs are syntax-recovery rather than logical-correction opportunities, and in the loop "
                  "the model received feedback about an answer it never gave.", "",
                  table(["Model", "Condition", "Empty truncated rounds", "Runs affected"],
                        [[f"`{m}`", c, n, r] for (m, c), (n, r) in sorted(per.items())]), ""]

    lines += ["## 2. Main result: within the reference time", "",
              "BTSR = 0.5 x (solvable solved rate + unsolvable identified rate), as in Liu Xi's baseline analysis. "
              "*Within budget* counts a success only if the successful round finished within the reference time "
              "(strict). Gap = BTSR(reference) - BTSR(challenger); because the reference answers in one round, "
              "Delta_G = G_1 - G_budget equals the challenger's accuracy gain. Gap closed = Delta_G / G_1 (only "
              "when the reference leads in round 1; above 100% means the challenger ended above the reference). "
              "CI: 95% stratified problem "
              "bootstrap of BTSR(challenger within budget) - BTSR(reference); descriptive only.", ""]
    rows = []
    for c in conditions:
        rows.append([model_label(c["model"], c["group"]), c["feedback_mode"], fmt(c["btsr_reference"]),
                     fmt(c["btsr1"]), fmt(c["btsr_within_budget"]), f"{c['accuracy_gain']:+.3f}",
                     fmt(c["gap_budget"]), fmt_pct(c["gap_closed"]), fmt(c["matched_reference"]),
                     fmt_ci(c["diff_vs_reference_ci_low"], c["diff_vs_reference_ci_high"]),
                     f"{c['wins']}/{c['ties']}/{c['losses']}",
                     f"{c['solvable_solved']}/{c['solvable_n']}", f"{c['unsolvable_identified']}/{c['unsolvable_n']}"])
    lines += [table(["Challenger", "Mode", "BTSR ref", "BTSR@1", "BTSR within budget", "Gain (Delta_G)",
                     "Gap left", "Gap closed", "Matched", "95% CI vs ref", "W/T/L vs ref",
                     "Solvable solved", "Unsolvable identified"], rows), ""]
    if plots:
        lines += ["![BTSR vs reference](e4_btsr_vs_reference.png)", ""]
    if rescored is not None:
        lines += scoring_check_lines(conditions, corrections, rescored, plots)
    lines += checker_value_lines(checker)

    lines += ["## 3. Logical correction and syntax recovery (focus of E4)", "",
              "Definitions follow Liu Xi's baseline analysis. **Logical correction**: solvable problem, round 1 is "
              "parseable Turtle with at least one rule violation, and a later round is a valid solution; only these "
              "corrections show the value of the KG/SHACL constraint feedback itself. **Syntax recovery**: round 1 "
              "is not parseable Turtle, a later answer is parseable and the task ends successfully; this is parser "
              "feedback, not constraint feedback. Counts are pooled over blocks; *within budget* also requires the "
              "successful round to finish within the reference time. `minimal` tells the model only that the answer "
              "is invalid, so a logical correction under `minimal` is found without constraint information.", "",
              "### 3.1 Rates", ""]
    lines += [table(["Challenger", "Mode", "Logical correction (any)", "within budget", "median round",
                     "partial progress", "gave up (false UNSOLVABLE)", "Syntax recovery (any)", "within budget",
                     "parseable later", "median round"],
                    [[model_label(c["model"], c["group"]), c["feedback_mode"],
                      f"{c['lc_successes']}/{c['lc_opportunities']} ({fmt_pct(c['lc_rate'])})",
                      f"{c['lc_within_budget']}/{c['lc_opportunities']} ({fmt_pct(c['lc_rate_within_budget'])})",
                      fmt(c["lc_median_round"], 1), c["lc_partial_progress"], c["lc_gave_up"],
                      f"{c['sr_successes']}/{c['sr_opportunities']} ({fmt_pct(c['sr_rate'])})",
                      f"{c['sr_within_budget']}/{c['sr_opportunities']} ({fmt_pct(c['sr_rate_within_budget'])})",
                      c["sr_parseable_later"], fmt(c["sr_median_round"], 1)] for c in corrections]), "",
              "Partial progress = a logical-correction opportunity that was not corrected but ended with fewer "
              "violations than in round 1.", ""]
    if plots:
        lines += ["![Corrections](e4_correction_rates.png)", ""]
    lines += ["### 3.2 Constraint information vs retrying (mode pairs)", "",
              "Differences of the within-budget rates. A positive logical-correction difference means the named "
              "violations helped beyond simply being told to try again.", ""]
    lines += [table(["Challenger", "Comparison", "Logical correction difference", "counts", "Syntax recovery difference",
                     "counts"],
                    [[f"`{e['model']}`", e["comparison"],
                      "N/A" if e["lc_rate_difference"] is None else f"{e['lc_rate_difference']:+.2f}", e["lc_counts"],
                      "N/A" if e["sr_rate_difference"] is None else f"{e['sr_rate_difference']:+.2f}", e["sr_counts"]]
                     for e in correction_effects]), ""]
    compared = corrections
    pooled_rows = []
    for mode in [m for m in MODE_ORDER if any(c["feedback_mode"] == m for c in compared)]:
        mine = [c for c in compared if c["feedback_mode"] == mode]
        lc_n, lc_k = sum(c["lc_opportunities"] for c in mine), sum(c["lc_within_budget"] for c in mine)
        sr_n, sr_k = sum(c["sr_opportunities"] for c in mine), sum(c["sr_within_budget"] for c in mine)
        pooled_rows.append([mode, f"{lc_k}/{lc_n} ({fmt_pct(rate(lc_k, lc_n))})",
                            f"{sr_k}/{sr_n} ({fmt_pct(rate(sr_k, sr_n))})"])
    if pooled_rows:
        lines += ["Pooled over all challengers (within budget):", "",
                  table(["Mode", "Logical correction", "Syntax recovery"], pooled_rows), ""]
    lines += ["### 3.3 Which rules were corrected", "",
              "All challengers pooled: logical-correction opportunities whose round 1 violated the rule, and how many "
              "of them ended with a valid solution within the budget (one run can violate several rules). Per "
              "challenger: `e4_rules.csv`.", ""]
    pooled = [r for r in rules if r["model"] == "all challengers"]
    lines += [table(["Mode", "Rule", "Opportunities with this rule", "Corrected within budget"],
                    [[r["feedback_mode"], r["rule"], r["opportunities"],
                      f"{r['corrected_within_budget']} ({fmt_pct(r['rate'])})"] for r in pooled]) if pooled
              else "No logical-correction opportunities.", ""]
    lines += ["### 3.4 BTSR difference between the modes", "",
              "BTSR within budget of the left mode minus the right mode on the same blocks and problems; the round-1 "
              "difference (same prompt in both modes) shows the sampling noise.", ""]
    lines += [table(["Challenger", "Comparison", "Pairs", "Difference", "95% CI", "Round-1 difference (noise)"],
                    [[f"`{e['model']}`", e["comparison"], e["pairs"], f"{e['btsr_budget_difference']:+.3f}",
                      fmt_ci(e["ci_low"], e["ci_high"]), f"{e['round1_difference']:+.3f}"] for e in effects]), ""]

    lines += ["## 4. Other feedback behaviour (Liu Xi's definitions, pooled over blocks)", "",
              "Recovery rate uses first-round failures as denominator; logical correction uses parseable but "
              "rule-violating first answers to solvable problems; syntax recovery uses invalid first Turtle answers. "
              "Only logical corrections show the value of the KG/SHACL constraint feedback itself.", ""]
    lines += [table(["Challenger", "Mode", "Recovery", "Logical correction", "Syntax recovery", "False UNSOLVABLE",
                     "Persistent failure", "New-violation rounds", "Syntax validity", "MRTC", "Non-convergence"],
                    [[f"`{c['model']}`", c["feedback_mode"],
                      f"{fmt_pct(c['feedback_recovery_rate'])} ({c['recovered']}/{c['initial_failures']})",
                      f"{fmt_pct(c['logical_correction_rate'])} ({c['logical_corrections']}/"
                      f"{c['logical_correction_opportunities']})",
                      f"{fmt_pct(c['syntax_recovery_rate'])} ({c['syntax_recoveries']}/"
                      f"{c['syntax_recovery_opportunities']})",
                      fmt_pct(c["false_unsolvable_rate"]), fmt_pct(c["persistent_failure_rate"]),
                      f"{fmt_pct(c['new_violation_round_rate'])} ({c['new_violation_rounds']}/{c['feedback_rounds']})",
                      fmt_pct(c["syntax_valid_rate"]), fmt(c["mrtc"], 2), fmt_pct(c["non_convergence_rate"])]
                     for c in conditions]), ""]
    if plots:
        lines += ["![Outcome types](e4_outcome_types.png)", ""]

    lines += ["## 5. Time and tokens", "",
              "Time ratio = challenger end-to-end problem time / reference end-to-end problem time (median over "
              "runs). Budget stops = runs that ended because the budget was used up before round "
              f"{s['max_rounds']}. Late successes = successes after the budget (counted only within K).", ""]
    lines += [table(["Challenger", "Mode", "Mean rounds", "Median time ratio", "Mean problem s", "Budget stops",
                     "Late successes", "Completion-token ratio"],
                    [[f"`{c['model']}`", c["feedback_mode"], fmt(c["mean_rounds"], 2), fmt(c["median_time_ratio"], 3),
                      fmt(c["mean_problem_seconds"], 1), f"{c['stopped_by_budget']}/{c['runs']}",
                      c["late_successes"], fmt(c["token_ratio"], 2)] for c in conditions]), ""]
    if plots:
        lines += ["![Anytime curve](e4_anytime_curve.png)", ""]

    lines += ["## 6. By difficulty (successes within budget / runs)", ""]
    pivot = defaultdict(dict)
    for r in difficulty:
        pivot[(r["model"], r["feedback_mode"])][r["difficulty"]] = f"{r['successes']}/{r['runs']}"
    lines += [table(["Model", "Mode", *DIFFICULTIES],
                    [[f"`{m}`", mode, *[v.get(d, "-") for d in DIFFICULTIES]] for (m, mode), v in pivot.items()]), ""]

    lines += ["## 7. Reading notes", "",
              "- Pilot-scale data: 12 problems per block. One problem changes a per-block success rate by "
              "1/6 within the solvable or unsolvable half; intervals are descriptive, not significance tests.",
              "- An UNSOLVABLE answer ends the loop (Rule 8), so a model that gives up in round 1 gets no feedback "
              "and its feedback modes can only differ by sampling noise.",
              "- If the challengers' rounds are much faster than the reference, the budget rarely binds; the "
              "comparison is then 'full loop vs single answer' and the anytime curve shows how much of the "
              "reference time was actually needed.",
              "- Size labels are service aliases and family/version differ between models, so these results do "
              "not isolate a parameter-count effect.", "",
              "Reproduce: `python loop_pipeline/experiments/e4_analysis.py --group " + data["group_id"] + "`"]
    (out_dir / "report.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def compute(data):
    """All tables of one scoring."""
    runs = run_rows(data)
    corrections = correction_rows(runs)
    effects = mode_effect_rows(runs)
    return {"data": data, "runs": runs, "conditions": condition_rows(runs), "effects": effects,
            "difficulty": difficulty_rows(runs), "anytime": anytime_rows(runs), "corrections": corrections,
            "correction_effects": correction_effect_rows(corrections), "rules": rule_rows(runs),
            "checker_value": checker_value_rows(runs, effects)}


def analyse(results_dir=RESULTS_DIR, group_id=None, analysis_dir=ANALYSIS_DIR, plots=True):
    original = load_group(results_dir, group_id, "original")
    if not run_rows(original):
        raise SystemExit(f"Group {original['group_id']}: no complete challenger runs with a reference yet.")
    results = {"original": compute(original),
               "rescored": compute(load_group(results_dir, original["group_id"], "rescored"))}
    out_dir = Path(analysis_dir) / f"{original['group_id']}_time_budget"
    out_dir.mkdir(parents=True, exist_ok=True)
    for scoring, r in results.items():
        suffix = "" if scoring == "original" else "_rescored"
        for name in ("runs", "conditions", "effects", "difficulty", "anytime", "corrections", "correction_effects",
                     "rules", "checker_value"):
            if name == "checker_value" and not r[name]:
                continue   # no blind runs in this group
            file_name = "mode_effects" if name == "effects" else name
            write_csv(r[name], out_dir / f"e4_{file_name}{suffix}.csv")
    write_csv(results["rescored"]["data"]["rescored"], out_dir / "e4_rescored_rounds.csv")
    write_csv(results["original"]["data"]["truncated"], out_dir / "e4_truncated_rounds.csv")
    r = results["original"]
    if plots:
        plot_btsr(r["conditions"], out_dir / "e4_btsr_vs_reference.png")
        plot_btsr(results["rescored"]["conditions"], out_dir / "e4_btsr_vs_reference_rescored.png",
                  title_suffix=" (rescored: UNSOLVABLE variants accepted)")
        plot_anytime(r["anytime"], r["conditions"], out_dir / "e4_anytime_curve.png")
        plot_outcomes(r["runs"], r["conditions"], out_dir / "e4_outcome_types.png")
        plot_corrections(r["corrections"], out_dir / "e4_correction_rates.png")
    write_report(r["data"], r["runs"], r["conditions"], r["effects"], r["difficulty"], r["corrections"],
                 r["correction_effects"], r["rules"], out_dir, plots, rescored=results["rescored"],
                 checker=r["checker_value"])
    print(f"E4 analysis of group {original['group_id']} written to {out_dir}")
    return out_dir


def main(argv=None):
    parser = argparse.ArgumentParser(description="Analyse an E4 group (time-matched feedback loop).")
    parser.add_argument("--group", default=None, help="E4 group id (default: the latest group)")
    parser.add_argument("--results-dir", default=str(RESULTS_DIR))
    parser.add_argument("--analysis-dir", default=str(ANALYSIS_DIR))
    parser.add_argument("--no-plots", action="store_true", help="skip the PNG figures (no matplotlib needed)")
    args = parser.parse_args(argv)
    return analyse(args.results_dir, args.group, args.analysis_dir, plots=not args.no_plots)


if __name__ == "__main__":
    main()
