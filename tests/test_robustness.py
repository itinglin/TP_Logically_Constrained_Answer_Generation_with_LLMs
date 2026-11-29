"""Tests for the grading and robustness changes of checker_v2 (fake LLM client, no API key or network needed).

Run from the repository root:
    python -m pytest tests/test_robustness.py -q
"""

import json
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest

ROOT = Path(__file__).resolve().parents[1]
for path in (ROOT, ROOT / "tests"):
    if str(path) not in sys.path:
        sys.path.insert(0, str(path))

from loop_pipeline import run_batch  # noqa: E402
from loop_pipeline.answer_generation import (round_stats, run_loop, safe_name, stop_decision,  # noqa: E402
                                             violation_keys)
from loop_pipeline.config import ConfigError, load_batch_config, load_config  # noqa: E402
from loop_pipeline.extract import extract  # noqa: E402
from loop_pipeline.instances import solution_to_turtle  # noqa: E402
from loop_pipeline.loop_checker import CHECKER_VERSION, check, extract_graph_block  # noqa: E402
from loop_pipeline.results_table import experiment_rows  # noqa: E402
from loop_pipeline.summarize import completed_pairs, summarize  # noqa: E402
from loop_pipeline.verbalizer import FORMAT_HINT, SELF_REVIEW, TRUNCATION_HINT, verbalize  # noqa: E402
from test_checker_extraction import ONTOLOGY, RULES, SHACL, problem_and_answer  # noqa: E402

CONFIG = ROOT / "tests" / "configs" / "batch_test.toml"


def fenced(turtle):
    return f"```turtle\n{turtle}```"


def reassigned(problem):
    """Only :storedOn triples, every book on the first shelf: a 'corrected assignment' without the full graph."""
    shelf = next(iter(problem["shelves"]))
    return "@prefix : <http://example.org/bookshelf#> .\n" + "".join(f":{b} :storedOn :{shelf} .\n" for b in problem["books"])


# ---------------------------------------------------------------- A1: the final graph is graded

def test_broken_final_graph_does_not_hide_behind_a_valid_draft():
    problem, answer = problem_and_answer("Easy")
    broken_final = answer.replace(" .\n", " \n", 1)   # a missing full stop: does not parse
    result = check(f"Draft:\n{fenced(answer)}\nCorrected:\n{fenced(broken_final)}", problem, SHACL, ONTOLOGY)
    assert not result["conforms"]
    assert [v["source"] for v in result["violations"]] == ["parse"]
    # checker v1 graded the valid draft
    assert extract_graph_block(f"{fenced(answer)}\n{fenced(broken_final)}", problem, "most_ids")[1] == "1/2"


def test_final_reassignment_is_graded_instead_of_the_valid_draft():
    problem, answer = problem_and_answer("Medium")
    result = check(f"Draft:\n{fenced(answer)}\nFinal assignment:\n{fenced(reassigned(problem))}",
                   problem, SHACL, ONTOLOGY)
    assert not result["conforms"] and result["graded_block"] == "2/2"


@pytest.mark.parametrize("trailing", ["```text\nB1 -> S1, B2 -> S2 (all rules hold)\n```",
                                      "```\nSummary: every book is storedOn a shelf, see B1 and B2.\n```",
                                      "```python\nprint('storedOn')\n```"])
def test_prose_block_after_the_final_graph_is_not_an_answer(trailing):
    problem, answer = problem_and_answer("Easy")
    result = check(f"{fenced(answer)}\nSummary:\n{trailing}", problem, SHACL, ONTOLOGY)
    assert result["conforms"], result["violations"]


def test_unknown_block_selection_is_rejected():
    problem, answer = problem_and_answer("Easy")
    with pytest.raises(ValueError):
        extract_graph_block(fenced(answer), problem, "first")


# ---------------------------------------------------------------- A2: empty and truncated replies

@pytest.mark.parametrize("reply", ["", "  \n\n "])
def test_empty_reply_is_a_syntax_error(reply):
    problem, _ = problem_and_answer("Easy")
    result = check(reply, problem, SHACL, ONTOLOGY)
    assert [(v["source"], v["rule"], v["kind"]) for v in result["violations"]] == [("parse", "Turtle syntax", "empty_reply")]
    assert round_stats(result, None)["syntax_valid"] == 0


