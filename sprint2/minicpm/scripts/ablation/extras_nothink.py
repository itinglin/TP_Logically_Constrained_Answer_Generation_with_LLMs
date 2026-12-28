"""Extra tables from saved minicpm5-2b results (no model calls). Reuses the metric definitions of
sprint2/gemma (plan_tables.metrics, best_failed_report.summarize/review, plan_audit.attempts/matched) and adds
rule counts per reply, first->final transitions, tokens per completed episode, exact McNemar tests.
usage: extras.py --cells main[,maki][,flawed] --compare main:maki,main:flawed"""
import argparse, csv, json, math, collections
from pathlib import Path
from statistics import mean

ROOT = Path.home() / "tp_minicpm"
RES = Path.home() / "tp_minicpm_results"
IN = RES / "analysis_extra"
OUT = RES / "ablation"   # new outputs only; the earlier analysis_extra files are read, never changed
CELLS = {  # label: (description, case table, rounds table, dir with the attempt folders)
    "main": ("t5_standard: qwen3.8-27b-thinking run1 SHACL (main test 5)",
             (RES / "analysis/test5_8_cases.csv", RES / "analysis/generated_rounds.csv", "5"),
             ROOT / "loop_pipeline/results_test_plan/t5_standard/minicpm5-2b/shared"),
    "maki": ("t5_standard_makichat_shacl: maki-chat run1 SHACL",
             (IN / "t5_makichat_run1_shacl/cases.csv", IN / "t5_makichat_run1_shacl/rounds.csv", None),
             ROOT / "loop_pipeline/results_test_plan/t5_standard_makichat_shacl/minicpm5-2b/shared"),
    "flawed": ("x5_flawed_makichat_run2: maki-chat run2 bundle (failed its own gate)",
               (IN / "x5_flawed_makichat_run2/cases.csv", IN / "x5_flawed_makichat_run2/rounds.csv", None),
               ROOT / "loop_pipeline/results_test_plan/x5_flawed_makichat_run2/minicpm5-2b/shared"),
    "own": ("x6_own_nothink_validator: minicpm5-2b own SHACL (thinking OFF in Loop 1; ablation, bundle did not pass its gate)",
            (OUT / "x6_own_nothink_validator/cases.csv", OUT / "x6_own_nothink_validator/rounds.csv", None),
            ROOT / "loop_pipeline/results_test_plan/x6_own_nothink_validator/minicpm5-2b/shared"),
}
CAT = {"unsolvable_correct": "claims UNSOLVABLE", "unsolvable_incorrect": "claims UNSOLVABLE", "gold_pass": "valid solution",
       "gold_violations": "invalid solution", "identity_failure": "invalid solution", "vocabulary_mismatch": "invalid solution",
       "missing_answer": "no usable answer", "parse_failure": "no usable answer", "technical_failure": "no result"}
RULES = ["2", "3", "4", "5", "6", "7"]


def lines(p):
    return [json.loads(l) for l in Path(p).read_text(encoding="utf-8").splitlines() if l.strip()]


def csv_rows(p, test=None):
    with open(p, newline="", encoding="utf-8") as f:
        return [r for r in csv.DictReader(f) if test is None or r["test"] == test]


def write(name, rows):
    OUT.mkdir(parents=True, exist_ok=True)
    if not rows:
        return
    with (OUT / name).open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(dict.fromkeys(k for r in rows for k in r))); w.writeheader(); w.writerows(rows)


def fmt(x):
    return "" if x is None else (f"{x:.3f}" if isinstance(x, float) else str(x))


