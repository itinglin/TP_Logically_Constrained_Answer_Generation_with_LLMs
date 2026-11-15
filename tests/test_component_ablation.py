"""Offline tests for the full component study. Every LLM client is a local fake."""
from collections import Counter
import copy
import json
from pathlib import Path
import shutil
import sys
from types import SimpleNamespace

import pytest

ROOT = Path(__file__).resolve().parents[1]
for path in (ROOT, ROOT / "loop_pipeline"):
    sys.path.insert(0, str(path))

from loop_pipeline import loop_checker
from loop_pipeline.answer_generation import run_loop
from loop_pipeline.experiments import component_ablation as study
from loop_pipeline.experiments import component_ablation_analysis as analysis
from loop_pipeline.experiments import component_ablation_data as data
from loop_pipeline.instances import solution_to_turtle, to_problem
from loop_pipeline.run_batch import prepare
from loop_pipeline.verbalizer import CONFIRMATION, FORMAT_HINT, SELF_REVIEW, verbalize


class FakeLLM:
    def __init__(self, answers=None):
        self.answers = iter(answers) if answers is not None else None
        self.calls = []
        self.chat = SimpleNamespace(completions=SimpleNamespace(create=self.create))

    def create(self, **kwargs):
        self.calls.append(copy.deepcopy(kwargs))
        text = next(self.answers) if self.answers is not None else "Fake reasoning, not a reason label.\nUNSOLVABLE"
        return SimpleNamespace(id="fake-response", system_fingerprint="fake-backend",
                               choices=[SimpleNamespace(message=SimpleNamespace(content=text), finish_reason="stop")],
                               usage=SimpleNamespace(prompt_tokens=10, completion_tokens=5, total_tokens=15))


def setup_loop(tmp_path, mode="self", rounds=5, seed=None):
    settings = study.load_settings()
    instance = next(i for i in settings["instances"] if i["difficulty"] == "Easy" and i["solvable"])
    instance = dict(instance, source_file="instances.csv")
    text, problem, rules = prepare(instance, {"input": settings["input"]})
    cfg = {"input": settings["input"],
           "llm": {"model": study.MODELS[0], "temperature": 0.7, "base_url": "https://invalid.example"},
           "run": {"check": True, "max_rounds": rounds, "answer_file": None},
           "feedback": {"mode": mode or "detailed"},
           "output": {"dir": tmp_path / "answers", "log_file": tmp_path / "stats.jsonl"}}
    if seed is not None:
        cfg["llm"]["seed"] = seed
    args = (text, problem, rules, settings["input"]["ontology_file"].read_text(), {"expected_solvable": True})
    return cfg, args, solution_to_turtle(problem, instance["solution"])


def rows(tmp_path):
    return [json.loads(s) for s in (tmp_path / "stats.jsonl").read_text().splitlines()]


def test_self_feedback_does_not_inspect_result():
    class ForbiddenResult:
        def __getitem__(self, key):
            raise AssertionError("self feedback read checker output")
    assert verbalize(ForbiddenResult(), "self") == SELF_REVIEW


def test_self_runs_five_rounds_before_any_check_and_scores_last(tmp_path, monkeypatch):
    cfg, args, correct = setup_loop(tmp_path)
    fake = FakeLLM([correct] * 4 + ["invalid final answer"])
    original = loop_checker.check
    checked = []

    def deferred_check(*args):
        assert len(fake.calls) == 5, "Checker ran during self-refinement"
        checked.append(args[0])
        return original(*args)

    monkeypatch.setattr(loop_checker, "check", deferred_check)
    summary = run_loop(cfg, *args, client=fake)
    assert len(checked) == 5 and summary["rounds"] == 5 and summary["outcome"] == "failed"
    assert [r["round_outcome"] for r in rows(tmp_path)] == ["solved"] * 4 + ["failed"]
    assert rows(tmp_path)[-1]["stop_reason"] == "max_rounds"
    assert [r["feedback_received"] for r in rows(tmp_path)] == [None] + [SELF_REVIEW] * 4
    for call in fake.calls[1:]:
        assert all(m["content"] == SELF_REVIEW for m in call["messages"][3::2])


@pytest.mark.parametrize("variant", study.VARIANTS)
@pytest.mark.parametrize("keyword", ["Wrong reason.\nUNSOLVABLE", "Wrong reason.\n**unsolvable**",
                                     "Wrong reason.\n```text\nUNSOLVABLE\n```"])
