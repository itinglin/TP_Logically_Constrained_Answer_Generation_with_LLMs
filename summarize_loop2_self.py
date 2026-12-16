#!/usr/bin/env python3
"""Summarise Loop 2 on self-gate Loop 1 shapes: variants C, C+R (and A), and the Loop 1 shapes.

Usage (from the repo root, standard library only):
    python summarize_loop2_self.py                    # reads loop_pipeline/results_self
    python summarize_loop2_self.py --root merged_results_self --out analysis/self
    python summarize_loop2_self.py --root loop_pipeline/results_level2/<tag> --out analysis/level2/<tag> --by-bundle
                                                      # Loop 2 on Loop 1 bundle folders (run_loop2_action_plan.sh)

Inputs
  --root        Loop 2 runs of run_loop2_self.sh: <root>/<model>/<run folder>/<case folder>/result.json
  --upper-root  gold-gate A/C runs of run_loop2_ac.sh (default loop_pipeline/results_ac), for the
                gate comparison C (self-gate shapes) vs C (gold-gate shapes); skipped if missing
  --loop1-root  Loop 1 self-gate results (status.json, evaluation/evaluation.json); runs on a bundle folder
                given directly (result.json "shape_dir") read their Loop 1 files from there
  --by-bundle   keep runs on different Loop 1 bundles of one model apart (several repeats per model);
                without it the latest run per model, wording and variant wins, as before
  --min-cases   runs with fewer cases are ignored (default 20; lower it for a smoke run)
Writes <out>/summary.md, <out>/per_run.csv and <out>/per_case.csv.

Definitions as in summarize_loop2_ac.py (success, H, round-1 solved, rescued). In addition:
  loop vs gold     final answers only (UNSOLVABLE answers are graded against the solver instead):
                   false_alarm = the own SHACL rejects an answer the gold SHACL accepts,
                   false_accept = the own SHACL accepts an answer the gold SHACL rejects
  choice           C+R: every call B reply that refers to an answer graph either requests a revision or
                   not; a request is right if the SHACL disagrees with gold on that answer (false alarm
                   or false accept), no request is right if they agree
  repair           a revision after which the own SHACL agrees with gold on the answer it was asked
                   about (false alarm removed, or false accept caught)
  shape drift      rules correct out of 9 under the gold judge: Loop 1 shapes vs an accepted revision
"""
import argparse
import csv
import json
from collections import Counter, defaultdict
from pathlib import Path

from summarize_loop2_ac import SUCCESS, mcnemar_p, pct, stats

MIN_CASES = 20          # runs with fewer cases are treated as tests and ignored
ORDER = ("C", "C+R", "A")


def shape_of(case):
    """The Loop 1 bundle folder of a run given directly (--bundle), else ""."""
    return case.get("shape_dir") or ""


def shape_label(case):
    """A short name of the Loop 1 bundle: the path below Shape synthesis loop/results/, else the run name."""
    shape = shape_of(case)
    parts = Path(shape).parts
    if not shape or "results" not in parts:
        label = case.get("shape_run") or "-"
    else:
        parts = parts[len(parts) - parts[::-1].index("results"):]
        label = "/".join(p for p in parts if p != "final") or Path(shape).name
    return label + (" (trusted SHACL)" if case.get("trusted_shacl") else "")


