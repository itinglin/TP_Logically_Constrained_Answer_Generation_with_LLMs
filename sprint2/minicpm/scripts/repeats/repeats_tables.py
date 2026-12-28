"""Run-to-run tables for the two repeated minicpm5-2b cells (n = 2 runs per cell). Offline; reads saved files only, no model calls.
Reuses extras.py (load, metr, cell_tables, mcnemar) unchanged; only the cell definitions and the output folder differ.
usage (cwd ~/tp_minicpm, PYTHONPATH=.): python ~/tp_repeats/repeats_tables.py
needs ~/tp_minicpm_results/repeats/x8_repeat_{main,flawed}/{cases,rounds}.csv from cell_tables.py"""
import sys
from pathlib import Path
from statistics import mean
sys.path.insert(0, str(Path.home() / "tp_analysis"))
import extras as ex

RES, ROOT = ex.RES, ex.ROOT
OUT = RES / "repeats"
ex.OUT = OUT          # extras.write() uses this module global; the original files are not edited
AE = RES / "analysis_extra"
R = ROOT / "loop_pipeline/results_test_plan"
ex.CELLS.update({
    "main_run1": ("t5_standard (run 1): qwen3.8-27b-thinking SHACL", (RES / "analysis/test5_8_cases.csv", RES / "analysis/generated_rounds.csv", "5"),
                  R / "t5_standard/minicpm5-2b/shared"),
    "main_run2": ("x8_repeat_main (run 2): same SHACL", (OUT / "x8_repeat_main/cases.csv", OUT / "x8_repeat_main/rounds.csv", None),
                  R / "x8_repeat_main/minicpm5-2b/shared"),
    "flawed_run1": ("x5_flawed_makichat_run2 (run 1): maki-chat run2 bundle", (AE / "x5_flawed_makichat_run2/cases.csv", AE / "x5_flawed_makichat_run2/rounds.csv", None),
                    R / "x5_flawed_makichat_run2/minicpm5-2b/shared"),
    "flawed_run2": ("x8_repeat_flawed (run 2): same bundle", (OUT / "x8_repeat_flawed/cases.csv", OUT / "x8_repeat_flawed/rounds.csv", None),
                    R / "x8_repeat_flawed/minicpm5-2b/shared"),
})
LABELS = ["main_run1", "main_run2", "flawed_run1", "flawed_run2"]
SCOPES = ["all", "Hard", "Hardest", "pv1", "pv3b"]
md = []


def p(*a):
    s = " ".join(str(x) for x in a); md.append(s); print(s)


def key(r):
    return (r["case"], r["wording"])


def in_scope(r, s):
    return s == "all" or s in (r["tier"], r["wording"])


def summary_row(label, scope, rs):
    m = ex.metr(rs, "final"); f = ex.metr(rs, "first")
    done = [r for r in rs if not r["tech"]]
    rep = [d for r in done for d in r["rounds_detail"]]
    cap = sum(d["finish_reason"] == "length" for d in rep)
    return dict(cell=label, scope=scope, episodes=len(rs), solved=m["solved"], S_n=m["S_n"], S=m["S"], detected=m["detected"], U_n=m["U_n"], U=m["U"], H=m["H"],
                false_unsolvable=m["false_unsolvable"], technical_failures=m["technical_failures"],
                first_reply_S=f["S"], first_reply_U=f["U"], first_reply_H=f["H"],
                mean_rounds=mean(r["rounds"] for r in done) if done else None, tokens_total=sum(r["tokens"] for r in done),
                tokens_per_episode=round(sum(r["tokens"] for r in done) / len(done)) if done else None,
                replies=len(rep), capped_replies=cap, capped_share=cap / len(rep) if rep else None)


def agreement(a, b, stage):
    A = {key(r): r for r in a}; B = {key(r): r for r in b}
    col = "final_correct" if stage == "final" else "first_correct"
    rows = []
    for scope, pred in [("all", lambda r: True), ("solvable", lambda r: r["solvable"]), ("unsolvable", lambda r: not r["solvable"]),
                        ("Hard", lambda r: r["tier"] == "Hard"), ("Hardest", lambda r: r["tier"] == "Hardest"),
                        ("pv1", lambda r: r["wording"] == "pv1"), ("pv3b", lambda r: r["wording"] == "pv3b")]:
        ks = [k for k in sorted(A) if k in B and not A[k]["tech"] and not B[k]["tech"] and pred(A[k])]
        same = sum(A[k][col] == B[k][col] for k in ks)
        rows.append(dict(stage=stage, scope=scope, cases=len(ks), same_correctness=same, share_same=same / len(ks) if ks else None,
                         changed=len(ks) - same, wrong_in_run1_right_in_run2=sum((not A[k][col]) and B[k][col] for k in ks),
                         right_in_run1_wrong_in_run2=sum(A[k][col] and not B[k][col] for k in ks),
                         right_both=sum(A[k][col] and B[k][col] for k in ks), wrong_both=sum(not A[k][col] and not B[k][col] for k in ks)))
    return rows


