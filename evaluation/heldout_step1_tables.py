"""Step 1 held-out tables from a connected evaluation (python -m evaluation.evaluation_pipeline).

H per model x arm (all cases, per wording, per tier), the no-loop baseline (first reply), error types, average
rounds and tokens (from the saved stats.jsonl), exact McNemar tests on matched cases (A vs C, C vs C+R, own J vs
Gold placements-only, Gold full-graph vs Gold placements-only) and the problems that fail most often. Reads saved files only; no LLM calls.

    python -m evaluation.heldout_step1_tables --connected <connected dir> --output STEP1_ANALYSIS.md [--max-case 30]
"""
import argparse, csv, json, collections, math
from pathlib import Path

parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
parser.add_argument("--connected", type=Path, required=True)
parser.add_argument("--output", type=Path, required=True)
parser.add_argument("--repo", type=Path, default=Path(__file__).resolve().parent.parent,
                    help="repository root with loop_pipeline/results_bundle (for rounds and tokens)")
parser.add_argument("--min-case", type=int, default=1, help="lowest held-out case number to include (ho_NNN)")
parser.add_argument("--max-case", type=int, default=30, help="highest held-out case number to include (ho_NNN)")
args = parser.parse_args()
conn, repo, out = args.connected, args.repo, args.output
in_range = lambda cid: cid.startswith("ho_") and args.min_case <= int(cid[3:]) <= args.max_case
finals = [r for r in csv.DictReader(open(conn / "per_final_results.csv", encoding="utf-8")) if in_range(r["problem_id"])]
answers = [r for r in csv.DictReader(open(conn / "per_answer_results.csv", encoding="utf-8")) if in_range(r["problem_id"])]
# Gold arms: the full-graph loop (reference, Sprint 1 contract: the answer restates every fact) and the
# placements-only loop (upper bound: same answer contract as own J, the loop check is the final score)
GFG, GP = "Gold full-graph loop (reference)", "Gold placements-only (upper bound)"
ARM = lambda r: ((GP if r.get("answer_content") == "placements_only" else GFG)
                 if r["experiment_family"] == "gold_upper_bound" else r["variant"])
MODELS = ["maki-chat", "qwen3.8-27b", "qwen3.8-27b-thinking", "qwen3.8-27b-short"]
ARMS = ["A", "C", "C+R", GFG, GP]

def metrics(rows):
    s = [r for r in rows if r["expected_solvable"] == "True"]
    u = [r for r in rows if r["expected_solvable"] == "False"]
    cs = sum(r["task_correct"] == "True" for r in s); cu = sum(r["task_correct"] == "True" for r in u)
    As = cs / len(s) if s else float("nan"); Au = cu / len(u) if u else float("nan")
    H = 2 * As * Au / (As + Au) if s and u and As + Au else 0.0
    # false UNSOLVABLE: solvable answered UNSOLVABLE; assignment on unsolvable: wrong graph for unsolvable
    fu = sum(r["validation_status"] == "unsolvable_incorrect" for r in s)
    return dict(n=len(rows), H=H, cs=cs, ns=len(s), cu=cu, nu=len(u), false_unsolvable=fu,
                graph_on_unsolvable=len(u) - cu, wrong_graph_solvable=len(s) - cs - fu)

def pct(x): return "–" if x != x else f"{100 * x:.1f}%"

# rounds and tokens from the saved stats.jsonl (same case folders as the scored runs)
cost = collections.defaultdict(lambda: [0, 0, 0])
for p in (repo / "loop_pipeline/results_bundle").rglob("stats.jsonl"):
    cid = p.parent.name.split("_pv")[0]
    if not in_range(cid):
        continue
    rows = [json.loads(l) for l in p.read_text(encoding="utf-8").splitlines() if l.strip()]
    r0 = rows[0]
    arm = ((GP if r0.get("answer_content") == "placements_only" else GFG)
           if r0.get("prompt_ontology") == "gold" else r0["loop2_variant"])
    if arm == "C" and r0.get("max_revision_requests"): arm = "C+R"
    c = cost[(r0["model"], arm)]
    c[0] += 1; c[1] += max(r["round"] for r in rows); c[2] += sum(r.get("total_tokens") or 0 for r in rows)

lines = []
def table(title, keyf, groups):
    lines.append(f"\n## {title}\n")
    lines.append("| Model | Arm | " + " | ".join(groups) + " |")
    lines.append("|---|---|" + "---|" * len(groups))
    for m in MODELS:
        for a in ARMS:
            rows = [r for r in finals if r["model"] == m and ARM(r) == a]
            if not rows: continue
            cells = []
            for g in groups:
                sub = [r for r in rows if keyf(r) == g] if g != "all" else rows
                x = metrics(sub)
                cells.append(f"{pct(x['H'])} ({x['cs']}/{x['ns']} · {x['cu']}/{x['nu']})")
            lines.append(f"| {m} | {a} | " + " | ".join(cells) + " |")

lines.append(f"# Step 1 held-out analysis (ho_{args.min_case:03d}-ho_{args.max_case:03d}, own J A/C/C+R and Gold-in-loop)\n")
lines.append("Arms: A / C / C+R = own J SHACL (mapping-first, placements only). Gold full-graph loop "
             "(reference; Sprint 1 contract: the answer restates every fact and the loop compares them with the "
             "given facts). Gold placements-only (upper bound; same answer contract as own J, Gold ontology "
             "and SHACL, the loop check is the final score).\n")
