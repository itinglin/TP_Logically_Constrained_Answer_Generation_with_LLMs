"""Offline tests: Loop 2 on a Loop 1 bundle folder given directly, e.g. a gold-gate run at verifier level 2
(results/<experiment>/<model>/<level>/run<n>/final), with the decision, SHACL_trusted.ttl and C+R."""

import json
import os
import stat
import subprocess
import sys

import pytest

import loop1_decision
import run_pipeline
from loop_pipeline.answer_loop import runner, vocabulary
from loop_pipeline.answer_loop.revision import RevisionChecker
from loop_pipeline.answer_loop.runner import run_case
from loop_pipeline.answer_loop.vocabulary import ShapeBundle, loop1_source_dir
from test_answer_loops import answer_for, case_for, config
from test_component_ablation import FakeLLM
from test_revision_loop import ONTOLOGY, SHACL, TOO_STRICT, loop1_reply, request
from test_revision_loop import tests_md as examples_md

ROOT = run_pipeline.ROOT


def level2_bundle(tmp_path, *, verified=True, failed_stage=None, verdicts=None, difficulty="Easy", shacl=SHACL,
                  experiment="2026-12-10_1200_plan_D_maki-chat", run="run1", level3_ok=True):
    """A level-2 gold-gate run as shape_loop.py writes it: final/ (no Tests.md), round2 examples, gate report."""
    source = tmp_path / "results" / experiment / "maki-chat" / difficulty / run
    final = source / "final"
    final.mkdir(parents=True)
    (final / "Ontology.ttl").write_text(ONTOLOGY, encoding="utf-8")
    (final / "SHACL.ttl").write_text(shacl, encoding="utf-8")
    (final / "mapping.json").write_text(json.dumps({"namespace": "http://example.org/bookshelf#", "terms": {}}),
                                        encoding="utf-8")
    status = {"model": "maki-chat", "difficulty": difficulty, "verified": verified,
              "outcome": "verified" if verified else "max_rounds", "rounds": 2, "naming": "fixed",
              "fact_rules": False, "gate": "gold", "prompt_version": "v2", "from_round": 2, "verifier_level": 2,
              # the gold battery's score: it must never change the decision
              "level3_score": {"audit_passed": level3_ok, "audit_failed_stage": None if level3_ok else "behaviour"}}
    (final / "status.json").write_text(json.dumps(status), encoding="utf-8")
    (source / "round2_examples.md").write_text("### EXAMPLES\n" + examples_md(), encoding="utf-8")
    (source / "gate_round2").mkdir()
    verdicts = verdicts or {f"R{n}": {"verdict": "OK"} for n in (1, 2, 3, 4)}
    (source / "gate_round2" / "report.json").write_text(
        json.dumps({"passed": verified, "failed_stage": failed_stage, "verifier_level": 2, "verdicts": verdicts}),
        encoding="utf-8")
    return final


PARTIAL = {"R1": {"verdict": "OK"}, "R2": {"verdict": "OK"}, "R3": {"verdict": "OK"},
           "R4": {"verdict": "TOO STRICT"}}


# ---------------------------------------------------------------- decision (loop1_decision.py)

def test_verified_level2_bundle_goes_to_loop2_whatever_its_level3_score(tmp_path):
    final = level2_bundle(tmp_path, verified=True, level3_ok=False)
    result = loop1_decision.decide(final, 8)
    assert result["decision"] == "verified" and result["failed_stage"] is None
    assert result["trusted_rules"] == ["R1", "R2", "R3", "R4"] and not (final / "SHACL_trusted.ttl").exists()
    assert json.loads((final / "decision.json").read_text(encoding="utf-8"))["decision"] == "verified"


def test_unverified_level2_bundle_is_blocked_even_with_a_good_level3_score(tmp_path):
    final = level2_bundle(tmp_path, verified=False, failed_stage="examples_syntax", verdicts={}, level3_ok=True)
    result = loop1_decision.decide(final, 1)
    assert result["decision"] == "blocked" and result["failed_stage"] == "examples_syntax"


def test_partial_level2_bundle_gets_a_trusted_shacl(tmp_path):
    final = level2_bundle(tmp_path, verified=False, failed_stage="examples", verdicts=PARTIAL)
    assert loop1_decision.decide(final, 4)["decision"] == "blocked"    # 3 of 4 rules OK < 4
    result = loop1_decision.decide(final, 3)
    assert result["decision"] == "partial" and result["not_ok"] == {"R4": "TOO STRICT"}
    assert result["trusted_rules"] == ["R1", "R2", "R3"] and result["trusted_shacl"] == "SHACL_trusted.ttl"
    trusted = (final / "SHACL_trusted.ttl").read_text(encoding="utf-8")
    # Rule 4's constraints are blank nodes with their own sh:description: removed with their links
    assert "Rule 4" not in trusted and ":capacity" not in trusted and "Rule 1" in trusted and "Rule 3" in trusted