def test_confirmed_unsolvable_is_terminal_even_when_wrong_in_every_variant(tmp_path, variant, keyword):
    """Two consecutive UNSOLVABLE answers end the run; the one-shot variant B1 needs no confirmation."""
    mode, rounds_limit = study.VARIANTS[variant]
    cfg, args, _ = setup_loop(tmp_path, mode, rounds_limit)
    fake = FakeLLM([keyword, keyword])
    summary = run_loop(cfg, *args, client=fake)
    assert summary["outcome"] == "unsolvable_wrong"
    if rounds_limit == 1:
        assert len(fake.calls) == 1 and rows(tmp_path)[0]["stop_reason"] == "unsolvable_last_round"
    else:
        assert len(fake.calls) == 2 and rows(tmp_path)[-1]["stop_reason"] == "unsolvable_confirmed"
        assert fake.calls[1]["messages"][-1]["content"] == CONFIRMATION
        assert [r["confirmation_requested"] for r in rows(tmp_path)] == [True, False]


def test_self_stops_on_later_confirmed_unsolvable_before_checking(tmp_path, monkeypatch):
    cfg, args, correct = setup_loop(tmp_path)
    fake = FakeLLM([correct, correct, "Wrong.\nUNSOLVABLE", "Still wrong.\nUNSOLVABLE"])
    original = loop_checker.check
    def deferred_check(*args):
        assert len(fake.calls) == 4
        return original(*args)
    monkeypatch.setattr(loop_checker, "check", deferred_check)
    summary = run_loop(cfg, *args, client=fake)
    assert summary["rounds"] == 4 and summary["outcome"] == "unsolvable_wrong"
    assert fake.calls[3]["messages"][-1]["content"] == CONFIRMATION


@pytest.mark.parametrize("mode", ["minimal", "raw", "detailed"])
def test_external_feedback_uses_checker_and_stops_on_success(tmp_path, mode):
    cfg, args, correct = setup_loop(tmp_path, mode)
    fake = FakeLLM(["invalid turtle", correct])
    summary = run_loop(cfg, *args, client=fake)
    assert summary["rounds"] == 2 and summary["outcome"] == "solved"
    feedback = fake.calls[1]["messages"][-1]["content"]
    # "invalid turtle" has no fenced block and no final UNSOLVABLE line: the format hint comes first
    assert feedback.startswith(FORMAT_HINT + "\nYour solution is not valid yet.")
    assert ("not valid Turtle" in feedback) == (mode != "minimal")
    assert ("[Turtle syntax]" in feedback) == (mode == "detailed")
    assert rows(tmp_path)[-1]["stop_reason"] == "conforms"
    assert rows(tmp_path)[0]["violations"] and rows(tmp_path)[0]["total_tokens"] == 15


@pytest.mark.parametrize("seed", [None, 17, 29, 43])
def test_seed_forwarding_and_response_metadata(tmp_path, seed):
    cfg, args, _ = setup_loop(tmp_path, rounds=1, seed=seed)
    fake = FakeLLM()
    run_loop(cfg, *args, client=fake)
    assert fake.calls[0].get("seed") == seed
    assert ("seed" in fake.calls[0]) == (seed is not None)
    assert rows(tmp_path)[0]["system_fingerprint"] == "fake-backend"


def test_formal_dataset_composition_labels_and_held_out_content():
    manifest, instances = data.load_dataset(data.DATA_DIR / "manifest.json")
    assert len(instances) == 30 and sum(i["solvable"] for i in instances) == 15
    assert Counter((i["difficulty"], i["solvable"]) for i in instances) == Counter(
        {(d, s): n for d, q in data.QUOTAS.items() for s, n in q.items()})
    assert not {data.content_id(i) for i in instances} & {data.content_id(i) for i in data.existing_instances()}
    from Problem_instance_generator.solver import check_assignment, passes_precheck, solve
    for i in instances:
        problem = to_problem(i)
        assert (solve(problem) is not None) == i["solvable"]
        assert passes_precheck(problem)
        if i["solvable"]:
            assert not check_assignment(problem, i["solution"])
            settings = study.load_settings()
            text, parsed, rules = prepare(dict(i, source_file="instances.csv"), {"input": settings["input"]})
            assert loop_checker.check(solution_to_turtle(parsed, i["solution"]), parsed,
                                      settings["input"]["shacl_file"], settings["input"]["ontology_file"])["conforms"]
    assert manifest["udr_r_status"].startswith("pending")
    regenerated, _ = data.generate_dataset()
    assert [data.content_id(i) for i in regenerated] == [data.content_id(i) for i in instances]