lines.append("qwen3.8-27b-short own J (A / C / C+R) is exploratory: it uses J run3, because J run1 and run2 failed the self gate (their SHACL cannot run in pySHACL); the other models use J run1.\n")
lines.append("Cells: H (solvable correct / solvable · UNSOLVABLE detected / unsolvable). One score: Call C mapping + trusted problem facts + Gold SHACL; UNSOLVABLE checked by the exact solver.")
_tiers = {r["problem_id"]: r["problem_tier"] for r in finals}
N_PROBLEMS = len(_tiers); N_CASES = 3 * N_PROBLEMS
_n = lambda t: sum(v == t for v in _tiers.values())
table(f"All {N_CASES} cases and per wording", lambda r: r["wording"], ["all", "pv1", "pv2a", "pv3b"])
_present = [t for t in ("Hard", "Harder", "Hardest") if _n(t)]
if len(_present) > 1:  # a single tier is already the "all" column
    table("Per tier (" + "; ".join(f"{t}: {_n(t)} problems = {3 * _n(t)} cases" for t in _present) + ")",
          lambda r: r["problem_tier"], _present)

lines.append(f"\n## Errors, rounds and tokens (final answers, {N_CASES} cases each)\n")
lines.append("| Model | Arm | False UNSOLVABLE (solvable) | Rule violations left (solvable) | Assignment for unsolvable | Avg rounds | Avg tokens / case |")
lines.append("|---|---|---|---|---|---|---|")
for m in MODELS:
    for a in ARMS:
        rows = [r for r in finals if r["model"] == m and ARM(r) == a]
        if not rows: continue
        x = metrics(rows); c = cost[(m, a)]
        lines.append(f"| {m} | {a} | {x['false_unsolvable']} | {x['wrong_graph_solvable']} | {x['graph_on_unsolvable']} | "
                     f"{c[1] / c[0]:.2f} | {c[2] / c[0]:,.0f} |")

# round-1 baseline (no loop): first reply of each case
lines.append("\n## No-loop baseline: first reply vs final answer (H)\n")
_hard_tier = _present[-1]  # the hardest tier present
lines.append(f"| Model | Arm | Round 1 all | Final all | Round 1 {_hard_tier} | Final {_hard_tier} |")
lines.append("|---|---|---|---|---|---|")
for m in MODELS:
    for a in ARMS:
        r1 = [r for r in answers if r["model"] == m and ARM(r) == a and r["event"] == "reply" and r["round_id"] == "1"]
        fi = [r for r in finals if r["model"] == m and ARM(r) == a]
        if not fi: continue
        h = lambda rows: pct(metrics(rows)["H"])
        lines.append(f"| {m} | {a} | {h(r1)} | {h(fi)} | {h([r for r in r1 if r['problem_tier'] == _hard_tier])} | "
                     f"{h([r for r in fi if r['problem_tier'] == _hard_tier])} |")

def mcnemar(b, c):
    n = b + c
    if n == 0: return 1.0
    k = min(b, c)
    return min(1.0, 2 * sum(math.comb(n, i) for i in range(k + 1)) / 2 ** n)

key = lambda r: (r["problem_id"], r["wording"])
lines.append(f"\n## Matched comparisons (exact McNemar on the {N_CASES} matched cases)\n")
lines.append("| Model | Left | Right | Left H | Right H | Only left correct | Only right correct | p |")
lines.append("|---|---|---|---|---|---|---|---|")
for m in MODELS:
    for l, rr in (("A", "C"), ("C", "C+R"), ("A", GP), ("C", GP), ("C+R", GP),
                  (GFG, GP)):
        L = {key(r): r for r in finals if r["model"] == m and ARM(r) == l}
        R = {key(r): r for r in finals if r["model"] == m and ARM(r) == rr}
        common = L.keys() & R.keys()
        if not common: continue
        b = sum(L[k]["task_correct"] == "True" and R[k]["task_correct"] != "True" for k in common)
        c = sum(L[k]["task_correct"] != "True" and R[k]["task_correct"] == "True" for k in common)
        lines.append(f"| {m} | {l} | {rr} | {pct(metrics([L[k] for k in common])['H'])} | "
                     f"{pct(metrics([R[k] for k in common])['H'])} | {b} | {c} | {mcnemar(b, c):.2f} |")

lines.append("\n## Problems that fail most often (all arms, final answers)\n")
fails = collections.Counter(); kinds = collections.defaultdict(collections.Counter); tiers = {}
for r in finals:
    tiers[r["problem_id"]] = r["problem_tier"]
    if r["task_correct"] != "True":
        fails[r["problem_id"]] += 1
        kind = ("false UNSOLVABLE" if r["validation_status"] == "unsolvable_incorrect" else
                "assignment for unsolvable" if r["expected_solvable"] == "False" else
                "rule violation left (" + (r["violated_rule_ids"] or "?").replace(";", ",") + ")")
        kinds[r["problem_id"]][kind] += 1
lines.append("| Problem | Tier | Failed finals (of " + str(len({(r['model'], ARM(r), r['wording']) for r in finals})) + ") | Error types |")
lines.append("|---|---|---|---|")
for pid, n in fails.most_common(8):
    lines.append(f"| {pid} | {tiers[pid]} | {n} | " + ", ".join(f"{k} ×{v}" for k, v in kinds[pid].most_common()) + " |")

out.write_text("\n".join(lines) + "\n", encoding="utf-8")
print("\n".join(lines))
