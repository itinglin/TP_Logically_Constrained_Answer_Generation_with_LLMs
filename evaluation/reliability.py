"""Run independent ontology mapping trials and write reliability CSV reports."""

import argparse
import csv
import hashlib
import json
import os
from collections import defaultdict
from datetime import datetime, timezone
from itertools import combinations
from pathlib import Path

from evaluation.mapping_generator import (
    ROOT, extract_terms, generate_mapping, load_llm_config, parse_mapping_json,
    validate_mapping, validate_mapping_structure, validate_mapping_uris,
)

DEFAULT_MANIFEST = ROOT / "evaluation/test_cases/cases.json"
GROUPS = ("class_mappings", "property_mappings")


def decisions(mapping):
    """Canonical decisions, including abstentions and direction, excluding prose."""
    return {(group, entry["source_uri"]):
            (entry["status"], entry["target_uri"], entry.get("direction"))
            for group in GROUPS for entry in mapping[group]}


def assertions(mapping):
    """Mapped correspondences only; an incorrect direction is an incorrect match."""
    return {(group, entry["source_uri"], entry["target_uri"], entry.get("direction"))
            for group in GROUPS for entry in mapping[group] if entry["status"] == "mapped"}


def score_mapping(mapping, expected):
    """Compare against independent expectations; unknown truth stays unscored."""
    result = dict.fromkeys(("generated_mappings", "expected_mappings", "correct_mappings",
                           "precision", "recall", "f1", "decision_accuracy",
                           "expected_unmapped", "correct_unmapped",
                           "expected_uncertain", "correct_uncertain"))
    if mapping is not None:
        result["generated_mappings"] = len(assertions(mapping))
    if expected is None:
        return result
    predicted = assertions(mapping) if mapping is not None else set()
    truth = assertions(expected)
    correct = len(predicted & truth)
    precision = correct / len(predicted) if predicted else 0.0
    recall = correct / len(truth) if truth else 0.0
    result.update(generated_mappings=len(predicted), expected_mappings=len(truth),
                  correct_mappings=correct, precision=precision, recall=recall,
                  f1=2 * precision * recall / (precision + recall) if precision + recall else 0.0)
    predicted_decisions = decisions(mapping) if mapping is not None else {}
    expected_decisions = decisions(expected)
    result["decision_accuracy"] = (sum(predicted_decisions.get(key) == value
                                       for key, value in expected_decisions.items())
                                   / len(expected_decisions) if expected_decisions else 0.0)
    for status in ("unmapped", "uncertain"):
        selected = {key: value for key, value in expected_decisions.items() if value[0] == status}
        result[f"expected_{status}"] = len(selected)
        result[f"correct_{status}"] = sum(predicted_decisions.get(key) == value for key, value in selected.items())
    return result


def assess_response(text, source, reference, expected=None):
    """Keep JSON structure, URI membership and full generator validity distinct."""
    result = {"json_parse_valid": 0, "json_valid": 0, "uri_valid": 0,
              "mapping_valid": 0, "decision_signature": "", "validation_error": ""}
    mapping = None
    parsed = None
    try:
        parsed = parse_mapping_json(text)
        result["json_parse_valid"] = 1
        mapping = validate_mapping_structure(parsed)
        result["json_valid"] = 1
    except ValueError as exc:
        result["validation_error"] = str(exc)
    # URI membership is independent of status/direction/coverage constraints.
    # A missing direction can violate the JSON contract while all URIs exist.
    uri_checkable = (isinstance(parsed, dict)
                     and all(isinstance(parsed.get(group), list) for group in GROUPS)
                     and all(isinstance(entry, dict)
                             and isinstance(entry.get("source_uri"), str)
                             and "target_uri" in entry
                             and (entry["target_uri"] is None or isinstance(entry["target_uri"], str))
                             for group in GROUPS for entry in parsed[group]))
    if uri_checkable:
        try:
            validate_mapping_uris(parsed, source, reference)
            result["uri_valid"] = 1
        except ValueError as exc:
            result["validation_error"] = str(exc)
    if mapping is not None:
        try:
            validate_mapping(text, source, reference)
            result["mapping_valid"] = 1
            canonical = sorted((key, value) for key, value in decisions(mapping).items())
            result["decision_signature"] = hashlib.sha256(json.dumps(canonical).encode()).hexdigest()
        except ValueError as exc:
            result["validation_error"] = str(exc)
    # Unknown URIs in a well-formed response count as incorrect assertions.
    # Unparseable/structurally invalid responses count as empty predictions.
    result.update(score_mapping(mapping, expected))
    result["needs_manual_review"] = int(expected is None)
    return result


def _ratio(numerator, denominator):
    return numerator / denominator if denominator else None


