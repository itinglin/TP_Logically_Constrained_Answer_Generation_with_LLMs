"""evaluate_shapes.py, but skipping the gold gate's ontology signature check (step 1).

Free-naming ontologies never match the gold signature exactly (e.g. capacity range
xsd:nonNegativeInteger), and that check stops the gate before any rule is tested. This wrapper
reports the ontology problems but still runs steps 2-4, so every rule gets a behaviour verdict
(random worlds + mutations, held-out seeds). The repository code is not changed.

Usage (from "Shape synthesis loop"):
    python ../provisional_eval/eval_shapes_behaviour.py BUNDLE MAPPING OUT
"""
import json
import os
import sys

sys.path.insert(0, os.getcwd())   # run from "Shape synthesis loop"
import check_ontology  # noqa: E402
import evaluate_shapes  # noqa: E402

real_check = check_ontology.check
skipped = []


def check_without_blocking(*args, **kwargs):
    ontology, extra, problems = real_check(*args, **kwargs)
    skipped.extend(problems)
    return ontology, extra, []


def main():
    check_ontology.check = check_without_blocking
    bundle, mapping, out = sys.argv[1:4]
    summary = evaluate_shapes.evaluate(bundle, mapping, seeds=10, seed0=9000, jobs=3, out_dir=out, log=lambda m: None)
    summary["ontology_problems_not_blocking"] = [list(p) for p in skipped]
    open(f"{out}/evaluation.json", "w", encoding="utf-8").write(json.dumps(summary, indent=2, default=str))
    print(json.dumps({k: summary[k] for k in ("failed_stage", "rules_ok", "rules_total", "verdicts")}))


if __name__ == "__main__":   # Windows: worker processes re-import this file
    main()