def test_level2_bundle_without_gate_report_is_blocked_unless_verified(tmp_path):
    final = level2_bundle(tmp_path, verified=False, failed_stage="examples", verdicts=PARTIAL)
    (final.parent / "gate_round2" / "report.json").unlink()
    assert loop1_decision.decide(final, 1)["decision"] == "blocked"


def test_published_copy_finds_its_experiment_folder(tmp_path, monkeypatch):
    final = level2_bundle(tmp_path, verified=False, failed_stage="examples", verdicts=PARTIAL)
    published = tmp_path / "Loop1_output" / "maki-chat" / "verifier_level2" / "Easy"
    published.mkdir(parents=True)
    for name in ("Ontology.ttl", "SHACL.ttl"):
        (published / name).write_text((final / name).read_text(encoding="utf-8"), encoding="utf-8")
    status = json.loads((final / "status.json").read_text(encoding="utf-8"))
    status.update(experiment_id="2026-12-10_1200_plan_D_maki-chat", repeat=1)
    (published / "status.json").write_text(json.dumps(status), encoding="utf-8")
    monkeypatch.setattr(vocabulary, "LOOP1_RESULTS", tmp_path / "results")
    assert loop1_source_dir(published, status) == final.parent
    assert loop1_decision.decide(published, 3)["decision"] == "partial"


def test_decision_cli_takes_a_bundle_folder(tmp_path, monkeypatch, capsys):
    final = level2_bundle(tmp_path)
    monkeypatch.setattr(sys, "argv", ["loop1_decision.py", "--bundle", str(final), "--line"])
    loop1_decision.main()
    assert capsys.readouterr().out.strip() == f"verified {final.resolve()}"


# ---------------------------------------------------------------- Loop 2 entry (runner, run_pipeline)

def run_cli(tmp_path, final, *extra, variant=None):
    case, _ = case_for("Easy", "csv")
    tmp_path.mkdir(parents=True, exist_ok=True)
    answer_file = tmp_path / "answer.txt"
    answer_file.write_text(answer_for(case), encoding="utf-8")
    out = tmp_path / "res"
    argv = ["--difficulty", "Easy", "--bundle", str(final), "--answer-file", str(answer_file),
            "--output-dir", str(out), *extra]
    folder = runner.main(gold_in_loop=False, argv=argv)
    result, = folder.glob("easy_001_csv/result.json")
    return json.loads(result.read_text(encoding="utf-8"))


def test_entry_uses_the_bundle_folder_and_records_it(tmp_path):
    final = level2_bundle(tmp_path)
    result = run_cli(tmp_path, final)
    assert result["shape_dir"] == str(final.resolve()) and result["shacl_file"] == "SHACL.ttl"
    assert result["shape_gate"] == "gold" and result["shape_verifier_level"] == 2
    assert result["shape_experiment"] == "2026-12-10_1200_plan_D_maki-chat"
    assert result["trusted_shacl"] is False and result["outcome"] == "solved"


def test_entry_picks_the_trusted_shacl_when_asked(tmp_path):
    final = level2_bundle(tmp_path, verified=False, failed_stage="examples", verdicts=PARTIAL)
    loop1_decision.decide(final, 3)
    plain = run_cli(tmp_path / "plain", final, "--allow-unverified")
    trusted = run_cli(tmp_path / "trusted", final, "--allow-unverified", "--use-trusted")
    assert plain["shacl_file"] == "SHACL.ttl" and plain["trusted_rules"] is None
    assert trusted["shacl_file"] == "SHACL_trusted.ttl" and trusted["trusted_shacl"] is True
    assert trusted["trusted_rules"] == ["R1", "R2", "R3"] and trusted["loop1_decision"] == "partial"
    assert ShapeBundle.load(final, "Easy", require_verified=False, use_trusted=True).shacl.name == "SHACL_trusted.ttl"
    # without a trusted file (a verified run) --use-trusted keeps SHACL.ttl
    assert ShapeBundle.load(level2_bundle(tmp_path / "v"), "Easy", use_trusted=True).shacl.name == "SHACL.ttl"


def test_pipeline_toml_passes_bundle_and_use_trusted(tmp_path):
    final = level2_bundle(tmp_path)
    path = tmp_path / "pipeline.toml"
    path.write_text(f'[pipeline]\nrun = "loop2"\n[loop2]\nmodel = "m"\ncheck = "loop1_shacl"\nrevision = true\n'
                    f'use_trusted = true\n[loop2.loop1_run]\nbundle = "{final}"\n', encoding="utf-8")
    (_, argv), = run_pipeline.loop2_jobs(run_pipeline.load(path))[0]
    assert argv[argv.index("--bundle") + 1] == str(final) and "--use-trusted" in argv