def test_truncation_hint_replaces_the_format_hint():
    problem, _ = problem_and_answer("Easy")
    result = check("Let me think about B1 ...", problem, SHACL, ONTOLOGY)
    assert verbalize(result, "detailed").startswith(FORMAT_HINT)
    for mode in ("minimal", "raw", "detailed"):
        text = verbalize(result, mode, truncated=True)
        assert text.startswith(TRUNCATION_HINT) and FORMAT_HINT not in text
    assert verbalize(result, "self", truncated=True) == SELF_REVIEW == verbalize(result, "blind", truncated=True)


# ---------------------------------------------------------------- A3: violation counts

def test_one_sentence_is_one_violation():
    """datatype and minInclusive of :capacity share one message: one violation, both kinds kept."""
    problem, answer = problem_and_answer("Easy")
    shelf, capacity = next((s, a["capacity"]) for s, a in problem["shelves"].items())
    wrong = answer.replace(f":{shelf} a :Shelf ;\n    :capacity {capacity}", f':{shelf} a :Shelf ;\n    :capacity "{capacity}"')
    assert wrong != answer
    rule4 = [v for v in check(wrong, problem, SHACL, ONTOLOGY)["violations"] if v["rule"] == "Rule 4" and v["focus"] == shelf]
    assert len(rule4) == 1 and len({v["message"] for v in rule4}) == 1


def test_focusless_compare_violations_are_tracked_separately():
    def result(*kinds):
        return {"conforms": False, "unsolvable": False, "raw_report": "",
                "violations": [{"source": "compare", "rule": "Given facts", "focus": None, "message": k,
                                "values": [], "kind": k} for k in kinds]}
    previous, current = result("missing_books", "unknown_shelves"), result("unknown_shelves", "unknown_books")
    stats = round_stats(current, violation_keys(previous))
    assert (stats["fixed"], stats["persisting"], stats["new"]) == (1, 1, 1)
    assert stats["fixed_violations"] == stats["new_violations"] == ["Given facts @ -"]


def test_shacl_violation_persists_when_its_kind_or_message_changes():
    def result(message, kind):
        return {"conforms": False, "unsolvable": False, "raw_report": "",
                "violations": [{"source": "shacl", "rule": "Rule 4", "focus": "S1", "message": message,
                                "values": [], "kind": kind}]}
    stats = round_stats(result("S1 holds 6 books", "b"), violation_keys(result("S1 holds 5 books", "a")))
    assert (stats["fixed"], stats["persisting"], stats["new"]) == (0, 1, 0)


# ---------------------------------------------------------------- stop policy

def decide(**changes):
    values = dict(round_no=1, max_rounds=3, unsolvable=False, previous_unsolvable=False, checked=True,
                  conforms=False, deferred=False, over_budget=False)
    return stop_decision(**{**values, **changes})


@pytest.mark.parametrize("changes, final, reason", [
    ({}, False, None),                                                             # invalid answer: feedback
    ({"conforms": True}, True, "conforms"),
    ({"round_no": 3}, True, "max_rounds"),
    ({"round_no": 3, "conforms": True}, True, "conforms"),
    ({"unsolvable": True}, False, None),                                           # asks for the confirmation
    ({"unsolvable": True, "previous_unsolvable": True, "round_no": 2}, True, "unsolvable_confirmed"),
    ({"unsolvable": True, "round_no": 3}, True, "unsolvable_last_round"),
    ({"unsolvable": True, "max_rounds": 1}, True, "unsolvable_last_round"),
    ({"unsolvable": True, "over_budget": True}, True, "time_budget"),
    ({"over_budget": True}, True, "time_budget"),
    ({"over_budget": True, "conforms": True}, True, "conforms"),
    ({"over_budget": True, "round_no": 3}, True, "max_rounds"),
    ({"checked": False, "max_rounds": 1}, True, "max_rounds"),                     # check = false
    ({"checked": False, "max_rounds": 3}, True, "unchecked"),
    ({"deferred": True, "checked": False}, False, None),                           # self / blind go on
    ({"deferred": True, "checked": False, "round_no": 3}, True, "max_rounds"),
    ({"deferred": True, "checked": False, "over_budget": True}, True, "time_budget"),
    ({"deferred": True, "checked": False, "unsolvable": True, "previous_unsolvable": True, "round_no": 2},
     True, "unsolvable_confirmed"),
])
def test_stop_decision(changes, final, reason):
    stop = decide(**changes)
    assert (stop["final"], stop["stop_reason"]) == (final, reason)
    assert stop["stopped_by_budget"] == (reason == "time_budget")