def summarize_rows(rows):
    groups = defaultdict(list)
    for row in rows:
        groups[row["case_id"]].append(row)
    groups["ALL"] = rows
    summary = []
    for case_id, trials in groups.items():
        received = sum(t["response_received"] for t in trials)
        scored = [t for t in trials if t["expected_mappings"] is not None]
        correct = sum(t["correct_mappings"] for t in scored)
        generated = sum(t["generated_mappings"] for t in scored)
        expected = sum(t["expected_mappings"] for t in scored)
        p = correct / generated if generated else 0.0
        r = correct / expected if expected else 0.0
        signatures = [t["decision_signature"] for t in trials]
        pairs = list(combinations(signatures, 2)) if case_id != "ALL" else []
        summary.append({
            "case_id": case_id, "mode": trials[0]["mode"], "attempts": len(trials),
            "responses": received, "request_success_rate": _ratio(received, len(trials)),
            "json_parse_validity_rate": _ratio(sum(t["json_parse_valid"] for t in trials), received),
            "json_validity_rate": _ratio(sum(t["json_valid"] for t in trials), received),
            "uri_validity_rate": _ratio(sum(t["uri_valid"] for t in trials), received),
            "mapping_validity_rate": _ratio(sum(t["mapping_valid"] for t in trials), received),
            "scored_trials": len(scored), "correct_mappings": correct if scored else None,
            "generated_mappings": generated if scored else None,
            "expected_mappings": expected if scored else None,
            "micro_precision": p if scored else None, "micro_recall": r if scored else None,
            "micro_f1": (2*p*r/(p+r) if p+r else 0.0) if scored else None,
            "macro_precision": _ratio(sum(t["precision"] for t in scored), len(scored)),
            "macro_recall": _ratio(sum(t["recall"] for t in scored), len(scored)),
            "macro_f1": _ratio(sum(t["f1"] for t in scored), len(scored)),
            "mean_decision_accuracy": _ratio(sum(t["decision_accuracy"] for t in scored), len(scored)),
            "unmapped_accuracy": _ratio(sum(t["correct_unmapped"] for t in scored), sum(t["expected_unmapped"] for t in scored)),
            "uncertain_accuracy": _ratio(sum(t["correct_uncertain"] for t in scored), sum(t["expected_uncertain"] for t in scored)),
            "distinct_valid_decision_sets": len(set(signatures) - {""}) if case_id != "ALL" else None,
            "all_runs_identical": int(all(signatures) and len(set(signatures)) == 1) if pairs else None,
            "pairwise_exact_agreement": _ratio(sum(bool(a) and a == b for a, b in pairs), len(pairs)),
            "total_tokens": sum(t["total_tokens"] or 0 for t in trials),
        })
    return summary


