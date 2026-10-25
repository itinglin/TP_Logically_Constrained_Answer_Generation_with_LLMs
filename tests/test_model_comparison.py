import importlib.util
from pathlib import Path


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
