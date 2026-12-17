"""Held-out step 2 and 3 tables: own J A and C without and with the verbalizer (thinking rewrites the raw SHACL
report), and A+V / C+V on thinking's J for the other answering models.

Reads a connected evaluation (python -m evaluation.evaluation_pipeline) and the saved stats files; no LLM calls.
Arms per answering model: A, C (step 1, detailed feedback) and A+V, C+V (step 2, verbalizer). A verbalizer case is
recognised by its result folder `<model>_verbalizer`.

    python -m evaluation.heldout_step2_tables --connected <connected dir> --output STEP2_ANALYSIS.md
"""
import argparse, csv, json, collections, math
from pathlib import Path

parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
parser.add_argument("--connected", type=Path, nargs="+", required=True,
                    help="one or more connected evaluation folders (e.g. step 1 and the step 2 verbalizer runs)")
parser.add_argument("--output", type=Path, required=True)
parser.add_argument("--min-case", type=int, default=1, help="first ho_ number to include (default 1)")
parser.add_argument("--max-case", type=int, default=50, help="last ho_ number to include (default 50)")
parser.add_argument("--repo", type=Path, default=Path(__file__).resolve().parent.parent)
args = parser.parse_args()
conn, repo = args.connected, args.repo

MODELS = ["maki-chat", "qwen3.8-27b", "qwen3.8-27b-thinking", "qwen3.8-27b-short"]
# own J arms, then step 3 arms on thinking's J (prefix "thinking J"), for answering models other than thinking
TJ = "thinking J "
ARMS = ["A", "C", "A+V", "C+V", TJ + "A+V", TJ + "C+V"]


def is_verbalizer(r):
    return "_verbalizer/" in (r.get("episode_id", "") + r.get("answer_bundle", "")).replace("\\", "/")


def arm(r):
    if r["experiment_family"] == "gold_upper_bound" or r["variant"] not in ("A", "C"):
        return None
    own = r.get("shape_model", r["model"]) == r["model"]
    return ("" if own else TJ) + r["variant"] + ("+V" if is_verbalizer(r) else "")


def load(name):
    rows = [r for d in conn for r in csv.DictReader(open(d / name, encoding="utf-8"))]
    return [r for r in rows if in_range(r["problem_id"]) and r["model"] in MODELS and arm(r)]


def in_range(name):
    return name.startswith("ho_") and args.min_case <= int(name[3:6]) <= args.max_case


finals, answers = load("per_final_results.csv"), load("per_answer_results.csv")


def metrics(rows):
    s = [r for r in rows if r["expected_solvable"] == "True"]
    u = [r for r in rows if r["expected_solvable"] == "False"]
    cs = sum(r["task_correct"] == "True" for r in s); cu = sum(r["task_correct"] == "True" for r in u)
    As = cs / len(s) if s else float("nan"); Au = cu / len(u) if u else float("nan")
    H = 2 * As * Au / (As + Au) if s and u and As + Au else 0.0
    fu = sum(r["validation_status"] == "unsolvable_incorrect" for r in s)
    return dict(H=H, cs=cs, ns=len(s), cu=cu, nu=len(u), false_unsolvable=fu,
                unsolvable_failures=len(u) - cu, other_solvable_failures=len(s) - cs - fu)


def pct(x): return "–" if x != x else f"{100 * x:.1f}%"


# rounds and tokens per (model, arm): answering model tokens from stats.jsonl, verbalizer tokens from
# stats_verbalizer.jsonl (one line per rewritten report)
cost = collections.defaultdict(lambda: [0, 0, 0, 0, 0])  # cases, rounds, answer tokens, verbalizer tokens, calls
for p in (repo / "loop_pipeline/results_bundle").rglob("stats.jsonl"):
    rows = [json.loads(l) for l in p.read_text(encoding="utf-8").splitlines() if l.strip()]
    r0 = rows[0]
    if not in_range(p.parent.name) or r0.get("prompt_ontology") == "gold" or r0.get("max_revision_requests"):
        continue
    a = (("" if r0.get("shape_model", r0["model"]) == r0["model"] else TJ) + r0["loop2_variant"]
         + ("+V" if r0.get("verbalizer_model") else ""))
    c = cost[(r0["model"], a)]
    c[0] += 1; c[1] += max(r["round"] for r in rows); c[2] += sum(r.get("total_tokens") or 0 for r in rows)
    vp = p.parent / "stats_verbalizer.jsonl"
    if vp.is_file():
        v = [json.loads(l) for l in vp.read_text(encoding="utf-8").splitlines() if l.strip()]
        c[3] += sum(int(x.get("tokens") or 0) for x in v); c[4] += len(v)

