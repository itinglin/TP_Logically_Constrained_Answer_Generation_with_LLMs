#!/usr/bin/env python3
"""E4-H analysis: Q1 (where the loop helps), Q2 (can smaller models match the reference on hard problems)
and Q3 (where the gains come from, and whether the edits follow the logical feedback).

The three questions build on each other:
    Q1  From an earlier E4 group with all difficulties (--q1-group, no new runs): round-1 success and
        success within the budget per difficulty. Easy/Medium leave little room (round 1 is mostly right
        already), so the main comparison uses Hard problems only.
    Q2  From the E4-H group (30 new Hard problems, one block, detailed feedback, consistency = "shacl"):
        BTSR within the reference time vs the reference's single answer (e4_analysis definitions).
    Q3  (a) Gain sources: every round-1 failure that ends in a success within the budget is classified as
            logical correction, syntax recovery, late UNSOLVABLE or other; round-1 successes that were
            only reached after the budget are losses. The BTSR contributions add up exactly to
            BTSR within budget - BTSR@1.
            Logical corrections are split by the round-1 violations: *assignment* (a placement rule,
            Rules 2-7, is violated) or *graph completeness* (only Rule 1, the topic hierarchy / Rule 9 or the
            book and shelf consistency checks: the graph omits or misstates given facts, the placements
            may already be valid). Only assignment corrections say something about assignment reasoning.
        (b) Edit locality: for every round k -> k+1 transition that starts from a parseable answer with
            SHACL violations (Rules 1-9 and the consistency checks; same definition as a logical-correction
            opportunity) on a solvable problem, the books whose shelf changed are compared
            with the books the violations point to ("flagged": named in a violation, or placed on a shelf
            named in a violation). If the model used the logical-correction information, changed books are
            flagged far more often than if the same number of books had been moved at random
            (chance = flagged / all books). A permutation test gives the one-sided p-value; p_exact is
            the same test computed exactly (sum of independent hypergeometric counts). Subsets restricted
            to transitions with assignment violations show whether the placement edits follow the feedback.
            Also reported: the share of flagged violations that are gone in round k+1 and the rule
            violations that are new in round k+1.

Only the Turtle placements (ex:storedOn) and the logged violations are used; no new checker calls.

Output: loop_pipeline/analysis/{group_id}_gain_sources/
    report.md                    Q1-Q3 tables with short explanations
    q1_difficulty.csv            (with --q1-group) success per difficulty and mode in the earlier group
    q2_conditions.csv            BTSR vs reference per challenger (original and rescored scoring)
    q3_gain_sources.csv          gain types and BTSR contributions per challenger (+ _rescored.csv)
    q3_edit_transitions.csv      one row per round transition (edit locality)
    q3_edit_locality.csv         pooled edit locality per challenger and in total

Run from the repository root:
    python loop_pipeline/experiments/e4_gain_sources.py --group <E4-H group id> --q1-group 2026-11-07_2356_e4
"""

from __future__ import annotations

import argparse
import math
import random
import re
import statistics
import sys
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
LOOP_PIPELINE = HERE.parent
ROOT = LOOP_PIPELINE.parent
for path in (HERE, LOOP_PIPELINE, ROOT):
    if str(path) not in sys.path:
        sys.path.append(str(path))

import e4_analysis as A  # noqa: E402  (loading, run rows, BTSR and formatting helpers of the E4 analysis)

BOOK_ID = re.compile(r"\bB\d+\b")
SHELF_ID = re.compile(r"\bS\d+\b")
PERMUTATIONS = 10_000
PERMUTATION_SEED = 0
GAIN_TYPES = ("logical_correction", "syntax_recovery", "late_unsolvable", "other")
# Placement rules (where books are put). Every other rule violation (Rule 1, Rule 9 / Topic Hierarchy
# Consistency, Book / Shelf Consistency, Given facts) is about an incomplete or wrong copy of given facts.
ASSIGNMENT_RULES = frozenset({"Rule 2", "Rule 3", "Rule 4", "Rule 5", "Rule 6", "Rule 7"})
CORRECTION_KINDS = ("assignment", "completeness")


