"""Offline tests for run_test_plan.py: case assignment, repeats after technical failures, and the commands."""

import json
from collections import Counter

import pytest

import run_test_plan as tp
from loop_pipeline.answer_loop.runner import build_parser


@pytest.fixture
def runs(tmp_path, monkeypatch):
    """Five test 1 runs of one model; run 2 did not pass the self gate, run 1 did but fails the gold check."""
    monkeypatch.setattr(tp, "SHAPES", tmp_path / "shapes")
    monkeypatch.setattr(tp, "RESULTS", tmp_path / "results")
    folders = []
    for n in range(1, 6):
        folder = tmp_path / f"shapes/results/2026-12-27_0900_tp1_JS_maki-chat/maki-chat/Hard/run{n}/final"
        (folder / "evaluation").mkdir(parents=True)
        (folder / "status.json").write_text(json.dumps({"verified": n != 2}))
        (folder / "evaluation/evaluation.json").write_text(json.dumps({"gold_gate_passed": n != 1}))
        folders.append(folder)
    return folders


def test_test8_spreads_the_cases_evenly_over_the_five_runs(runs):
    parts = tp.assignment("8", "maki-chat", tp.final_cases())
    assert [folder for _, folder, _ in parts] == runs
    assert sorted(len(cases) for *_, cases in parts) == [16, 17, 17, 17, 17]
    assert Counter(c for *_, cases in parts for c in cases) == Counter(tp.final_cases())
    for *_, cases in parts:   # both wordings, and no problem twice with the same run
        assert {w for _, w in cases} == {"pv1", "pv3b"}
        assert len({c for c, _ in cases}) == len(cases)


def test_pick_takes_the_first_run_that_both_checks_accept(runs):
    assert tp.pick() == runs[2]


def test_cases_of_a_rejected_run_use_the_first_reply(runs, monkeypatch):
    answered = []
    monkeypatch.setattr(tp, "answer", lambda module, extra, model, folder, case, wording, out:
                        answered.append((folder, f"{case}_{wording}")) or True)
    assert tp.run_loop2("8", ["maki-chat"], 1, False)
    first_reply = json.loads((tp.RESULTS / "t8_own_shapes/maki-chat/first_reply.json").read_text())
    assert len(first_reply) + len(answered) == 84 and runs[1] not in {folder for folder, _ in answered}
    assert not set(first_reply) & {label for _, label in answered}


@pytest.mark.parametrize("results, expected_calls, finished", [([True], 1, True), ([False, True], 2, True),
                                                               ([False, False, True], 2, False)])
def test_a_technical_failure_is_repeated_once(tmp_path, monkeypatch, results, expected_calls, finished):
    calls = []

    def fake_run(*args, **kwargs):
        folder = tmp_path / f"attempt{len(calls)}" / "fi_001_pv1"
        folder.mkdir(parents=True)
        if results[len(calls)]:
            (folder / "result.json").write_text("{}")
        calls.append(args)
    monkeypatch.setattr(tp.subprocess, "run", fake_run)
    run = lambda: tp.answer("generated_shacl_loop", [], "m", tmp_path, "fi_001", "pv1", tmp_path)
    assert run() is finished and len(calls) == expected_calls
    assert run() is finished and len(calls) == expected_calls   # starting again repeats nothing


def test_every_loop2_command_is_accepted_by_the_runner(tmp_path):
    for setups in tp.LOOP2_TESTS.values():
        for module, extra in setups.values():
            argv = tp.command(module, extra, "m", tmp_path, "fi_001", "pv1", tmp_path)[3:]
            args = build_parser("loop1", module == "revision_loop").parse_args(argv)
            assert args.max_tokens == 32768 and args.max_rounds == 5 and args.temperature == 0.7 and args.defer_gold and args.naming == "free"
            assert args.loop_mapping == ("call_b" if "call_b" in extra else "none")


def test_loop1_conditions_have_one_config_each():
    for jobs in tp.LOOP1_TESTS.values():
        for _, conditions, *_ in jobs:
            for condition in conditions.split():
                assert len(list(tp.SHAPES.glob(f"configs/plan_{condition}_*.toml"))) == 1, condition


def test_a_lost_loop1_run_is_repeated_once(tmp_path, monkeypatch):
    monkeypatch.setattr(tp, "SHAPES", tmp_path / "shapes")
    monkeypatch.setattr(tp, "RESULTS", tmp_path / "results")
    monkeypatch.setattr(tp.time, "sleep", lambda seconds: None)
    calls = []

    def fake_run(command, cwd, env):   # the first call loses one run, the second one finishes it
        assert env["SCORE_ARGS"] == "--behaviour-only" and env["MAX_TOKENS"] == "32768"
        calls.append((env["MODELS"], env["REPEATS"]))
        done = int(env["REPEATS"]) - (len(calls) == 1)
        base = tmp_path / f"shapes/results/2026-12-27_090{len(calls)}_tp1_JS_maki-chat/maki-chat/Hard"
        for n in range(1, done + 1):
            (base / ("final" if env["REPEATS"] == "1" else f"run{n}/final")).mkdir(parents=True)
    monkeypatch.setattr(tp.subprocess, "run", fake_run)
    assert tp.run_loop1("1", ["maki-chat"], 6, False)
    assert calls == [("maki-chat", "5"), ("maki-chat", "1")]
    assert len(tp.test1_runs("maki-chat")) == 5 and None not in tp.test1_runs("maki-chat")
    assert tp.run_loop1("1", ["maki-chat"], 6, False) and len(calls) == 2


def test_attempts_option_allows_another_start(monkeypatch):
    monkeypatch.setattr(tp, "ATTEMPTS", tp.ATTEMPTS)   # restored after the test
    monkeypatch.setattr(tp, "run_loop1", lambda *a: seen.append(tp.ATTEMPTS) or True)
    seen = []
    assert tp.main(["1", "--dry-run"]) == 0 and tp.main(["1", "--dry-run", "--attempts", "3"]) == 0
    assert seen == [2, 3]


def test_pick_with_only_some_models_ignores_the_others(runs, monkeypatch):
    monkeypatch.setattr(tp, "MAIN", ("qwen3.8-27b", "maki-chat"))   # the first one has no test 1 runs
    with pytest.raises(SystemExit):
        tp.pick()
    assert tp.pick(["maki-chat"]) == runs[2]
