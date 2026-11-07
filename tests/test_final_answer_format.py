"""Tests for the final-answer format (prompt version final_answer_v1) and the UNSOLVABLE confirmation.

The model may reason first; only the end of the reply is graded (loop_checker.check):
a last line that is exactly UNSOLVABLE, otherwise the last complete fenced graph.
An UNSOLVABLE counts once it is confirmed by a second consecutive one, or in the last round.

Run from the repository root:
    python -m pytest tests/test_final_answer_format.py -q
"""

import sys
from pathlib import Path

import pytest

TESTS = Path(__file__).resolve().parent
ROOT = TESTS.parent
for path in (ROOT, ROOT / "loop_pipeline", TESTS):
    if str(path) not in sys.path:
        sys.path.insert(0, str(path))

from loop_pipeline.answer_generation import OUTPUT_FORMAT, PROMPT_VERSION, build_system_prompt, run_loop  # noqa: E402
from loop_pipeline.loop_checker import check, claims_unsolvable  # noqa: E402
from loop_pipeline.summarize import summarize  # noqa: E402
from loop_pipeline.verbalizer import CONFIRMATION, FORMAT_HINT, SELF_REVIEW, verbalize  # noqa: E402
from test_checker_extraction import ONTOLOGY, RULES, SHACL, problem_and_answer  # noqa: E402
from test_component_ablation import FakeLLM, rows, setup_loop  # noqa: E402


def fenced(graph):
    return f"```turtle\n{graph.strip()}\n```"


def broken(problem, answer):
    """The answer with the first shelf's capacity set to 0 (breaks Rule 4 and the given facts)."""
    shelf = next(iter(problem["shelves"]))
    return answer.replace(f":capacity {problem['shelves'][shelf]['capacity']}", ":capacity 0", 1)


# ---------------------------------------------------------------- prompt

@pytest.mark.parametrize("difficulty", ["Easy", "Medium", "Hard"])
def test_prompt_asks_for_reasoning_and_a_final_answer(difficulty):
    prompt = build_system_prompt(RULES[difficulty], ONTOLOGY.read_text(encoding="utf-8"))
    assert "Work step by step before you answer" in prompt and "```turtle" in prompt
    assert "a last line that contains only the word UNSOLVABLE" in prompt   # output format and Rule 8
    assert "Do not explain" not in prompt and "UNSOLVABLE first" not in prompt
    assert PROMPT_VERSION == "final_answer_v1" and OUTPUT_FORMAT in prompt


# ---------------------------------------------------------------- final UNSOLVABLE line

@pytest.mark.parametrize("last_line", ["UNSOLVABLE", "**UNSOLVABLE**", "UNSOLVABLE.", "unsolvable", "`UNSOLVABLE`",
                                       "  UNSOLVABLE  "])
def test_last_line_unsolvable_is_a_claim(last_line):
    assert claims_unsolvable(f"B2 fits on no shelf.\n\n{last_line}\n")


def test_unsolvable_inside_a_text_fence_is_a_claim():
    assert claims_unsolvable("No shelf is large enough.\n```text\nUNSOLVABLE\n```")


@pytest.mark.parametrize("text", ["Reason.\nUNSOLVABLE: B2 fits on no shelf.", "Therefore, the problem is UNSOLVABLE",
                                  "UNSOLVABLE\nB2 fits on no shelf.", "UNSOLVABLE?\nLet me check again.\n:B1 a :Book .",
                                  "", "```turtle\n```"])
def test_other_mentions_are_not_a_claim(text):
    assert not claims_unsolvable(text)


def test_graphs_then_final_unsolvable_line_is_unsolvable():
    problem, answer = problem_and_answer("Easy")
    text = f"First attempt:\n{fenced(answer)}\nThis breaks no rule? It does. No assignment works.\nUNSOLVABLE"
    result = check(text, problem, SHACL, ONTOLOGY)
    assert result["unsolvable"] and not result["conforms"] and result["violations"] == []
    assert result["format_followed"] is True and result["graded_block"] is None


# ---------------------------------------------------------------- final graph

def test_reasoning_then_final_graph_is_graded():
    problem, answer = problem_and_answer("Medium")
    text = f"Let me assign the books.\nB1 goes to S1, ...\nAll rules hold.\n\n{fenced(answer)}"
    result = check(text, problem, SHACL, ONTOLOGY)
    assert result["conforms"], result["violations"]
    assert result["format_followed"] is True and result["graded_block"] == "1/1"


