"""Check supplementary-review definitions without any model or Gold calls."""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from evaluation import loop2_supplementary_review as review


def gold(passed, raw=True, unsolvable=False, parse=False):
    return {"conforms": passed, "raw_report": "Validation Report" if raw else "",
            "unsolvable": unsolvable,
            "violations": [{"source": "parse", "rule": "Turtle syntax"}] if parse else []}


def generated(passed, source="shacl"):
    return {"conforms": passed, "violations": [] if passed else [{"source": source}]}


def test_shape_comparison_distinguishes_false_acceptance_and_rejection():
    assert review.shape_pair(generated(True), gold(True)) == "both_pass"
    assert review.shape_pair(generated(False), gold(True)) == "false_reject"
    assert review.shape_pair(generated(True), gold(False)) == "false_accept"
    assert review.shape_pair(generated(False), gold(False)) == "both_fail"


def test_parse_guard_and_unsolvable_are_not_shape_comparisons():
    assert review.shape_pair(generated(False), gold(False, raw=False, parse=True)) is None
    assert review.shape_pair(generated(False, source="compare"), gold(True)) is None
    assert review.shape_pair(generated(False), gold(False, raw=False, unsolvable=True)) is None


def test_false_verdict_rates_use_their_own_gold_denominators():
    summary = review.verdict_summary([{"verdict_pair": value} for value in (
        "both_pass", "false_reject", "both_fail", "both_fail", "false_accept")])
    assert summary["checked_pairs"] == 5
    assert summary["gold_valid_denominator"] == 2
    assert summary["gold_invalid_denominator"] == 3
    assert summary["false_rejection_rate"] == 1/2
    assert summary["false_acceptance_rate"] == 1/3


def test_request_types_keep_confirmation_and_stage_failures_separate():
    assert review.feedback_kind(generated(False), gold(False)) == "rdf_rule_feedback"
    assert review.feedback_kind(generated(False), gold(False, raw=False, parse=True)) == "parse_failure_feedback"
    assert review.feedback_kind(generated(False), gold(False, raw=False, unsolvable=True)) == "unsolvable_confirmation"
    assert review.feedback_kind(generated(False, source="compare"), gold(False, raw=False)) == "pre_shacl_guard_feedback"


def test_task_success_requires_correct_solvability_decision():
    assert review.task_correct(gold(True), True)
    assert not review.task_correct(gold(True), False)
    assert review.task_correct(gold(False, raw=False, unsolvable=True), False)
    assert not review.task_correct(gold(False, raw=False, unsolvable=True), True)
    assert not review.task_correct(gold(False, raw=False, parse=True), True)
