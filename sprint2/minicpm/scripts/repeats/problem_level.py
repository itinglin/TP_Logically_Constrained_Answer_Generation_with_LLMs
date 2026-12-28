"""Problem-level paired comparison main vs flawed, both runs combined (offline). Per problem: number of correct episodes of 4 (2 wordings x 2 runs)."""
import csv, math, collections
from pathlib import Path
D = Path.home() / "tp_minicpm_results/repeats"
rows = list(csv.DictReader(open(D / "per_case_correct_runs.csv", encoding="utf-8")))
by = collections.defaultdict(lambda: [0, 0, 0, None])
for r in rows:
    b = by[r["case"]]; b[0] += int(r["main_correct_runs"]); b[1] += int(r["flawed_correct_runs"]); b[2] += 1; b[3] = (r["tier"], r["solvable"])
def p2(a, b):
    n = a + b
    return 1.0 if n == 0 else min(1.0, 2 * sum(math.comb(n, i) for i in range(min(a, b) + 1)) / 2 ** n)
out = []
for scope, pred in [("all", lambda v: True), ("solvable", lambda v: v[3][1] == "True"), ("unsolvable", lambda v: v[3][1] == "False"),
                    ("Hard", lambda v: v[3][0] == "Hard"), ("Hardest", lambda v: v[3][0] == "Hardest")]:
    vs = [v for v in by.values() if pred(v)]
    a = sum(v[0] > v[1] for v in vs); b = sum(v[0] < v[1] for v in vs)
    out.append(dict(scope=scope, problems=len(vs), main_more_correct_episodes=a, flawed_more_correct_episodes=b, equal=len(vs) - a - b,
                    correct_episodes_main=sum(v[0] for v in vs), correct_episodes_flawed=sum(v[1] for v in vs), episodes_per_cell=sum(v[2] for v in vs) * 2,
                    sign_test_p_two_sided=round(p2(a, b), 4)))
with open(D / "main_vs_flawed_problem_level_both_runs.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(out[0])); w.writeheader(); w.writerows(out)
for r in out: print(r)
