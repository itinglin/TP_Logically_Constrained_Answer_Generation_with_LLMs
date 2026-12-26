#!/usr/bin/env python3
"""Self gate against verifier level 2 for the same method, and how good each gate is. No LLM calls.

    python compare_gates.py [--pairs D:DS J:JS] [--level2-tags fixed_DEIJ fixed_DEIJ_free]
                            [--self-tags self_DJ self_DJ_free] [--out logs/compare_gates.md]

Reads the final folders of run_action_plan.sh. Every run is scored on the side with the gold gate
(evaluate_shapes.py, held-out seeds), whether or not its own gate accepted it, so a gate can be judged both ways:
  wrong accepts    its own gate passed, the gold gate did not
  missed           its own gate rejected the final files, the gold gate passes them
"""
import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
RESULTS = ROOT / "Shape synthesis loop" / "results"
MODELS = ("maki-chat", "qwen3.8-27b", "qwen3.8-27b-short", "qwen3.8-27b-thinking")


def load(condition, tags, results=RESULTS, evaluation="evaluation"):
    """One dict per run of `condition` under one of `tags`; "gold" is None when the run is not scored."""
    rows = []
    for tag in tags:
        for model in MODELS:
            for exp in sorted(Path(results).glob(f"*_{tag}_{condition}_{model}")):
                stats = [json.loads(line) for line in (exp / "stats.jsonl").read_text(encoding="utf-8").splitlines()
                         if line.strip()] if (exp / "stats.jsonl").is_file() else []
                for status_file in sorted(exp.glob("*/*/run*/final/status.json")):
                    status = json.loads(status_file.read_text(encoding="utf-8"))
                    ev_file = status_file.parent / evaluation / "evaluation.json"
                    repeat = int(status_file.parents[1].name[3:])
                    rounds = [r for r in stats if r.get("type") != "audit" and (r.get("repeat") or 1) == repeat]
                    rows.append({"model": model, "difficulty": status["difficulty"], "naming": status["naming"],
                                 "run": str(status_file.parents[1].relative_to(results)),
                                 "accepted": bool(status.get("verified")), "outcome": status.get("outcome"),
                                 "rounds": status.get("rounds"),
                                 "tokens": sum(r.get("completion_tokens") or 0 for r in rounds),
                                 "gold": json.loads(ev_file.read_text(encoding="utf-8")) if ev_file.is_file() else None})
    return rows


def measure(rows):
    """Counts over the scored runs of one group."""
    scored = [r for r in rows if r["gold"]]
    good = lambda r: bool(r["gold"].get("gold_gate_passed"))
    accepted = [r for r in scored if r["accepted"]]
    mean = lambda xs: sum(xs) / len(xs) if xs else None
    return {"runs": len(rows), "scored": len(scored), "accepted": len(accepted),
            "trustworthy": sum(good(r) for r in accepted), "wrong_accepts": sum(not good(r) for r in accepted),
            "missed": sum(good(r) for r in scored if not r["accepted"]),
            "rules_ok": mean([r["gold"]["rules_ok"] for r in scored]),
            "rounds": mean([r["rounds"] for r in rows if r["rounds"]]),
            "tokens": mean([r["tokens"] for r in rows])}


def line(label, m):
    num = lambda x, f="{:.1f}": "-" if x is None else f.format(x)
    share = f"{m['trustworthy'] / m['accepted']:.0%}" if m["accepted"] else "-"
    return (f"| {label} | {m['scored']}/{m['runs']} | {m['accepted']} | {m['trustworthy']} | {share} | "
            f"{m['wrong_accepts']} | {m['missed']} | {num(m['rules_ok'])} | {num(m['rounds'])} | {num(m['tokens'], '{:.0f}')} |")


HEAD = ("| method | gate | naming | scored | accepted by its gate | trustworthy | share of accepts correct | wrong accepts "
        "| missed | mean rules OK | rounds | completion tokens per run |\n|" + "---|" * 12)


def report(pairs, level2_tags, self_tags, results=RESULTS, evaluation="evaluation"):
    out = ["# Self gate against verifier level 2", "",
           "Trustworthy = accepted by its own gate and passed by the gold gate on held-out seeds. The gold gate only "
           "measures; the self gate runs never saw it.", "", HEAD]
    details = ["", "## Per model (trustworthy / accepted / runs)", "",
               "| method | naming | gate | " + " | ".join(MODELS) + " |", "|" + "---|" * (3 + len(MODELS))]
    wrong = ["", "## Runs where the gate and the gold gate disagree, and unscored runs", "",
             "| run | own gate | gold gate | stage | rules not OK |", "|---|---|---|---|---|"]
    for level2, self_ in pairs:
        groups = {"level 2": load(level2, level2_tags, results, evaluation), "self": load(self_, self_tags, results, evaluation)}
        for naming in ("fixed", "free"):
            for gate, rows in groups.items():
                rows = [r for r in rows if r["naming"] == naming]
                if not rows:
                    continue
                out.append(line(f"{level2} | {gate} | {naming}", measure(rows)))
                cells = []
                for model in MODELS:
                    m = measure([r for r in rows if r["model"] == model])
                    cells.append(f"{m['trustworthy']} / {m['accepted']} / {m['runs']}")
                details.append(f"| {level2} | {naming} | {gate} | " + " | ".join(cells) + " |")
                for r in rows:
                    gold = r["gold"]
                    if gold is None or bool(gold.get("gold_gate_passed")) != r["accepted"]:
                        bad = [k for k, v in ((gold or {}).get("verdicts") or {}).items() if v != "OK"]
                        wrong.append(f"| {r['run']} | {'accepted' if r['accepted'] else 'rejected'} | "
                                     f"{'not scored' if gold is None else 'passed' if gold.get('gold_gate_passed') else 'failed'} | "
                                     f"{(gold or {}).get('failed_stage') or '-'} | {', '.join(bad) or '-'} |")
    return "\n".join(out + details + wrong) + "\n"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--pairs", nargs="+", default=["D:DS", "J:JS"], help="level 2 condition : self gate condition")
    ap.add_argument("--level2-tags", nargs="+", default=["fixed_DEIJ", "fixed_DEIJ_free"])
    ap.add_argument("--self-tags", nargs="+", default=["self_DJ", "self_DJ_free"])
    ap.add_argument("--evaluation", default="evaluation", help="score folder in final/ (e.g. evaluation_behaviour)")
    ap.add_argument("--out")
    a = ap.parse_args()
    text = report([p.split(":") for p in a.pairs], a.level2_tags, a.self_tags, evaluation=a.evaluation)
    if a.out:
        Path(a.out).write_text(text, encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
