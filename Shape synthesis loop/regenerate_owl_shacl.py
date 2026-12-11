#!/usr/bin/env python3
"""Regenerate the SHACL of a finished shacl_from = "owl" Loop 1 run with the current owl2shacl.py.

No LLM call: the run's own Ontology.ttl, SHACL_sparql.ttl and Tests.md are copied to a new sibling
folder (the tag in the folder name gets a suffix), SHACL.ttl is rebuilt by owl2shacl and the self gate
is run again with the same settings. The old folder is not changed. The new status.json records the
new gate result and where the files came from.

Usage (from "Shape synthesis loop"):
    python regenerate_owl_shacl.py --tag owl_free_1209 --suffix int --note "integer subtype fix" \
        Loop1_output_self/*/free/Hard/*_owl_free_1209_r1
"""
import argparse
import json
import shutil
from pathlib import Path

import self_gate

COPIED = ("Ontology.ttl", "SHACL_sparql.ttl", "Tests.md", "mapping.json")


def regenerate(source, tag, suffix, note, meta_shacl=True, inference="light"):
    source = Path(source)
    status = json.loads((source / "status.json").read_text(encoding="utf-8"))
    if status.get("shacl_from") != "owl":
        raise SystemExit(f"{source}: shacl_from is {status.get('shacl_from')!r}, not 'owl'")
    if f"_{tag}_" not in source.name:
        raise SystemExit(f"{source}: the folder name has no _{tag}_")
    target = source.with_name(source.name.replace(f"_{tag}_", f"_{tag}_{suffix}_", 1))
    if target.exists():
        raise SystemExit(f"{target} exists already; not overwritten")
    target.mkdir()
    for name in COPIED:
        if (source / name).exists():
            shutil.copy2(source / name, target / name)

    tests, test_problems = self_gate.parse_tests((target / "Tests.md").read_text(encoding="utf-8"),
                                                 status["difficulty"])
    report = self_gate.self_gate(target / "Ontology.ttl", (target / "SHACL_sparql.ttl").read_text(encoding="utf-8"),
                                 tests, status["difficulty"], meta_shacl=meta_shacl, inference=inference,
                                 log=lambda msg: None, shacl_from="owl")
    (target / "SHACL.ttl").write_text(report["shacl"], encoding="utf-8")
    (target / "gate_report.json").write_text(json.dumps(report, indent=2, default=str), encoding="utf-8")

    verified = bool(report["passed"]) and not test_problems
    new_status = {**status, "verified": verified, "outcome": "verified" if verified else "not_verified",
                  "experiment_id": status["experiment_id"].replace(tag, f"{tag}_{suffix}", 1),
                  "regenerated_from": source.name, "regenerated_note": note,
                  "regenerated_failed_stage": report["failed_stage"],
                  "regenerated_verdicts": report["verdicts"], "llm_called": False}
    (target / "status.json").write_text(json.dumps(new_status, indent=2), encoding="utf-8")
    return target, status.get("verified"), verified, report, test_problems


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("runs", nargs="+", help="Loop 1 run folders (shacl_from = owl)")
    ap.add_argument("--tag", required=True, help="tag in the folder name, e.g. owl_free_1209")
    ap.add_argument("--suffix", required=True, help="added to the tag in the new folder name, e.g. int")
    ap.add_argument("--note", default="", help="why the SHACL was regenerated (stored in status.json)")
    args = ap.parse_args()
    for run in args.runs:
        target, old, new, report, test_problems = regenerate(run, args.tag, args.suffix, args.note)
        bad = {r: v for r, v in report["verdicts"].items() if v != "OK"}
        print(f"{target}: verified {old} -> {new}; failed stage {report['failed_stage']}; "
              f"rules not OK {bad or '-'}; test problems {len(test_problems)}")


if __name__ == "__main__":
    main()