def _write_json(path, value):
    path.write_text(json.dumps(value, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def _write_csv(path, rows):
    if not rows:
        return
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def _repo_path(value):
    path = Path(value)
    return path if path.is_absolute() else ROOT / path


def _sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load_cases(manifest_path=DEFAULT_MANIFEST, case_ids=None):
    """Validate all inputs and expectations before spending any API tokens."""
    manifest = json.loads(Path(manifest_path).read_text(encoding="utf-8"))
    reference_path = _repo_path(manifest["reference_ontology"])
    reference = extract_terms(reference_path)
    cases, seen = [], set()
    for case in manifest["cases"]:
        case_id = case["id"]
        if (not case_id or not isinstance(case_id, str) or case_id in seen
                or not all(c.isalnum() or c in "_-" for c in case_id) or case_id == "ALL"):
            raise ValueError(f"Invalid or duplicate case ID: {case_id!r}")
        seen.add(case_id)
        if case_ids and case_id not in case_ids:
            continue
        source_path = _repo_path(case["ontology"])
        source = extract_terms(source_path)
        expected_path = _repo_path(case["expected"]) if case.get("expected") else None
        expected = validate_mapping(expected_path.read_text(encoding="utf-8"), source, reference) if expected_path else None
        cases.append({**case, "source_path": source_path, "source": source,
                      "expected_path": expected_path, "expected_mapping": expected})
    if case_ids and set(case_ids) - seen:
        raise ValueError(f"Unknown cases: {sorted(set(case_ids) - seen)}")
    if not cases:
        raise ValueError("No cases selected")
    return reference_path, reference, cases


def run_suite(manifest_path, output_dir, *, repeats=1, llm=None,
              offline_expected=False, client=None, case_ids=None):
    """One independent generation per trial; expected mappings never enter prompts."""
    if type(repeats) is not int or repeats < 1:
        raise ValueError("repeats must be a positive integer")
    reference_path, reference, cases = load_cases(manifest_path, case_ids)
    if offline_expected and any(case["expected_mapping"] is None for case in cases):
        raise ValueError("--offline-expected requires expectations for every selected case")
    if not offline_expected:
        if not llm or not isinstance(llm.get("model"), str) or not llm["model"].strip():
            raise ValueError("[llm] model must contain one model ID; use --model for lists")
        if not isinstance(llm.get("temperature"), (int, float)) or isinstance(llm["temperature"], bool):
            raise ValueError("[llm] temperature must be configured as a number")
        if client is None and not os.environ.get("MAKI_API_KEY"):
            raise ValueError("Set MAKI_API_KEY before running live reliability tests")
    output = Path(output_dir)
    if output.exists() and any(output.iterdir()):
        raise ValueError(f"Output directory is not empty: {output}; choose a new directory")
    output.mkdir(parents=True, exist_ok=True)
    mode = "offline_expected" if offline_expected else ("injected_client" if client is not None else "live_llm")
    metadata = {
        "mode": mode, "started_at": datetime.now(timezone.utc).isoformat(),
        "repeats": repeats, "manifest_sha256": _sha256(Path(manifest_path)),
        "reference_ontology": str(reference_path.relative_to(ROOT)) if reference_path.is_relative_to(ROOT) else str(reference_path),
        "reference_sha256": _sha256(reference_path),
        "llm": {key: llm[key] for key in ("model", "base_url", "temperature", "max_tokens", "timeout") if llm and key in llm},
        "cases": [{"id": c["id"], "ontology": c["ontology"], "expected": c.get("expected"),
                   "source_sha256": _sha256(c["source_path"]),
                   "expected_sha256": _sha256(c["expected_path"]) if c["expected_path"] else None} for c in cases],
    }
    _write_json(output / "run.json", metadata)
    rows = []
    for case in cases:
        case_dir = output / case["id"]
        case_dir.mkdir()
        if case["expected_mapping"] is not None:
            _write_json(case_dir / "expected.json", case["expected_mapping"])
        for repeat in range(1, repeats + 1):
            trial = case_dir / f"run_{repeat:03d}"
            trial.mkdir()
            error = ""
            try:
                fixture = json.dumps(case["expected_mapping"]) if offline_expected else None
                generate_mapping(case["source_path"], reference_path, trial / "mapping.json",
                                 llm=llm, client=client, response_text=fixture, artifacts_dir=trial)
            except Exception as exc:
                # API exception bodies may contain request details. Persist only type/status.
                error = str(exc) if isinstance(exc, ValueError) else f"{type(exc).__name__} (HTTP {getattr(exc, 'status_code', 'n/a')})"
            raw_path = trial / "llm_response.txt"
            text = raw_path.read_text(encoding="utf-8") if raw_path.exists() else ""
            stats_path = trial / "stats.json"
            stats = (json.loads(stats_path.read_text()) or {}) if stats_path.exists() else {}
            assessment = assess_response(text, case["source"], reference, case["expected_mapping"])
            if not offline_expected and stats.get("finish_reason") != "stop":
                assessment["mapping_valid"] = 0
                assessment["decision_signature"] = ""
            row = {"case_id": case["id"], "kind": case.get("kind", "custom"), "repeat": repeat,
                   "mode": mode, "model": llm["model"] if llm else "offline_fixture",
                   "temperature": llm["temperature"] if llm else None,
                   "response_received": int(raw_path.exists()), **assessment,
                   "prompt_tokens": stats.get("prompt_tokens"), "completion_tokens": stats.get("completion_tokens"),
                   "total_tokens": stats.get("total_tokens"), "seconds": stats.get("seconds"),
                   "finish_reason": stats.get("finish_reason"), "generation_error": error,
                   "raw_response": raw_path.relative_to(output).as_posix() if raw_path.exists() else "",
                   "mapping_file": (trial / "mapping.json").relative_to(output).as_posix() if (trial / "mapping.json").exists() else ""}
            rows.append(row)
            _write_json(trial / "assessment.json", row)
            _write_csv(output / "reliability.csv", rows)
            print(f"{case['id']} #{repeat}: JSON={row['json_valid']} URI={row['uri_valid']} F1={row['f1']}", flush=True)
    _write_csv(output / "summary.csv", summarize_rows(rows))
    metadata.update(finished_at=datetime.now(timezone.utc).isoformat(), attempts=len(rows),
                    completed_responses=sum(row["response_received"] for row in rows),
                    completion_requests_attempted=0 if offline_expected else len(rows))
    _write_json(output / "run.json", metadata)
    return rows


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", type=Path, default=DEFAULT_MANIFEST)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--repeats", type=int, default=1)
    parser.add_argument("--cases", nargs="+", help="Optional case IDs from the manifest")
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--config", type=Path, help="Existing TOML with an [llm] table")
    mode.add_argument("--offline-expected", action="store_true", help="Replay expectations to smoke-test the harness; NOT a model evaluation")
    parser.add_argument("--model", help="Override the configured model")
    args = parser.parse_args(argv)
    try:
        llm = load_llm_config(args.config, args.model) if args.config else None
        run_suite(args.manifest, args.output, repeats=args.repeats, llm=llm,
                  offline_expected=args.offline_expected, case_ids=args.cases)
    except (OSError, ValueError, KeyError) as exc:
        parser.exit(1, f"Reliability run failed: {exc}\n")
    print(f"Report saved to {args.output / 'reliability.csv'}")


if __name__ == "__main__":
    main()
