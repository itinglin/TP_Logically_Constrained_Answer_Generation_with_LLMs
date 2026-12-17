"""Regression checks for saved-answer counts, eligibility and experiment boundaries."""

from evaluation.audit_heldout import condition, rule_metrics


def test_switched_to_unsolvable_is_not_a_rule_repair():
    first = {"checked": {3, 4}, "bad": {3, 4}}
    fixed = {"checked": {3, 4}, "bad": {4}}
    finals = [
        {**fixed, "generated": [first, fixed], "feedback": True, "expected_solvable": True},
        {**first, "generated": [first], "feedback": False, "expected_solvable": True},
        {"checked": set(), "bad": set(), "generated": [first], "feedback": True, "expected_solvable": False},
    ]
    topic = rule_metrics(finals, 3)
    assert (topic["round_checked"], topic["round_violations"]) == (4, 3)
    assert (topic["final_checked"], topic["final_violations"]) == (2, 1)
    assert topic["initially_violated"] == 3 and topic["final_not_checked"] == 1
    assert topic["correction_rate"] == 0.5 and topic["feedback_correction_rate"] == 1
    assert rule_metrics(finals, 4)["corrected"] == 0
    assert rule_metrics(finals, 7)["final_rate"] is None


def test_heldout_arms_do_not_collapse_on_variant_or_gate():
    base = dict(model="qwen3.8-27b", shape_model="qwen3.8-27b", shape_run="run1", shape_gate="gold")
    verbalized = dict(base, verbalizer_model="qwen3.8-27b-thinking")
    assert condition(base) == "own_J"
    assert condition(verbalized) == "own_J_verbalizer"
    assert condition(dict(verbalized, shape_model="qwen3.8-27b-thinking")) == "thinking_J_verbalizer"
    assert condition(dict(base, shape_run="run3")) == "exploratory_own_J_run3"
    assert condition(dict(base, shape_model="gold", answer_content="full_graph")) == "gold_full_graph"
    assert condition(dict(base, shape_model="gold", answer_content="placements_only")) == "gold_placements_only"