# ---------------------------------------------------------------- failed LLM requests

class FakeLLM:
    """Replies with the given texts in order; an Exception in the list is raised instead."""

    def __init__(self, replies, finish_reason="stop"):
        self.replies, self.finish_reason, self.calls = list(replies), finish_reason, 0
        self.chat = SimpleNamespace(completions=SimpleNamespace(create=self.create))

    def create(self, model, messages, temperature, **kwargs):
        self.calls += 1
        reply = self.replies.pop(0)
        if isinstance(reply, Exception):
            raise reply
        usage = SimpleNamespace(prompt_tokens=10, completion_tokens=5, total_tokens=15)
        return SimpleNamespace(choices=[SimpleNamespace(message=SimpleNamespace(content=reply),
                                                        finish_reason=self.finish_reason)], usage=usage)


def loop_setup(tmp_path, mode="detailed", on_llm_error=None, model="fake"):
    problem, answer = problem_and_answer("Easy")
    cfg = {"input": {"shacl_file": SHACL, "ontology_file": ONTOLOGY, "consistency": "python"},
           "llm": {"model": model, "temperature": 0.0},
           "run": {"check": True, "precheck": False, "answer_file": None, "max_rounds": 3},
           "feedback": {"mode": mode},
           "output": {"dir": tmp_path / "answers", "log_file": tmp_path / "stats.jsonl"}}
    if on_llm_error:
        cfg["run"]["on_llm_error"] = on_llm_error
    info = {"run_id": "r1", "model": model, "case_id": "easy_x", "difficulty": "Easy", "expected_solvable": True}
    args = ("problem text", problem, RULES["Easy"], ONTOLOGY.read_text(encoding="utf-8"), info)
    return cfg, args, fenced(answer)


def rows(tmp_path, name="stats.jsonl"):
    return [json.loads(line) for line in (tmp_path / name).read_text(encoding="utf-8").splitlines()]


def test_failed_request_raises_by_default(tmp_path):
    cfg, args, _ = loop_setup(tmp_path)
    with pytest.raises(TimeoutError):
        run_loop(cfg, *args, client=FakeLLM(["not turtle", TimeoutError("too slow")]))
    assert [r["final"] for r in rows(tmp_path)] == [False]   # as before: no final row


def test_failed_request_is_recorded_when_the_run_continues(tmp_path):
    cfg, args, _ = loop_setup(tmp_path, on_llm_error="continue")
    summary = run_loop(cfg, *args, client=FakeLLM(["not turtle", TimeoutError("too slow")]))
    first, last = rows(tmp_path)
    assert summary["outcome"] == "llm_error" and summary["rounds"] == 2
    assert not first["final"] and last["final"] and last["round"] == 2
    assert (last["outcome"], last["stop_reason"], last["unsolved"]) == ("llm_error", "llm_error", 1)
    assert last["error"] == "TimeoutError: too slow" and last["answer_file"] is None and last["conforms"] is None
    assert last["checker_version"] == CHECKER_VERSION


def test_deferred_rounds_are_graded_when_a_later_request_fails(tmp_path):
    cfg, args, correct = loop_setup(tmp_path, mode="blind", on_llm_error="continue")
    summary = run_loop(cfg, *args, client=FakeLLM([correct, RuntimeError("server down")]))
    first, last = rows(tmp_path)
    assert summary["outcome"] == "llm_error"
    assert first["round_outcome"] == "solved" and not first["final"] and first["conforms"] is True
    assert last["outcome"] == "llm_error" and last["final"]
    assert len(rows(tmp_path, "stats_generation.jsonl")) == 1


