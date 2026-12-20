"""Exercise the V2 comparison offline with the independent case labels."""

import json

import pytest

from evaluation import compare_call_c_v2 as exp


@pytest.fixture(scope="module")
def inputs():
    ref, _, cases = exp.rel.load_cases()
    return {c["id"]: (exp.cc.inventory(c["source_path"]), exp.cc.inventory(ref),
                      c["expected_mapping"]) for c in cases}


def run_case(inputs, name, edit=None, finished=True):
    source, ref, expected = inputs[name]
    pred = json.loads(json.dumps(dict(expected, individual_mappings=[])))
    if edit:
        edit(pred)
    return exp.assess(json.dumps(pred), source, ref, expected, finished)


def test_all_expected_mappings_pass(inputs):
    for name in inputs:
        row = run_case(inputs, name)
        assert row["mapping_valid"] == row["placement_correct"] == row["exact"] == 1
        assert row["correct_inverse"] == (2 if name == "inverse_property" else 0)


def test_missing_direction_on_abstention_does_not_block_placement(inputs):
    def edit(mapping):
        next(e for e in mapping["property_mappings"] if e["status"] == "unmapped").pop("direction")
    row = run_case(inputs, "unmapped_property", edit)
    assert row["json_valid"] == row["mapping_valid"] == row["f1"] == 0
    assert row["uri_valid"] == row["placement_correct"] == 1


def test_wrong_direction_passes_structure_but_fails_conversion(inputs):
    def edit(mapping):
        next(e for e in mapping["property_mappings"]
             if e["target_uri"] == str(exp.STORED_ON))["direction"] = "same"
    row = run_case(inputs, "inverse_property", edit)
    assert row["mapping_valid"] == row["placement_usable"] == 1
    assert row["exact"] == row["placement_correct"] == 0
    assert row["correct_inverse"] == 1


def test_bad_uri_and_incomplete_completion(inputs):
    def edit(mapping):
        next(e for e in mapping["property_mappings"]
             if e["target_uri"] == str(exp.STORED_ON))["source_uri"] = "urn:unknown"
    row = run_case(inputs, "identity", edit)
    assert row["json_valid"] == 1
    assert row["uri_valid"] == row["mapping_valid"] == row["placement_correct"] == 0
    row = run_case(inputs, "identity", finished=False)
    assert row["mapping_valid"] == row["placement_correct"] == 0


def test_duplicate_key_cannot_receive_placement_credit(inputs):
    row = exp.assess('{"k":1,"k":2}', *inputs["identity"], finished=True)
    assert row["json_parse_valid"] == row["placement_usable"] == row["f1"] == 0
    assert "Duplicate" in row["placement_error"]


def test_summary_keeps_failed_trials_in_denominator(inputs):
    rows = []
    for completed in (True, True, False):
        trial = run_case(inputs, "identity", finished=completed)
        trial.update(case_id="identity", mode="fixture", response_received=1, total_tokens=12,
                     prompt_tokens=10, completion_tokens=2, seconds=0.5)
        rows.append(trial)
    case, total = exp.summarize("fixture", rows)
    assert case["all_runs_identical"] == total["stable_cases"] == 0
    assert total["placement_accuracy"] == total["macro_f1"] == 2 / 3
    assert total["micro_f1"] == pytest.approx(0.8)
    assert total["exact"] == 2 and total["total_tokens"] == 36


def test_efficiency_charges_failures_and_excludes_all_repeats_together():
    a = dict(model="fixture", case_id="A", total_tokens=8, exact=1, placement_correct=1)
    b = dict(model="fixture", case_id="B", total_tokens=4, exact=0, placement_correct=1)
    full, omit_a, omit_b = exp.token_efficiency([a, a, b, b])
    assert full["tokens_per_exact"] == 12 and full["tokens_per_placement"] == 6
    assert omit_a["omitted_case"] == "A" and omit_a["tokens_per_exact"] is None
    assert omit_b["attempts"] == 2 and omit_b["tokens_per_exact"] == 8
    missing = exp.token_efficiency([a, dict(b, total_tokens=None)])[0]
    assert missing["tokens_per_exact"] is None and missing["tokens_per_placement"] is None
