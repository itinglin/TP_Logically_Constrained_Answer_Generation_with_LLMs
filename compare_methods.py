#!/usr/bin/env python3
"""One table over every action-plan run: per method and setting, how many runs passed their own check and
how many of those are fully correct on held-out gold (evaluate_shapes.py). No LLM calls.

    python compare_methods.py [--out logs/compare_methods.md]

Reads Shape synthesis loop/results/*_<tag>_<COND>_<model>/<model>/<level>/run<n>/final/{status.json,
evaluation/evaluation.json}. A tag's B runs of qwen3.8-27b-thinking from plan_20261211 are skipped (rerun in
plan_20261211_Bfix after the $this-check fix).
"""
import argparse
import collections
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
RESULTS = ROOT / "Shape synthesis loop" / "results"
LABELS = {"A": "full SHACL, v1, self gate", "B": "full SHACL, v1, level 2", "C": "full SHACL, v2, self gate + mutations",
          "D": "full SHACL, v2, level 2", "E": "OWL axioms + owl2shacl", "F": "JSON spec + compiler",
          "G": "spec + templates", "H": "D + dual-encoding vote", "I": "D + clause examples",
          "J": "E + clause examples"}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out")
    a = ap.parse_args()
    cells = collections.defaultdict(list)
    for status_file in RESULTS.glob("*/*/*/run*/final/status.json"):
        m = re.search(r"_([A-J])_([^/]+)$", status_file.parents[4].name)
        if not m or "plan_20261211_B_qwen3.8-27b-thinking" in status_file.parents[4].name:
            continue
        status = json.loads(status_file.read_text(encoding="utf-8"))
        ev_file = status_file.parent / "evaluation" / "evaluation.json"
        ev = json.loads(ev_file.read_text(encoding="utf-8")) if ev_file.is_file() else None
        cells[(m.group(1), status.get("difficulty"), status.get("naming"))].append(
            (bool(status.get("verified")), ev, status.get("rounds")))
    out = ["# All methods, scored on held-out gold", "",
           "Trustworthy = passed its own check and every rule OK on held-out gold. Unscored runs are left out.", "",
           "| method | level | naming | runs scored | passed own check | trustworthy | share of passes correct "
           "| mean rules OK | rounds to pass |", "|---|---|---|---|---|---|---|---|---|"]
    for (c, level, naming), rows in sorted(cells.items()):
        scored = [r for r in rows if r[1]]
        passed = [r for r in scored if r[0]]
        good = [r for r in passed if r[1].get("gold_gate_passed")]
        total = max((r[1]["rules_total"] for r in scored), default="?")
        mean = sum(r[1]["rules_ok"] for r in scored) / len(scored) if scored else None
        rounds = sum(r[2] for r in passed) / len(passed) if passed else None
        out.append(f"| {c} ({LABELS.get(c, '?')}) | {level} | {naming} | {len(scored)} | {len(passed)} | {len(good)} | "
                   f"{f'{len(good) / len(passed):.0%}' if passed else '-'} | "
                   f"{f'{mean:.1f}' if mean is not None else '-'} of {total} | {f'{rounds:.1f}' if rounds else '-'} |")
    text = "\n".join(out) + "\n"
    if a.out:
        Path(a.out).write_text(text, encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
