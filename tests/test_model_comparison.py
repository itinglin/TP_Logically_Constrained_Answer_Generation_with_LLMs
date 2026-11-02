import importlib.util
from pathlib import Path

import pytest


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "loop_pipeline" / "analysis" / "2026-10-25_0118_baseline_model_comparison" / "analyze_baseline.py"
SPEC = importlib.util.spec_from_file_location("analyze_baseline", SCRIPT)
analysis = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(analysis)


def metrics_by_model():
    _experiment, metrics, _runs = analysis.build_analysis(analysis.DEFAULT_EXPERIMENT)
    return {metric["model"]: metric for metric in metrics}


def test_baseline_key_aggregates():
    metrics = metrics_by_model()
    assert len(metrics) == 14
    assert metrics["qwen3.8-27b-thinking"]["pass1_count"] == 8
    assert metrics["qwen3.8-27b-thinking"]["passk_count"] == 10
    assert metrics["gemma4-12b"]["false_unsolvable"] == 6
    assert metrics["llama-3.3-70b"]["syntax_valid_pct"] == 100.0
    assert metrics["gemma4-12b"]["btsr1"] == 1 / 6
    assert metrics["gemma4-12b"]["btsrk"] == 0.5
    assert metrics["qwen3.8-27b-thinking"]["btsrk"] == 1.0


def test_success_decomposes_into_two_ground_truth_outcomes():
    metrics = metrics_by_model()
    for metric in metrics.values():
        assert metric["passk_count"] == metric["solvable_solved"] + metric["unsolvable_identified"]
        assert metric["unsolved"] == 7 - metric["solvable_solved"]


def test_pareto_frontier_is_reproducible():
    _experiment, metrics, _runs = analysis.build_analysis(analysis.DEFAULT_EXPERIMENT)
    assert analysis.pareto_frontier(metrics) == {
        "ministral-3-14b",
        "qwen3.8-27b-short",
        "qwen3.8-27b",
        "qwen3.8-27b-thinking",
    }


def test_primary_categories_are_exclusive_and_match_rules():
    metrics = metrics_by_model()
    expected = {
        "A": {"qwen3.8-27b", "qwen3.8-27b-thinking"},
        "B": {"gemma4-26b-thinking", "qwen3.5-122b-thinking", "qwen3.6-36b-thinking"},
        "C": {"gemma4-12b", "maki-chat", "minicpm5-2b", "qwen3.5-122b", "qwen3.8-27b-short", "qwen3.8-flash-next"},
        "D": {"llama-3.3-70b", "ministral-3-14b", "qwen3.6-36b"},
    }
    for category, models in expected.items():
        assert {model for model, metric in metrics.items() if metric["category"] == category} == models


def test_pareto_tie_handling_and_category_boundary():
    tied = [
        {"model": "x", "btsrk": 0.75, "response_seconds_problem": 10.0},
        {"model": "y", "btsrk": 0.75, "response_seconds_problem": 10.0},
        {"model": "z", "btsrk": 0.70, "response_seconds_problem": 11.0},
    ]
    assert analysis.pareto_frontier(tied) == {"x", "y"}
    assert analysis.category_for(0.75, True) == "A"
    assert analysis.category_for(0.75, False) == "B"
    assert analysis.category_for(0.50, False) == "C"
    assert analysis.category_for(0.499999, True) == "D"


def test_threshold_and_leave_one_case_out_sensitivity():
    experiment, metrics, runs = analysis.build_analysis(analysis.DEFAULT_EXPERIMENT)
    sensitivity = {row["threshold"]: row for row in analysis.threshold_sensitivity(metrics)}
    assert sensitivity[0.70]["movers"] == []
    assert sensitivity[0.80]["movers"] == ["qwen3.8-27b"]
    loco = analysis.leave_one_case_out(experiment, metrics, runs)
    assert loco["qwen3.8-flash-next"]["changes"] == 3
    assert loco["qwen3.8-27b-thinking"]["changes"] == 0


def test_behavior_rates_use_opportunity_denominators_and_na():
    metrics = metrics_by_model()
    flash = metrics["qwen3.8-flash-next"]
    assert flash["feedback_recovery_rate"] == 4 / 7
    assert flash["logical_correction_rate"] == 2 / 4
    assert flash["successful_syntax_recovery_rate"] == 2 / 2
    assert flash["new_violation_round_rate"] == 3 / 20
    assert metrics["gemma4-12b"]["successful_syntax_recovery_rate"] is None
    assert metrics["minicpm5-2b"]["new_violation_round_rate"] is None


def test_within_class_selection_uses_maximum_behavior_distance():
    _experiment, metrics, _runs = analysis.build_analysis(analysis.DEFAULT_EXPERIMENT)
    assert {metric["model"] for metric in metrics if metric["selected"]} == {
        "qwen3.8-27b", "qwen3.8-27b-thinking",
        "gemma4-26b-thinking", "qwen3.5-122b-thinking",
        "minicpm5-2b", "qwen3.8-flash-next",
        "ministral-3-14b", "qwen3.6-36b",
    }
    distances = analysis.within_class_distances(metrics)
    assert distances["C"][0]["models"] == ("minicpm5-2b", "qwen3.8-flash-next")
    assert distances["C"][0]["distance"] == pytest.approx(0.3424242424)
    assert distances["C"][0]["coverage"] == pytest.approx(0.6875)


def test_shortlist_contains_comparable_qwen_size_pairs():
    _experiment, metrics, _runs = analysis.build_analysis(analysis.DEFAULT_EXPERIMENT)
    pairs = {frozenset((left["model"], right["model"])) for left, right in analysis.comparable_size_pairs(metrics)}
    assert pairs == {
        frozenset(("qwen3.8-27b", "qwen3.6-36b")),
        frozenset(("qwen3.8-27b-thinking", "qwen3.5-122b-thinking")),
    }
