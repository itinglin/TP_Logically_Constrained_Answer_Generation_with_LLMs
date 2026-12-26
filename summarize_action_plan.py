#!/usr/bin/env python3
"""Summary of run_action_plan.sh: one row per condition and model.

Reads Shape synthesis loop/results/*_<tag>_<condition>_<model>/ : final/status.json (gate outcome, rounds),
final/evaluation/evaluation.json (gold score, held-out seeds), evaluation/failures/ (failure kinds) and
stats.jsonl (rounds that failed at a Turtle / SPARQL syntax stage).

    python summarize_action_plan.py --tag plan_20261211_0930 [--out summary.md]
"""
import argparse
import json
import re
import statistics
from pathlib import Path

ROOT = Path(__file__).resolve().parent
RESULTS = ROOT / "Shape synthesis loop" / "results"
SYNTAX_STAGES = {"format", "spec_format", "ontology_syntax", "shacl_syntax", "sparql_syntax", "meta_shacl", "examples_syntax"}
# Gold failure kinds that are about the "Properties" part (type, cardinality, allowed values), not rule logic
STRUCTURAL = re.compile(r"(literal|as_string|missing_capacity|two_|invalid_|not_boolean|negative_capacity)")
CONDITIONS = {"A": "self gate, prompt v1", "B": "level 2, prompt v1",
              "C": "self gate, prompt v2 + own mutations", "D": "level 2, prompt v2",
              "E": "level 2, OWL axioms + owl2shacl", "F": "level 2, JSON spec + compiler",
              "G": "level 2, spec + templates", "H": "level 2, v2 + own mutations + dual encoding",
              "I": "D + clause examples", "J": "E (owl2shacl) + clause examples",
              "DS": "D with the self gate", "JS": "J with the self gate",
              "JN": "J with the syntax gate"}


def runs(tag):
    pattern = re.compile(rf"_{re.escape(tag)}_([A-Z]+)_(.+)$")
    for exp in sorted(RESULTS.glob(f"*_{tag}_*")):
        m = pattern.search(exp.name)
        if not m:
            continue
        stats = [json.loads(l) for l in (exp / "stats.jsonl").read_text(encoding="utf-8").splitlines()
                 if l.strip()] if (exp / "stats.jsonl").is_file() else []
        for final in sorted(exp.rglob("final")):
            status = json.loads((final / "status.json").read_text(encoding="utf-8")) \
                if (final / "status.json").is_file() else {}
            ev_file = final / "evaluation" / "evaluation.json"
            ev = json.loads(ev_file.read_text(encoding="utf-8")) if ev_file.is_file() else None
            kinds = {re.sub(r"^seed\d+_", "", f.stem) for f in (final / "evaluation" / "failures").glob("*.ttl")} \
                if (final / "evaluation" / "failures").is_dir() else set()
            repeat = int(final.parent.name[3:]) if re.fullmatch(r"run\d+", final.parent.name) else 1
            rows = [r for r in stats if r.get("type") != "audit" and (r.get("repeat") or 1) == repeat]
            yield {"condition": m.group(1), "model": m.group(2), "difficulty": status.get("difficulty", "?"),
                   "naming": status.get("naming", "?"), "rules_total": (ev or {}).get("rules_total"), "verified": status.get("verified"),
                   "rounds": status.get("rounds"), "gold": ev,
                   "structural": sorted(k for k in kinds if STRUCTURAL.search(k)),
                   "logic": sorted(k for k in kinds if not STRUCTURAL.search(k)),
                   "syntax_rounds": sum(r.get("failed_stage") in SYNTAX_STAGES for r in rows)}


def mean(xs):
    xs = [x for x in xs if x is not None]
    return f"{statistics.mean(xs):.1f}" if xs else "-"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tag", required=True)
    ap.add_argument("--out")
    a = ap.parse_args()
    groups = {}
    for r in runs(a.tag):
        groups.setdefault((r["condition"], r["difficulty"], r["naming"], r["model"]), []).append(r)
    out = [f"# Loop 1 action plan, tag {a.tag}", "",
           "Gold score: evaluate_shapes.py on held-out seeds 9000-9009, never sent to the LLM. "
           "Rules OK out of the level's rule count (Hard 8). Structural / logic = distinct gold failure kinds per run.", "",
           "| condition | level | naming | model | runs | passed own gate | gold rules OK (mean) | gold passed | rounds (mean) "
           "| syntax-failed rounds (mean) | structural kinds (mean) | logic kinds (mean) |",
           "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for (c, level, naming, model), rs in sorted(groups.items()):
        golds = [r["gold"] for r in rs if r["gold"]]
        total = next((r["rules_total"] for r in rs if r["rules_total"]), "?")
        out.append(f"| {c} ({CONDITIONS.get(c, '?')}) | {level} | {naming} | {model} | {len(rs)} | {sum(bool(r['verified']) for r in rs)} | "
                   f"{mean([g.get('rules_ok') for g in golds])} of {total} | {sum(bool(g.get('gold_gate_passed')) for g in golds)} | "
                   f"{mean([r['rounds'] for r in rs])} | {mean([r['syntax_rounds'] for r in rs])} | "
                   f"{mean([len(r['structural']) for r in rs if r['gold']])} | {mean([len(r['logic']) for r in rs if r['gold']])} |")
    text = "\n".join(out) + "\n"
    if a.out:
        Path(a.out).write_text(text, encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
