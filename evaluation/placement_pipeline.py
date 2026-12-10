"""Replay the two reviewed real mapping pilots through CONSTRUCT, without APIs."""

import argparse
import hashlib
import json
import re
import subprocess
import tempfile
from pathlib import Path

from rdflib import Graph, URIRef

from evaluation.call_c import inventory, validate_response, write_json
from evaluation.mapping_generator import ROOT
from evaluation.rdf_placements import STORED_ON, construct_placements
from loop_pipeline.instances import load_csv, to_problem

PILOT = ROOT / "evaluation/results/call_c_v2_eden_pilot_2026-12-08"
REVIEWS = ROOT / "evaluation/reviews/eden_pilot_2026-12-09"
REFERENCE = ROOT / "loop_pipeline/pipeline_input/Ontology.ttl"
INSTANCES = ROOT / "Problem_instance_generator/generated_data/hard_instances.csv"


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def verify_review(mapping_bytes, source_bytes, shacl_bytes, reference_bytes, review):
    """Bind the narrow evidence review to the exact mapping and bundle version."""
    if review.get("scope") != "placement_conversion_only" or review.get("decision") != "supported_for_scope":
        raise ValueError("A placement-scoped review is required")
    for key, data in (("mapping_sha256", mapping_bytes), ("source_ontology_sha256", source_bytes),
                      ("source_shacl_sha256", shacl_bytes), ("reference_ontology_sha256", reference_bytes)):
        if review.get(key) != sha256(data):
            raise ValueError(f"Review/input version mismatch: {key}")
    mapping = json.loads(mapping_bytes)
    entries = [e for e in mapping["property_mappings"]
               if e["status"] == "mapped" and e["target_uri"] == str(STORED_ON)]
    if len(entries) != 1 or {k: entries[0][k] for k in ("source_uri", "target_uri", "direction")} != review["placement_correspondence"]:
        raise ValueError("Reviewed placement does not match the mapping")


def git_file(commit, path):
    return subprocess.check_output(["git", "show", f"{commit}:{path}"], cwd=ROOT, stderr=subprocess.PIPE)


def run_pilot(name, output):
    """Runnable saved-data example, not batch Gold evaluation or a new experiment."""
    output = Path(output)
    if output.exists() and any(output.iterdir()):
        raise ValueError("Output must be new or empty")
    output.mkdir(parents=True, exist_ok=True)
    manifest = {"pilot": name, "status": "not_converted", "api_calls": 0,
                "gold_validation_run": False, "full_ontology_alignment_approved": False}
    try:
        review_bytes = (REVIEWS / f"{name}.json").read_bytes()
        review = json.loads(review_bytes)
        commit, bundle = review["source_commit"], review["source_bundle"]
        mapping_bytes = (PILOT / name / "mapping.json").read_bytes()
        source = git_file(commit, bundle + "/Ontology.ttl")
        shacl = git_file(commit, bundle + "/SHACL.ttl")
        verify_review(mapping_bytes, source, shacl, REFERENCE.read_bytes(), review)
        with tempfile.TemporaryDirectory(prefix="reviewed-placement-") as temporary:
            source_path = Path(temporary) / "Ontology.ttl"
            source_path.write_bytes(source)
            mapping, _ = validate_response(mapping_bytes.decode(), inventory(source_path), inventory(REFERENCE))
        saved = json.loads(git_file(commit, review["example_result"]))
        if saved["case_id"] != review["example_problem_id"] or saved["shape_run"] != bundle.rsplit("/", 1)[1]:
            raise ValueError("Saved answer is not from the reviewed problem and initial bundle")
        if any(r.get("accepted") for r in (saved.get("revision") or {}).get("revisions", [])):
            raise ValueError("An accepted revision needs its own mapping review")
        answer = saved["answer"]
        old_smoke = json.loads((PILOT / name / "connection_smoke.json").read_text())
        if sha256(answer.encode()) != old_smoke["source_answer_sha256"]:
            raise ValueError("Saved answer differs from the recorded source answer")
        if sha256(INSTANCES.read_bytes()) != old_smoke["trusted_identity_csv_sha256"]:
            raise ValueError("Trusted instance CSV differs from the recorded source")
        blocks = re.findall(r"```(?:turtle|ttl)\s*\n(.*?)```", answer, re.DOTALL | re.IGNORECASE)
        if len(blocks) != 1:
            raise ValueError("This saved-pilot adapter requires exactly one explicit Turtle block")
        # The saved pilots have complete prefixes; do not guess missing prefixes.
        manifest["status"] = "parse_failure"
        graph = Graph().parse(data=blocks[0], format="turtle")
        manifest["status"] = "conversion_failure"
        instances = [i for i in load_csv(INSTANCES) if i["case_id"] == saved["case_id"]]
        if len(instances) != 1:
            raise ValueError("Expected one trusted problem instance")
        facts = to_problem(instances[0])
        namespace, reference_namespace = review["instance_namespace"], str(STORED_ON).rsplit("#", 1)[0] + "#"
        books = {URIRef(namespace + b): URIRef(reference_namespace + b) for b in facts["books"]}
        shelves = {URIRef(namespace + s): URIRef(reference_namespace + s) for s in facts["shelves"]}
        converted = construct_placements(graph, mapping, books, shelves)
        converted.serialize(destination=output / "placements.ttl", format="turtle")
        manifest.update(status="converted", source_commit=commit, source_result=review["example_result"],
                        source_answer_sha256=sha256(answer.encode()), review_sha256=sha256(review_bytes),
                        mapping_sha256=sha256(mapping_bytes), source_ontology_sha256=sha256(source),
                        source_shacl_sha256=sha256(shacl), reference_ontology_sha256=sha256(REFERENCE.read_bytes()),
                        trusted_identity_csv_sha256=sha256(INSTANCES.read_bytes()),
                        problem_id=saved["case_id"], placement_count=len(converted),
                        input_extraction="one_explicit_turtle_block", evaluation_scope="placements_only",
                        trusted_facts_added=False, note="Converted decisions are not a Gold correctness score.")
    except Exception as exc:
        manifest.update(error_type=type(exc).__name__, error=str(exc))
        raise
    finally:
        write_json(output / "manifest.json", manifest)
    return manifest


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pilot", choices=("thinking", "maki"), required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args(argv)
    try:
        result = run_pilot(args.pilot, args.output)
    except (ValueError, OSError, subprocess.SubprocessError) as exc:
        parser.exit(1, f"Placement conversion failed: {exc}\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
