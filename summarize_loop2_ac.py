#!/usr/bin/env python3
"""Summarise Loop 2 results for variants A (SHACL hidden) and C (SHACL visible).

Usage (from the repo root, standard library only):
    python3 summarize_loop2_ac.py                              # reads loop_pipeline/results_ac
    python3 summarize_loop2_ac.py --root merged_results --out analysis/ac

Expected layout: <root>/<model>/<run folder>/<case folder>/result.json
Writes <out>/summary.md, <out>/per_run.csv and <out>/per_case.csv.

Definitions
  success          outcome is 'solved' (solvable problem) or 'unsolvable_correct' (unsolvable problem)
  round-1 success  success reached in the first round, i.e. before any feedback
  rescued          success reached only after feedback (rounds > 1)
  round-1 success, rescued and avg rounds are computed on SOLVABLE problems only, because an
                   UNSOLVABLE answer needs a second, confirming round (never succeeds in round 1)
  H                harmonic mean of the solved rate on solvable problems and the
                   detection rate on unsolvable problems (a working definition, not the team's)
"""
import argparse, csv, json
from collections import defaultdict
from math import comb
from pathlib import Path

SUCCESS = {"solved", "unsolvable_correct"}
MIN_CASES = 20  # runs with fewer cases are treated as old tests and ignored


def load(root):
    runs, ignored = {}, []
    for model_dir in sorted(p for p in root.iterdir() if p.is_dir() and not p.name.startswith("_")):
        for run in sorted(p for p in model_dir.iterdir() if p.is_dir()):
            cases = [json.loads(f.read_text()) for f in sorted(run.glob("*/result.json"))]
            if not cases:
                continue
            if len(cases) < MIN_CASES:
                ignored.append((str(run), len(cases)))
                continue
            first = cases[0]
            key = (first["model"], first["variant"], first["loop2_variant"])
            if key in runs:
                ignored.append((f"{runs[key][0]} (duplicate of {run.name}, older kept out)", len(cases)))
            runs[key] = (str(run), cases)  # sorted order: the latest folder wins
    return runs, ignored


def stats(cases):
    n = len(cases)
    ok = [c["outcome"] in SUCCESS for c in cases]
    sol = [c for c in cases if c["expected_solvable"]]
    uns = [c for c in cases if not c["expected_solvable"]]
    rate = lambda xs, f: (sum(map(f, xs)) / len(xs)) if xs else float("nan")
    s_rate = rate(sol, lambda c: c["outcome"] == "solved")
    u_rate = rate(uns, lambda c: c["outcome"] == "unsolvable_correct")
    h = 2 * s_rate * u_rate / (s_rate + u_rate) if (s_rate + u_rate) > 0 else 0.0
    return {
        "n": n,
        "success": sum(ok) / n,
        "solvable_n": len(sol), "solved_rate": s_rate,
        "unsolvable_n": len(uns), "unsolvable_detect_rate": u_rate,
        "H": h,
        # Solvable problems only: an UNSOLVABLE answer must be confirmed in a second round,
        # so unsolvable problems can never succeed in round 1.
        "round1_success": rate(sol, lambda c: c["outcome"] == "solved" and c["rounds"] == 1),
        "rescued": rate(sol, lambda c: c["outcome"] == "solved" and c["rounds"] > 1),
        "failed": sum(c["outcome"] == "failed" for c in cases),
        "unsolvable_wrong": sum(c["outcome"] == "unsolvable_wrong" for c in cases),
        "avg_rounds": rate(sol, lambda c: c["rounds"]),  # solvable problems only
        "avg_seconds": sum(c.get("problem_seconds") or 0 for c in cases) / n,
    }


def mcnemar_p(b, c):
    """Two-sided exact McNemar test from the discordant counts b and c."""
    n = b + c
    if n == 0:
        return 1.0
    k = min(b, c)
    return min(1.0, 2 * sum(comb(n, i) for i in range(k + 1)) / 2 ** n)


def pct(x):
    return "n/a" if x != x else f"{100 * x:.0f}%"


