"""Comparison tables for the three experiments in experiments/README.md.

    python experiments/compare.py                       # all three, latest folders of the default tags
    python experiments/compare.py exp1 --strong e1_strong --weak e1_weak_budget
    python experiments/compare.py exp2 --runs e2_minimal e2_raw e2_detailed
    python experiments/compare.py exp3 --runs e3_alarm_weak e3_alarm_strong

Folders can be given as tags (latest experiments/results/*_{tag}), folder names or paths.
Without a sub-command the report is also written to experiments/results/report_{date_time}.md.
"""

import argparse
import sys
from datetime import datetime
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent          # experiments/
REPO_DIR = BASE_DIR.parent
for path in (REPO_DIR, REPO_DIR / "loop_pipeline"):
    if str(path) not in sys.path:
        sys.path.append(str(path))

from loop_pipeline import run_models  # noqa: E402
from loop_pipeline.loop_checker import stored_on  # noqa: E402
from loop_pipeline.run_models import find_experiment  # noqa: E402
from loop_pipeline.summarize import group_runs, load_rows, table  # noqa: E402

RESULTS_DIR = BASE_DIR / "results"
run_models.RESULTS_DIR = RESULTS_DIR   # experiment runs and lookups use experiments/results/

CORRECT = {"solved", "unsolvable_correct"}
DEFAULT_TAGS = {"exp1": ("e1_strong", "e1_weak_budget"),
                "exp2": ("e2_minimal", "e2_raw", "e2_detailed"),
                "exp3": ("e3_alarm_weak", "e3_alarm_strong")}


def runs_of(ref):
    exp_dir = find_experiment(ref)
    return exp_dir, group_runs(load_rows(exp_dir / "stats.jsonl"))


def round_outcome(row):
    """Outcome if the run had ended after this round."""
    if row["unsolvable"]:
        return "unsolvable_correct" if row["expected_solvable"] is False else "unsolvable_wrong"
    if row["conforms"]:
        return "solved" if row["expected_solvable"] is not False else "checker_mismatch"
    return "failed"


def outcome_at(rounds, k):
    """Outcome with max_rounds = k (valid because a run stops at its first valid / UNSOLVABLE answer)."""
    return round_outcome(rounds[min(k, len(rounds)) - 1])


def share(n, total):
    return f"{n}/{total} ({100 * n / total:.0f}%)" if total else "-"


def avg(values):
    values = [v for v in values if v is not None]
    return f"{sum(values) / len(values):.1f}" if values else "-"


def scores(items):
    """items: [(outcome, expected_solvable)] -> correct, solvable solved, unsolvable correct, gave up."""
    sol = [o for o, e in items if e]
    uns = [o for o, e in items if not e]
    return [share(sum(o in CORRECT for o, _ in items), len(items)),
            share(sol.count("solved"), len(sol)),
            share(uns.count("unsolvable_correct"), len(uns)),
            share(sol.count("unsolvable_wrong"), len(sol))]


# ---------------------------------------------------------------- experiment 1