def test_last_complete_graph_of_several_drafts_is_graded():
    problem, answer = problem_and_answer("Hard")
    text = (f"Draft:\n{fenced(broken(problem, answer))}\nWrong capacity. Again:\n{fenced(broken(problem, answer))}\n"
            f"Final:\n{fenced(answer)}")
    result = check(text, problem, SHACL, ONTOLOGY)
    assert result["conforms"] and result["graded_block"] == "3/3"


def test_complete_graph_before_a_small_snippet_is_graded():
    problem, answer = problem_and_answer("Easy")
    book = next(iter(problem["books"]))
    text = f"{fenced(answer)}\nNote that\n{fenced(f':{book} a :Book .')}"
    result = check(text, problem, SHACL, ONTOLOGY)
    assert result["conforms"] and result["graded_block"] == "1/2"


def test_leading_unsolvable_then_invalid_final_graph_is_an_invalid_solution():
    """The last item decides: a leading UNSOLVABLE followed by a graph is graded as that graph."""
    problem, answer = problem_and_answer("Easy")
    text = f"UNSOLVABLE\nWait, let me try.\n{fenced(broken(problem, answer))}"
    result = check(text, problem, SHACL, ONTOLOGY)
    assert not result["unsolvable"] and not result["conforms"] and result["violations"]


def test_unsolvable_mentioned_mid_text_then_final_graph_is_graded():
    problem, answer = problem_and_answer("Medium")
    text = f"Is the problem UNSOLVABLE?\nUNSOLVABLE?\nNo, S3 can take B2.\n{fenced(answer)}"
    assert check(text, problem, SHACL, ONTOLOGY)["conforms"]


# ---------------------------------------------------------------- format not followed

def test_pure_unfenced_turtle_is_graded_but_marked():
    problem, answer = problem_and_answer("Easy")
    result = check(answer, problem, SHACL, ONTOLOGY)
    assert result["conforms"] and result["format_followed"] is False and result["graded_block"] == "whole_text"


@pytest.mark.parametrize("mode", ["minimal", "raw", "detailed"])
def test_prose_without_final_answer_gets_the_format_hint(mode):
    problem, _ = problem_and_answer("Easy")
    result = check("I think B1 goes on S1 and B2 on S2.", problem, SHACL, ONTOLOGY)
    assert [v["source"] for v in result["violations"]] == ["parse"] and result["format_followed"] is False
    assert verbalize(result, mode).startswith(FORMAT_HINT + "\n")


def test_feedback_for_a_fenced_answer_has_no_format_hint():
    problem, answer = problem_and_answer("Easy")
    result = check(fenced(broken(problem, answer)), problem, SHACL, ONTOLOGY)
    assert not result["conforms"] and FORMAT_HINT not in verbalize(result, "detailed")


def test_self_and_blind_feedback_stay_neutral():
    result = {"conforms": False, "violations": [], "raw_report": "", "format_followed": False}
    assert verbalize(result, "self") == verbalize(result, "blind") == SELF_REVIEW


# ---------------------------------------------------------------- UNSOLVABLE confirmation in the loop

UNSOLVABLE = "No assignment works.\nUNSOLVABLE"


def test_two_consecutive_unsolvable_answers_end_the_run(tmp_path):
    cfg, args, _ = setup_loop(tmp_path, "detailed")
    fake = FakeLLM([UNSOLVABLE, UNSOLVABLE])
    summary = run_loop(cfg, *args, client=fake)
    log = rows(tmp_path)
    assert summary["rounds"] == 2 and summary["outcome"] == "unsolvable_wrong"
    assert log[1]["feedback_received"] == CONFIRMATION == fake.calls[1]["messages"][-1]["content"]
    assert [r["confirmation_requested"] for r in log] == [True, False]
    assert [r["unsolvable_confirmed"] for r in log] == [False, True]
    assert [r["outcome"] for r in log] == [None, "unsolvable_wrong"]
    assert log[-1]["stop_reason"] == "unsolvable_confirmed" and log[-1]["prompt_version"] == PROMPT_VERSION


def test_unsolvable_withdrawn_after_confirmation_is_solved(tmp_path):
    cfg, args, correct = setup_loop(tmp_path, "detailed")
    fake = FakeLLM([UNSOLVABLE, f"I missed S3.\n{fenced(correct)}"])
    summary = run_loop(cfg, *args, client=fake)
    assert summary["rounds"] == 2 and summary["outcome"] == "solved"
    assert rows(tmp_path)[-1]["stop_reason"] == "conforms"


