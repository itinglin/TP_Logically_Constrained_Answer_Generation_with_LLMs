"""Loop 1 (test 1) comparison: plan (thinking on, test_plan 26 Dec) vs ablation (thinking off), minicpm5-2b. Saved files only."""
import csv, json, glob, collections, statistics as st
from pathlib import Path
H = Path.home()
plan_rounds = list(csv.DictReader(open(H / "tp_minicpm_results/analysis/test1_rounds.csv", encoding="utf-8")))
plan_runs = list(csv.DictReader(open(H / "tp_minicpm_results/analysis/test1_runs.csv", encoding="utf-8")))
base = H / "tp_minicpm_nothink/Shape synthesis loop/results/"
COUNTED = [("2026-12-28_1045", "1"), ("2026-12-28_1619", "1"), ("2026-12-28_1619", "2"), ("2026-12-28_1801", "1"), ("2026-12-28_1801", "2")]
EXTRA = [("2026-12-28_1802", "1")]   # duplicate start, not counted
abl = []
for exp, run in COUNTED + EXTRA:
    d = base / f"{exp}_tp1_JS_minicpm5-2b"
    rows = [json.loads(l) for l in (d / "stats.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
    rs = [r for r in rows if str(r.get("repeat")) == run and not r.get("error")]
    status = json.loads((d / f"minicpm5-2b/Hard/run{run}/final/status.json").read_text(encoding="utf-8"))
    ev = d / f"minicpm5-2b/Hard/run{run}/final/evaluation/evaluation.json"
    gold = json.loads(ev.read_text(encoding="utf-8")) if ev.is_file() else None
    abl.append(dict(experiment=exp, run=run, counted=(exp, run) in COUNTED, rounds=len(rs), self_gate_passed=status["verified"],
                    replies_capped_length=sum(r["finish_reason"] == "length" for r in rs),
                    completion_tokens=sum(r["completion_tokens"] for r in rs), total_tokens=sum(r["total_tokens"] for r in rs),
                    seconds=round(sum(r["seconds"] for r in rs)), stages="; ".join(f"{k} {v}" for k, v in collections.Counter(r["failed_stage"] for r in rs).items()),
                    gold_scored=bool(gold), gold_failed_stage=(gold or {}).get("failed_stage"), gold_rules_ok=(gold or {}).get("rules_ok"),
                    ontology_parses=None))
import rdflib
for a in abl:
    f = base / f"{a['experiment']}_tp1_JS_minicpm5-2b/minicpm5-2b/Hard/run{a['run']}/final"
    ok = []
    for n in ("Ontology.ttl", "SHACL.ttl"):
        try:
            rdflib.Graph().parse(f / n, format="turtle"); ok.append("ok")
        except Exception as e:
            ok.append("missing" if not (f / n).is_file() else "syntax error")
    a["ontology_parses"], a["shacl_parses"] = ok
with open(H / "tp_minicpm_results/ablation/loop1_nothink_runs.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(abl[0])); w.writeheader(); w.writerows(abl)
c = [a for a in abl if a["counted"]]
nrep = sum(a["rounds"] for a in c); ncap = sum(a["replies_capped_length"] for a in c)
pn = len(plan_rounds); pc = sum(r["finish_reason"] == "length" for r in plan_rounds)
out = [dict(condition="plan: thinking ON (test 1, 26 Dec)", runs=5, self_gate_passed=sum(r["self_pass"] == "True" for r in plan_runs), gold_passed=0,
            replies=pn, capped=pc, capped_share=round(pc / pn, 3), rounds_mean=st.mean(int(r["rounds"]) for r in plan_runs),
            tokens_per_run_mean=round(st.mean(int(r["tokens"]) for r in plan_runs)),
            completion_tokens_per_reply_mean=round(st.mean(int(r["completion_tokens"]) for r in plan_rounds))),
       dict(condition="ablation: thinking OFF in Loop 1 (5 counted runs)", runs=5, self_gate_passed=sum(a["self_gate_passed"] for a in c),
            gold_passed=0, replies=nrep, capped=ncap, capped_share=round(ncap / nrep, 3), rounds_mean=st.mean(a["rounds"] for a in c),
            tokens_per_run_mean=round(st.mean(a["total_tokens"] for a in c)),
            completion_tokens_per_reply_mean=round(sum(a["completion_tokens"] for a in c) / nrep))]
with open(H / "tp_minicpm_results/ablation/loop1_plan_vs_nothink.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(out[0])); w.writeheader(); w.writerows(out)
for r in out + abl: print(r)
