"""Offline checks for JS summary tables and the Test 8 first-reply fallback."""

import csv
import json

import pytest

from sprint2.gemma import plan_tables as tables


def test_harmonic_score():
    rows = [dict(solvable=s, correct=c, status=status, rounds=1, source="own", tokens=3,
                 seconds=2) for s, c, status in (
        (True, True, "gold_pass"), (True, False, "unsolvable_incorrect"),
        (False, True, "unsolvable_correct"), (False, True, "unsolvable_correct"))]
    metrics = tables.metrics(rows)
    assert metrics["H"] == pytest.approx(2/3)
    assert metrics["false_unsolvable"] == 1
    assert metrics["tokens"] == 12


def test_mixed_fallback(tmp_path, monkeypatch):
    tp = tables.tp
    monkeypatch.setattr(tables, "OUT", tmp_path)
    for name in ("SHAPES", "RESULTS", "PICKED", "ROOT"):
        monkeypatch.setattr(tp, name, tmp_path / getattr(tp, name).relative_to(tp.ROOT))
    rules = tp.ROOT / "loop_pipeline/pipeline_input/rules_hard.txt"
    rules.parent.mkdir(parents=True)
    rules.write_text("Test")
    monkeypatch.setattr(tables, "MappingRegistry", lambda *args, **kwargs: None)
    exp = tp.SHAPES / f"results/2026-12-26_1234_tp1_JS_{tables.MODEL}"
    exp.mkdir(parents=True)
    (exp / "stats.jsonl").write_text("".join(json.dumps(dict(
        repeat=i, round=1, total_tokens=5, seconds=1))+"\n" for i in range(1, 6)))
    for i in range(1, 6):
        final = exp / tables.MODEL / "Hard" / f"run{i}/final"
        tp.write(final / "status.json", dict(verified=i <= 2, rounds=1, naming="free", model=tables.MODEL,
                                             gate="self", generation="owl2shacl", rule9_shape=False))
        tp.write(final / "evaluation/evaluation.json", dict(ontology_checked=False, gold_gate_passed=i == 1))
    tp.write(tp.PICKED, {"shapes": str((exp / tables.MODEL / "Hard/run1/final").relative_to(tp.ROOT))})
    from types import SimpleNamespace
    monkeypatch.setattr(tables, "ProblemCase", SimpleNamespace(load=lambda *args: [
        SimpleNamespace(label=f"{p}_{w}", expected_solvable=tables.INDEX[p]["solvable"], text="test")
        for p, w in tables.CASES]))
    monkeypatch.setattr(tables, "Evaluator", lambda *args: SimpleNamespace(score=lambda *args:
                        dict(task_correct=args[-1].endswith("/2"), validation_status="parse_failure")))
    for test in ("5", "8"):
        base = tp.RESULTS / next(iter(tp.LOOP2_TESTS[test])) / tables.MODEL
        tp.write(base / "failed.json", [])
        fallback = []
        for label, bundle, cases in tp.assignment(test, tables.MODEL, tables.CASES):
            for case, wording in cases:
                name = f"{case}_{wording}"
                if not tp.accepted(bundle):
                    fallback.append(name)
                    continue
                path = base / label / "time" / name
                tp.write(path / "result.json", dict(model=tables.MODEL, mapping_source="own", case_id=case,
                         variant=wording, rounds=2, problem_seconds=3, temperature=0.7, max_rounds=5,
                         shacl_in_prompt=True, outcome="solved" if tables.INDEX[case]["solvable"] else "unsolvable_correct",
                         gold_pending=False, gold_result={"evaluation_status":"gold_pass"}, shape_dir=str(bundle)))
                (path / "stats.jsonl").write_text('{"total_tokens":5,"elapsed_seconds":2,"finish_reason":"stop","answer_file":"test.txt"}\n' * 2)
                (path / "problem.txt").write_text("test")
                (path / "test.txt").write_text("broken")
        tp.write(base / "first_reply.json", fallback)
    tables.loop1()
    tables.loop2()
    with (tmp_path / "test5_8_cases.csv").open() as f:
        rows = list(csv.DictReader(f))
    own = [r for r in rows if r["test"] == "8" and r["stage"] == "final"]
    assert len(own) == 84
    assert 0 < len(fallback) < 84
    for r in own:
        reused = f"{r['case']}_{r['wording']}" in fallback
        assert r["tokens"] == ("5" if reused else "10")
        assert r["correct"] == ("False" if reused else "True")
