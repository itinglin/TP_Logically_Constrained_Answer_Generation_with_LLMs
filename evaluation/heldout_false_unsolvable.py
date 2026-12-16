"""Harder-tier false UNSOLVABLE analysis for held-out steps 1-3 (own J and thinking's J, A/C with and without
the verbalizer). Reads the saved per_answer/per_final CSVs only; no LLM calls.

    python evaluation/heldout_false_unsolvable.py
"""
import csv, collections, sys
from pathlib import Path
R = Path("evaluation/results")
dirs = [R/"heldout_gold_placements_2026-12-15"] + [d for s in ("heldout_step2_verbalizer_2026-12-16","heldout_step3_thinkingJ_2026-12-16") for d in (R/s).iterdir() if d.is_dir()]
def arm(r):
    if r["experiment_family"]=="gold_upper_bound" or r["variant"] not in ("A","C"): return None
    v = "+V" if "_verbalizer/" in r["episode_id"].replace("\\","/") else ""
    return ("tJ " if r["shape_model"]!=r["model"] else "") + r["variant"] + v
ans = collections.defaultdict(list); fin = {}
for d in dirs:
    for r in csv.DictReader(open(d/"per_answer_results.csv",encoding="utf-8")):
        a = arm(r)
        if a and r["problem_tier"]=="Harder" and r["model"]!="qwen3.8-27b-thinking": ans[(r["model"],a,r["problem_id"],r["wording"])].append(r)
    for r in csv.DictReader(open(d/"per_final_results.csv",encoding="utf-8")):
        a = arm(r)
        if a and r["problem_tier"]=="Harder" and r["model"]!="qwen3.8-27b-thinking": fin[(r["model"],a,r["problem_id"],r["wording"])] = r
stat = collections.defaultdict(collections.Counter)
for k, f in fin.items():
    s = stat[k[:2]]
    rows = sorted([r for r in ans[k] if r["event"]=="reply"], key=lambda r:int(r["round_id"]))
    for r in rows:
        if r["gold_conforms"] in ("True","False") and r["loop_conforms"] in ("True","False"):
            if r["gold_conforms"]=="True" and r["loop_conforms"]=="False": s["false_alarm"]+=1
            if r["gold_conforms"]=="False" and r["loop_conforms"]=="True": s["false_accept"]+=1
            if r["gold_conforms"]=="False" and r["loop_conforms"]=="False": s["true_reject"]+=1
    if f["validation_status"]=="unsolvable_incorrect":
        s["falseUNSOLV"]+=1
        n = int(f["round_id"] or 0)
        s["fU_round1" if n<=1 else "fU_after_feedback"]+=1
        s["fU_pid_"+k[2]]+=1
for k in sorted(stat):
    s = stat[k]; print(k, {x:s[x] for x in ("falseUNSOLV","fU_round1","fU_after_feedback","true_reject","false_alarm","false_accept")}, sorted(x[7:] for x in s if x.startswith("fU_pid_")))
print("---- per false-UNSOLVABLE case: sequence of (round, loop stage, loop_conforms, gold_conforms)")
seqs = collections.Counter(); fa_stage = collections.Counter()
for k, f in fin.items():
    rows = sorted([r for r in ans[k] if r["event"]=="reply"], key=lambda r:int(r["round_id"]))
    for r in rows:
        if r["gold_conforms"]=="True" and r["loop_conforms"]=="False": fa_stage[(k[1].startswith("tJ"), r["loop_validation_stage"])]+=1
    if f["validation_status"]=="unsolvable_incorrect":
        pre = [r for r in rows if r["validation_status"]!="unsolvable_incorrect"]
        had_reject = any(r["loop_conforms"]=="False" for r in pre)
        had_fa = any(r["gold_conforms"]=="True" and r["loop_conforms"]=="False" for r in pre)
        seqs[(k[1].startswith("tJ"), "no assignment before UNSOLVABLE" if not pre else ("after a FALSE ALARM" if had_fa else ("after a correct rejection" if had_reject else "other")))]+=1
for x in sorted(seqs): print(x, seqs[x])
print("false alarms by stage:", dict(fa_stage))
