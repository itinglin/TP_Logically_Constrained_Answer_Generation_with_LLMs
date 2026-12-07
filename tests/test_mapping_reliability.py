"""Reliability metrics and trial orchestration; every test is offline."""

import copy
import json
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from evaluation import reliability as rel


@pytest.fixture
def cases():
    _, reference, selected = rel.load_cases()
    return reference, {case["id"]: case for case in selected}


def assess(case, reference, mapping):
    return rel.assess_response(json.dumps(mapping), case["source"], reference, case["expected_mapping"])


@pytest.mark.parametrize("case_id", ["identity", "different_names", "different_namespaces",
                                    "inverse_property", "unmapped_property", "ambiguous_mapping", "real_free_easy"])
def test_expected_fixtures_are_complete_and_valid(cases, case_id):
    reference, by_id = cases
    case = by_id[case_id]
    result = assess(case, reference, case["expected_mapping"])
    assert result["mapping_valid"] == 1
    assert result["precision"] == result["recall"] == result["f1"] == 1
    assert result["decision_accuracy"] == 1


def test_incorrect_inverse_counts_as_false_positive_and_false_negative(cases):
    reference, by_id = cases
    case = by_id["inverse_property"]
    mapping = copy.deepcopy(case["expected_mapping"])
    mapping["property_mappings"][0]["direction"] = "same"
    result = assess(case, reference, mapping)
    assert result["mapping_valid"] == 1  # Structure cannot detect wrong semantic direction.
    assert result["correct_mappings"] == 5
    assert result["generated_mappings"] == result["expected_mappings"] == 6
    assert result["precision"] == result["recall"] == pytest.approx(5/6)


def test_forced_ambiguous_match_can_pass_validator_but_fails_semantics(cases):
    reference, by_id = cases
    case = by_id["ambiguous_mapping"]
    mapping = copy.deepcopy(case["expected_mapping"])
    mapping["property_mappings"][1].update(status="mapped", target_uri="http://example.org/bookshelf#bookSize", direction="same")
    result = assess(case, reference, mapping)
    assert result["mapping_valid"] == 1
    assert result["precision"] == 3/4
    assert result["recall"] == 1
    assert result["f1"] == pytest.approx(6/7)
    assert result["expected_uncertain"] == 1
    assert result["correct_uncertain"] == 0
    assert result["decision_accuracy"] == 3/4


def test_all_abstentions_cannot_win_by_avoiding_false_positives(cases):
    reference, by_id = cases
    case = by_id["different_names"]
    mapping = copy.deepcopy(case["expected_mapping"])
    for group in rel.GROUPS:
        for entry in mapping[group]:
            entry.update(status="unmapped", target_uri=None)
            if group == "property_mappings":
                entry["direction"] = None
    result = assess(case, reference, mapping)
    assert result["mapping_valid"] == 1
    assert result["precision"] == result["recall"] == result["f1"] == 0


def test_unknown_uri_is_not_dropped_from_precision_denominator(cases):
    reference, by_id = cases
    case = by_id["identity"]
    mapping = copy.deepcopy(case["expected_mapping"])
    mapping["class_mappings"][0]["target_uri"] = "urn:invented"
    result = assess(case, reference, mapping)
    assert result["json_valid"] == 1
    assert result["uri_valid"] == result["mapping_valid"] == 0
    assert result["generated_mappings"] == 6
    assert result["precision"] == pytest.approx(5/6)


def test_uri_validity_is_independent_of_missing_direction(cases):
    reference, by_id = cases
    case = by_id["identity"]
    mapping = copy.deepcopy(case["expected_mapping"])
    del mapping["property_mappings"][0]["direction"]
    result = assess(case, reference, mapping)
    assert result["json_parse_valid"] == 1
    assert result["json_valid"] == result["mapping_valid"] == 0
    assert result["uri_valid"] == 1


@pytest.mark.parametrize("text,parse_valid,json_valid,uri_valid", [
    ("not JSON", 0, 0, 0), ("[]", 1, 0, 0),
    ('{"class_mappings": [], "property_mappings": []}', 1, 1, 1),
])
def test_invalid_outputs_remain_in_reports(cases, text, parse_valid, json_valid, uri_valid):
    reference, by_id = cases
    case = by_id["identity"]
    result = rel.assess_response(text, case["source"], reference, case["expected_mapping"])
    assert result["json_parse_valid"] == parse_valid
    assert result["json_valid"] == json_valid
    assert result["uri_valid"] == uri_valid
    assert result["mapping_valid"] == 0
    assert result["recall"] == result["f1"] == 0


def test_missing_expected_mapping_requires_manual_review(cases):
    reference, by_id = cases
    case = by_id["real_free_easy"]
    result = rel.assess_response(json.dumps(case["expected_mapping"]), case["source"], reference)
    assert result["mapping_valid"] == 1
    assert result["precision"] is result["recall"] is result["f1"] is None
    assert result["needs_manual_review"] == 1