def violation_class(rules):
    """'assignment' if a placement rule (Rules 2-7) is among the rules, else 'completeness'."""
    return "assignment" if set(rules) & ASSIGNMENT_RULES else "completeness"


def run_class(run):
    """Violation class of a run's round-1 answer (None if round 1 had no rule violation)."""
    rules = (run["_rounds"][0].get("by_rule") or {}).keys()
    return violation_class(rules) if rules else None


# ---------------------------------------------------------------- Q1: difficulty (earlier group)

def q1_rows(runs, modes=("detailed",)):
    """Round-1 success and success within the budget per feedback mode x difficulty (pooled challengers)."""
    cells = defaultdict(list)
    for r in runs:
        if modes and r["feedback_mode"] not in modes:
            continue
        cells[(r["feedback_mode"], r["difficulty"])].append(r)
    rows = []
    for (mode, difficulty), rs in sorted(cells.items(), key=lambda kv: (
            A.MODE_ORDER.index(kv[0][0]) if kv[0][0] in A.MODE_ORDER else 9, A.DIFFICULTIES.index(kv[0][1]))):
        n = len(rs)
        r1 = sum(r["success_round1"] for r in rs)
        wb = sum(r["success_within_budget"] for r in rs)
        rows.append({"feedback_mode": mode, "difficulty": difficulty, "runs": n,
                     "success_round1": r1, "success_within_budget": wb, "gain": wb - r1,
                     "round1_rate": A.rate(r1, n), "within_budget_rate": A.rate(wb, n),
                     "logical_corrections": sum(r["lc_within_budget"] for r in rs),
                     "logical_opportunities": sum(r["lc_opportunity"] for r in rs)})
    return rows


def q1_reference_rows(data):
    by_difficulty = defaultdict(list)
    for (_, case), row in data["reference"].items():
        by_difficulty[row["difficulty"]].append(A.LX.is_success(row))
    return {d: (sum(v), len(v)) for d, v in by_difficulty.items()}


# ---------------------------------------------------------------- Q3a: gain sources

def gain_type(run):
    """Type of a run that failed in round 1 and succeeded within the budget (None otherwise)."""
    if run["success_round1"] or not run["success_within_budget"]:
        return None
    if run["lc_within_budget"]:
        return "logical_correction"
    if run["sr_within_budget"]:
        return "syntax_recovery"
    first = run["_rounds"][0]
    if not run["expected_solvable"] and first.get("syntax_valid") == 1 and not first.get("unsolvable"):
        return "late_unsolvable"   # round 1 tried a solution, a later round said UNSOLVABLE (correctly)
    return "other"


def gain_rows(runs):
    """Per challenger x mode (and pooled): gain counts and their exact BTSR contributions."""
    groups = defaultdict(list)
    for r in runs:
        groups[(r["model"], r["feedback_mode"])].append(r)
        groups[("all challengers", r["feedback_mode"])].append(r)
    rows = []
    for (model, mode), rs in groups.items():
        ns = sum(r["expected_solvable"] for r in rs)
        nu = len(rs) - ns
        weight = lambda r: 0.5 / (ns if r["expected_solvable"] else nu)  # noqa: E731  (BTSR weight of one run)
        row = {"model": model, "feedback_mode": mode, "runs": len(rs), "solvable_n": ns, "unsolvable_n": nu}
        for kind in GAIN_TYPES:
            hits = [r for r in rs if gain_type(r) == kind]
            row[kind] = len(hits)
            row[f"{kind}_btsr"] = sum(weight(r) for r in hits)
        lost = [r for r in rs if r["success_round1"] and not r["success_within_budget"]]
        row["lost_round1_success"] = len(lost)
        row["lost_btsr"] = -sum(weight(r) for r in lost)
        row["btsr1"] = A.balanced(rs, "success_round1")
        row["btsr_within_budget"] = A.balanced(rs, "success_within_budget")
        row["btsr_gain"] = (row["btsr_within_budget"] - row["btsr1"]
                            if row["btsr1"] is not None and row["btsr_within_budget"] is not None else None)
        row["lc_opportunities"] = sum(r["lc_opportunity"] for r in rs)
        row["lc_rate_within_budget"] = A.rate(row["logical_correction"], row["lc_opportunities"])
        for kind in CORRECTION_KINDS:
            row[f"{kind}_correction"] = sum(1 for r in rs if gain_type(r) == "logical_correction"
                                            and run_class(r) == kind)
            row[f"{kind}_opportunities"] = sum(1 for r in rs if r["lc_opportunity"] and run_class(r) == kind)
        row["sr_opportunities"] = sum(r["sr_opportunity"] for r in rs)
        row["sr_rate_within_budget"] = A.rate(row["syntax_recovery"], row["sr_opportunities"])
        gains = sum(row[k] for k in GAIN_TYPES)
        row["logical_share_of_gains"] = A.rate(row["logical_correction"], gains)
        rows.append(row)
    order = lambda r: (r["model"] == "all challengers", r["model"])  # noqa: E731
    return sorted(rows, key=order)