def test_rescore_reads_the_bundle_folder_of_the_result(tmp_path):
    import rescore_loop2
    final = level2_bundle(tmp_path, verified=False, failed_stage="examples", verdicts=PARTIAL)
    loop1_decision.decide(final, 3)
    bundle = rescore_loop2.bundle_of({"shape_dir": str(final), "difficulty": "Easy", "shape_gate": "gold",
                                      "shacl_file": "SHACL_trusted.ttl", "mapping_source": "none"})
    assert bundle.ontology.parent == final and bundle.shacl.name == "SHACL_trusted.ttl"


def test_rescore_finds_the_bundle_after_the_repository_moved():
    import rescore_loop2
    moved = "/elsewhere/repo/Shape synthesis loop/Loop1_output/maki-chat/Easy"
    assert rescore_loop2.shape_dir_of({"shape_dir": moved}) == runner.LOOP1 / "maki-chat" / "Easy"
    assert rescore_loop2.shape_dir_of({"shape_dir": "/nowhere/Easy"}) is None


# ---------------------------------------------------------------- C+R on a level-2 bundle

def test_cr_on_a_level2_bundle_uses_its_own_examples(tmp_path):
    final = level2_bundle(tmp_path, shacl=TOO_STRICT)
    bundle = ShapeBundle.load(final, "Easy")
    case, rules = case_for("Easy", "csv")
    checker = RevisionChecker(bundle, case, rules, tmp_path / "rev")
    assert checker.tests_file.name == "round2_examples.md" and len(checker.tests) == 8
    cfg = config(tmp_path / "out")
    cfg["run"]["max_rounds"] = 5
    answer = answer_for(case)
    result = run_case(case, bundle, rules, cfg, revisable=True,
                      client=FakeLLM([answer, request(), loop1_reply()]))
    assert result["loop2_variant"] == "C+R" and result["revision"]["n_revised"] == 1
    assert result["outcome"] == "solved"
    status = json.loads((tmp_path / "out" / "revisions" / "rev1" / "status.json").read_text(encoding="utf-8"))
    assert "level3_score" not in status and status["revision_gate"] == "self" and status["verified"] is True


def test_bundle_without_own_examples_starts_cr_with_no_tests(tmp_path):
    # Since the merge with main (setting J): C+R also runs on a folder without own examples; the Loop 1
    # model then writes its examples with its first revision.
    from loop_pipeline.answer_loop.revision import loop1_tests_file
    final = level2_bundle(tmp_path)
    (final.parent / "round2_examples.md").unlink()
    status = json.loads((final / "status.json").read_text(encoding="utf-8"))
    assert loop1_tests_file(final, status) is None


# ---------------------------------------------------------------- summary of several bundles

def test_summary_keeps_bundles_of_one_model_apart(tmp_path, monkeypatch):
    import summarize_loop2_self as summary
    case, rules = case_for("Easy", "csv")
    answer = answer_for(case)
    for run in ("run1", "run2"):
        bundle = ShapeBundle.load(level2_bundle(tmp_path / run, run=run), "Easy")
        for variant, revisable in (("C", False), ("CR", True)):
            case_dir = tmp_path / "results_level2" / "scripted" / f"{run}_{variant}" / case.label
            result = run_case(case, bundle, rules, config(case_dir), revisable=revisable, client=FakeLLM([answer]))
            (case_dir / "result.json").write_text(json.dumps(result, default=str), encoding="utf-8")
    argv = ["summarize_loop2_self.py", "--root", str(tmp_path / "results_level2"), "--upper-root",
            str(tmp_path / "none"), "--out", str(tmp_path / "analysis" / "tag"), "--min-cases", "1"]
    monkeypatch.setattr(sys, "argv", argv + ["--by-bundle", "--title", "Level 2"])
    summary.main()
    text = (tmp_path / "analysis" / "tag" / "summary.md").read_text(encoding="utf-8")
    assert text.startswith("# Level 2")
    assert "`2026-12-10_1200_plan_D_maki-chat/maki-chat/Easy/run1`" in text
    assert "`2026-12-10_1200_plan_D_maki-chat/maki-chat/Easy/run2`" in text
    assert "| scripted | C | 2 |" in text and "| scripted | C+R | 2 |" in text   # pooled over the bundles
    monkeypatch.setattr(sys, "argv", argv)
    summary.main()   # without --by-bundle the latest run per model, wording and variant wins, as before
    assert "| scripted | C | 1 |" in (tmp_path / "analysis" / "tag" / "summary.md").read_text(encoding="utf-8")