def load(label):
    desc, (cp, rp, test), cdir = CELLS[label]
    cases, rounds = csv_rows(cp, test), csv_rows(rp, test)
    by = collections.defaultdict(dict)
    for r in cases:
        by[r["case"], r["wording"]][r["stage"]] = r
    rr = collections.defaultdict(list)
    for r in rounds:
        rr[r["case"], r["wording"]].append(r)
    recs = []
    for key, st in by.items():
        f, l = st["first"], st["final"]
        tech = l["status"] == "technical_failure"
        rec = dict(case=key[0], wording=key[1], tier=l["tier"], solvable=l["solvable"] == "True",
                   first_status=f["status"], first_correct=f["correct"] == "True", first_rules=f.get("rules", ""),
                   final_status=l["status"], final_correct=(l["correct"] == "True"), tech=tech,
                   rounds=int(l["rounds"]), tokens=int(l["tokens"]), path=l.get("path", ""), loop_vs_gold="", final_feedback="")
        folders = sorted(cdir.glob(f"*/{key[0]}_{key[1]}"))
        att = []
        for fo in folders:
            lg = fo / "stats.jsonl"
            reps = lines(lg) if lg.is_file() else []
            att.append(dict(done=(fo / "result.json").is_file(), tokens=sum(x["total_tokens"] for x in reps)))
        rec["attempts"] = len(folders)
        rec["interrupted_tokens"] = sum(a["tokens"] for a in att if not a["done"])
        rec["interrupted_attempts"] = sum(not a["done"] for a in att)
        if not tech:
            res = json.loads((ROOT / rec["path"]).read_text(encoding="utf-8"))
            rec["loop_vs_gold"] = res.get("loop_vs_gold") or ""
            logs = lines((ROOT / rec["path"]).with_name("stats.jsonl"))
            rec["final_feedback"] = ";".join(sorted(logs[-1].get("by_rule") or {}))
            rec["length_stops"] = sum(x["finish_reason"] == "length" for x in logs)
            rec["loop_rounds"] = [dict(conforms=x.get("conforms"), unsolv=x.get("unsolvable"), by_rule=sorted(x.get("by_rule") or {})) for x in logs]
        else:
            rec["length_stops"] = 0
        rec["rounds_detail"] = rr.get(key, [])
        recs.append(rec)
    recs.sort(key=lambda r: (r["case"], r["wording"]))
    return desc, recs


def hmean(s, u):
    return None if None in (s, u) else (2 * s * u / (s + u) if s + u else 0.0)


def metr(rs, stage="final"):
    c = lambda r: r["final_correct"] if stage == "final" else r["first_correct"]
    st = lambda r: r["final_status"] if stage == "final" else r["first_status"]
    sol = [r for r in rs if r["solvable"]]; imp = [r for r in rs if not r["solvable"]]
    s = sum(map(c, sol)) / len(sol) if sol else None; u = sum(map(c, imp)) / len(imp) if imp else None
    return dict(n=len(rs), correct=sum(map(c, rs)), solved=sum(map(c, sol)), S_n=len(sol), S=s, detected=sum(map(c, imp)),
                U_n=len(imp), U=u, H=hmean(s, u), false_unsolvable=sum(st(r) == "unsolvable_incorrect" for r in sol),
                technical_failures=sum(r["tech"] for r in rs))


def scopes(rs):
    yield "all", rs
    for w in ("pv1", "pv3b"):
        yield w, [r for r in rs if r["wording"] == w]
    for t in ("Hard", "Hardest"):
        yield t, [r for r in rs if r["tier"] == t]
    for t in ("Hard", "Hardest"):
        for w in ("pv1", "pv3b"):
            yield f"{t}/{w}", [r for r in rs if r["tier"] == t and r["wording"] == w]


