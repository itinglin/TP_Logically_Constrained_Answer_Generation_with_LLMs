"""Task A supplement: original cell t5_standard_makichat_shacl as is vs the cell with the 4 recovered cases added.
Reads saved files only. Originals unchanged."""
import csv, json, sys
from pathlib import Path
from statistics import mean
R = Path.home() / "tp_minicpm"
orig = list(csv.DictReader(open(Path.home() / "tp_minicpm_results/analysis_extra/t5_makichat_run1_shacl/cases.csv", encoding="utf-8")))
orig_rounds = list(csv.DictReader(open(Path.home() / "tp_minicpm_results/analysis_extra/t5_makichat_run1_shacl/rounds.csv", encoding="utf-8")))
fin = {(r["case"], r["wording"]): r for r in orig if r["stage"] == "final"}
rec = Path(sys.argv[1])
new = {}
for res in rec.glob("*/*/result.json"):
    d = json.loads(res.read_text(encoding="utf-8"))
    logs = [json.loads(l) for l in res.with_name("stats.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
    key = (d["case_id"], d["variant"])
    new[key] = dict(solvable=d["expected_solvable"], outcome=d["outcome"], rounds=len(logs), tokens=sum(l["total_tokens"] for l in logs),
                    capped=sum(l["finish_reason"] == "length" for l in logs), correct=d["outcome"] in ("solved", "unsolvable_correct"))
def table(rows):
    sol = [r for r in rows if r["solvable"]]; imp = [r for r in rows if not r["solvable"]]
    s = sum(r["correct"] for r in sol); u = sum(r["correct"] for r in imp)
    S, U = s / 56, u / 28
    H = 2 * S * U / (S + U)
    return dict(S=f"{s}/56", U=f"{u}/28", H=round(H, 3), false_unsolvable=sum(r["outcome"] == "unsolvable_incorrect" for r in sol),
                episodes=len(rows), rounds_mean=round(mean(r["rounds"] for r in rows), 3), tokens_mean=round(mean(r["tokens"] for r in rows)),
                capped=sum(r["capped"] for r in rows), replies=sum(r["rounds"] for r in rows))
base = []
cap = {}
for r in orig_rounds:
    cap.setdefault((r["case"], r["wording"]), []).append(r)
for k, r in fin.items():
    if r["status"] == "technical_failure":
        continue
    rs = cap[k]
    base.append(dict(solvable=r["solvable"] == "True", outcome="unsolvable_incorrect" if r["status"] == "unsolvable_incorrect" else r["status"],
                     rounds=int(r["rounds"]), tokens=int(r["tokens"]), capped=sum(x["finish_reason"] == "length" for x in rs),
                     correct=r["correct"] == "True"))
# the 4 missing count as wrong in the original (plan rule), so S/U use the full 56/28 denominators
add = [dict(v, outcome="unsolvable_incorrect" if v["outcome"] == "unsolvable_wrong" else v["outcome"]) for v in new.values()]
print("original (80 completed + 4 counted wrong):", table(base))
print("with the 4 recovered cases (84 completed):", table(base + add))
for k, v in sorted(new.items()):
    print(k, v)
