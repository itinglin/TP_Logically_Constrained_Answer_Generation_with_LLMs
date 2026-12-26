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

A bundle folder can also be given directly (--bundle, repeatable), e.g. a gold-gate run at verifier level 2:
    Shape synthesis loop/results/<experiment>/<model>/Hard/run<n>/final/   (or its Loop1_output/ copy)
Such a bundle has no Tests.md. Its decision uses only what the run itself knows, never level3_score
(the gold battery's score, written for level 1 / 2 runs afterwards):

  verified  status.json "verified" is true (the level-2 gate: syntax, terms, coverage, own examples)
  partial   not verified, the gate report of the published round (gate_round<from_round>/report.json
            next to final/) failed only at the last stage ("examples": the SHACL disagrees with some of
            the model's own examples), and at least --min-rules-ok rules agree with them
  blocked   anything else, or no gate report found

At level 2 only the placement rules have own examples (Hard: R1-R7, not R9), so rules_total is 7 and the
default --min-rules-ok 8 again means "verified only"; use e.g. --min-rules-ok 6 to let partial runs through.
Self-gate folders given with --bundle are decided as above (recomputed with self_gate.py).

For a partial run the SHACL without the shapes of the failed rules is written to SHACL_trusted.ttl, and
decision.json lists "trusted_rules" (Loop 2 uses that file with --use-trusted / USE_TRUSTED=1).

Usage (from the repo root):
    python loop1_decision.py --naming free                      # table for all models
    python loop1_decision.py --naming free --min-rules-ok 6
    python loop1_decision.py --naming free --model qwen3.8-27b --line   # "<decision> <run folder>"
    python loop1_decision.py --bundle "Shape synthesis loop/results/<exp>/<model>/Hard/run1/final" --line
                                                                # "<decision> <bundle folder>"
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
    """The SHACL without every shape (and its blank-node parts) whose sh:description names a failed rule.

    A named shape is removed whole; a blank-node constraint (sh:property [...] or sh:sparql [...] with its
    own sh:description) is removed together with the link from its parent shape.
    """
    import re
    from rdflib import BNode, Graph
    from rdflib.namespace import SH
    g = Graph().parse(data=shacl_text, format="turtle")
    rule_of = lambda node: {int(n) for o in g.objects(node, SH.description) for n in re.findall(r"Rule\s*(\d+)", str(o))}
    drop = [s for s in set(g.subjects(SH.description, None)) if rule_of(s) & failed_rules]
    for s in drop:
        if isinstance(s, BNode):
            for parent, link, _ in list(g.triples((None, None, s))):
                g.remove((parent, link, s))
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
    run = Path(run)
    status = json.loads((run / "status.json").read_text(encoding="utf-8"))
    if status.get("gate", "gold") not in ("self", "syntax"):
        return decide_gold_gate(run, status, min_rules_ok)
    tests_file = run / "Tests.md"
    tests, problems = self_gate.parse_tests(tests_file.read_text(encoding="utf-8") if tests_file.is_file() else "",
                                            status["difficulty"], rules=self_gate.bundle_rules(status))
    report = self_gate.self_gate(run / "Ontology.ttl", (run / "SHACL.ttl").read_text(encoding="utf-8"), tests,
                                 status["difficulty"], log=lambda *_: None,
                                 own_mutations=bool(status.get("own_mutations")), rules=self_gate.bundle_rules(status),
                                 **self_gate.gate_options(status))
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
              "rules_ok": rules_ok, "rules_total": len(self_gate.rule_numbers(status["difficulty"], self_gate.bundle_rules(status))),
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


def decide_gold_gate(run, status, min_rules_ok):
    """The decision for a gold-gate bundle (verifier level 2, or 1 / 3), from its own gate result only.

    status.json "verified" decides; for a run that did not pass, the gate report of the published round says
    at which stage it failed and which rules disagree with their own examples. level3_score is never read.
    """
    import self_gate
    from loop_pipeline.answer_loop.vocabulary import loop1_source_dir
    source = loop1_source_dir(run, status)
    report_file = (source / f"gate_round{status['from_round']}" / "report.json"
                   if source is not None and status.get("from_round") else None)
    report = (json.loads(report_file.read_text(encoding="utf-8"))
              if report_file is not None and report_file.is_file() else None)
    verdicts = {r: v if isinstance(v, str) else v.get("verdict")
                for r, v in ((report or {}).get("verdicts") or {}).items()}
    verified = status.get("verified") is True
    failed_stage = None if verified else (report or {}).get("failed_stage") or "unknown (no gate report)"
    all_rules = [f"R{n}" for n in self_gate.RULE_NUMBERS[status["difficulty"]]]
    not_ok = {r: v for r, v in verdicts.items() if v != "OK"}
    rules_ok = sum(v == "OK" for v in verdicts.values()) if verdicts else (len(all_rules) if verified else 0)
    if verified:
        decision = "verified"
    elif failed_stage == "examples" and verdicts and rules_ok >= min_rules_ok:
        decision = "partial"
    else:
        decision = "blocked"
    result = {"decision": decision, "run": str(run), "model": status.get("model"), "naming": status.get("naming"),
              "gate": status.get("gate", "gold"), "verifier_level": status.get("verifier_level"),
              "loop1_rounds": status.get("rounds"), "from_round": status.get("from_round"),
              "failed_stage": failed_stage, "rules_ok": rules_ok, "rules_total": len(verdicts) or len(all_rules),
              "not_ok": not_ok, "min_rules_ok": min_rules_ok,
              "trusted_rules": [r for r in all_rules if r not in not_ok],
              "gate_report": str(report_file) if report is not None else None,
              "decided_from": "status.json verified" + (" + own gate report" if report is not None else "")}
    if decision == "partial":
        trusted = trusted_shacl((run / "SHACL.ttl").read_text(encoding="utf-8"), {int(r[1:]) for r in not_ok})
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
    ap.add_argument("--bundle", action="append", type=Path,
                    help="a Loop 1 bundle folder given directly (repeatable), e.g. results/<exp>/<model>/Hard/"
                         "run1/final of a verifier-level-2 run; replaces the model lookup")
    ap.add_argument("--line", action="store_true", help="print only '<decision> <run folder>' (for scripts)")
    args = ap.parse_args()

    if args.bundle:
        rows = []
        for bundle in args.bundle:
            if not (bundle / "status.json").is_file():
                rows.append({"decision": "blocked", "run": str(bundle), "model": "-", "failed_stage": "no status.json",
                             "rules_ok": 0, "rules_total": 0, "not_ok": {}, "loop1_rounds": None, "attempts": 0})
                continue
            rows.append({**decide(bundle, args.min_rules_ok), "run": str(bundle.resolve()), "attempts": 1})
        if args.line:
            print(f"{rows[0]['decision']} {rows[0]['run']}")
            return
        print(f"Loop 1 -> Loop 2 decision (bundles given directly, partial needs >= {args.min_rules_ok} rules OK)\n")
        print_table(rows)
        return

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
    print_table(rows)


def print_table(rows):
    print("| Model | Loop 1 runs | Run used | Rounds | Failed stage | Rules OK | Not OK | Decision |")
    print("|---|---|---|---|---|---|---|---|")
    for r in rows:
        not_ok = ", ".join(f"{k} {v}" for k, v in r["not_ok"].items()) or "-"
        print(f"| {r['model']} | {r['attempts']} | {r['run']} | {r['loop1_rounds']} | {r['failed_stage'] or '-'} | "
              f"{r['rules_ok']}/{r['rules_total']} | {not_ok} | {r['decision']} |")


if __name__ == "__main__":
    main()