# ---------------------------------------------------------------- Q3b: edit locality

def assignment(placements):
    """{book: frozenset(shelves)} from a set of (book, shelf) placements."""
    shelves = defaultdict(set)
    for book, shelf in placements:
        shelves[book].add(shelf)
    return {book: frozenset(s) for book, s in shelves.items()}


def rule_violations(row):
    """SHACL violations of a round (Rules 1-9 and the consistency checks); Turtle syntax errors are excluded."""
    return [v for v in (row.get("violations") or [])
            if v.get("source") != "parse" and v.get("rule") != "Turtle syntax"]


def violation_key(v):
    """Identity of a rule violation across rounds: the rule and the entities it names."""
    text = " ".join([v.get("message") or "", v.get("focus") or "", " ".join(map(str, v.get("values") or []))])
    return (v["rule"], tuple(sorted(set(BOOK_ID.findall(text)) | set(SHELF_ID.findall(text)))))


def flagged_books(violations, before):
    """Books a violation points to: named in it, or placed (in this round) on a shelf named in it."""
    books, shelves = set(), set()
    for v in violations:
        text = " ".join([v.get("message") or "", v.get("focus") or "", " ".join(map(str, v.get("values") or []))])
        books |= set(BOOK_ID.findall(text))
        shelves |= set(SHELF_ID.findall(text))
    books |= {book for book, on in before.items() if on & shelves}
    return books


def transition_rows(runs, data):
    """One row per round transition k -> k+1 that starts from a rule-violating parseable answer."""
    rows = []
    for run in runs:
        if not run["expected_solvable"]:
            continue
        answers_dir = data["answers_dir"][(run["block"], run["feedback_mode"], run["model"], run["case_id"])]
        rounds = run["_rounds"]
        for k in range(len(rounds) - 1):
            now, nxt = rounds[k], rounds[k + 1]
            violations = rule_violations(now)
            if now.get("syntax_valid") != 1 or now.get("unsolvable") or not violations:
                continue
            p_now, p_next = A.answer_key(now, answers_dir), A.answer_key(nxt, answers_dir)
            if not isinstance(p_now, frozenset) or not isinstance(p_next, frozenset):
                continue   # the next round is UNSOLVABLE or unparseable: no placements to compare
            before, after = assignment(p_now), assignment(p_next)
            universe = set(before) | set(after)
            flagged = flagged_books(violations, before) & universe
            changed = {b for b in universe if before.get(b) != after.get(b)}
            keys_now = {violation_key(v) for v in violations}
            keys_next = {violation_key(v) for v in rule_violations(nxt)}
            rows.append({
                "block": run["block"], "case_id": run["case_id"], "model": run["model"],
                "feedback_mode": run["feedback_mode"], "round": now["round"],
                "run_logical_correction": bool(run["lc_within_budget"]),
                "next_round_valid": A.round_success(nxt),
                "books": len(universe), "flagged": len(flagged), "changed": len(changed),
                "changed_flagged": len(changed & flagged),
                "precision": A.rate(len(changed & flagged), len(changed)),
                "chance": A.rate(len(flagged), len(universe)),
                "recall": A.rate(len(changed & flagged), len(flagged)),
                "violations": len(keys_now), "violations_resolved": len(keys_now - keys_next),
                "violations_new": len(keys_next - keys_now),
                "rules": ";".join(sorted({v["rule"] for v in violations})),
                "violation_class": violation_class({v["rule"] for v in violations}),
            })
    return rows