def test_dataset_and_generation_never_overwrite(tmp_path):
    with pytest.raises(FileExistsError):
        data.write_dataset(data.DATA_DIR)
    shutil.copytree(data.DATA_DIR, tmp_path / "data")
    with (tmp_path / "data" / "instances.csv").open("a") as stream:
        stream.write("\n")
    with pytest.raises(ValueError, match="checksum"):
        data.load_dataset(tmp_path / "data" / "manifest.json")
    rebuilt = tmp_path / "rebuilt"
    data.write_dataset(rebuilt)
    assert (rebuilt / "instances.csv").read_bytes() == (data.DATA_DIR / "instances.csv").read_bytes()
    assert b"\r" not in (rebuilt / "instances.csv").read_bytes()


def test_model_selection_and_local_execution_config_do_not_change_contract(tmp_path):
    local = tmp_path / "person.local.toml"
    local.write_text('[execution]\nmodels = ["qwen3.6-36b"]\noutput_dir = "my-results"\n')
    a = study.load_settings(models=[study.MODELS[0]], output_dir=tmp_path / "a")
    b = study.load_settings(execution_config=local)
    assert b["models"] == ["qwen3.6-36b"]
    assert study.plan(a)["contract_id"] == study.plan(b)["contract_id"]
    assert study.plan(a)["trajectory_count"] == 450
    assert study.plan(a)["repetitions"] == [{"repetition": n, "seed": None, "seed_label": s}
                                            for n, s in enumerate([17, 29, 43], 1)]
    local.write_text('[execution]\nmodels = ["qwen3.6-36b"]\n[llm]\ntemperature = 1.0\n')
    with pytest.raises(ValueError, match="only"):
        study.load_settings(execution_config=local)
    with pytest.raises(ValueError, match="subset"):
        study.load_settings(models=["not-a-selected-model"])


def test_dry_run_makes_no_results_and_no_client(tmp_path, monkeypatch):
    monkeypatch.delenv("MAKI_API_KEY", raising=False)
    study.main(["--dry-run", "--models", study.MODELS[0], "--output-dir", str(tmp_path / "unused")])
    assert not (tmp_path / "unused").exists()


def test_seeded_schedule_and_self_budget_rejection(tmp_path):
    settings = study.load_settings(models=[study.MODELS[0]])
    settings["shared"]["ablation"]["sampling"] = "seeded"
    assert [r["seed"] for r in study.plan(settings)["repetitions"]] == [17, 29, 43]
    cfg, args, _ = setup_loop(tmp_path)
    cfg["run"]["time_budget_s"] = 1
    fake = FakeLLM()
    with pytest.raises(ValueError, match="no time budget"):
        run_loop(cfg, *args, client=fake)
    assert not fake.calls


def test_self_usage_survives_a_later_request_failure_without_checking(tmp_path, monkeypatch):
    cfg, args, correct = setup_loop(tmp_path)
    fake = FakeLLM([correct])
    monkeypatch.setattr(loop_checker, "check", lambda *a: pytest.fail("S1 must not check during generation"))
    with pytest.raises(StopIteration):
        run_loop(cfg, *args, client=fake)
    pending = [json.loads(s) for s in (tmp_path / "stats_generation.jsonl").read_text().splitlines()]
    assert len(pending) == 1 and pending[0]["total_tokens"] == 15
    assert pending[0]["round_outcome"] is None and pending[0]["violations"] is None
    assert not (tmp_path / "stats.jsonl").exists()


@pytest.fixture(scope="module")
def exported_runs(tmp_path_factory):
    folder = tmp_path_factory.mktemp("component-exports")
    original = study.provenance
    # Allow only local fake-client execution of the uncommitted code under test.
    with pytest.MonkeyPatch.context() as patch:
        patch.setattr(study, "provenance", lambda settings: (original(settings)[0], False))
        fake = FakeLLM()
        a = study.run(study.load_settings(models=[study.MODELS[0]], output_dir=folder / "a"), lambda: fake)
        b = study.run(study.load_settings(models=[study.MODELS[1]], output_dir=folder / "b"), lambda: fake)
    # the fake always answers UNSOLVABLE: 1 call in the one-shot variant B1, 2 (with confirmation) in the
    # four 5-round variants; 90 cases per variant and model, 2 models
    assert len(fake.calls) == 2 * 90 * (1 + 4 * 2) and all("seed" not in c for c in fake.calls)
    return a, b