def cell_tables(label, recs):
    out = {}
    # 1 tier / wording split, first and final
    rows = []
    for stage in ("first", "final"):
        for scope, rs in scopes(recs):
            rows.append(dict(cell=label, stage=stage, scope=scope, **metr(rs, stage)))
    write(f"{label}_by_tier_wording.csv", rows); out["split"] = rows
    # 2 rule violations per reply (rule counted once per reply; only replies that reached the gold SHACL)
    rr = [d for r in recs for d in r["rounds_detail"]]
    reached = [d for d in rr if d["checked_rules"]]
    fin = [d for d in reached if d["is_final"] == "True"]
    first = [d for d in reached if d["round"] == "1"]
    def cnt(ds):
        c = collections.Counter(x for d in ds for x in d["rules"].split(";") if x)
        return {f"R{k}": c.get(k, 0) for k in RULES}
    rows = [dict(cell=label, group="all replies of completed episodes", replies=len(rr), reached_gold_shacl=len(reached), **cnt(reached)),
            dict(cell=label, group="first replies", replies=sum(d["round"] == "1" for d in rr), reached_gold_shacl=len(first), **cnt(first)),
            dict(cell=label, group="final replies (RDF answers only)", replies=sum(d["is_final"] == "True" for d in rr), reached_gold_shacl=len(fin), **cnt(fin))]
    status = collections.Counter(d["status"] for d in rr)
    rows.append(dict(cell=label, group="reply status (all replies): " + ", ".join(f"{k} {v}" for k, v in sorted(status.items()))))
    write(f"{label}_rule_violations.csv", rows); out["rules"] = rows
    # 3 transitions first -> final
    t = collections.Counter()
    for r in recs:
        if r["tech"]:
            continue
        t[("solvable" if r["solvable"] else "unsolvable", CAT[r["first_status"]], CAT[r["final_status"]], r["final_correct"])] += 1
    rows = [dict(cell=label, case_type=a, first_reply=b, final_answer=c, final_correct=d, cases=n) for (a, b, c, d), n in sorted(t.items())]
    chg = collections.Counter((r["first_correct"], r["final_correct"]) for r in recs if not r["tech"])
    rows.append(dict(cell=label, case_type="all", first_reply="first correct -> final", final_answer="wrong->right %d, right->wrong %d, right->right %d, wrong->wrong %d" % (
        chg[(False, True)], chg[(True, False)], chg[(True, True)], chg[(False, False)])))
    fu = [r for r in recs if r["solvable"] and not r["tech"]]
    rows.append(dict(cell=label, case_type="solvable", first_reply="false UNSOLVABLE first", final_answer="false UNSOLVABLE final",
                     cases=f"{sum(r['first_status']=='unsolvable_incorrect' for r in fu)} -> {sum(r['final_status']=='unsolvable_incorrect' for r in fu)}"))
    write(f"{label}_first_to_final.csv", rows); out["trans"] = rows
    # 4 tokens
    done = [r for r in recs if not r["tech"]]
    rep = [d for r in done for d in r["rounds_detail"]]
    corr = [r for r in done if r["final_correct"]]
    tok = lambda rs: sum(r["tokens"] for r in rs)
    rows = [dict(cell=label, completed_episodes=len(done), tokens_completed=tok(done), tokens_per_episode=round(tok(done) / len(done)),
                 rounds_mean=round(mean(r["rounds"] for r in done), 3), replies=len(rep),
                 replies_capped_length=sum(d["finish_reason"] == "length" for d in rep),
                 capped_share=round(sum(d["finish_reason"] == "length" for d in rep) / len(rep), 4),
                 first_replies_capped=sum(r["rounds_detail"][0]["finish_reason"] == "length" for r in done),
                 episodes_with_capped_reply=sum(r["length_stops"] > 0 for r in done),
                 episodes_with_capped_reply_final_correct=sum(r["length_stops"] > 0 and r["final_correct"] for r in done),
                 capped_replies_status="; ".join(f"{k} {v}" for k, v in sorted(collections.Counter(d["status"] for d in rep if d["finish_reason"] == "length").items())),
                 tokens_per_correct_answer=round(tok(done) / len(corr)) if corr else None,
                 tokens_mean_correct_episodes=round(tok(corr) / len(corr)) if corr else None,
                 tokens_mean_wrong_episodes=round(tok([r for r in done if not r["final_correct"]]) / max(1, len(done) - len(corr))),
                 tokens_first_replies=sum(int(r["rounds_detail"][0]["tokens"]) for r in done),
                 interrupted_attempts=sum(r["interrupted_attempts"] for r in recs),
                 tokens_in_interrupted_attempts=sum(r["interrupted_tokens"] for r in recs),
                 cases_with_interrupted_attempt=sum(r["interrupted_attempts"] > 0 for r in recs))]
    for scope, rs in list(scopes(recs))[1:5]:
        d = [r for r in rs if not r["tech"]]
        rows[0][f"tokens_per_episode[{scope}]"] = round(tok(d) / len(d))
    write(f"{label}_tokens.csv", rows); out["tokens"] = rows
    # 5 loop vs gold and rounds that were not needed
    lvg = collections.Counter(r["loop_vs_gold"] or "(UNSOLVABLE answer or none)" for r in done)
    extra = 0; ex_cases = []
    for r in done:
        ds = r["rounds_detail"]
        okr = [int(d["round"]) for d in ds if d["status"] == "gold_pass"]
        if okr and min(okr) < len(ds):
            extra += 1; ex_cases.append(f"{r['case']}_{r['wording']}(gold-valid from round {min(okr)} of {len(ds)})")
    ff = collections.Counter(x for r in done if not r["final_correct"] for x in r["final_feedback"].split(";") if x)
    rows = [dict(cell=label, loop_vs_gold="; ".join(f"{k}: {v}" for k, v in sorted(lvg.items())),
                 episodes_with_a_gold_valid_reply_before_the_last_round=extra, which=" ".join(ex_cases),
                 final_feedback_rules_of_wrong_episodes="; ".join(f"{k}: {v}" for k, v in ff.most_common()))]
    write(f"{label}_loop_vs_gold.csv", rows); out["lvg"] = rows
    # 6 per problem (both wordings)
    pb = collections.defaultdict(list)
    for r in recs:
        pb[r["case"]].append(r["final_correct"])
    pc = collections.Counter((sum(v), len(v)) for v in pb.values())
    rows = [dict(cell=label, correct_wordings=f"{a} of {b}", problems=n) for (a, b), n in sorted(pc.items())]
    write(f"{label}_problem_level.csv", rows); out["problem"] = rows
    # 7 case list
    write(f"{label}_cases_flat.csv", [{k: v for k, v in r.items() if k not in ("rounds_detail", "loop_rounds")} for r in recs])
    return out