def load(root, min_cases=None, by_bundle=False):
    """{(model, wording, variant, bundle): (run folder, cases)}; the latest folder wins. Each case gets _dir.

    bundle is "" unless by_bundle (then the Loop 1 folder of the run, so repeats of one model stay apart).
    """
    min_cases = MIN_CASES if min_cases is None else min_cases
    runs, ignored = {}, []
    if not root.is_dir():
        return runs, ignored
    for model_dir in sorted(p for p in root.iterdir() if p.is_dir() and not p.name.startswith("_")):
        for run in sorted(p for p in model_dir.iterdir() if p.is_dir()):
            files = sorted(run.glob("*/result.json"))
            if not files:
                continue
            if len(files) < min_cases:
                ignored.append((str(run), len(files)))
                continue
            cases = []
            for file in files:
                case = json.loads(file.read_text(encoding="utf-8"))
                case["_dir"] = file.parent
                cases.append(case)
            pending = sum(1 for c in cases if c.get("gold_pending"))
            if pending:   # free naming without a mapping in the loop: no gold score yet
                print(f"WARNING: {run}: {pending} case(s) have no gold score yet; run rescore_loop2.py "
                      "with the evaluation mapping.json first (they count as not solved here)")
            first = cases[0]
            key = (first["model"], first["variant"], first.get("loop2_variant", "C"),
                   shape_of(first) if by_bundle else "")
            if key in runs:
                ignored.append((f"{runs[key][0]} (older run of the same condition)", len(runs[key][1])))
            runs[key] = (str(run), cases)
    return runs, ignored


def rounds_of(case):
    path = case.get("_dir") and Path(case["_dir"]) / "stats.jsonl"
    if not path or not path.is_file():
        return []
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def tokens(case):
    """Call B tokens of all rounds plus, in C+R, the tokens of the Loop 1 re-runs."""
    return (sum(r.get("total_tokens") or 0 for r in rounds_of(case))
            + ((case.get("revision") or {}).get("loop1_tokens") or 0))


def read_json(path):
    path = Path(path)
    return json.loads(path.read_text(encoding="utf-8")) if path.is_file() else None


def pooled(runs, model, variant):
    return [c for (m, _, v, _), (_, cases) in runs.items() if m == model and v == variant for c in cases]


def paired(runs_x, runs_y, model, vx, vy, same_bundle=True):
    """[(success x, success y)] for the same model, wording and problem (and Loop 1 bundle, if same_bundle)."""
    pairs = []
    for (m, wording, v, shape), (_, cases) in runs_x.items():
        if m != model or v != vx:
            continue
        match = [k for k in runs_y if k[:3] == (model, wording, vy) and (not same_bundle or k[3] == shape)]
        if not match:
            continue
        other = {c["case_id"]: c for c in runs_y[match[0]][1]}
        for c in cases:
            if c["case_id"] in other:
                pairs.append((c["outcome"] in SUCCESS, other[c["case_id"]]["outcome"] in SUCCESS))
    return pairs