def test_stability_ignores_reason_and_order_but_checks_decisions(cases):
    reference, by_id = cases
    case = by_id["identity"]
    first = assess(case, reference, case["expected_mapping"])
    changed = copy.deepcopy(case["expected_mapping"])
    changed["class_mappings"].reverse()
    changed["property_mappings"][0]["reason"] = "Different prose"
    second = assess(case, reference, changed)
    assert first["decision_signature"] == second["decision_signature"]
    changed["property_mappings"][0].update(status="uncertain", target_uri=None, direction=None)
    assert first["decision_signature"] != assess(case, reference, changed)["decision_signature"]


def test_offline_suite_is_explicitly_a_smoke_test(tmp_path, monkeypatch):
    from evaluation import mapping_generator as mg

    monkeypatch.delenv("MAKI_API_KEY", raising=False)
    monkeypatch.setattr(mg, "_existing_call_llm", lambda: pytest.fail("No LLM wrapper in offline mode"))
    rows = rel.run_suite(rel.DEFAULT_MANIFEST, tmp_path, repeats=2, offline_expected=True)
    assert len(rows) == 14
    assert all(row["mode"] == "offline_expected" for row in rows)
    assert (tmp_path / "reliability.csv").exists()
    assert json.loads((tmp_path / "run.json").read_text())["completion_requests_attempted"] == 0
    summary = rel.summarize_rows(rows)
    assert all(s["all_runs_identical"] == 1 for s in summary if s["case_id"] != "ALL")
    assert summary[-1]["micro_f1"] == 1
    with pytest.raises(ValueError, match="not empty"):
        rel.run_suite(rel.DEFAULT_MANIFEST, tmp_path, offline_expected=True)


def test_each_repeat_is_one_call_and_expectations_never_enter_prompt(tmp_path, cases):
    _, by_id = cases
    expected = copy.deepcopy(by_id["real_free_easy"]["expected_mapping"])
    for entry in expected["class_mappings"]:
        entry["reason"] = "PRIVATE_EXPECTED_REASON_NOT_FOR_PROMPT"
    expected_path = tmp_path / "expected.json"
    expected_path.write_text(json.dumps(expected))
    manifest = tmp_path / "cases.json"
    manifest.write_text(json.dumps({"reference_ontology": "loop_pipeline/pipeline_input/Ontology.ttl", "cases": [{
        "id": "real", "kind": "real", "ontology": by_id["real_free_easy"]["ontology"], "expected": str(expected_path)}]}))
    calls = []

    def create(**kwargs):
        calls.append(kwargs)
        assert "PRIVATE_EXPECTED_REASON_NOT_FOR_PROMPT" not in json.dumps(kwargs["messages"])
        return SimpleNamespace(usage=None, choices=[SimpleNamespace(
            message=SimpleNamespace(content=json.dumps(expected)), finish_reason="stop")])

    client = SimpleNamespace(chat=SimpleNamespace(completions=SimpleNamespace(create=create)))
    rows = rel.run_suite(manifest, tmp_path / "out", repeats=3,
                         llm={"model": "fake", "temperature": 0}, client=client)
    assert len(calls) == 3
    assert all(row["f1"] == 1 and row["mode"] == "injected_client" for row in rows)


def test_transport_failure_is_recorded_without_exception_body(tmp_path):
    def create(**kwargs):
        raise RuntimeError("Private request details must not be persisted")

    client = SimpleNamespace(chat=SimpleNamespace(completions=SimpleNamespace(create=create)))
    rows = rel.run_suite(rel.DEFAULT_MANIFEST, tmp_path, llm={"model": "fake", "temperature": 0},
                         client=client, case_ids=["identity"])
    assert rows[0]["response_received"] == 0
    assert rows[0]["f1"] == 0
    assert "Private request details" not in (tmp_path / "reliability.csv").read_text()
    summary = rel.summarize_rows(rows)[0]
    assert summary["request_success_rate"] == 0
    assert summary["json_validity_rate"] is None  # No response, not a 100% validity claim.
    assert summary["all_runs_identical"] is None  # One attempt cannot establish stability.


def test_invalid_expected_mapping_fails_before_client_call(tmp_path):
    expected = tmp_path / "expected.json"
    expected.write_text("{}")
    manifest = tmp_path / "manifest.json"
    manifest.write_text(json.dumps({"reference_ontology": "loop_pipeline/pipeline_input/Ontology.ttl", "cases": [{
        "id": "bad", "ontology": "evaluation/test_cases/identity/source.ttl", "expected": str(expected)}]}))
    with pytest.raises(ValueError):
        rel.run_suite(manifest, tmp_path / "out", llm={"model": "fake", "temperature": 0}, client=object())
    assert not (tmp_path / "out").exists()
