"""Check condition separation, partial runs and incomplete paired scores offline."""

import sys
import json
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from evaluation.integrate_experiments import cohort, matched_pairs, integrate, write_rows
from evaluation.analyze_saved_evaluation import read_csv


def row(problem, variant="C", **updates):
    value = {"run_panel_complete": True, "cohort": "results_owl_int_free", "variant": variant,
             "model": "model", "problem_id": problem, "wording": "pv1", "difficulty": "Hard",
             "temperature": .7, "max_rounds": 5, "feedback_mode": "detailed", "shape_model": "model",
             "naming": "free", "verified": True, "check": "loop1", "prompt_ontology": "loop1", "shape_run": "run",
             "expected_solvable": problem == "solvable", "task_correct": True, "strict_task_correct": True,
             "B_total_tokens": 10}
    return {**value, **updates}


def test_partial_repeated_runs_are_retained_outside_pair_selection():
    rows = [row(p, v) for p in ("solvable", "unsolvable") for v in ("C", "C+R")]
    rows.append(row("solvable", "C+R", run_panel_complete=False, task_correct=False))
    pair = next(r for r in matched_pairs(rows) if r["wording"] == "all_available_descriptive" and r["score"] == "task_correct")
    assert pair["matched_pairs"] == pair["both_checked"] == 2
    assert pair["left_H_complete"] == pair["right_H_complete"] == 1
    assert len(rows) == 5


def test_unknown_strict_outcomes_do_not_create_complete_paired_scores():
    rows = [row(p, v, strict_task_correct=None if (p, v) == ("solvable", "C+R") else True)
            for p in ("solvable", "unsolvable") for v in ("C", "C+R")]
    pair = next(r for r in matched_pairs(rows) if r["wording"] == "all_available_descriptive" and r["score"] == "strict_task_correct")
    assert pair["both_checked"] == 1 and pair["matched_pairs"] == 2
    assert pair["right_H_complete"] is pair["delta_H_complete"] is None


def test_cross_validator_arms_are_explicit_and_duplicate_complete_runs_fail():
    rows = [row(p, cohort=c, shape_run=c) for p in ("solvable", "unsolvable") for c in ("llm_shacl", "owl_int")]
    pairs = matched_pairs(rows)
    assert {p["comparison"] for p in pairs} == {"cross_validator"}
    assert cohort({"dataset": "results_cross_validator", "episode_id": "loop_pipeline/results_cross_validator/owl_int/run/case"}) == "owl_int"
    rows.append(rows[0].copy())
    with pytest.raises(ValueError, match="Ambiguous pairing"):
        matched_pairs(rows)


def test_integration_keeps_physical_runs_and_does_not_overwrite_new_pairs(tmp_path):
    source, previous, connected, tables, output = [tmp_path / n for n in ("source", "old", "new", "tables", "out")]
    for p in (source, previous, connected, tables, output):
        p.mkdir()
    old = {**row("solvable"), "dataset": "old", "episode_id": "loop_pipeline/old/model/run/case",
           "condition": "old", "gold_conforms": True, "validation_status": "gold_pass"}
    write_rows(previous / "per_final_results.csv", [old])
    (previous / "run.json").write_text(json.dumps({"source_commit": "old"}))
    finals = []
    for variant in ("C", "C+R"):
        for problem in ("solvable", "unsolvable"):
            value = {**row(problem, variant), "dataset": "results_owl_int_free", "condition": variant,
                     "episode_id": f"loop_pipeline/results_owl_int_free/model/{variant}/{problem}",
                     "gold_conforms": True, "validation_status": "gold_pass", "fact_consistency_status": "pass"}
            folder = source / value["episode_id"]
            folder.mkdir(parents=True)
            (folder / "result.json").write_text(json.dumps({**value, "shape_verified": True}))
            (folder / "stats.jsonl").write_text(json.dumps({"total_tokens": 10}))
            finals.append(value)
    write_rows(connected / "per_final_results.csv", finals)
    write_rows(connected / "revision_results.csv", [])
    (connected / "run.json").write_text(json.dumps({"source_commit": "new", "new_mapping_calls": 0, "original_results_unchanged": True}))
    for name in ("paired_comparisons.csv", "rule_ranking.csv", "operational_agreement.csv"):
        write_rows(tables / name, [])
    manifest = integrate(source, previous, connected, tables, output)
    assert manifest["run_folders"] == 3
    assert manifest["total_problem_runs"] == 5
    assert len(read_csv(output / "new_paired_comparisons.csv")) == 4
    assert len(read_csv(output / "per_final_results.csv")) == 5
