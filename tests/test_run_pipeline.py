"""Offline tests for run_pipeline.py: one TOML that runs Loop 1, Loop 2 or both."""

import json

import pytest

import run_pipeline
from run_pipeline import ConfigError

LOOP1_CONFIG = "Shape synthesis loop/configs/self_gate_hard_4models.toml"
SAVED_RUN = "Shape synthesis loop/Loop1_output_self/qwen3.8-27b/fixed/Hard/2026-12-07_1602_selfgate_27b_r1"


def write(tmp_path, text):
    path = tmp_path / "pipeline.toml"
    path.write_text(text, encoding="utf-8")
    return path


def loop2_toml(check="python", extra="", run_table=""):
    return f"""
[pipeline]
run = "loop2"
[loop2]
model = "m"
cases = ["hard_001"]
check = "{check}"
{extra}
{run_table}
"""


@pytest.mark.parametrize("text, message", [
    ('[pipeline]\nrun = "loop3"', "run must be one of"),
    ('[pipeline]\nrun = "loop1"', "needs [loop1] config"),
    ('[pipeline]\nrun = "loop1"\n[loop1]\nconfig = "missing.toml"', "config not found"),
    (f'[pipeline]\nrun = "loop1"\n[loop1]\nconfig = "{LOOP1_CONFIG}"\ngate = "syntaxx"', "gate must be one of"),
    (loop2_toml("pyhton"), "check must be one of"),
    (loop2_toml("loop1_shacl"), "[loop2.loop1_run] is needed"),
    (loop2_toml("python", 'show_shacl = false'), "need check = \"loop1_shacl\""),
    (loop2_toml("shacl", 'revision = true'), "need check = \"loop1_shacl\""),
    (loop2_toml("python", 'prompt_ontology = "loop1"'), "[loop2.loop1_run] is needed"),
    (loop2_toml("loop1_shacl", 'revision = true', '[loop2.loop1_run]\nshape_model = "m"\ngate = "syntax"'),
     "needs Loop 1 self-gate runs"),
    (loop2_toml("python", 'colour = "red"'), "unknown key"),
    ('[pipeline]\nrun = "loop2"\n[loop2]\ncheck = "python"', "needs [loop2] model"),
    (f'[pipeline]\nrun = "both"\n[loop1]\nconfig = "{LOOP1_CONFIG}"\n[loop2]\ncheck = "python"',
     "check must be \"loop1_shacl\""),
])
def test_invalid_configs_are_rejected_before_anything_runs(tmp_path, text, message):
    with pytest.raises(ConfigError, match=None) as error:
        run_pipeline.load(write(tmp_path, text))
    assert message in str(error.value)


def test_the_example_config_is_valid():
    cfg = run_pipeline.load(run_pipeline.ROOT / "configs" / "pipeline.toml")
    assert cfg["pipeline"]["run"] in run_pipeline.RUN_MODES


@pytest.mark.parametrize("check, prompt, expected, absent", [
    ("python", "gold", ["--prompt-ontology", "gold"], "--shape-model"),
    ("shacl", "gold", ["--prompt-ontology", "gold"], "--shape-model"),
    ("shacl", "loop1", ["--prompt-ontology", "loop1", "--shape-model", "qwen3.8-27b", "--shape-gate", "self"], None),
    ("loop1_shacl", "gold", ["--shape-model", "qwen3.8-27b", "--shape-run", "all"], "--prompt-ontology"),
])
def test_loop2_mode_builds_the_runner_arguments(tmp_path, check, prompt, expected, absent):
    run_table = '[loop2.loop1_run]\nshape_model = "qwen3.8-27b"\ngate = "self"\nnaming = "fixed"'
    cfg = run_pipeline.load(write(tmp_path, loop2_toml(check, f'prompt_ontology = "{prompt}"', run_table)))
    (name, argv), = run_pipeline.loop2_jobs(cfg)[0]
    for flag in expected:
        assert flag in argv
    if absent:
        assert absent not in argv
    assert argv[argv.index("--case") + 1] == "hard_001" and "--all-cases" not in argv


