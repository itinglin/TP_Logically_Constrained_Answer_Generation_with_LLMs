"""Check saved-data conversion and exact review/version binding, without APIs."""

import json
import sys
from pathlib import Path

import pytest
from rdflib import Graph

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from evaluation.placement_pipeline import PILOT, REVIEWS, run_pilot, sha256, verify_review


@pytest.mark.parametrize("name,count", [("thinking", 12), ("maki", 11)])
def test_real_reviewed_saved_answers_convert_without_new_calls(tmp_path, name, count):
    out = tmp_path / name
    result = run_pilot(name, out)
    assert result["api_calls"] == 0
    assert result["status"] == "converted"
    assert result["placement_count"] == count
    assert not result["gold_validation_run"]
    assert not result["full_ontology_alignment_approved"]
    before = Graph().parse(PILOT / name / "constructed_placements.ttl")
    after = Graph().parse(out / "placements.ttl")
    assert set(before) == set(after)


@pytest.mark.parametrize("index", range(4))
def test_a_changed_mapping_ontology_shapes_or_reference_invalidates_review(index):
    data = [b"mapping", b"ontology", b"shacl", b"reference"]
    keys = ("mapping_sha256", "source_ontology_sha256", "source_shacl_sha256", "reference_ontology_sha256")
    review = {"scope": "placement_conversion_only", "decision": "supported_for_scope",
              **{key: sha256(value) for key, value in zip(keys, data)}}
    data[index] += b" changed"
    with pytest.raises(ValueError, match="version mismatch"):
        verify_review(*data, review)


def test_scope_and_actual_placement_claim_must_match_review():
    data = [json.dumps({"property_mappings": [{"source_uri": "urn:placement", "status": "mapped",
                         "target_uri": "http://example.org/bookshelf#storedOn", "direction": "same"}]}).encode(),
            b"ontology", b"shacl", b"reference"]
    review = {"scope": "placement_conversion_only", "decision": "supported_for_scope",
              "placement_correspondence": {"source_uri": "urn:placement",
                  "target_uri": "http://example.org/bookshelf#storedOn", "direction": "inverse"},
              **{key: sha256(value) for key, value in zip(
                  ("mapping_sha256", "source_ontology_sha256", "source_shacl_sha256", "reference_ontology_sha256"), data)}}
    with pytest.raises(ValueError, match="does not match"):
        verify_review(*data, review)
    review["scope"] = "full_ontology"
    with pytest.raises(ValueError, match="placement-scoped"):
        verify_review(*data, review)


def test_failed_review_is_retained_and_produces_no_rdf(tmp_path, monkeypatch):
    from evaluation import placement_pipeline as pipeline
    reviews = tmp_path / "reviews"
    reviews.mkdir()
    review = json.loads((REVIEWS / "thinking.json").read_text())
    review["mapping_sha256"] = "wrong"
    (reviews / "thinking.json").write_text(json.dumps(review))
    monkeypatch.setattr(pipeline, "REVIEWS", reviews)
    out = tmp_path / "failed"
    with pytest.raises(ValueError, match="version mismatch"):
        run_pilot("thinking", out)
    assert not (out / "placements.ttl").exists()
    record = json.loads((out / "manifest.json").read_text())
    assert record["api_calls"] == 0
    assert record["error_type"] == "ValueError"
