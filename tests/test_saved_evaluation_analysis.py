"""Check score denominators, verdict directions and held-out repair comparisons."""

import sys
from pathlib import Path
from types import SimpleNamespace

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from evaluation.analyze_saved_evaluation import agreement, answer_metrics, compare_tests, harmonic
from evaluation import analyze_saved_evaluation as analysis


def test_pending_is_not_a_complete_harmonic_score():
    rows = [{"expected_solvable": True, "task_correct": True},
            {"expected_solvable": True, "task_correct": None},
            {"expected_solvable": False, "task_correct": True},
            {"expected_solvable": False, "task_correct": False}]
    score = answer_metrics(rows)
    assert score["coverage"] == .75
    assert score["As_checked"] == 1
    assert score["Au_checked"] == .5
    assert score["H_checked"] == pytest.approx(2 / 3)
    assert score["H_complete"] is None
    assert harmonic(0, 0) == 0
    assert harmonic(1, None) is None


def test_strict_metrics_preserve_assignment_scores_and_use_their_own_denominator():
    rows = [{"model": "m", "expected_solvable": True, "task_correct": True, "strict_task_correct": False,
             "fact_consistency_status": "fail", "fact_error_types": "changed_fact;multiple_values"},
            {"model": "m", "expected_solvable": True, "task_correct": True, "strict_task_correct": None,
             "fact_consistency_status": "uncheckable"},
            {"model": "m", "expected_solvable": False, "task_correct": True, "strict_task_correct": True,
             "fact_consistency_status": "not_applicable"}]
    result, = analysis.strict_fact_table(rows, ("model",))
    assert result["assignment_correct"] == 3
    assert result["assignment_successes_strict_failed"] == 1
    assert result["checked"] == 2 and result["pending"] == 1
    assert result["As_checked"] == 0 and result["Au_checked"] == 1
    assert result["H_checked"] == 0 and result["H_complete"] is None
    assert result["answers_multiple_values"] == result["answers_changed_fact"] == 1
    assert rows[0]["task_correct"] is True


def test_agreement_uses_separate_valid_and_invalid_denominators():
    rows = [{"gold_conforms": True, "loop_conforms": True},
            {"gold_conforms": True, "loop_conforms": False},
            {"gold_conforms": False, "loop_conforms": True},
            {"gold_conforms": None, "loop_conforms": False}]
    score = agreement(rows)
    assert score["false_alarm_rate"] == .5
    assert score["false_accept_rate"] == 1
    assert score["uncheckable"] == 1


def test_improvement_does_not_hide_regression():
    a = [{"seed": 1, "name": "valid", "expected": [], "shacl_conforms": True},
         {"seed": 1, "name": "invalid", "expected": ["R4"], "shacl_conforms": True}]
    b = [{**a[0], "shacl_conforms": False}, {**a[1], "shacl_conforms": False}]
    score = compare_tests(a, b)
    assert score["improved_tests"] == score["regressed_tests"] == 1
    assert score["net_correct_change"] == 0
    with pytest.raises(ValueError, match="labels differ"):
        compare_tests(a, [{**b[0], "expected": ["R3"]}, b[1]])


def test_requests_without_candidate_judgement_remain_in_the_ledger():
    choice = {"episode_id": "case", "reply": "1", "choice": "request", "judgement": "right_request"}
    revisions = [{"episode_id": "case", "reply": "1"}, {"episode_id": "case", "reply": "2"}]
    ledger = analysis.complete_request_ledger([choice], revisions)
    assert len(ledger) == 2
    assert sum(r["choice"] == "request" for r in ledger) == 2
    assert ledger[1]["judgement"] == "uncheckable"
    assert ledger[1]["gold_conforms"] is None


def test_controlled_request_uses_pre_revision_shapes_and_final_uses_current_shapes(tmp_path, monkeypatch):
    before, after = tmp_path / "before", tmp_path / "after"
    for folder in (before, after):
        folder.mkdir()
        (folder / "SHACL.ttl").write_text(folder.name)
        (folder / "Ontology.ttl").write_text("ontology")
    connected = tmp_path / "connected"
    connected.mkdir()
    (connected / "gold_data.ttl").write_text("<urn:b> <urn:on> <urn:s> .")
    def check(graph, shape, ontology, **kwargs):
        return ([{"rule": "test"}] if shape.parent == before else [], "report")
    monkeypatch.setattr(analysis, "GoldAdapter", lambda source: SimpleNamespace(
        lc=SimpleNamespace(shacl_check=check, claims_unsolvable=lambda answer: False)))
    monkeypatch.setattr(analysis, "answer_timeline", lambda *args: ({1: {"before_bundle": before}}, None))
    fields = {k: "test" for k in ("dataset", "model", "variant", "wording", "shape_run")}
    final = {**fields, "episode_id": "episode", "naming": "fixed"}
    event = {"episode_id": "episode", "round_id": 1, "gold_conforms": True,
             "validation_bundle": "after", "artifact_path": "."}
    rows = analysis.controlled_fixed_checks(tmp_path, connected, [final],
        [{**event, "event": "reply"}, {**event, "event": "final"}],
        [{"episode_id": "episode", "reply": 1}], {"episode": ({"naming": "fixed"}, [])})
    assert rows[0]["loop_conforms"] is False
    assert rows[1]["loop_conforms"] is True