def permutation_p(transitions, resamples=PERMUTATIONS, seed=PERMUTATION_SEED):
    """One-sided p-value: P(random edits of the same size hit flagged books at least as often as observed)."""
    moved = [t for t in transitions if t["changed"] > 0]
    if not moved:
        return None
    observed = sum(t["changed_flagged"] for t in moved)
    rng = random.Random(seed)
    population = [(list(range(t["books"])), t["flagged"], t["changed"]) for t in moved]
    at_least = 0
    for _ in range(resamples):
        hits = 0
        for books, flagged, changed in population:
            hits += sum(1 for b in rng.sample(books, changed) if b < flagged)   # books 0..flagged-1 are flagged
        at_least += hits >= observed
    return (at_least + 1) / (resamples + 1)


def exact_p(transitions):
    """Exact one-sided p-value of the same test: the flagged hits of random edits are independent
    hypergeometric counts per transition; P(their sum >= observed)."""
    moved = [t for t in transitions if t["changed"] > 0]
    if not moved:
        return None
    observed = sum(t["changed_flagged"] for t in moved)
    dist = [1.0]
    for t in moved:
        n_all, n_flag, n_moved = t["books"], t["flagged"], t["changed"]
        hyper = [math.comb(n_flag, k) * math.comb(n_all - n_flag, n_moved - k) / math.comb(n_all, n_moved)
                 for k in range(n_moved + 1)]
        new = [0.0] * (len(dist) + len(hyper) - 1)
        for i, a in enumerate(dist):
            for j, b in enumerate(hyper):
                new[i + j] += a * b
        dist = new
    return min(1.0, sum(dist[observed:]))


LOCALITY_SUBSETS = (
    ("all transitions", lambda t: True),
    ("runs with a logical correction", lambda t: t["run_logical_correction"]),
    ("assignment violations", lambda t: t["violation_class"] == "assignment"),
    ("assignment violations, runs with a logical correction",
     lambda t: t["violation_class"] == "assignment" and t["run_logical_correction"]),
)


def locality_rows(transitions, resamples=PERMUTATIONS):
    """Pooled edit locality per challenger x mode and per subset (LOCALITY_SUBSETS)."""
    groups = defaultdict(list)
    for t in transitions:
        for model in (t["model"], "all challengers"):
            for subset, keep in LOCALITY_SUBSETS:
                if keep(t):
                    groups[(model, t["feedback_mode"], subset)].append(t)
    rows = []
    for (model, mode, subset), ts in groups.items():
        moved = [t for t in ts if t["changed"] > 0]
        changed = sum(t["changed"] for t in moved)
        hits = sum(t["changed_flagged"] for t in moved)
        expected = sum(t["changed"] * (t["chance"] or 0.0) for t in moved)
        violations = sum(t["violations"] for t in ts)
        rows.append({
            "model": model, "feedback_mode": mode, "subset": subset, "transitions": len(ts),
            "unchanged_transitions": len(ts) - len(moved), "changed_books": changed,
            "changed_flagged": hits, "precision": A.rate(hits, changed),
            "chance": expected / changed if changed else None,
            "lift": (hits / expected) if expected else None,
            "mean_share_changed": statistics.mean(t["changed"] / t["books"] for t in ts if t["books"]) if ts else None,
            "violations": violations, "resolved_share": A.rate(sum(t["violations_resolved"] for t in ts), violations),
            "new_per_transition": (sum(t["violations_new"] for t in ts) / len(ts)) if ts else None,
            "p_value": permutation_p(ts, resamples),
            "p_exact": exact_p(ts),
        })
    subset_order = [s for s, _ in LOCALITY_SUBSETS]
    return sorted(rows, key=lambda r: (r["model"] == "all challengers", r["model"],
                                       subset_order.index(r["subset"])))


