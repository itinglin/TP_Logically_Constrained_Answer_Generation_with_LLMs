#!/usr/bin/env python3
"""Decision point between Loop 1 and Loop 2: which self-gate Loop 1 results may go to Loop 2?

For every model (self-test gate, one naming, Hard) the run looked at is its latest verified Loop 1 run, or,
if none passed, its latest run. Several runs of one model come from new attempts (shape_loop.py --repeats or
a second command); report how many attempts were needed. The decision is:

  verified  the run passed its self-test gate                                  -> Loop 2
  partial   it failed only at the last stage (its own valid / invalid examples),
            all syntax, term and coverage checks passed, and at least
            --min-rules-ok of its rules agree with their own examples          -> Loop 2, reported apart
  blocked   anything else (syntax errors, missing rules, most rules failing)   -> no Loop 2

The verdicts are recomputed here with self_gate.py on the published files (Ontology.ttl, SHACL.ttl,
Tests.md), so no gold knowledge is used. The decision is written to <run folder>/decision.json.

Usage (from the repo root):
    python loop1_decision.py --naming free                      # table for all models
    python loop1_decision.py --naming free --min-rules-ok 6
    python loop1_decision.py --naming free --model qwen3.8-27b --line   # "<decision> <run folder>"
"""
import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SHAPES = ROOT / "Shape synthesis loop"
sys.path.insert(0, str(SHAPES))


def choose_run(level_dir):
    """(run folder, number of runs): the latest verified run, else the latest run (names start with the date)."""
    runs = sorted(d for d in level_dir.iterdir() if (d / "status.json").is_file()) if level_dir.is_dir() else []
    verified = [d for d in runs if json.loads((d / "status.json").read_text(encoding="utf-8")).get("verified") is True]
    return (verified or runs or [None])[-1], len(runs)


def trusted_shacl(shacl_text, failed_rules):
    """The SHACL without every shape (and its blank-node parts) whose sh:description names a failed rule."""
    import re
    from rdflib import BNode, Graph
    from rdflib.namespace import SH
    g = Graph().parse(data=shacl_text, format="turtle")
    rule_of = lambda node: {int(n) for o in g.objects(node, SH.description) for n in re.findall(r"Rule\s*(\d+)", str(o))}
    drop = [s for s in set(g.subjects(SH.description, None)) if not isinstance(s, BNode) and rule_of(s) & failed_rules]
    for s in drop:
        stack = [s]
        while stack:
            node = stack.pop()
            for _, _, o in list(g.triples((node, None, None))):
                if isinstance(o, BNode):
                    stack.append(o)
            g.remove((node, None, None))
    return g.serialize(format="turtle")


def decide(run, min_rules_ok):
    """{"decision", "run", "rules_ok", "rules_total", "failed_stage", "not_ok": {rule: verdict}}."""
    import self_gate
    status = json.loads((run / "status.json").read_text(encoding="utf-8"))
    tests_file = run / "Tests.md"
    tests, problems = self_gate.parse_tests(tests_file.read_text(encoding="utf-8") if tests_file.is_file() else "",
                                            status["difficulty"])
    report = self_gate.self_gate(run / "Ontology.ttl", (run / "SHACL.ttl").read_text(encoding="utf-8"), tests,
                                 status["difficulty"], log=lambda *_: None,
                                 own_mutations=bool(status.get("own_mutations")))
    verdicts = report["verdicts"]
    rules_ok = sum(v == "OK" for v in verdicts.values())
    if status.get("verified") is True and report["passed"]:
        decision = "verified"
    elif report["failed_stage"] in ("self_tests", "own_mutations") and not problems and rules_ok >= min_rules_ok:
        decision = "partial"
    else:
        decision = "blocked"
    result = {"decision": decision, "run": run.name, "model": status.get("model"), "naming": status.get("naming"),
              "loop1_rounds": status.get("rounds"), "failed_stage": report["failed_stage"],
              "rules_ok": rules_ok, "rules_total": len(self_gate.RULE_NUMBERS[status["difficulty"]]),
              "not_ok": {r: v for r, v in verdicts.items() if v != "OK"}, "min_rules_ok": min_rules_ok,
              "trusted_rules": [r for r, v in verdicts.items() if v == "OK"],
              "mutations_not_rejected": [f"{m['property']}:{m['operator']}" for m in report.get("mutations", [])
                                         if m["verdict"] != "OK"]}
    if decision == "partial":   # per-rule trust: a copy of the SHACL without the shapes of rules that failed
        trusted = trusted_shacl((run / "SHACL.ttl").read_text(encoding="utf-8"),
                                {int(r[1:]) for r, v in verdicts.items() if v != "OK"})
        (run / "SHACL_trusted.ttl").write_text(trusted, encoding="utf-8")
        result["trusted_shacl"] = "SHACL_trusted.ttl"
    (run / "decision.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    return result


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--naming", choices=("fixed", "free"), default="free")
    ap.add_argument("--difficulty", default="Hard")
    ap.add_argument("--min-rules-ok", type=int, default=8,
                    help="partial runs need at least this many rules OK (default 8: verified runs only)")
    ap.add_argument("--model", help="only this model")
    ap.add_argument("--line", action="store_true", help="print only '<decision> <run folder>' (for scripts)")
    args = ap.parse_args()

    base = SHAPES / "Loop1_output_self"
    models = [args.model] if args.model else sorted(p.name for p in base.iterdir() if p.is_dir()) if base.is_dir() else []
    rows = []
    for model in models:
        run, attempts = choose_run(base / model / args.naming / args.difficulty)
        if run is None:
            rows.append({"decision": "blocked", "run": "-", "model": model, "failed_stage": "no Loop 1 run",
                         "rules_ok": 0, "rules_total": 0, "not_ok": {}, "loop1_rounds": None, "attempts": 0})
            continue
        rows.append({**decide(run, args.min_rules_ok), "attempts": attempts})
    if args.line:
        row = rows[0] if rows else {"decision": "blocked", "run": "-"}
        print(f"{row['decision']} {row['run']}")
        return
    print(f"Loop 1 -> Loop 2 decision ({args.naming} naming, {args.difficulty}, partial needs >= "
          f"{args.min_rules_ok} rules OK)\n")
    print("| Model | Loop 1 runs | Run used | Rounds | Failed stage | Rules OK | Not OK | Decision |")
    print("|---|---|---|---|---|---|---|---|")
    for r in rows:
        not_ok = ", ".join(f"{k} {v}" for k, v in r["not_ok"].items()) or "-"
        print(f"| {r['model']} | {r['attempts']} | {r['run']} | {r['loop1_rounds']} | {r['failed_stage'] or '-'} | "
              f"{r['rules_ok']}/{r['rules_total']} | {not_ok} | {r['decision']} |")


if __name__ == "__main__":
    main()