def test_all_variants_repetitions_isolated_merge_and_metrics(exported_runs, tmp_path):
    a, b = exported_runs
    before = analysis.tree_digest(a)
    merged = analysis.merge([a, b], tmp_path / "merged")
    assert analysis.tree_digest(a) == before
    assert len(list(merged.rglob("result.json"))) == 900
    # Default report requires all five models, preventing accidental omission of model five.
    with pytest.raises(ValueError, match="Missing expected models"):
        analysis.report([merged], tmp_path / "absent")
    metrics = analysis.report([merged], tmp_path / "report", list(study.MODELS[:2]))
    pooled = [m for m in metrics if m["repetition"] == "all"]
    assert len(pooled) == 10
    assert all((m["planned"], m["complete"], m["solvable_n"], m["unsolvable_n"]) == (90, 90, 45, 45) for m in pooled)
    assert all((m["SSR"], m["FRR"], m["UDR"], m["UDR-R"]) == (0, 1, 1, None) for m in pooled)
    one_shot = {v for v, (_, k) in study.VARIANTS.items() if k == 1}
    for m in pooled:
        if m["variant"] in one_shot:
            assert m["total_tokens"] == 1350 and m["stop_reasons"] == {"unsolvable_last_round": 90}
        else:
            assert m["total_tokens"] == 2700 and m["stop_reasons"] == {"unsolvable_confirmed": 90}
    with pytest.raises(FileExistsError):
        analysis.merge([a, b], merged)
    with pytest.raises(FileExistsError):
        analysis.report([merged], tmp_path / "report", list(study.MODELS[:2]))
    assert len(analysis.read_sessions([a, a])) == 1


def test_merge_rejects_incompatible_and_duplicate_jobs(exported_runs, tmp_path):
    a, b = exported_runs
    changed = tmp_path / "changed"
    shutil.copytree(b, changed)
    manifest = json.loads((changed / "run.json").read_text())
    manifest["contract"]["configuration"]["llm"]["temperature"] = 1.0
    manifest["contract_id"] = study.fingerprint(manifest["contract"])
    (changed / "run.json").write_text(json.dumps(manifest))
    with pytest.raises(ValueError, match="Cannot combine"):
        analysis.merge([a, changed], tmp_path / "bad-merge")
    assert not (tmp_path / "bad-merge").exists()
    manifest = json.loads((a / "run.json").read_text())
    manifest["session_id"] = "a-separate-job"
    (changed / "run.json").write_text(json.dumps(manifest))
    with pytest.raises(ValueError, match="Duplicate logical"):
        analysis.read_sessions([a, changed])


def test_missing_or_error_runs_do_not_disappear_from_denominators(exported_runs, tmp_path):
    a, _ = exported_runs
    incomplete = tmp_path / "incomplete"
    shutil.copytree(a, incomplete)
    result_path = next(incomplete.rglob("result.json"))
    variant = json.loads(result_path.read_text())["variant"]
    result_path.unlink()
    with pytest.raises(ValueError, match="error/missing"):
        analysis.report([incomplete], tmp_path / "strict", [study.MODELS[0]])
    metrics = analysis.report([incomplete], tmp_path / "partial", [study.MODELS[0]], allow_incomplete=True)
    row = next(m for m in metrics if m["variant"] == variant and m["repetition"] == "all")
    assert row["planned"] == 90 and row["complete"] == 89 and row["missing"] == 1
    assert row["solvable_n"] == 45 and row["unsolvable_n"] == 45


def test_dirty_source_cannot_launch_execution(tmp_path, monkeypatch):
    settings = study.load_settings(models=[study.MODELS[0]], output_dir=tmp_path)
    original = study.provenance
    monkeypatch.setattr(study, "provenance", lambda settings: (original(settings)[0], True))
    with pytest.raises(ValueError, match="Commit"):
        study.run(settings, client_factory=lambda: pytest.fail("Client should not be created"))
    assert not list(tmp_path.iterdir())


def test_merge_rejects_truncated_plan(exported_runs, tmp_path):
    a, _ = exported_runs
    changed = tmp_path / "truncated"
    shutil.copytree(a, changed)
    manifest = json.loads((changed / "run.json").read_text())
    manifest["repetitions"] = manifest["repetitions"][:1]
    (changed / "run.json").write_text(json.dumps(manifest))
    with pytest.raises(ValueError, match="Run plan"):
        analysis.read_sessions([changed])