def test_unsolvable_answers_must_be_consecutive(tmp_path):
    cfg, args, correct = setup_loop(tmp_path, "detailed")
    invalid = fenced(":B1 a :Book .")
    fake = FakeLLM([UNSOLVABLE, invalid, UNSOLVABLE, UNSOLVABLE])
    summary = run_loop(cfg, *args, client=fake)
    log = rows(tmp_path)
    assert summary["rounds"] == 4 and summary["outcome"] == "unsolvable_wrong"
    assert [r["confirmation_requested"] for r in log] == [True, False, True, False]
    assert fake.calls[2]["messages"][-1]["content"].startswith("Your solution is not valid yet.")   # normal feedback
    assert fake.calls[3]["messages"][-1]["content"] == CONFIRMATION


def test_unsolvable_in_the_last_round_counts_without_confirmation(tmp_path):
    cfg, args, _ = setup_loop(tmp_path, "detailed", rounds=2)
    fake = FakeLLM([fenced(":B1 a :Book ."), UNSOLVABLE])
    summary = run_loop(cfg, *args, client=fake)
    assert summary["rounds"] == 2 and summary["outcome"] == "unsolvable_wrong"
    assert rows(tmp_path)[-1]["stop_reason"] == "unsolvable_last_round"


def test_one_shot_unsolvable_counts(tmp_path):
    cfg, args, _ = setup_loop(tmp_path, "detailed", rounds=1)
    fake = FakeLLM([UNSOLVABLE])
    summary = run_loop(cfg, *args, client=fake)
    assert len(fake.calls) == 1 and summary["outcome"] == "unsolvable_wrong"
    assert rows(tmp_path)[0]["stop_reason"] == "unsolvable_last_round"


def test_unconfirmed_unsolvable_at_the_time_budget_counts(tmp_path):
    cfg, args, _ = setup_loop(tmp_path, "detailed")
    cfg["run"]["time_budget_s"] = 0.0001
    fake = FakeLLM([UNSOLVABLE])
    summary = run_loop(cfg, *args, client=fake)
    log = rows(tmp_path)
    assert len(fake.calls) == 1 and summary["outcome"] == "unsolvable_wrong"
    assert log[0]["stop_reason"] == "time_budget" and log[0]["confirmation_requested"] is False


@pytest.mark.parametrize("mode", ["self", "blind"])
def test_self_review_modes_confirm_unsolvable_too(tmp_path, mode):
    cfg, args, correct = setup_loop(tmp_path, mode)
    fake = FakeLLM([fenced(correct), UNSOLVABLE, UNSOLVABLE])
    summary = run_loop(cfg, *args, client=fake)
    assert summary["rounds"] == 3 and summary["outcome"] == "unsolvable_wrong"   # the last answer counts
    assert fake.calls[1]["messages"][-1]["content"] == SELF_REVIEW
    assert fake.calls[2]["messages"][-1]["content"] == CONFIRMATION
    assert rows(tmp_path)[-1]["stop_reason"] == "unsolvable_confirmed"


# ---------------------------------------------------------------- statistics and summary

def test_stats_and_summary_report_format_and_confirmations(tmp_path):
    cfg, args, correct = setup_loop(tmp_path, "detailed")
    run_info = dict(args[4], model="fake-model", case_id="easy_001", run_id="r1")
    fake = FakeLLM([UNSOLVABLE, "B1 on S1, B2 on S2.", fenced(correct)])
    summary = run_loop(cfg, *args[:4], run_info, client=fake)
    log = rows(tmp_path)
    assert summary["outcome"] == "solved" and len(log) == 3
    assert [r["format_followed"] for r in log] == [True, False, True]
    assert [r["graded_block"] for r in log] == [None, None, "1/1"]   # unparsable prose: nothing graded
    assert all(r["prompt_version"] == PROMPT_VERSION for r in log)
    assert fake.calls[2]["messages"][-1]["content"].startswith(FORMAT_HINT)
    text = summarize(tmp_path)
    assert "### Answer format and UNSOLVABLE confirmations" in text
    assert "| fake-model | 2/3 | 1 | 1 | 1 |" in text   # format 2/3, 1 asked, 1 withdrawn, then solved
    assert "UNSOLVABLE?" in text