TIERS = [t for t in ("Hard", "Harder", "Hardest") if any(r["problem_tier"] == t for r in finals)]
HT = TIERS[-1]  # the hardest tier present
lines = [f"# Held-out steps 2 and 3 (ho_{args.min_case:03d}-ho_{args.max_case:03d}): verbalizer on own J and on thinking's J, A and C\n",
         "Arms: A / C = own J SHACL, mapping-first, detailed SHACL feedback (step 1). A+V / C+V = the same with the "
         "verbalizer: after every failed round qwen3.8-27b-thinking rewrites the raw SHACL report as plain repair "
         "instructions (step 2). thinking J A+V / C+V = the same pipeline, but the SHACL comes from qwen3.8-27b-thinking's Loop 1 J run (step 3; qwen3.8-27b-short has no own J: its Loop 1 failed its own gate). "
         "C+R and the Gold arms are not part of steps 2 and 3.\n",
         "Cells: H (solvable correct / solvable · UNSOLVABLE detected / unsolvable). One score: Call C mapping + "
         "trusted problem facts + Gold SHACL; UNSOLVABLE checked by the exact solver."]


def table(title, keyf, groups):
    lines.append(f"\n## {title}\n")
    lines.append("| Model | Arm | " + " | ".join(groups) + " |")
    lines.append("|---|---|" + "---|" * len(groups))
    for m in MODELS:
        for a in ARMS:
            rows = [r for r in finals if r["model"] == m and arm(r) == a]
            if not rows: continue
            cells = []
            for g in groups:
                x = metrics(rows if g == "all" else [r for r in rows if keyf(r) == g])
                cells.append(f"{pct(x['H'])} ({x['cs']}/{x['ns']} · {x['cu']}/{x['nu']})")
            lines.append(f"| {m} | {a} | " + " | ".join(cells) + " |")


table("All cases and per wording", lambda r: r["wording"], ["all", "pv1", "pv2a", "pv3b"])
if len(TIERS) > 1:
    table("Per tier", lambda r: r["problem_tier"], TIERS)

lines.append("\n## Errors, rounds and tokens (final answers)\n")
lines.append("| Model | Arm | Cases | False UNSOLVABLE | Other failures (solvable) | Failures (unsolvable) | Avg rounds "
             "| Avg answer tokens / case | Avg verbalizer tokens / case | Verbalizer calls |")
lines.append("|---|---|---|---|---|---|---|---|---|---|")
for m in MODELS:
    for a in ARMS:
        rows = [r for r in finals if r["model"] == m and arm(r) == a]
        if not rows: continue
        x = metrics(rows); c = cost[(m, a)]; n = c[0] or 1
        lines.append(f"| {m} | {a} | {len(rows)} | {x['false_unsolvable']} | {x['other_solvable_failures']} | "
                     f"{x['unsolvable_failures']} | {c[1] / n:.2f} | {c[2] / n:,.0f} | {c[3] / n:,.0f} | {c[4]} |")

lines.append("\n## First reply (no loop) vs final answer (H)\n")
lines.append(f"| Model | Arm | Round 1 all | Final all | Round 1 {HT} | Final {HT} |")
lines.append("|---|---|---|---|---|---|")
for m in MODELS:
    for a in ARMS:
        r1 = [r for r in answers if r["model"] == m and arm(r) == a and r["event"] == "reply" and r["round_id"] == "1"]
        fi = [r for r in finals if r["model"] == m and arm(r) == a]
        if not fi: continue
        h = lambda rows: pct(metrics(rows)["H"])
        hard = lambda rows: [r for r in rows if r["problem_tier"] == HT]
        lines.append(f"| {m} | {a} | {h(r1)} | {h(fi)} | {h(hard(r1))} | {h(hard(fi))} |")


def mcnemar(b, c):
    n = b + c
    if n == 0: return 1.0
    return min(1.0, 2 * sum(math.comb(n, i) for i in range(min(b, c) + 1)) / 2 ** n)


key = lambda r: (r["problem_id"], r["wording"])
lines.append("\n## Matched comparisons (exact McNemar on matched cases)\n")
lines.append("| Model | Left | Right | Matched | Left H | Right H | Only left correct | Only right correct | p |")
lines.append("|---|---|---|---|---|---|---|---|---|")
for m in MODELS:
    for l, rr in (("A", "A+V"), ("C", "C+V"), ("A+V", "C+V"), ("A", "C"),
                  ("A+V", TJ + "A+V"), ("C+V", TJ + "C+V"), (TJ + "A+V", TJ + "C+V")):
        L = {key(r): r for r in finals if r["model"] == m and arm(r) == l}
        R = {key(r): r for r in finals if r["model"] == m and arm(r) == rr}
        common = L.keys() & R.keys()
        if not common: continue
        b = sum(L[k]["task_correct"] == "True" and R[k]["task_correct"] != "True" for k in common)
        c = sum(L[k]["task_correct"] != "True" and R[k]["task_correct"] == "True" for k in common)
        lines.append(f"| {m} | {l} | {rr} | {len(common)} | {pct(metrics([L[k] for k in common])['H'])} | "
                     f"{pct(metrics([R[k] for k in common])['H'])} | {b} | {c} | {mcnemar(b, c):.2f} |")

args.output.write_text("\n".join(lines) + "\n", encoding="utf-8")
print("\n".join(lines))