# ---------------------------------------------------------------- the shell entry points (no LLM calls)

def fake_python(tmp_path):
    """A PYTHON that runs the decision and small helpers for real and only records every other call."""
    log = tmp_path / "calls.log"
    fake = tmp_path / "fakepy"
    fake.write_text(f"""#!/bin/bash
echo "$*" >> "{log}"
case "$1" in
  -|-c|loop1_decision.py) exec "{sys.executable}" "$@" ;;
esac
exit 0
""", encoding="utf-8")
    fake.chmod(fake.stat().st_mode | stat.S_IEXEC)
    return fake, log


def shell(script, env, *args):
    full = {**os.environ, "MAKI_API_KEY": "test", "HOME": env.pop("HOME_DIR"), **env}
    return subprocess.run(["bash", str(ROOT / script), *args], cwd=ROOT, env=full, capture_output=True, text=True,
                          timeout=120)


def test_run_loop2_self_honours_loop1_bundle_and_use_trusted(tmp_path):
    final = level2_bundle(tmp_path, verified=False, failed_stage="examples", verdicts=PARTIAL, difficulty="Hard")
    fake, log = fake_python(tmp_path)
    done = shell("run_loop2_self.sh", {"HOME_DIR": str(tmp_path), "PYTHON": str(fake), "LOOP1_BUNDLE": str(final),
                                       "MIN_RULES_OK": "3", "USE_TRUSTED": "1", "CASES": "hard_001 hard_002",
                                       "RESULTS_ROOT": str(tmp_path / "res"), "LOG_DIR": str(tmp_path / "logs")},
                 "maki-chat")
    assert done.returncode == 0, done.stdout + done.stderr
    calls = log.read_text(encoding="utf-8").splitlines()
    loops = [c for c in calls if c.startswith("-m loop_pipeline.answer_loop.")]
    assert [c.split()[1].rsplit(".", 1)[1] for c in loops] == ["generated_shacl_loop", "revision_loop"]
    for call in loops:
        assert f"--bundle {final.resolve()}" in call and "--use-trusted" in call and "--allow-unverified" in call
        assert "--case hard_001 --case hard_002" in call and "--all-cases" not in call
        assert f"--output-dir {tmp_path / 'res' / 'maki-chat'}" in call and "--defer-gold" in call
    assert any(c.startswith("rescore_loop2.py --results") for c in calls)
    assert (final / "SHACL_trusted.ttl").is_file()


def test_run_loop2_self_skips_a_blocked_bundle(tmp_path):
    final = level2_bundle(tmp_path, verified=False, failed_stage="shacl_syntax", verdicts={}, difficulty="Hard")
    fake, log = fake_python(tmp_path)
    done = shell("run_loop2_self.sh", {"HOME_DIR": str(tmp_path), "PYTHON": str(fake), "LOOP1_BUNDLE": str(final),
                                       "RESULTS_ROOT": str(tmp_path / "res"), "LOG_DIR": str(tmp_path / "logs")},
                 "maki-chat")
    assert done.returncode == 2
    assert not any("answer_loop" in c for c in log.read_text(encoding="utf-8").splitlines())


def test_action_plan_script_runs_every_verified_bundle_of_a_list(tmp_path):
    good = level2_bundle(tmp_path / "a", difficulty="Hard")
    bad = level2_bundle(tmp_path / "b", verified=False, failed_stage="examples", verdicts=PARTIAL, difficulty="Hard")
    fake, log = fake_python(tmp_path)
    done = shell("run_loop2_action_plan.sh",
                 {"HOME_DIR": str(tmp_path), "PY": str(fake), "TAG": "smoke", "CASES": "hard_001",
                  "RESULTS_ROOT": str(tmp_path / "res"), "LOG_ROOT": str(tmp_path / "logs"),
                  "ANALYSIS_DIR": str(tmp_path / "analysis")},
                 str(good), str(bad))
    assert done.returncode == 0, done.stdout + done.stderr
    calls = log.read_text(encoding="utf-8").splitlines()
    loops = [c for c in calls if c.startswith("-m loop_pipeline.answer_loop.")]
    assert len(loops) == 2 and all(f"--bundle {good.resolve()}" in c for c in loops)
    assert all(f"--output-dir {tmp_path / 'res' / 'maki-chat'}" in c for c in loops)
    summary, = [c for c in calls if c.startswith("summarize_loop2_self.py")]
    assert "--by-bundle" in summary and "--min-cases 1" in summary and str(tmp_path / "analysis") in summary