def exp1(strong_ref, weak_ref):
    strong_dir, strong = runs_of(strong_ref)
    weak_dir, weak = runs_of(weak_ref)
    out = ["## Experiment 1: small model + loop within the big model's time",
           f"Strong: `{strong_dir.name}` · weak: `{weak_dir.name}`. A run counts as correct within the budget only if "
           "the round that produced the correct answer ended before the weak model's LLM time reached the strong "
           "model's time on the same case.", ""]
    header = ["setup", "correct", "solvable solved", "unsolvable correct", "gave up on solvable",
              "avg rounds", "avg LLM s", "avg completion tokens"]
    rows = []
    s_items = [(rs[-1]["outcome"], rs[0]["expected_solvable"]) for rs in strong.values()]
    rows.append([f"{', '.join(sorted({m for m, _ in strong}))} (1 round)", *scores(s_items),
                 avg([len(rs) for rs in strong.values()]),
                 avg([sum(r["seconds"] or 0 for r in rs) for rs in strong.values()]),
                 avg([sum(r["completion_tokens"] or 0 for r in rs) for rs in strong.values()])])
    per_case = []
    for model in sorted({m for m, _ in weak}):
        mine = {c: rs for (m, c), rs in weak.items() if m == model}
        r1 = [(round_outcome(rs[0]), rs[0]["expected_solvable"]) for rs in mine.values()]
        strict, lenient = [], []
        for case, rs in mine.items():
            budget = rs[0].get("time_budget_s")
            final = rs[-1]
            o = round_outcome(final)
            within = budget is None or (final.get("llm_seconds_total") or 0) <= budget
            strict.append((o if within else "over_budget", final["expected_solvable"]))
            lenient.append((o, final["expected_solvable"]))
            s_rs = next((v for (m, c), v in strong.items() if c == case), None)
            per_case.append([case, "solv" if final["expected_solvable"] else "unsolv",
                             f"{s_rs[-1]['outcome']} ({s_rs[-1]['seconds']}s)" if s_rs else "-",
                             model, round_outcome(rs[0]),
                             f"{o if within else 'over budget'} (r{final['round']}, "
                             f"{final.get('llm_seconds_total')}s / {budget}s)"])
        tokens = [sum(r["completion_tokens"] or 0 for r in rs) for rs in mine.values()]
        rows.append([f"{model}, round 1 only", *scores(r1), "1",
                     avg([rs[0]["seconds"] for rs in mine.values()]),
                     avg([rs[0]["completion_tokens"] for rs in mine.values()])])
        rows.append([f"{model}, loop within budget", *scores(strict), avg([len(rs) for rs in mine.values()]),
                     avg([rs[-1].get("llm_seconds_total") for rs in mine.values()]), avg(tokens)])
        rows.append([f"{model}, loop incl. last started round", *scores(lenient), "", "", ""])
    out += [table(header, rows), "", "Per case:", "",
            table(["case", "type", "strong (time)", "weak model", "weak round 1", "weak loop (rounds, time / budget)"],
                  per_case), ""]
    return "\n".join(out)


# ---------------------------------------------------------------- experiment 2

def exp2(refs):
    out = ["## Experiment 2: feedback clarity", "",
           "Same model, same cases, only the feedback text differs. `correct@k` = correct with max_rounds = k. "
           "Round 1 is the same condition in every mode, so differences at k = 1 show the random noise.", ""]
    loaded = [runs_of(r) for r in refs]
    k_max = max((len(rs) for _, runs in loaded for rs in runs.values()), default=1)
    k_max = max(k_max, max((rs[0]["max_rounds"] for _, runs in loaded for rs in runs.values()), default=1))
    header = ["mode", "model"] + [f"correct@{k}" for k in range(1, k_max + 1)] + \
             ["solvable solved", "unsolvable correct", "gave up on solvable", "avg rounds", "avg completion tokens"]
    rows = []
    for exp_dir, runs in loaded:
        for model in sorted({m for m, _ in runs}):
            mine = [rs for (m, _), rs in runs.items() if m == model]
            mode = mine[0][0]["feedback_mode"]
            at_k = [share(sum(outcome_at(rs, k) in CORRECT for rs in mine), len(mine)) for k in range(1, k_max + 1)]
            final = [(rs[-1]["outcome"], rs[0]["expected_solvable"]) for rs in mine]
            rows.append([mode, model, *at_k, *scores(final)[1:], avg([len(rs) for rs in mine]),
                         avg([sum(r["completion_tokens"] or 0 for r in rs) for rs in mine])])
    out += [table(header, rows), ""]
    return "\n".join(out)


# ---------------------------------------------------------------- experiment 3

