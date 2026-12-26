"""Evaluate a Loop 1 result with the gold-judge gate, without sending any feedback.

With gate = "self" the LLM never sees our judge. This script then measures how good the
accepted ontology + SHACL really are, using the same checks as the gold gate
(run_gate.gate): the ontology against the concept inventory, and the SHACL against random
worlds and mutations judged by our independent checker. New seeds are used, so the tests
are held out from anything a gold-gate run could have seen.

    python evaluate_shapes.py --bundle Loop1_output_self/qwen3.5-122b/free/Hard/<run folder> \
        --mapping reference_mapping.json

A free-naming result needs a mapping: the reference mapping written by hand for that run (or
a call C mapping). A fixed-naming result needs no --mapping. Writes evaluation.json next to the bundle
(or to --out) with the per-rule verdicts.
"""
import argparse
import json
import os
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))

from prompts import GOLD_NS, concept_keys  # noqa: E402
from render import Variant  # noqa: E402
from run_gate import gate  # noqa: E402


def evaluate(bundle, mapping=None, seeds=10, seed0=9000, inference="light", jobs=1, out_dir=None, log=print,
             ontology_check=True):
    """Gold-gate verdicts for one Loop 1 result. Returns a summary dict (also written to evaluation.json)."""
    bundle = Path(bundle)
    status = json.loads((bundle / "status.json").read_text(encoding="utf-8"))
    difficulty = status["difficulty"]
    concepts = json.loads((BASE_DIR / f"concepts_{difficulty.lower()}.json").read_text(encoding="utf-8"))
    if mapping is None and status.get("naming") == "free":
        raise ValueError("free naming: pass --mapping (written by call C)")
    if mapping is None:
        namespace, terms = GOLD_NS, {k: k for k in concept_keys(concepts)}
    else:
        data = json.loads(Path(mapping).read_text(encoding="utf-8"))
        namespace, terms = data["namespace"], data["terms"]
    ontology = bundle / "Ontology.ttl"
    shacl = (bundle / "SHACL.ttl").read_text(encoding="utf-8")
    out_dir = Path(out_dir or bundle / "evaluation")
    out_dir.mkdir(parents=True, exist_ok=True)
    variant = Variant.from_mapping(namespace, terms, str(ontology))
    if mapping is not None:
        variant.values = data.get("values") or {}
    report = gate(ontology, shacl, variant, difficulty=difficulty, concepts=concepts, seeds=seeds, seed0=seed0,
                  inference=inference, jobs=jobs, meta_shacl=True, fact_rules=bool(status.get("fact_rules")),
                  require_query_prefixes="file",   # as in Loop 1 (shape_loop default); strict failed the gold reference itself
                  out_dir=str(out_dir), keep_tests=False, log=log, ontology_check=ontology_check)
    verdicts = {r: v["verdict"] if isinstance(v, dict) else v for r, v in (report.get("verdicts") or {}).items()}
    summary = {
        "bundle": str(bundle), "mapping": str(mapping) if mapping else None, "model": status.get("model"),
        "difficulty": difficulty, "loop1_gate": status.get("gate", "gold"), "naming": status.get("naming"),
        "gold_gate_passed": report["passed"], "failed_stage": report["failed_stage"],
        "ontology_checked": ontology_check, "ontology_problems": report.get("ontology_problems"), "verdicts": verdicts,
        "rules_ok": sum(v == "OK" for v in verdicts.values()), "rules_total": len(verdicts),
        "tests_agree": report.get("agree"), "seeds": report.get("seeds"),
    }
    (out_dir / "evaluation.json").write_text(json.dumps(summary, indent=2, default=str), encoding="utf-8")
    return summary


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--bundle", required=True, help="Loop 1 result folder (Ontology.ttl, SHACL.ttl, status.json)")
    ap.add_argument("--mapping", help="mapping.json (gold term -> LLM term); required for free naming")
    ap.add_argument("--seeds", type=int, default=10, help="number of random worlds")
    ap.add_argument("--seed0", type=int, default=9000, help="first seed (held out from the Loop 1 seeds)")
    ap.add_argument("--inference", default="light", choices=["light", "rdfs", "none"])
    ap.add_argument("--jobs", type=int, default=max(1, (os.cpu_count() or 2) - 1))
    ap.add_argument("--out", help="output folder (default: <bundle>/evaluation)")
    ap.add_argument("--behaviour-only", action="store_true",
                    help="do not fail the bundle when its ontology differs from our concept list (e.g. one size class "
                         "instead of two): list the differences and still test the SHACL")
    a = ap.parse_args()
    summary = evaluate(a.bundle, a.mapping, a.seeds, a.seed0, a.inference, a.jobs, a.out,
                       ontology_check=not a.behaviour_only)
    print(json.dumps({k: summary[k] for k in ("gold_gate_passed", "failed_stage", "rules_ok", "rules_total",
                                              "verdicts")}, indent=2))


if __name__ == "__main__":
    main()
