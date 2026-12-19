"""What the G1 (+ revision) SHACL told the answering model, reply by reply, compared with the Gold score of the same reply.

For every reply that gave an assignment: the loop verdict from stats.jsonl (SHACL crashed / reported violations /
accepted) next to the Gold verdict from scored/<model>/per_answer_results.csv. Also, for every correct solvable
final answer: what the loop said about it in the last round, and in which round the model first gave a correct
assignment. Writes a Markdown report to stdout.

usage (from the repo root): python evaluation/results/heldout_hardest_g1cr_2026-12-19/trace_loop_verdicts.py
"""
import collections
import csv
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
MODELS = ["maki-chat", "qwen3.8-27b", "qwen3.8-27b-thinking"]


def loop_kind(stat):
    """crash / violations / accepted / unsolvable / other, from one stats.jsonl round."""
    viol = stat.get("violations") or []
    if any(v.get("rule") == "SHACL runtime error" for v in viol):
        return "crash"
    if stat.get("unsolvable"):
        return "unsolvable"
    if stat.get("conforms") is True:
        return "accepted"
    if any(v.get("source") == "shacl" for v in viol):
        return "violations"
    return "other"


def main():
    out = []
    for m in MODELS:
        rows = list(csv.DictReader(open(HERE / f"scored/{m}/per_answer_results.csv", encoding="utf-8")))
        stats = {}
        for ep in {r["episode_id"] for r in rows}:
            for line in open(ROOT / ep / "stats.jsonl", encoding="utf-8"):
                s = json.loads(line)
                stats[(ep, int(s["round"]))] = s
        replies = collections.Counter()
        first_ok = collections.Counter()
        last_said = collections.Counter()
        finals = [r for r in rows if r["event"] == "final" and r["expected_solvable"] == "True" and r["task_correct"] == "True"]
        for r in rows:
            if r["event"] != "reply" or r["gold_conforms"] not in ("True", "False"):
                continue
            kind = loop_kind(stats.get((r["episode_id"], int(r["round_id"])), {}))
            replies[(kind, "gold pass" if r["gold_conforms"] == "True" else "gold fail")] += 1
        for f in finals:
            ep = f["episode_id"]
            mine = sorted((int(r["round_id"]), r) for r in rows if r["episode_id"] == ep and r["event"] == "reply")
            ok_rounds = [n for n, r in mine if r["task_correct"] == "True"]
            first_ok["round 1" if ok_rounds and ok_rounds[0] == 1 else f"round {ok_rounds[0]}" if ok_rounds else "?"] += 1
            last = max(n for n, _ in mine)
            last_said[loop_kind(stats.get((ep, last), {}))] += 1
        out.append(f"## {m}\n")
        out.append("Replies with an assignment (loop verdict × Gold):\n")
        out.append("| Loop said | Gold pass | Gold fail |\n|---|---|---|")
        for kind in ("accepted", "violations", "crash", "other"):
            out.append(f"| {kind} | {replies[(kind, 'gold pass')]} | {replies[(kind, 'gold fail')]} |")
        out.append(f"\nCorrect solvable final answers: {len(finals)}. First correct assignment in: "
                   + ", ".join(f"{k} {v}" for k, v in sorted(first_ok.items())) + ".")
        out.append("Loop verdict on the last reply of those cases: "
                   + ", ".join(f"{k} {v}" for k, v in last_said.most_common()) + ".\n")
    print("\n".join(out))


if __name__ == "__main__":
    main()
