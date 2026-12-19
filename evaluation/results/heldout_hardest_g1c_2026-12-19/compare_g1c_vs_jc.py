"""Compare G1 + C, no revision (2026-12-19) with J + C (held-out step 1, 2026-12-16) on the Hardest tier (ho_067-ho_092).

Reads the scored per_final_results.csv of both runs (evaluation_pipeline output), and for tokens and time the saved
stats.jsonl / result.json of every case folder. Writes a Markdown table to stdout.

usage: python compare_g1cr_vs_jc.py --g1 <dir with <model>/per_final_results.csv> --jc <step1 dir> --root <repo root>
"""
import argparse
import csv
import json
from math import comb
from pathlib import Path

MODELS = ["maki-chat", "qwen3.8-27b", "qwen3.8-27b-thinking"]


def mcnemar(b, c):
    """Exact two-sided McNemar p from the discordant counts b and c."""
    n = b + c
    if n == 0:
        return 1.0
    k = min(b, c)
    return min(1.0, 2 * sum(comb(n, i) for i in range(k + 1)) / 2 ** n)


def load(per_final, model, variant):
    rows = {}
    for r in csv.DictReader(open(per_final, encoding="utf-8")):
        if r["model"] != model or r["variant"] != variant or r["problem_id"] < "ho_067":
            continue
        if variant == "C" and r["shape_model"] != model:
            continue
        if r["validation_status"] == "input_error":
            # every reply of the case was empty (no answer at all): counted as a wrong answer
            r["task_correct"] = "False"
        rows[(r["problem_id"], r["wording"])] = r
    return rows


def case_cost(root, episode):
    """Loop 2 tokens, Loop 1 revision tokens and seconds of one case folder."""
    folder = Path(root) / episode
    stats = [json.loads(line) for line in open(folder / "stats.jsonl", encoding="utf-8") if line.strip()]
    meta = json.loads((folder / "result.json").read_text(encoding="utf-8"))
    rev = meta.get("revision") or {}
    return (sum(s.get("total_tokens") or 0 for s in stats), rev.get("loop1_tokens") or 0,
            meta.get("problem_seconds") or 0, rev)


def summarize(rows, root):
    solv = [r for r in rows.values() if r["expected_solvable"] == "True"]
    unsolv = [r for r in rows.values() if r["expected_solvable"] != "True"]
    scored = lambda rs: [r for r in rs if r["task_correct"] in ("True", "False")]
    s_ok = sum(r["task_correct"] == "True" for r in solv)
    u_ok = sum(r["task_correct"] == "True" for r in unsolv)
    s_n, u_n = len(scored(solv)), len(scored(unsolv))
    S, U = (s_ok / s_n if s_n else 0), (u_ok / u_n if u_n else 0)
    H = 2 * S * U / (S + U) if S + U else 0
    cost = [case_cost(root, r["episode_id"]) for r in rows.values()]
    rev = [c[3] for c in cost]
    return {
        "n": len(rows), "unscored": len(rows) - s_n - u_n, "s_ok": s_ok, "s_n": s_n, "u_ok": u_ok, "u_n": u_n,
        "H": H, "acc": (s_ok + u_ok) / max(1, s_n + u_n),
        "false_unsolvable": sum(r["validation_status"] == "unsolvable_incorrect" for r in solv),
        "violations_left": sum(r["validation_status"] == "gold_violations" for r in solv),
        "assignment_for_unsolvable": sum(r["task_correct"] == "False" for r in unsolv),
        "loop2_tok": sum(c[0] for c in cost) / len(cost), "loop1_tok": sum(c[1] for c in cost) / len(cost),
        "sec": sum(c[2] for c in cost) / len(cost),
        "requests": sum(x.get("n_requests") or 0 for x in rev), "revised": sum(x.get("n_revised") or 0 for x in rev),
        "kept": sum(x.get("n_kept_by_author") or 0 for x in rev), "rejected": sum(x.get("n_rejected") or 0 for x in rev),
        "loop_accepted_solvable": sum(r.get("loop_conforms") == "True" for r in solv),
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--g1", required=True)
    ap.add_argument("--jc", required=True)
    ap.add_argument("--root", default=".")
    a = ap.parse_args()
    out = ["| Model | Arm | H | Accuracy (78) | Solvable | Unsolvable | False UNSOLVABLE | Violations left | "
           "Loop 2 tokens / case | Loop 1 revision tokens / case | Total tokens / case | Time / case |",
           "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    tests, revs = [], []
    for m in MODELS:
        g = load(Path(a.g1) / m / "per_final_results.csv", m, "C")
        j = load(Path(a.jc) / m / "per_final_results.csv", m, "C")
        for arm, rows in [("G1 + C", g), ("J + C", j)]:
            s = summarize(rows, a.root)
            un = f" ({s['unscored']} not scored)" if s["unscored"] else ""
            out.append(f"| {m} | {arm} | {s['H']:.1%} | {s['acc']:.1%}{un} | {s['s_ok']}/{s['s_n']} | {s['u_ok']}/{s['u_n']} | "
                       f"{s['false_unsolvable']} | {s['violations_left']} | {s['loop2_tok']/1000:.1f}k | "
                       f"{s['loop1_tok']/1000:.1f}k | {(s['loop2_tok']+s['loop1_tok'])/1000:.1f}k | {s['sec']:.0f} s |")
            if arm == "G1 + C":
                revs.append(f"| {m} | {s['requests']} | {s['revised']} | {s['kept']} | {s['rejected']} | "
                            f"{s['loop_accepted_solvable']} of {s['s_ok']} |")
        keys = [k for k in g if k in j and g[k]["task_correct"] in ("True", "False") and j[k]["task_correct"] in ("True", "False")]
        b = sum(g[k]["task_correct"] == "True" and j[k]["task_correct"] == "False" for k in keys)
        c = sum(g[k]["task_correct"] == "False" and j[k]["task_correct"] == "True" for k in keys)
        tests.append(f"| {m} | {len(keys)} | {b} | {c} | {mcnemar(b, c):.3f} |")
    print("\n".join(out))
    print("\n| Model | Matched cases | Only G1 + C right | Only J + C right | McNemar p (exact) |\n|---|---|---|---|---|")
    print("\n".join(tests))
    print("\n| Model | Revision requests | Accepted (syntax gate) | Kept by author | Rejected | Solvable right with loop acceptance |\n|---|---|---|---|---|---|")
    print("\n".join(revs))


if __name__ == "__main__":
    main()