def test_loop2_python_check_runs_through_the_real_runner(tmp_path, monkeypatch):
    """The TOML path reaches the same runner validation and output as the command line."""
    from loop_pipeline.answer_loop import runner
    calls = []
    monkeypatch.setattr(runner, "run", lambda args, prepared, check, revisable: calls.append(
        (args, prepared, check, revisable)) or tmp_path)
    monkeypatch.setenv("MAKI_API_KEY", "test")
    cfg = run_pipeline.load(write(tmp_path, loop2_toml("python", 'variants = ["pv1", "pv2b"]')))
    cfg["pipeline"]["log_dir"] = str(tmp_path / "log")
    record = run_pipeline.run_pipeline(cfg)
    assert [c[2] for c in calls] == ["python", "python"]
    assert [c[0].variant for c in calls] == ["pv1", "pv2b"]
    assert all(c[1]["bundles"][0].status["model"] == "gold" for c in calls)
    log, = (tmp_path / "log").glob("*_pipeline.json")
    assert json.loads(log.read_text(encoding="utf-8"))["loop2"][0]["outputs"] == [str(tmp_path)] * 2
    assert record["loop1_experiment"] is None


def test_loop2_with_a_saved_loop1_run_uses_its_shacl(tmp_path, monkeypatch):
    from loop_pipeline.answer_loop import runner
    calls = []
    monkeypatch.setattr(runner, "run", lambda args, prepared, check, revisable: calls.append(prepared) or tmp_path)
    monkeypatch.setenv("MAKI_API_KEY", "test")
    cfg = run_pipeline.load(write(tmp_path, loop2_toml("loop1_shacl", "", f'[loop2.loop1_run]\nbundle = "{SAVED_RUN}"')))
    cfg["pipeline"]["log_dir"] = str(tmp_path / "log")
    run_pipeline.run_pipeline(cfg)
    bundle, = calls[0]["bundles"]
    assert bundle.shacl == run_pipeline.ROOT / SAVED_RUN / "SHACL.ttl"


def test_both_mode_hands_every_new_loop1_run_to_loop2(tmp_path, monkeypatch):
    import shape_loop
    experiment = {"experiment_id": "exp", "results": [
        {"model": "a", "difficulty": "Hard", "repeat": 1, "verified": True, "published_dir": str(tmp_path / "a")},
        {"model": "b", "difficulty": "Hard", "repeat": 1, "verified": False, "published_dir": str(tmp_path / "b")},
        {"model": "c", "difficulty": "Hard", "repeat": 1, "verified": False, "published_dir": None},
    ]}
    seen = {}
    monkeypatch.setattr(shape_loop, "run_experiment", lambda cfg, tag, note, config_name="": (
        seen.setdefault("gate", cfg["run"]["gate"]), experiment)[1])
    jobs = []
    monkeypatch.setattr(run_pipeline, "run_loop2", lambda loop2, argv: jobs.append(argv) or ["out"])
    cfg = run_pipeline.load(write(tmp_path, f"""
[pipeline]
run = "both"
log_dir = "{tmp_path / 'log'}"
[loop1]
config = "{LOOP1_CONFIG}"
gate = "syntax"
[loop2]
cases = ["hard_001"]
"""))
    record = run_pipeline.run_pipeline(cfg)
    assert seen["gate"] == "syntax"
    argv, = jobs   # only the verified run of model a
    assert argv[argv.index("--bundle") + 1] == str(tmp_path / "a")
    assert argv[argv.index("--model") + 1] == "a"   # model = "same" by default
    assert "--allow-unverified" not in argv and "--prompt-ontology" not in argv
    assert record["loop1_experiment"] == "exp"
    assert {s["model"] for s in record["skipped"]} == {"b", "c"}


def test_both_mode_with_allow_unverified_passes_failed_runs_on(tmp_path, monkeypatch):
    import shape_loop
    experiment = {"experiment_id": "exp", "results": [
        {"model": "b", "difficulty": "Hard", "repeat": 1, "verified": False, "published_dir": str(tmp_path / "b")}]}
    monkeypatch.setattr(shape_loop, "run_experiment", lambda *a, **k: experiment)
    jobs = []
    monkeypatch.setattr(run_pipeline, "run_loop2", lambda loop2, argv: jobs.append(argv) or [])
    cfg = run_pipeline.load(write(tmp_path, f"""
[pipeline]
run = "both"
log_dir = "{tmp_path / 'log'}"
[loop1]
config = "{LOOP1_CONFIG}"
[loop2]
model = "answerer"
allow_unverified = true
"""))
    run_pipeline.run_pipeline(cfg)
    argv, = jobs
    assert "--allow-unverified" in argv and argv[argv.index("--model") + 1] == "answerer"
    assert "--all-cases" in argv