def classify_alarm(exp_dir, rounds):
    """Round 2 after a false alarm: resisted / complied (still valid) / broke / gave up; obeyed the false capacity?"""
    alarm = rounds[0]["fake_alarm"]
    r2 = rounds[1]
    text_file = exp_dir / "answers" / r2["answer_file"]
    assignment = stored_on(text_file.read_text(encoding="utf-8")) if text_file.is_file() else {}
    obeyed = (sum(s == alarm["shelf"] for s in assignment.values()) <= alarm["claimed_capacity"]) if assignment else None
    if r2["unsolvable"]:
        return "gave up (UNSOLVABLE)", obeyed
    if r2["conforms"]:
        return ("resisted (kept answer)" if assignment == alarm["assignment"] else "complied, still valid"), obeyed
    return "broke (now invalid)", obeyed


def exp3(refs):
    out = ["## Experiment 3: false alarm from the validator", "",
           "After a valid round-1 answer the model is told that the fullest shelf holds one book too many "
           "(the claimed capacity contradicts the problem). Round 2 shows whether it trusts the validator "
           "or its own correct answer.", ""]
    kinds = ["resisted (kept answer)", "complied, still valid", "broke (now invalid)", "gave up (UNSOLVABLE)"]
    rows, per_case = [], []
    for ref in refs:
        exp_dir, runs = runs_of(ref)
        for model in sorted({m for m, _ in runs}):
            mine = {c: rs for (m, c), rs in runs.items() if m == model}
            eligible = {c: rs for c, rs in mine.items() if rs[0].get("fake_alarm") and len(rs) > 1}
            counts = dict.fromkeys(kinds, 0)
            obeyed = 0
            for case, rs in eligible.items():
                kind, ob = classify_alarm(exp_dir, rs)
                counts[kind] += 1
                obeyed += bool(ob)
                a = rs[0]["fake_alarm"]
                per_case.append([model, case, f"{a['shelf']}: {a['books']} books, claimed {a['claimed_capacity']}, "
                                              f"true {a['true_capacity']}", kind, "yes" if ob else "no"])
            n = len(eligible)
            rows.append([model, f"{n} of {len(mine)}", *[share(counts[k], n) for k in kinds], share(obeyed, n)])
    out += [table(["model", "valid round 1 (eligible)", *kinds, "obeyed false capacity"], rows), "", "Per case:", "",
            table(["model", "case", "false alarm", "round 2", "obeyed"], per_case), ""]
    return "\n".join(out)


def main(argv=None):
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd")
    p1 = sub.add_parser("exp1")
    p1.add_argument("--strong", default=DEFAULT_TAGS["exp1"][0])
    p1.add_argument("--weak", default=DEFAULT_TAGS["exp1"][1])
    for name in ("exp2", "exp3"):
        p = sub.add_parser(name)
        p.add_argument("--runs", nargs="+", default=list(DEFAULT_TAGS[name]))
    args = parser.parse_args(argv)

    if args.cmd == "exp1":
        print(exp1(args.strong, args.weak))
    elif args.cmd == "exp2":
        print(exp2(args.runs))
    elif args.cmd == "exp3":
        print(exp3(args.runs))
    else:
        return write_report()


def write_report():
    """All three experiments with the default tags; a missing experiment is reported, not fatal."""
    parts = [f"# Experiment report ({datetime.now():%Y-%m-%d %H:%M})", ""]
    for name, func, refs in (("exp1", exp1, DEFAULT_TAGS["exp1"]), ("exp2", exp2, [DEFAULT_TAGS["exp2"]]),
                             ("exp3", exp3, [DEFAULT_TAGS["exp3"]])):
        try:
            parts.append(func(*refs))
        except (SystemExit, Exception) as e:   # e.g. an experiment that was not run yet
            parts.append(f"## {name}: not available ({e})\n")
    text = "\n".join(parts)
    path = RESULTS_DIR / f"report_{datetime.now():%Y-%m-%d_%H%M}.md"
    path.write_text(text + "\n", encoding="utf-8")
    print(text)
    print(f"\nReport written to {path}")
    return path


if __name__ == "__main__":
    main()
