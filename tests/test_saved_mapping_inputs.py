"""Check explicit bundle provenance, portable paths and independent legacy Call C."""

import json
from pathlib import Path
import sys

import pytest
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from evaluation.saved_inputs import portable_path, resolve_bundle
from evaluation.legacy_call_c import legacy_projection, verify_logged_mapping
from evaluation.call_c import inventory

ROOT = Path(__file__).resolve().parents[1]


def test_j_and_upper_bound_do_not_use_the_legacy_gold_gate_folder():
    meta = {"shape_model": "maki-chat", "shape_run": "run1", "naming": "free", "difficulty": "Hard",
            "shape_gate": "gold", "prompt_ontology": "loop1"}
    assert resolve_bundle(ROOT, meta) == ROOT / "Shape synthesis loop/Loop1_output_J/maki-chat/free/Hard/run1"
    assert resolve_bundle(ROOT, {**meta, "prompt_ontology": "gold"}) == ROOT / "loop_pipeline/pipeline_input"


def test_relocated_saved_paths_are_bounded_by_the_repository(tmp_path):
    assert portable_path(tmp_path, '/Users/other/project/loop_pipeline/results/x') == tmp_path / 'loop_pipeline/results/x'
    assert portable_path(tmp_path, r'C:\other\project\loop_pipeline\results\x') == tmp_path / 'loop_pipeline/results/x'
    with pytest.raises(ValueError):
        portable_path(tmp_path, '/Users/other/secret')
    with pytest.raises(ValueError):
        portable_path(tmp_path, '/project/loop_pipeline/../../secret')


def test_legacy_mapping_checks_the_consumed_uri_and_can_report_missing():
    terms = inventory(ROOT / "loop_pipeline/pipeline_input/Ontology.ttl")
    valid = {"namespace": "http://example.org/bookshelf#", "terms": {"storedOn": "storedOn"}}
    assert legacy_projection(json.dumps(valid), terms, terms)[0]["property_mappings"][0]["direction"] == "same"
    for own in (None, "invented", "not a name"):
        with pytest.raises(ValueError):
            legacy_projection(json.dumps({**valid, "terms": {"storedOn": own}}), terms, terms)


def test_independent_log_must_match_the_selected_mapping(tmp_path):
    mapping = tmp_path / "mapping.json"
    mapping.write_text(json.dumps({"namespace": "urn:source:", "terms": {"storedOn": "on"}, "mapping_model": "offline"}))
    log = tmp_path / "call_c.json"
    log.write_text(json.dumps({"valid": True, "mapping_model": "offline", "round_log": [
        {"reply": json.dumps({"namespace": "urn:source:", "storedOn": "on"})}]}))
    assert verify_logged_mapping(mapping, log)["valid"] is True
    mapping.write_text(mapping.read_text().replace('"on"', '"different"'))
    with pytest.raises(ValueError, match="differs"):
        verify_logged_mapping(mapping, log)


def test_heldout_pairing_keeps_tiers_and_rejects_duplicate_repetitions():
    from evaluation.heldout_report import pair_answers
    rows = []
    for tier in ("Hard", "Harder"):
        for solvable in (True, False):
            for variant in ("A", "C"):
                rows.append({"experiment_family": "J_mapping_first", "model": "offline",
                    "variant": variant, "problem_id": tier + str(solvable), "wording": "pv1",
                    "shape_model": "offline", "shape_run": "run1", "temperature": .7,
                    "max_rounds": 5, "feedback_mode": "detailed", "problem_tier": tier,
                    "expected_solvable": solvable, "task_correct": True})
    paired = pair_answers(rows)
    assert {r["problem_tier"]: r["matched_pairs"] for r in paired} == {"Hard": 2, "Harder": 2, "all_available_descriptive": 4}
    assert all(r["delta_H_complete"] == 0 for r in paired)
    with pytest.raises(ValueError, match="Ambiguous held-out repetition"):
        pair_answers(rows + [rows[0].copy()])