def combined(Ma, Mb, label_a, label_b):
    """Main vs flawed on both runs, paired by (case, wording). Per case: number of correct runs (0..2) under each validator."""
    ks = sorted(k for k in Ma[0] if all(k in M and not M[k]["tech"] for M in (*Ma, *Mb)))
    rows = []
    for scope, pred in [("all", lambda r: True), ("solvable", lambda r: r["solvable"]), ("unsolvable", lambda r: not r["solvable"]),
                        ("Hard", lambda r: r["tier"] == "Hard"), ("Hardest", lambda r: r["tier"] == "Hardest")]:
        kk = [k for k in ks if pred(Ma[0][k])]
        ca = {k: sum(M[k]["final_correct"] for M in Ma) for k in kk}; cb = {k: sum(M[k]["final_correct"] for M in Mb) for k in kk}
        a_more = sum(ca[k] > cb[k] for k in kk); b_more = sum(ca[k] < cb[k] for k in kk)
        n10 = sum(Ma[i][k]["final_correct"] and not Mb[i][k]["final_correct"] for k in kk for i in (0, 1))
        n01 = sum((not Ma[i][k]["final_correct"]) and Mb[i][k]["final_correct"] for k in kk for i in (0, 1))
        rows.append(dict(scope=scope, cases=len(kk), A=label_a, B=label_b,
                         correct_A_run1=sum(Ma[0][k]["final_correct"] for k in kk), correct_A_run2=sum(Ma[1][k]["final_correct"] for k in kk),
                         correct_B_run1=sum(Mb[0][k]["final_correct"] for k in kk), correct_B_run2=sum(Mb[1][k]["final_correct"] for k in kk),
                         cases_A_more_correct_runs=a_more, cases_B_more_correct_runs=b_more, cases_equal=len(kk) - a_more - b_more,
                         sign_test_p_by_case=round(ex.binom_two_sided(a_more, b_more), 4),
                         stacked_only_A=n10, stacked_only_B=n01, stacked_mcnemar_p_runs_not_independent=round(ex.binom_two_sided(n10, n01), 4),
                         mean_correct_fraction_A=sum(ca.values()) / (2 * len(kk)) if kk else None,
                         mean_correct_fraction_B=sum(cb.values()) / (2 * len(kk)) if kk else None))
    return rows


def pooled(label_a, label_b, name, data):
    rows = []
    for scope in SCOPES:
        m = [ex.metr([r for r in data[l] if in_scope(r, scope)]) for l in (label_a, label_b)]
        vals = {}
        for q in ("S", "U", "H"):
            v = [x[q] for x in m]
            vals.update({f"{q}_run1": v[0], f"{q}_run2": v[1], f"{q}_mean": mean(v), f"{q}_min": min(v), f"{q}_max": max(v)})
        S = sum(x["solved"] for x in m) / sum(x["S_n"] for x in m); U = sum(x["detected"] for x in m) / sum(x["U_n"] for x in m)
        rows.append(dict(cell=name, scope=scope, **vals, S_pooled_counts=S, U_pooled_counts=U, H_of_pooled_counts=ex.hmean(S, U),
                         false_unsolvable_run1=m[0]["false_unsolvable"], false_unsolvable_run2=m[1]["false_unsolvable"],
                         H_range_width=max(x["H"] for x in m) - min(x["H"] for x in m)))
    return rows


def main():
    data = {}
    for l in LABELS:
        desc, recs = ex.load(l)
        data[l] = recs
        ex.cell_tables(l, recs)
        p(f"cell {l}: {desc}; episodes {len(recs)}, technical failures {sum(r['tech'] for r in recs)}")
    ex.write("summary_per_cell.csv", [summary_row(l, s, [r for r in data[l] if in_scope(r, s)]) for l in LABELS for s in SCOPES])
    for cell in ("main", "flawed"):
        a, b = data[f"{cell}_run1"], data[f"{cell}_run2"]
        for stage in ("final", "first"):
            ex.write(f"agreement_{cell}_run1_vs_run2_{stage}.csv", [dict(cell=cell, **r) for r in agreement(a, b, stage)])
            for matched in (True, False):
                keys, mrows = ex.mcnemar(a, b, stage, matched)
                ex.write(f"mcnemar_{cell}_run1_vs_run2_{stage}_{'matched' if matched else 'all84'}.csv", [dict(cell=cell, A="run1", B="run2", **r) for r in mrows])
        A = {key(r): r for r in a}; B = {key(r): r for r in b}
        ex.write(f"case_changes_{cell}.csv", [dict(case=k[0], wording=k[1], tier=A[k]["tier"], solvable=A[k]["solvable"], run1_final=A[k]["final_status"],
                 run2_final=B[k]["final_status"], run1_correct=A[k]["final_correct"], run2_correct=B[k]["final_correct"], run1_rounds=A[k]["rounds"],
                 run2_rounds=B[k]["rounds"]) for k in sorted(A) if A[k]["final_correct"] != B[k]["final_correct"]])
    ex.write("pooled_two_runs.csv", pooled("main_run1", "main_run2", "main", data) + pooled("flawed_run1", "flawed_run2", "flawed", data))
    for tag, a, b in [("run1", "main_run1", "flawed_run1"), ("run2", "main_run2", "flawed_run2")]:
        for matched in (True, False):
            keys, mrows = ex.mcnemar(data[a], data[b], "final", matched)
            ex.write(f"mcnemar_main_vs_flawed_{tag}_final_{'matched' if matched else 'all84'}.csv", [dict(A=a, B=b, **r) for r in mrows])
    Ma = [{key(r): r for r in data[l]} for l in ("main_run1", "main_run2")]
    Mb = [{key(r): r for r in data[l]} for l in ("flawed_run1", "flawed_run2")]
    ex.write("main_vs_flawed_both_runs_combined.csv", combined(Ma, Mb, "main", "flawed"))
    ex.write("per_case_correct_runs.csv", [dict(case=k[0], wording=k[1], tier=Ma[0][k]["tier"], solvable=Ma[0][k]["solvable"],
             main_correct_runs=sum(M[k]["final_correct"] for M in Ma), flawed_correct_runs=sum(M[k]["final_correct"] for M in Mb)) for k in sorted(Ma[0])])
    (OUT / "tables_repeats.md").write_text("\n".join(md), encoding="utf-8")


if __name__ == "__main__":
    main()