def test_truncated_reply_is_logged_and_named_in_the_feedback(tmp_path):
    cfg, args, correct = loop_setup(tmp_path)
    fake = FakeLLM(["Let me think about B1 ...", correct], finish_reason="length")
    assert run_loop(cfg, *args, client=fake)["outcome"] == "solved"   # a complete graph counts, cut off or not
    first, last = rows(tmp_path)
    assert first["truncated"] is True and last["feedback_received"].startswith(TRUNCATION_HINT)


def test_model_name_with_a_slash_is_a_valid_file_name(tmp_path):
    assert safe_name("qwen3.8-27b-thinking") == "qwen3.8-27b-thinking"
    cfg, args, correct = loop_setup(tmp_path, model="org/model:free")
    run_loop(cfg, *args, client=FakeLLM([correct]))
    assert (tmp_path / "answers" / "org_model_free_round1.txt").is_file()


# ---------------------------------------------------------------- incomplete runs and --resume

def stats_row(model, case, round_no, final, outcome, run_id="r1", solvable=True):
    return {"model": model, "case_id": case, "run_id": run_id, "round": round_no, "final": final, "outcome": outcome,
            "expected_solvable": solvable, "difficulty": "Easy", "unsolvable": False,
            "n_violations": 0 if outcome == "solved" else 1,
            "fixed": None, "new": None, "by_rule": {}, "syntax_valid": 1, "prompt_tokens": 1, "completion_tokens": 1,
            "total_tokens": 2, "seconds": 1.0, "llm_seconds": 1.0}


def test_all_reports_leave_incomplete_runs_out(tmp_path):
    lines = [stats_row("m", "easy_001", 1, True, "solved"),
             stats_row("m", "easy_002", 1, False, None),                       # interrupted after round 1
             stats_row("m", "easy_003", 1, True, "llm_error")]                 # complete: counts as a failure
    (tmp_path / "stats.jsonl").write_text("\n".join(map(json.dumps, lines)) + "\n", encoding="utf-8")
    assert completed_pairs(lines) == {("m", "easy_001"), ("m", "easy_003")}

    table2 = summarize(tmp_path).split("## 2. Per model")[1].split("##")[0]
    assert "| m | 1/2 | 1 | 1 |" in table2                                     # solved, unsolved, incomplete
    assert "incomplete (r1)" in summarize(tmp_path) and "LLM error (r1)" in summarize(tmp_path)
    (_, counts, _), = extract(tmp_path)
    assert (counts["Easy", "solved"], counts["Easy", "total"]) == (1, 2)
    assert experiment_rows(tmp_path, {})[0][2] == "1/2"


def test_resume_runs_only_the_unfinished_pairs(tmp_path, monkeypatch):
    cfg, instances = run_batch.load_selection(CONFIG, limit=2, difficulty="Easy")
    replies = {}
    for instance in instances:
        text, problem, _ = run_batch.prepare(instance, cfg)
        replies[text] = (fenced(solution_to_turtle(problem, instance["solution"])) if instance["solvable"]
                         else "No assignment works.\nUNSOLVABLE")
    calls, fail = [], {"on": True}

    def create(model, messages, temperature, **kwargs):
        if fail["on"] and model == "b" and len([c for c in calls if c[0] == "b"]) == 1:
            raise RuntimeError("server down")
        calls.append((model, messages[1]["content"]))
        usage = SimpleNamespace(prompt_tokens=10, completion_tokens=5, total_tokens=15)
        return SimpleNamespace(choices=[SimpleNamespace(message=SimpleNamespace(content=replies[messages[1]["content"]]),
                                                        finish_reason="stop")], usage=usage)

    fake = SimpleNamespace(chat=SimpleNamespace(completions=SimpleNamespace(create=create)))
    monkeypatch.setenv("MAKI_API_KEY", "dummy")
    monkeypatch.setattr(run_batch, "OpenAI", lambda **kwargs: fake)
    monkeypatch.setattr(run_batch, "RESULTS_DIR", tmp_path)
    monkeypatch.setattr(run_batch, "write_summary", lambda d: "")
    options = dict(difficulty="Easy", limit=2, models=["a", "b"])

    with pytest.raises(RuntimeError):
        run_batch.run_experiment(CONFIG, tag="t", **options)
    folder, = tmp_path.iterdir()
    assert len(completed_pairs(rows(folder))) == 3 and "run" in json.loads((folder / "experiment.json").read_text())["errors"]

    fail["on"], before = False, len(calls)
    assert run_batch.run_experiment(CONFIG, resume=folder, **options) == folder
    unfinished_text = run_batch.prepare(instances[1], cfg)[0]
    assert set(calls[before:]) == {("b", unfinished_text)}                      # only the missing pair ran
    experiment = json.loads((folder / "experiment.json").read_text())
    assert len(completed_pairs(rows(folder))) == 4 and len(experiment["resumed"]) == 1 and not experiment["errors"]
    assert experiment["checker_version"] == CHECKER_VERSION

    with pytest.raises(ValueError, match="max_rounds"):                         # other settings: a new experiment
        run_batch.run_experiment(CONFIG, resume=folder, overrides={"max_rounds": 5}, **options)


