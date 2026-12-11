"""Replay historical format failures and prepare or run Call C on Eden bundles."""

import argparse
import csv
import json
import subprocess
import tempfile
from pathlib import Path

from evaluation.call_c import parse_response, run, write_json
from evaluation.mapping_generator import ROOT, extract_terms, load_llm_config, validate_mapping
from evaluation.reliability import score_mapping

EDEN_COMMIT = "03384098"
BUNDLES = {
    "thinking": "qwen3.8-27b-thinking/free/Hard/2026-12-07_2350_selffree_thinking_r1",
    "short": "qwen3.8-27b-short/free/Hard/2026-12-07_2349_selffree_short_r1",
    "27b": "qwen3.8-27b/free/Hard/2026-12-07_2349_selffree_27b_r1",
    "maki": "maki-chat/free/Hard/2026-12-07_2350_selffree_maki_r1",
}
REFERENCE = ROOT / "loop_pipeline/pipeline_input/Ontology.ttl"


def historical_replay():
    """Change only transport parsing; these are not new-prompt or full-v2 trials."""
    manifest = json.loads((ROOT / "evaluation/test_cases/cases.json").read_text())
    cases = {c["id"]: c for c in manifest["cases"]}
    reference = extract_terms(REFERENCE)
    folders = {"qwen3.5-122b": ROOT / "evaluation/results/reliability_qwen3.5-122b_2026-12-07"}
    folders.update({m: ROOT / "evaluation/results/mapping_model_comparison_2026-12-08" / m
                    for m in ("llama-3.3-70b", "gemma4-26b")})
    rows = []
    for model, folder in folders.items():
        for path in sorted(folder.glob("*/run_*/llm_response.txt")):
            case = cases[path.parent.parent.name]
            text = path.read_text(encoding="utf-8")
            source = extract_terms(ROOT / case["ontology"])
            old, new, error, transport, mapping = False, False, "", "", None
            try:
                validate_mapping(text, source, reference)
                old = True
            except ValueError:
                pass
            try:
                parsed, transport = parse_response(text)
                validate_mapping(json.dumps(parsed), source, reference)
                mapping, new = parsed, True
            except ValueError as exc:
                error = str(exc)
            scores = score_mapping(mapping, json.loads((ROOT / case["expected"]).read_text()))
            rows.append({"model": model, "case_id": case["id"], "trial": path.parent.name,
                         "original_strict_valid": int(old), "transport_only_valid": int(new),
                         "transport": transport, "error": error,
                         **{k: scores[k] for k in ("f1", "decision_accuracy", "correct_unmapped", "expected_unmapped",
                                                   "correct_uncertain", "expected_uncertain")}})
    return rows


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--source-ref", default=EDEN_COMMIT, help="Locally available Git commit; no fetch")
    parser.add_argument("--cases", nargs="+", choices=sorted(BUNDLES), default=list(BUNDLES))
    parser.add_argument("--config", type=Path, default=ROOT / "evaluation/configs/mapping.toml")
    parser.add_argument("--model")
    parser.add_argument("--live", action="store_true", help="One new request per selected bundle; no retries")
    args = parser.parse_args(argv)
    if args.output.exists() and any(args.output.iterdir()):
        parser.error("Output must be new or empty")
    commit = subprocess.check_output(["git", "rev-parse", args.source_ref], cwd=ROOT, text=True).strip()
    llm = load_llm_config(args.config, args.model)
    args.output.mkdir(parents=True, exist_ok=True)
    rows = historical_replay()
    with (args.output / "historical_transport_replay.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    cases = []
    with tempfile.TemporaryDirectory(prefix="call-c-eden-") as temporary:
        for name in args.cases:
            relative = "Shape synthesis loop/Loop1_output_self/" + BUNDLES[name]
            bundle = Path(temporary) / name
            bundle.mkdir()
            for file in ("Ontology.ttl", "SHACL.ttl"):
                content = subprocess.check_output(["git", "show", f"{commit}:{relative}/{file}"], cwd=ROOT)
                (bundle / file).write_bytes(content)
            out = args.output / name
            try:
                assessment = run(bundle / "Ontology.ttl", REFERENCE, out, shacl_path=bundle / "SHACL.ttl",
                                 llm=llm, prepare_only=not args.live)
            except Exception as exc:
                assessment = json.loads((out / "assessment.json").read_text()) if (out / "assessment.json").exists() else {"error": str(exc)}
            assessment.update(source_commit=commit, source_bundle=relative, expected_mapping=None,
                              needs_manual_semantic_review=True)
            # Use persistent Git paths rather than temporary extraction paths.
            for key, file in (("source", "Ontology.ttl"), ("shacl", "SHACL.ttl")):
                if key in assessment.get("inputs", {}):
                    assessment["inputs"][key]["path"] = relative + "/" + file
            write_json(out / "assessment.json", assessment)
            cases.append({"case_id": name, **assessment})
    write_json(args.output / "review.json", {"mode": "live_pilot" if args.live else "offline_preparation",
               "source_commit": commit, "new_calls_attempted": sum(c.get("attempted_calls", 0) for c in cases),
               "cases": cases})
    for case in cases:
        print(case["case_id"], case.get("mode"), "valid:", case.get("mapping_valid"),
              "eden:", case.get("eden_export_valid"), "error:", case.get("error"))
    if args.live and any(not c.get("mapping_valid") for c in cases):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