def pair_cases(runs, model, variants):
    """Per-case (A success, C success) over the given wordings."""
    pairs = []
    for v in variants:
        a, c = runs.get((model, v, "A")), runs.get((model, v, "C"))
        if not a or not c:
            continue
        ca = {x["case_id"]: x for x in a[1]}
        cc = {x["case_id"]: x for x in c[1]}
        for cid in sorted(set(ca) & set(cc)):
            pairs.append((v, cid, ca[cid]["outcome"] in SUCCESS, cc[cid]["outcome"] in SUCCESS,
                          ca[cid]["rounds"], cc[cid]["rounds"]))
    return pairs


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default="loop_pipeline/results_ac")
    ap.add_argument("--out", default="analysis/ac")
    args = ap.parse_args()
    root, out = Path(args.root), Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    runs, ignored = load(root)
    if not runs:
        raise SystemExit(f"No complete runs found under {root}")

    models = sorted({k[0] for k in runs})
    variants = sorted({k[1] for k in runs})
    cols = ["n", "success", "solved_rate", "unsolvable_detect_rate", "H", "round1_success",
            "rescued", "failed", "unsolvable_wrong", "avg_rounds", "avg_seconds"]

    with open(out / "per_run.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["model", "wording", "variant"] + cols + ["run_folder"])
        for (m, v, a), (folder, cases) in sorted(runs.items()):
            s = stats(cases)
            w.writerow([m, v, a] + [round(s[c], 4) if isinstance(s[c], float) else s[c] for c in cols] + [folder])
    with open(out / "per_case.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["model", "wording", "variant", "case_id", "expected_solvable", "outcome", "rounds",
                    "loop_conforms", "gold_conforms", "loop_vs_gold", "seconds"])
        for (m, v, a), (_, cases) in sorted(runs.items()):
            for c in cases:
                w.writerow([m, v, a, c["case_id"], c["expected_solvable"], c["outcome"], c["rounds"],
                            c.get("loop_conforms"), c.get("gold_conforms"), c.get("loop_vs_gold"),
                            c.get("problem_seconds")])

    L = ["# Loop 2: A (SHACL hidden) vs C (SHACL visible)", "",
         f"Source: `{root}`. {len(runs)} complete runs, {sum(len(c) for _, c in runs.values())} problem runs. "
         "Setting: Hard, gold-gate fixed-naming Loop 1 bundles (upper-bound setting), one run per condition, "
         "temperature 0.7. The six wordings are paired representations of the same 20 instances, "
         "not independent samples.", ""]

    L += ["## 1. A vs C per model (all wordings pooled)", "",
          "| Model | Variant | n | Success | Solved (solvable) | Detected (unsolvable) | H | Round-1 solved | Rescued by feedback | Avg rounds |",
          "|---|---|---|---|---|---|---|---|---|---|"]
    for m in models:
        for a in ("C", "A"):
            cs = [c for (mm, v, aa), (_, cases) in runs.items() if mm == m and aa == a for c in cases]
            if not cs:
                continue
            s = stats(cs)
            L.append(f"| {m} | {a} | {s['n']} | {pct(s['success'])} | {pct(s['solved_rate'])} | "
                     f"{pct(s['unsolvable_detect_rate'])} | {pct(s['H'])} | {pct(s['round1_success'])} | "
                     f"{pct(s['rescued'])} | {s['avg_rounds']:.2f} |")
    L.append("")

    L += ["## 2. Paired A vs C (same model, wording and problem)", "",
          "Success in both / only C / only A / neither, with an exact McNemar test on the discordant pairs "
          "(treat p-values as indicative: the six wordings of one instance are not independent).", "",
          "| Model | Pairs | Both | Only C | Only A | Neither | McNemar p |", "|---|---|---|---|---|---|---|"]
    for m in models:
        P = pair_cases(runs, m, variants)
        if not P:
            continue
        both = sum(1 for p in P if p[2] and p[3]); only_c = sum(1 for p in P if p[3] and not p[2])
        only_a = sum(1 for p in P if p[2] and not p[3]); neither = sum(1 for p in P if not p[2] and not p[3])
        L.append(f"| {m} | {len(P)} | {both} | {only_c} | {only_a} | {neither} | {mcnemar_p(only_c, only_a):.3f} |")
    L.append("")

    for m in models:
        L += [f"## 3. {m}: by wording", "",
              "| Wording | Variant | n | Success | Solved | Detected | H | Round-1 solved | Rescued | Avg rounds | Failed | Unsolvable wrong |",
              "|---|---|---|---|---|---|---|---|---|---|---|---|"]
        for v in variants:
            for a in ("C", "A"):
                r = runs.get((m, v, a))
                if not r:
                    continue
                s = stats(r[1])
                L.append(f"| {v} | {a} | {s['n']} | {pct(s['success'])} | {pct(s['solved_rate'])} | "
                         f"{pct(s['unsolvable_detect_rate'])} | {pct(s['H'])} | {pct(s['round1_success'])} | "
                         f"{pct(s['rescued'])} | {s['avg_rounds']:.2f} | {s['failed']} | {s['unsolvable_wrong']} |")
        L.append("")

    L += ["## Notes", "",
          "- Round-1 solved, rescued and avg rounds use solvable problems only (an UNSOLVABLE answer needs a "
          "confirming second round). Round-1 solved is the no-feedback baseline; the gap between A and C "
          "there is the effect of showing the SHACL in the prompt. Rescued = solved only after feedback.",
          "- 'failed' = no valid answer within the round limit; 'unsolvable_wrong' = the model declared the "
          "problem unsolvable although it is solvable.",
          "- H is a working definition (harmonic mean of the solvable-solved rate and the unsolvable-detection "
          "rate); replace it if the team defines the score differently."]
    if ignored:
        L += ["", "## Ignored folders", ""] + [f"- `{p}` ({n} cases)" for p, n in ignored]
    (out / "summary.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))
    print(f"\nWritten: {out}/summary.md, per_run.csv, per_case.csv")


if __name__ == "__main__":
    main()