def pair_row(label, pairs):
    both = sum(x and y for x, y in pairs)
    only_x = sum(x and not y for x, y in pairs)
    only_y = sum(y and not x for x, y in pairs)
    neither = len(pairs) - both - only_x - only_y
    return (f"| {label} | {len(pairs)} | {both} | {only_x} | {only_y} | {neither} | "
            f"{mcnemar_p(only_x, only_y):.3f} |")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default="loop_pipeline/results_self")
    ap.add_argument("--upper-root", default="loop_pipeline/results_ac")
    ap.add_argument("--loop1-root", default="Shape synthesis loop/Loop1_output_self")
    ap.add_argument("--out", default="analysis/self")
    ap.add_argument("--by-bundle", action="store_true",
                    help="keep runs on different Loop 1 bundles of one model apart (repeats)")
    ap.add_argument("--min-cases", type=int, help=f"ignore runs with fewer cases (default {MIN_CASES})")
    ap.add_argument("--title", default=None, help="heading of summary.md")
    args = ap.parse_args()
    root, out = Path(args.root), Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    runs, ignored = load(root, args.min_cases, args.by_bundle)
    if not runs:
        raise SystemExit(f"No complete runs found under {root}")
    upper, _ = load(Path(args.upper_root), args.min_cases)
    models = sorted({k[0] for k in runs})
    variants = [v for v in ORDER if any(k[2] == v for k in runs)]

    # ------------------------------------------------------------ CSV files
    cols = ["n", "success", "solved_rate", "unsolvable_detect_rate", "H", "round1_success",
            "rescued", "failed", "unsolvable_wrong", "avg_rounds", "avg_seconds"]
    with open(out / "per_run.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["model", "wording", "variant"] + cols + ["avg_tokens", "run_folder", "shape", "shacl_file"])
        for (m, wording, v, _), (folder, cases) in sorted(runs.items()):
            s = stats(cases)
            w.writerow([m, wording, v] + [round(s[c], 4) if isinstance(s[c], float) else s[c] for c in cols]
                       + [round(sum(map(tokens, cases)) / len(cases)), folder, shape_label(cases[0]),
                          cases[0].get("shacl_file")])
    with open(out / "per_case.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["model", "wording", "variant", "case_id", "expected_solvable", "outcome", "rounds",
                    "loop_conforms", "gold_conforms", "loop_vs_gold", "seconds", "tokens",
                    "n_revise", "n_accepted", "right_choice_rate", "last_reply_was_revision", "shape_run",
                    "shape_dir", "shacl_file"])
        for (m, wording, v, _), (_, cases) in sorted(runs.items()):
            for c in cases:
                r = c.get("revision") or {}
                w.writerow([m, wording, v, c["case_id"], c["expected_solvable"], c["outcome"], c["rounds"],
                            c.get("loop_conforms"), c.get("gold_conforms"), c.get("loop_vs_gold"),
                            c.get("problem_seconds"), tokens(c), r.get("n_revise"), r.get("n_accepted"),
                            r.get("right_choice_rate"), c.get("last_reply_was_revision"), c.get("shape_run"),
                            c.get("shape_dir"), c.get("shacl_file")])

    title = args.title or "Loop 2 on self-gate Loop 1 shapes: C vs C+R" + (" vs A" if "A" in variants else "")
    L = ["# " + title, "",
         f"Source: `{root}`. {len(runs)} complete runs, {sum(len(c) for _, c in runs.values())} problem runs. "
         "Setting: Hard, Loop 1 with the self-test gate (no gold knowledge), fixed naming, one Loop 1 run "
         "per model, Loop 2 at most 5 rounds, temperature 0.7.", ""]

    # ------------------------------------------------------------ 0. Loop 1
    L += ["## 0. Loop 1 shapes", "",
          "Rules OK = rules the gold judge accepts (evaluate_shapes.py, held-out seeds, no feedback).", "",
          "| Model | Loop 1 run | Verified | Rounds | Rules OK (gold) | Rules not OK |", "|---|---|---|---|---|---|"]
    loop1_rules_ok = {}
    for m, shape in sorted({(k[0], k[3]) for k in runs}):
        case = next(c for (mm, _, _, ss), (_, cs) in runs.items() if mm == m and ss == shape for c in cs)
        shape_model = case.get("shape_model") or m   # differs from the model in fallback runs
        folder = (Path(case["shape_dir"]) if case.get("shape_dir") else
                  Path(args.loop1_root) / shape_model / case.get("naming", "fixed") / case.get("difficulty", "Hard")
                  / case["shape_run"])
        status = read_json(folder / "status.json") or {}
        evaluation = read_json(folder / "evaluation" / "evaluation.json")
        if evaluation:
            loop1_rules_ok[(m, shape)] = evaluation["rules_ok"]
            bad = ", ".join(f"{r} {v}" for r, v in evaluation["verdicts"].items() if v != "OK") or "none"
            ok = f"{evaluation['rules_ok']}/{evaluation['rules_total']}"
        else:
            ok, bad = "not evaluated", "-"
        run_label = shape_label(case) if shape_model == m else f"{shape_model} / {shape_label(case)} (fallback)"
        L.append(f"| {m} | `{run_label}` | {status.get('verified')} | {status.get('rounds')} | {ok} | {bad} |")
    L.append("")

    # ------------------------------------------------------------ 1. per model and variant
    L += ["## 1. Results per model and variant (wordings pooled)", "",
          "| Model | Variant | n | Success | Solved | Detected | H | Round-1 solved | Rescued | Avg rounds "
          "| Avg tokens | Avg seconds |", "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for m in models:
        for v in variants:
            cs = pooled(runs, m, v)
            if not cs:
                continue
            s = stats(cs)
            L.append(f"| {m} | {v} | {s['n']} | {pct(s['success'])} | {pct(s['solved_rate'])} | "
                     f"{pct(s['unsolvable_detect_rate'])} | {pct(s['H'])} | {pct(s['round1_success'])} | "
                     f"{pct(s['rescued'])} | {s['avg_rounds']:.2f} | {sum(map(tokens, cs)) / len(cs):.0f} | "
                     f"{s['avg_seconds']:.0f} |")
    L.append("")
    if args.by_bundle:
        L += ["### Per Loop 1 bundle (wordings pooled)", "",
              "| Model | Loop 1 bundle | Variant | n | Success | Solved | Detected | H | Avg rounds |",
              "|---|---|---|---|---|---|---|---|---|"]
        for m in models:
            for shape in sorted({k[3] for k in runs if k[0] == m}):
                for v in variants:
                    cs = [c for (mm, _, vv, ss), (_, cases) in runs.items() if (mm, vv, ss) == (m, v, shape)
                          for c in cases]
                    if not cs:
                        continue
                    s = stats(cs)
                    L.append(f"| {m} | `{shape_label(cs[0])}` | {v} | {s['n']} | {pct(s['success'])} | "
                             f"{pct(s['solved_rate'])} | {pct(s['unsolvable_detect_rate'])} | {pct(s['H'])} | "
                             f"{s['avg_rounds']:.2f} |")
        L.append("")

    # ------------------------------------------------------------ 2. own SHACL vs gold
    L += ["## 2. Own SHACL vs gold on the final answers", "",
          "Counts of final answers that are not UNSOLVABLE. A false alarm is what C+R is meant to repair.", "",
          "| Model | Variant | Both pass | False alarm | False accept | Both fail |", "|---|---|---|---|---|---|"]
    for m in models:
        for v in variants:
            counts = Counter(c.get("loop_vs_gold") for c in pooled(runs, m, v))
            if counts:
                L.append(f"| {m} | {v} | {counts['both_pass']} | {counts['false_alarm']} | "
                         f"{counts['false_accept']} | {counts['both_fail']} |")
    L.append("")

    # ------------------------------------------------------------ 3. paired comparisons
    L += ["## 3. Paired comparisons (same model, wording and problem)", "",
          "Success in both / only the first / only the second / neither, exact McNemar test on the "
          "discordant pairs (indicative: 20 problems per wording).", "",
          "| Comparison | Pairs | Both | Only first | Only second | Neither | McNemar p |",
          "|---|---|---|---|---|---|---|"]
    for m in models:
        for vx, vy in (("C+R", "C"), ("C", "A")):
            pairs = paired(runs, runs, m, vx, vy)
            if pairs:
                L.append(pair_row(f"{m}: {vx} vs {vy}", pairs))
        pairs = paired(runs, upper, m, "C", "C", same_bundle=False) if upper else []
        if pairs:
            L.append(pair_row(f"{m}: C self-gate vs C gold-gate", pairs))
    L.append("")

    # ------------------------------------------------------------ 4. C+R behaviour
    cr_cases = {m: pooled(runs, m, "C+R") for m in models}
    if any(cr_cases.values()):
        L += ["## 4. C+R: does the model ask for a revision when its SHACL is wrong?", "",
              "Per call B reply that refers to an answer graph. The SHACL is wrong on that answer when it "
              "disagrees with gold (false alarm or false accept). Requests re-run Loop 1, whose model revises "
              "the files, keeps them, or fails its own tests (rejected).", "",
              "| Model | Replies | Requests | Right requests (SHACL wrong) | Unneeded requests | Missed (SHACL wrong, "
              "no request) | Revised / kept / rejected | False alarms removed | False accepts caught | Loop 1 tokens |",
              "|---|---|---|---|---|---|---|---|---|---|"]
        for m in models:
            cs = cr_cases[m]
            if not cs:
                continue
            summaries = [c.get("revision") or {} for c in cs]
            revisions = [rv for r in summaries for rv in r.get("revisions", [])]
            decisions = Counter(rv["decision"] for rv in revisions)

            def repaired(rv, before_loop):
                before, after = rv.get("answer_before") or {}, rv.get("answer_after") or {}
                return (before.get("loop_conforms") is before_loop and before.get("gold_conforms") is (not before_loop)
                        and after.get("loop_conforms") is (not before_loop))
            total = lambda key: sum(r.get(key) or 0 for r in summaries)
            L.append(f"| {m} | {total('n_replies_judged')} | {total('n_requests')} | {total('n_requests_right')} | "
                     f"{total('n_requests_unneeded')} | {total('n_missed')} | "
                     f"{decisions['revised']} / {decisions['keep']} / {decisions['rejected']} | "
                     f"{sum(repaired(rv, False) for rv in revisions)} | {sum(repaired(rv, True) for rv in revisions)} | "
                     f"{total('loop1_tokens')} |")
        L.append("")

        L += ["### Shape drift of accepted revisions", "",
              "| Model | Case | Revision | Rules OK before (Loop 1) | Rules OK after | Rules dropped in the proposal |",
              "|---|---|---|---|---|---|"]
        rows = 0
        for m in models:
            for c in cr_cases[m]:
                for r in (c.get("revision") or {}).get("revisions", []):
                    if not r["accepted"]:
                        continue
                    evaluation = read_json(Path(r["files"]) / "evaluation" / "evaluation.json")
                    after = f"{evaluation['rules_ok']}/{evaluation['rules_total']}" if evaluation else "not evaluated"
                    L.append(f"| {m} | {c['case_id']}_{c['variant']} | {r['revision']} | "
                             f"{loop1_rules_ok.get((m, shape_of(c) if args.by_bundle else ''), 'n/a')} | "
                             f"{after} | {r['rules_dropped'] or '-'} |")
                    rows += 1
        if not rows:
            L.append("| - | no accepted revision | | | | |")
        L.append("")

    # ------------------------------------------------------------ 5. violated rules
    L += ["## 5. Most violated rules", "",
          "Own SHACL: violations reported in the loop, all rounds. Gold: violations of the final answers "
          "under the gold SHACL.", "", "| Model | Variant | Own SHACL (top 5) | Gold, final answers (top 5) |",
          "|---|---|---|---|"]
    for m in models:
        for v in variants:
            cs = pooled(runs, m, v)
            if not cs:
                continue
            own, gold = Counter(), Counter()
            for c in cs:
                for r in rounds_of(c):
                    own.update(r.get("by_rule") or {})
                gold.update(issue["rule"] for issue in ((c.get("gold_result") or {}).get("violations") or []))
            fmt = lambda counter: ", ".join(f"{k} ({n})" for k, n in counter.most_common(5)) or "-"
            L.append(f"| {m} | {v} | {fmt(own)} | {fmt(gold)} |")
    L.append("")

    L += ["## Notes", "",
          "- H: harmonic mean of the solved rate (solvable) and the detection rate (unsolvable), as in "
          "summarize_loop2_ac.py.",
          "- C self-gate vs C gold-gate compares the same model and wording with the Loop 1 shapes of the two "
          "gates (`--upper-root`); the gold-gate runs come from run_loop2_ac.sh.",
          "- One Loop 1 run per model: differences between models mix the model and its shapes."]
    if ignored:
        L += ["", "## Ignored folders", ""] + [f"- `{p}` ({n} cases)" for p, n in ignored]
    (out / "summary.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print("\n".join(L))
    print(f"\nWritten: {out}/summary.md, per_run.csv, per_case.csv")


if __name__ == "__main__":
    main()