def binom_two_sided(b, c):
    n = b + c
    if n == 0:
        return 1.0
    k = min(b, c)
    p = sum(math.comb(n, i) for i in range(k + 1)) / 2 ** n
    return min(1.0, 2 * p)


def mcnemar(a, b, stage="final", matched=True):
    A = {(r["case"], r["wording"]): r for r in a}; B = {(r["case"], r["wording"]): r for r in b}
    keys = sorted(set(A) & set(B))
    if matched:
        keys = [k for k in keys if not A[k]["tech"] and not B[k]["tech"]]
    col = "final_correct" if stage == "final" else "first_correct"
    rows = []
    for scope, pred in [("all", lambda r: True), ("solvable", lambda r: r["solvable"]), ("unsolvable", lambda r: not r["solvable"]),
                        ("Hard", lambda r: r["tier"] == "Hard"), ("Hardest", lambda r: r["tier"] == "Hardest"),
                        ("pv1", lambda r: r["wording"] == "pv1"), ("pv3b", lambda r: r["wording"] == "pv3b")]:
        ks = [k for k in keys if pred(A[k])]
        n11 = sum(A[k][col] and B[k][col] for k in ks); n10 = sum(A[k][col] and not B[k][col] for k in ks)
        n01 = sum(not A[k][col] and B[k][col] for k in ks); n00 = sum(not A[k][col] and not B[k][col] for k in ks)
        rows.append(dict(stage=stage, scope=scope, cases=len(ks), both_correct=n11, only_A=n10, only_B=n01, both_wrong=n00,
                         correct_A=n11 + n10, correct_B=n11 + n01, exact_mcnemar_p_two_sided=round(binom_two_sided(n10, n01), 4)))
    # problem level sign test on the number of correct wordings per problem (ties dropped)
    pa, pbm = collections.defaultdict(int), collections.defaultdict(int)
    pn = collections.Counter()
    for k in keys:
        pa[k[0]] += A[k][col]; pbm[k[0]] += B[k][col]; pn[k[0]] += 1
    up = sum(pa[p] > pbm[p] for p in pn); dn = sum(pa[p] < pbm[p] for p in pn)
    rows.append(dict(stage=stage, scope="problem level (sign test on correct wordings per problem, ties dropped)", cases=len(pn),
                     only_A=up, only_B=dn, both_correct=sum(pa[p] == pbm[p] for p in pn), exact_mcnemar_p_two_sided=round(binom_two_sided(up, dn), 4)))
    return keys, rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cells", default="main,maki")
    ap.add_argument("--compare", default="main:maki")
    a = ap.parse_args()
    data, md = {}, []
    for label in a.cells.split(","):
        desc, recs = load(label)
        data[label] = recs
        t = cell_tables(label, recs)
        md.append(f"\n## cell {label}: {desc}")
        for k, rows in t.items():
            md.append(f"\n### {k}")
            for r in rows:
                md.append("- " + "; ".join(f"{kk}={fmt(v)}" for kk, v in r.items() if v not in ("", None)))
    for pair in filter(None, a.compare.split(",")):
        x, y = pair.split(":")
        for matched in (True, False):
            for stage in ("final", "first"):
                keys, rows = mcnemar(data[x], data[y], stage, matched)
                tag = "matched" if matched else "all84"
                write(f"mcnemar_{x}_vs_{y}_{stage}_{tag}.csv", [dict(A=x, B=y, **r) for r in rows])
                md.append(f"\n## McNemar {x} (A) vs {y} (B), stage {stage}, {tag} ({len(keys)} cases)")
                for r in rows:
                    md.append("- " + "; ".join(f"{k}={v}" for k, v in r.items()))
        A = {(r["case"], r["wording"]): r for r in data[x]}; B = {(r["case"], r["wording"]): r for r in data[y]}
        write(f"disagreements_{x}_vs_{y}.csv", [dict(case=k[0], wording=k[1], tier=A[k]["tier"], solvable=A[k]["solvable"],
              **{f"{x}_final": A[k]["final_status"], f"{y}_final": B[k]["final_status"], f"{x}_correct": A[k]["final_correct"], f"{y}_correct": B[k]["final_correct"]})
              for k in sorted(A) if A[k]["final_correct"] != B[k]["final_correct"] or A[k]["tech"] != B[k]["tech"]])
    (OUT / f"tables_{'_'.join(a.cells.split(','))}.md").write_text("\n".join(md), encoding="utf-8")
    print("\n".join(md))


if __name__ == "__main__":
    main()