# ---------------------------------------------------------------- report

def pct(value):
    return A.fmt_pct(value)


def q1_lines(q1, reference):
    lines = ["## Q1 - On which problems does the correction loop help?", "",
             "Earlier E4 group (all difficulties, no new runs). Successes over all challengers and blocks: "
             "round 1 -> within the reference time. Easy/Medium are mostly solved in round 1 already, so they "
             "leave little room for the loop; the gain is concentrated on Hard problems.", ""]
    refs = " | ".join(f"{d}: {reference[d][0]}/{reference[d][1]}" for d in A.DIFFICULTIES if d in reference)
    lines.append(f"Reference (1 round): {refs}")
    lines.append("")
    lines.append(A.table(["Mode", "Difficulty", "Runs", "Round 1", "Within budget", "Gain", "Logical corrections"],
                     [[r["feedback_mode"], r["difficulty"], r["runs"],
                       f"{r['success_round1']} ({pct(r['round1_rate'])})",
                       f"{r['success_within_budget']} ({pct(r['within_budget_rate'])})", f"{r['gain']:+d}",
                       f"{r['logical_corrections']}/{r['logical_opportunities']}"] for r in q1]))
    return lines + [""]


def q2_lines(conditions, rescored):
    by_key = {(r["model"], r["feedback_mode"]): r for r in rescored}
    rows = []
    for r in conditions:
        rr = by_key.get((r["model"], r["feedback_mode"]), {})
        rows.append([A.model_label(r["model"], r["group"]), r["feedback_mode"], A.fmt(r["btsr_reference"]),
                     A.fmt(r["btsr1"]), A.fmt(r["btsr_within_budget"]), A.fmt(rr.get("btsr_within_budget")),
                     A.fmt_ci(r["diff_vs_reference_ci_low"], r["diff_vs_reference_ci_high"]),
                     "yes" if r["matched_reference"] else "no",
                     f"{r['solvable_solved']}/{r['solvable_n']}", f"{r['unsolvable_identified']}/{r['unsolvable_n']}",
                     A.fmt(r["median_time_ratio"], 2), f"{r['stopped_by_budget']}/{r['runs']}"])
    return ["## Q2 - Can smaller models match the reference within its time on hard problems?", "",
            "BTSR = 0.5 x (solvable solved rate + unsolvable identified rate). *Within budget*: the successful "
            "round finished within the reference's time on the same problem. *Rescored*: UNSOLVABLE variants "
            "(UNSATISFIABLE, misspellings) accepted. CI: 95% stratified bootstrap of challenger - reference.", "",
            A.table(["Challenger", "Mode", "BTSR ref", "BTSR@1", "BTSR within budget", "rescored",
                      "95% CI vs ref", "Matched", "Solvable solved", "Unsolvable identified",
                      "Median time ratio", "Budget stops"], rows), ""]


def gain_table(gains):
    rows = [[f"`{r['model']}`" if r["model"] != "all challengers" else "**all challengers**", r["feedback_mode"],
               f"{r['logical_correction']}/{r['lc_opportunities']} ({pct(r['lc_rate_within_budget'])})",
               f"{r['assignment_correction']}/{r['assignment_opportunities']}",
               f"{r['completeness_correction']}/{r['completeness_opportunities']}",
               f"{r['syntax_recovery']}/{r['sr_opportunities']} ({pct(r['sr_rate_within_budget'])})",
               r["late_unsolvable"], r["other"], r["lost_round1_success"], pct(r["logical_share_of_gains"]),
               f"{r['logical_correction_btsr']:+.3f}", f"{r['syntax_recovery_btsr']:+.3f}",
               f"{r['late_unsolvable_btsr'] + r['other_btsr']:+.3f}", f"{r['lost_btsr']:+.3f}",
               A.fmt(r["btsr_gain"])] for r in gains]
    return A.table(["Challenger", "Mode", "Logical correction", "of which assignment", "of which graph completeness",
                    "Syntax recovery", "Late UNSOLVABLE", "Other",
                    "Lost", "Logical share of gains", "BTSR logical", "BTSR syntax", "BTSR other", "BTSR lost",
                    "BTSR gain"], rows)


