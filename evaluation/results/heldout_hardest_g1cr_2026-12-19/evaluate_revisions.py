"""Gold rule tests for every SHACL the G1 + C+R run used on the Hardest tier (base G1 bundles and accepted revisions).

For each distinct (Ontology, SHACL) pair it runs the Loop 1 gold gate (run_gate.gate, as evaluate_shapes.py does)
with the ontology inventory check skipped ("rules only"; its problems are listed apart), so that a revision whose ontology has a cosmetic problem (an unused individual, a range) still gets
per-rule verdicts. Gold is used only here, after all answers were written.

usage (from the repo root): python evaluation/results/heldout_hardest_g1cr_2026-12-19/evaluate_revisions.py --jobs 6
writes revision_gold_tests.json next to this script.
"""
import argparse
import hashlib
import json
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SHAPES = ROOT / "Shape synthesis loop"
MODELS = ["maki-chat", "qwen3.8-27b", "qwen3.8-27b-thinking"]


def g1_bundle(model):
    return SHAPES / f"Loop1_output_G1/{model}/free/Hard/2026-12-17_2203_G1_syntax_{model}_r1"


def run_one(args):
    bundle, mapping, skip_ontology = args
    sys.path.insert(0, str(SHAPES))
    import check_ontology
    from prompts import concept_keys  # noqa: F401
    from render import Variant
    from run_gate import gate
    concepts = json.loads((SHAPES / "concepts_hard.json").read_text(encoding="utf-8"))
    data = json.loads(Path(mapping).read_text(encoding="utf-8"))
    variant = Variant.from_mapping(data["namespace"], data["terms"], str(Path(bundle) / "Ontology.ttl"))
    try:
        ontology_problems = [list(p) for p in check_ontology.check(str(Path(bundle) / "Ontology.ttl"), concepts, variant.terms)[2]]
    except Exception as exc:  # noqa: BLE001
        ontology_problems = [["ERROR", str(exc)[:200]]]
    if skip_ontology:
        check_ontology.check = lambda *a, **k: (None, None, [])
    import tempfile
    tmp = tempfile.mkdtemp(prefix="g1rev-")
    try:
        report = gate(Path(bundle) / "Ontology.ttl", (Path(bundle) / "SHACL.ttl").read_text(encoding="utf-8"), variant,
                      difficulty="Hard", concepts=concepts, seeds=10, seed0=9000, inference="light", jobs=1,
                      meta_shacl=True, fact_rules=False, require_query_prefixes="file", out_dir=tmp,
                      keep_tests=False, log=lambda *a, **k: None)
    except Exception as exc:  # noqa: BLE001
        return {"error": f"{type(exc).__name__}: {exc}"[:300]}
    verdicts = {r: v["verdict"] if isinstance(v, dict) else v for r, v in (report.get("verdicts") or {}).items()}
    return {"passed": report["passed"], "failed_stage": report["failed_stage"], "verdicts": verdicts,
            "rules_ok": sum(v == "OK" for v in verdicts.values()), "rules_total": len(verdicts),
            "ontology_problems": ontology_problems}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--jobs", type=int, default=4)
    a = ap.parse_args()
    items, cases = {}, []
    for m in MODELS:
        mapping = g1_bundle(m) / "mapping_qwen3.5-122b.json"
        bundles = [g1_bundle(m)] + sorted({p.parent for p in (ROOT / "loop_pipeline/results_g1cr_hardest" / m).rglob("revisions/rev*/SHACL.ttl")})
        for b in bundles:
            key = hashlib.sha256((b / "Ontology.ttl").read_bytes() + b"\0" + (b / "SHACL.ttl").read_bytes()).hexdigest()[:16]
            status = json.loads((b / "status.json").read_text(encoding="utf-8")) if (b / "status.json").exists() else {}
            items.setdefault((m, key), {"model": m, "key": key, "bundle": str(b.relative_to(ROOT)), "mapping": str(mapping),
                                        "accepted": status.get("verified")})
            cases.append({"model": m, "bundle": str(b.relative_to(ROOT)), "key": key, "accepted": status.get("verified")})
    todo = list(items.values())
    # rules only: the ontology inventory problems are recorded separately (ontology_problems), so one run per SHACL
    jobs = [(str(ROOT / it["bundle"]), it["mapping"], True) for it in todo]
    with ProcessPoolExecutor(a.jobs) as ex:
        results = list(ex.map(run_one, jobs))
    for i, it in enumerate(todo):
        it["rules_only"] = results[i]
    out = Path(__file__).with_name("revision_gold_tests.json")
    out.write_text(json.dumps({"distinct": todo, "bundles": cases}, indent=1), encoding="utf-8")
    print(f"{len(todo)} distinct SHACL, {len(cases)} bundles -> {out}")


if __name__ == "__main__":
    main()