# ---------------------------------------------------------------- config

def write_config(tmp_path, text):
    path = tmp_path / "config.toml"
    path.write_text(text, encoding="utf-8")
    return path


MINIMAL_BATCH = """
[input]
instances_files = ["../Problem_instance_generator/generated_data/easy_instances.csv"]
ontology_file = "pipeline_input/Ontology.ttl"
shacl_file = "shacl.ttl"
[input.rules_files]
Easy = "pipeline_input/rules_easy.txt"
[run]
[llm]
model = "some-model"
"""


def test_batch_config_defaults(tmp_path):
    cfg = load_batch_config(write_config(tmp_path, MINIMAL_BATCH))
    assert cfg["run"] == {"check": True, "max_rounds": 3, "precheck": False, "on_llm_error": "raise",
                          "difficulties": [], "case_ids": [], "limit": 0, "answer_file": None}
    assert cfg["feedback"]["mode"] == "detailed" and cfg["input"]["consistency"] == "python"
    assert cfg["llm"]["temperature"] == 0.7 and "maki" in cfg["llm"]["base_url"]


@pytest.mark.parametrize("change, message", [
    (("[llm]\nmodel = \"some-model\"", "[llm]"), r"\[llm\] model is missing"),
    (("[run]", "[run]\non_llm_error = \"ignore\""), "on_llm_error"),
    (("[run]", "[run]\nmax_rounds = 0"), "max_rounds"),
    (("[run]", "[run]\nlimit = -1"), "limit"),
    (("[llm]", "[llm]\ntimeout_s = 0"), "timeout_s"),
    (("[llm]", "[llm]\nmax_retries = -1"), "max_retries"),
    (("[run]\n", ""), r"section \[run\] is missing"),
])
def test_batch_config_errors_name_the_key(tmp_path, change, message):
    with pytest.raises(ConfigError, match=message):
        load_batch_config(write_config(tmp_path, MINIMAL_BATCH.replace(*change)))


def test_client_options_pass_timeout_and_retries_only_when_set(monkeypatch):
    from loop_pipeline.config import client_options
    monkeypatch.setenv("MAKI_API_KEY", "k1")
    monkeypatch.setenv("OTHER_KEY", "k2")
    assert client_options({"base_url": "u"}) == {"base_url": "u", "api_key": "k1"}
    assert client_options({"base_url": "u", "api_key_env": "OTHER_KEY", "timeout_s": 30, "max_retries": 0}) == {
        "base_url": "u", "api_key": "k2", "timeout": 30, "max_retries": 0}
    monkeypatch.delenv("MAKI_API_KEY")
    with pytest.raises(SystemExit, match="MAKI_API_KEY"):
        client_options({"base_url": "u"})


def test_single_problem_config_still_loads():
    cfg = load_config(ROOT / "loop_pipeline" / "configs" / "full_loop.toml")
    assert cfg["run"]["on_llm_error"] == "raise" and cfg["input"]["problem_file"].is_file()