def q3_lines(gains, locality, resamples=PERMUTATIONS, gains_rescored=None):
    l_rows = [[f"`{r['model']}`" if r["model"] != "all challengers" else "**all challengers**", r["feedback_mode"],
               r["subset"], r["transitions"], r["unchanged_transitions"],
               f"{r['changed_flagged']}/{r['changed_books']} ({pct(r['precision'])})", pct(r["chance"]),
               A.fmt(r["lift"], 2), A.fmt(r["p_value"], 4), A.fmt(r["p_exact"], 4), pct(r["mean_share_changed"]),
               pct(r["resolved_share"]), A.fmt(r["new_per_transition"], 2)] for r in locality]
    return ["## Q3 - Where do the gains come from?", "",
            "### Q3a - Gain sources", "",
            "Runs that failed in round 1 and succeeded within the budget, by type. *Logical correction*: solvable, "
            "round 1 parseable with rule violations, later valid; split into *assignment* (round 1 violates a "
            "placement rule, Rules 2-7) and *graph completeness* (round 1 only omits or misstates given facts: Rule 1, "
            "topic hierarchy / Rule 9, book or shelf consistency; the placements may already be valid). Only "
            "assignment corrections bear on assignment reasoning. *Syntax recovery*: round 1 not parseable, later "
            "success. *Late UNSOLVABLE*: unsolvable, round 1 tried a solution, a later round answered UNSOLVABLE. "
            "*Lost*: round-1 success that only finished after the budget. The BTSR columns add up to the BTSR gain "
            "(within budget - round 1).", "",
            gain_table(gains), "",
            *([] if not gains_rescored else [
                "**Rescored** (UNSOLVABLE variants such as UNSATISFIABLE or misspellings accepted as UNSOLVABLE, run "
                "cut at that round; see e4_analysis.py). A run whose only problem was the misspelled final word then "
                "counts as a round-1 success, so it no longer appears as a syntax recovery.", "",
                gain_table(gains_rescored), ""]),
            "### Q3b - Do the edits follow the logical-correction information?", "",
            "Round transitions k -> k+1 on solvable problems that start from a parseable answer with SHACL "
            "violations (Rules 1-9 and consistency checks) and end in a parseable answer. *Flagged* books are named in a violation or "
            "stand on a shelf named in one. *Precision*: changed books that were flagged. *Chance*: expected "
            "precision if the same number of books had been moved at random. *Lift* = precision / chance; "
            f"*p*: one-sided permutation test ({resamples} resamples); *p exact*: the same test computed "
            "exactly. *Assignment violations*: transitions whose round-k answer violates a placement rule "
            "(Rules 2-7). *Resolved*: share of the round-k "
            "rule violations that are gone in round k+1; *new*: rule violations per transition that were not "
            "there before. *Unchanged*: the next answer keeps every placement (e.g. it only adds missing "
            ":ParentTopic links or facts).", "",
            A.table(["Challenger", "Mode", "Subset", "Transitions", "Unchanged", "Changed books flagged",
                      "Chance", "Lift", "p", "p exact", "Books changed (mean share)", "Violations resolved",
                      "New violations"], l_rows), "",
            "Reading: a lift clearly above 1 (small p) means the model moved the books the violations point to, "
            "not random ones, i.e. it used the logical-correction information. A small mean share of changed "
            "books means local repairs rather than rewrites.", ""]


def write_report(out_dir, group_id, q1_group, q1, reference, conditions, rescored, gains, locality, data,
                 resamples=PERMUTATIONS, gains_rescored=None):
    lines = [f"# E4-H - correction loop on hard problems ({group_id})", "",
             f"Challengers: {', '.join(data['settings'].get('challenger_models', []))}; reference "
             f"{data['settings'].get('reference_model')}; modes {', '.join(data['settings'].get('feedback_modes', []))}; "
             f"blocks {data['blocks']}; consistency {data['settings'].get('consistency', 'python')}; "
             f"{len(data['case_ids'])} problems.", ""]
    if q1 is not None:
        lines += [f"Q1 uses group {q1_group}.", ""] + q1_lines(q1, reference)
    lines += q2_lines(conditions, rescored) + q3_lines(gains, locality, resamples, gains_rescored)
    lines += ["Reproduce: `python loop_pipeline/experiments/e4_gain_sources.py --group "
              f"{group_id}" + (f" --q1-group {q1_group}`" if q1_group else "`")]
    (out_dir / "report.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


# ---------------------------------------------------------------- main

def strip(rows):
    return [{k: v for k, v in r.items() if not k.startswith("_")} for r in rows]


def analyse(results_dir=A.RESULTS_DIR, group_id=None, q1_group=None, analysis_dir=A.ANALYSIS_DIR,
            resamples=PERMUTATIONS, q1_modes=("detailed",)):
    data = A.load_group(results_dir, group_id, "original")
    runs = A.run_rows(data)
    if not runs:
        raise SystemExit(f"Group {data['group_id']}: no complete challenger runs with a reference yet.")
    conditions = A.condition_rows(runs)
    runs_rescored = A.run_rows(A.load_group(results_dir, data["group_id"], "rescored"))
    rescored = A.condition_rows(runs_rescored)
    gains = gain_rows(runs)
    gains_rescored = gain_rows(runs_rescored)
    transitions = transition_rows(runs, data)
    locality = locality_rows(transitions, resamples)
    q1 = reference = None
    if q1_group:
        old = A.load_group(results_dir, q1_group, "original")
        q1, reference = q1_rows(A.run_rows(old), q1_modes), q1_reference_rows(old)
    out_dir = Path(analysis_dir) / f"{data['group_id']}_gain_sources"
    out_dir.mkdir(parents=True, exist_ok=True)
    if q1 is not None:
        A.write_csv(q1, out_dir / "q1_difficulty.csv")
    A.write_csv(strip(conditions), out_dir / "q2_conditions.csv")
    A.write_csv(gains, out_dir / "q3_gain_sources.csv")
    A.write_csv(gains_rescored, out_dir / "q3_gain_sources_rescored.csv")
    A.write_csv(transitions, out_dir / "q3_edit_transitions.csv")
    A.write_csv(locality, out_dir / "q3_edit_locality.csv")
    write_report(out_dir, data["group_id"], q1_group, q1, reference, conditions, rescored, gains, locality, data,
                 resamples, gains_rescored)
    print(f"E4-H analysis of group {data['group_id']} written to {out_dir}")
    return out_dir


def main(argv=None):
    parser = argparse.ArgumentParser(description="E4-H: where the loop helps, Q2 on hard problems, gain sources.")
    parser.add_argument("--group", default=None, help="E4-H group id (default: the latest E4 group)")
    parser.add_argument("--q1-group", default=None,
                        help="earlier E4 group with all difficulties for Q1 (e.g. 2026-11-07_2356_e4)")
    parser.add_argument("--results-dir", default=str(A.RESULTS_DIR))
    parser.add_argument("--analysis-dir", default=str(A.ANALYSIS_DIR))
    parser.add_argument("--q1-modes", nargs="+", default=["detailed"], choices=A.MODE_ORDER,
                        help="feedback modes of the Q1 group to report (default: detailed)")
    parser.add_argument("--permutations", type=int, default=PERMUTATIONS)
    args = parser.parse_args(argv)
    return analyse(args.results_dir, args.group, args.q1_group, args.analysis_dir, args.permutations,
                   tuple(args.q1_modes))


if __name__ == "__main__":
    main()
