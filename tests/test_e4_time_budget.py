"""Tests for experiment E4 (loop_pipeline/experiments/): time budget, case selection, runner and analysis.

A fake LLM client is used, so no API key and no network are needed:
    python -m pytest -q tests/test_e4_time_budget.py
"""
import importlib.util
import json
import sys
import time
from pathlib import Path
from types import SimpleNamespace

import openai
import pytest

ROOT = Path(__file__).resolve().parents[1]
for path in (ROOT, ROOT / "loop_pipeline"):
    sys.path.insert(0, str(path))

from loop_pipeline import run_batch  # noqa: E402
from loop_pipeline.answer_generation import load_config, problem_from_text, run_loop  # noqa: E402
from loop_pipeline.experiments import e4_analysis, e4_time_budget as e4  # noqa: E402
from loop_pipeline.instances import instance_to_problem_text, solution_to_turtle  # noqa: E402
from loop_pipeline.loop_checker import check  # noqa: E402
from loop_pipeline.verbalizer import SELF_REVIEW, verbalize  # noqa: E402

INPUT = ROOT / "loop_pipeline" / "pipeline_input"
RULES = {d: (INPUT / f"rules_{d.lower()}.txt").read_text(encoding="utf-8") for d in ("Easy", "Medium", "Hard")}
HAS_MATPLOTLIB = importlib.util.find_spec("matplotlib") is not None   # figures are optional
MINIMAL = verbalize({"conforms": False, "violations": [], "raw_report": ""}, "minimal")


def instances():
    return e4.all_instances(run_batch.load_batch_config(e4.DEFAULT_CONFIG))


class FakeLLM:
    """Reference: always correct (optionally slow or timing out).
    qwen3.8-flash-next: invalid Turtle in round 1, correct after detailed/raw feedback (syntax recovery),
                        never correct after minimal feedback; blind: correct in round 2 only, invalid
                        Turtle again from round 3 on (a correct answer that is later overwritten).
    qwen3.6-36b:        solvable: parseable Turtle that breaks rules (all books on one shelf) in round 1, correct
                        after detailed/raw feedback (logical correction), unchanged after minimal feedback;
                        unsolvable: the reason, then a last line UNSATISFIABLE (invalid Turtle for the checker).
    minicpm5-2b:        answers UNSOLVABLE in every round (Rule 8: confirmed in round 2 ends the loop).
    UNSOLVABLE answers use the final-answer format: the reason, then a last line UNSOLVABLE."""

    def __init__(self, timeout_cases=(), reference_delay=0.0):
        self.by_text = {instance_to_problem_text(i): i for i in instances()}
        self.timeout_cases = set(timeout_cases)
        self.reference_delay = reference_delay
        self.calls = []
        self.chat = SimpleNamespace(completions=SimpleNamespace(create=self.create))
        self.models = SimpleNamespace(list=lambda: SimpleNamespace(
            data=[SimpleNamespace(id=m) for m in [e4.REFERENCE_MODEL, *e4.CHALLENGER_MODELS]]))

    def correct(self, instance, text):
        if not instance["solvable"]:
            return "The books cannot be stored without breaking a rule.\nUNSOLVABLE"
        problem = problem_from_text(text, RULES[instance["difficulty"]])
        return solution_to_turtle(problem, instance["solution"])

    def wrong(self, instance, text):
        problem = problem_from_text(text, RULES[instance["difficulty"]])
        first_shelf = sorted(problem["shelves"])[0]
        return solution_to_turtle(problem, {book: first_shelf for book in problem["books"]})

    def create(self, model, messages, temperature):
        text = messages[1]["content"]
        instance = self.by_text[text]
        self.calls.append((model, instance["case_id"], len(messages)))
        if model == e4.REFERENCE_MODEL:
            if instance["case_id"] in self.timeout_cases:
                raise openai.APITimeoutError(request=None)
            time.sleep(self.reference_delay)
            content = self.correct(instance, text)
        elif model == "minicpm5-2b":
            content = "Too hard.\nUNSOLVABLE"
        elif model == "qwen3.8-flash-next" and messages[-1]["content"] == SELF_REVIEW:
            content = self.correct(instance, text) if len(messages) == 4 else "this is not turtle :("
        elif model == "qwen3.6-36b" and not instance["solvable"]:
            content = "No shelf can hold the books.\n\nUNSATISFIABLE"   # right idea, wrong keyword (seen in E4)
        elif model == "qwen3.6-36b" and (len(messages) == 2 or messages[-1]["content"].endswith(MINIMAL)):
            content = self.wrong(instance, text)
        elif len(messages) == 2 or messages[-1]["content"].endswith(MINIMAL):
            content = "this is not turtle :("
        else:
            content = self.correct(instance, text)
        usage = SimpleNamespace(prompt_tokens=100, completion_tokens=50, total_tokens=150)
        return SimpleNamespace(choices=[SimpleNamespace(message=SimpleNamespace(content=content),
                                                        finish_reason="stop")], usage=usage)


# ---------------------------------------------------------------- shared-code changes

def test_minimal_feedback_names_no_rule():
    result = {"conforms": False, "raw_report": "report",
              "violations": [{"source": "shacl", "rule": "Rule 4", "focus": "S1", "message": "too many", "values": []}]}
    text = verbalize(result, "minimal")
    assert "Rule 4" not in text and "S1" not in text and text.startswith("Your solution is not valid yet.")


def test_run_loop_stops_when_the_time_budget_is_used(tmp_path):
    instance = next(i for i in instances() if i["difficulty"] == "Easy" and i["solvable"])
    text = instance_to_problem_text(instance)
    problem = problem_from_text(text, RULES["Easy"])

    def create(**kwargs):
        usage = SimpleNamespace(prompt_tokens=1, completion_tokens=1, total_tokens=2)
        return SimpleNamespace(choices=[SimpleNamespace(message=SimpleNamespace(content="not turtle"),
                                                        finish_reason="stop")], usage=usage)

    client = SimpleNamespace(chat=SimpleNamespace(completions=SimpleNamespace(create=create)))
    cfg = load_config(run_batch.BASE_DIR / "configs" / "full_loop.toml")
    cfg["run"].update(answer_file=None, check=True, max_rounds=5, time_budget_s=0.0001)
    cfg["output"].update(dir=tmp_path, log_file=tmp_path / "stats.jsonl")
    summary = run_loop(cfg, text, problem, RULES["Easy"], (INPUT / "Ontology.ttl").read_text(encoding="utf-8"),
                       {"expected_solvable": True}, client=client)
    rows = [json.loads(line) for line in (tmp_path / "stats.jsonl").read_text(encoding="utf-8").splitlines()]
    assert summary["rounds"] == 1 and summary["outcome"] == "failed"
    assert rows[0]["stopped_by_budget"] is True and rows[0]["time_budget_s"] == 0.0001
    assert rows[0]["time_budget_basis"] == "problem" and rows[0]["elapsed_seconds"] is not None


def test_run_loop_without_budget_logs_no_budget_fields(tmp_path):
    instance = next(i for i in instances() if i["difficulty"] == "Easy" and i["solvable"])
    text = instance_to_problem_text(instance)
    problem = problem_from_text(text, RULES["Easy"])
    answer = solution_to_turtle(problem, instance["solution"])

    def create(**kwargs):
        usage = SimpleNamespace(prompt_tokens=1, completion_tokens=1, total_tokens=2)
        return SimpleNamespace(choices=[SimpleNamespace(message=SimpleNamespace(content=answer),
                                                        finish_reason="stop")], usage=usage)

    client = SimpleNamespace(chat=SimpleNamespace(completions=SimpleNamespace(create=create)))
    cfg = load_config(run_batch.BASE_DIR / "configs" / "full_loop.toml")
    cfg["run"].update(answer_file=None, check=True, max_rounds=3)
    cfg["output"].update(dir=tmp_path, log_file=tmp_path / "stats.jsonl")
    run_loop(cfg, text, problem, RULES["Easy"], (INPUT / "Ontology.ttl").read_text(encoding="utf-8"),
             {"expected_solvable": True}, client=client)
    row = json.loads((tmp_path / "stats.jsonl").read_text(encoding="utf-8").splitlines()[0])
    assert row["outcome"] == "solved" and row["time_budget_s"] is None and row["stopped_by_budget"] is False


def blind_setup(tmp_path, answers, budget=None, mode="blind", rounds=4):
    """run_loop with a client that returns answers[i] in round i+1 (the last one repeats)."""
    instance = next(i for i in instances() if i["difficulty"] == "Easy" and i["solvable"])
    text = instance_to_problem_text(instance)
    problem = problem_from_text(text, RULES["Easy"])
    contents = [solution_to_turtle(problem, instance["solution"]) if a == "correct" else a for a in answers]
    seen = []

    def create(**kwargs):
        seen.append(kwargs["messages"][-1]["content"])
        content = contents[min(len(seen) - 1, len(contents) - 1)]
        usage = SimpleNamespace(prompt_tokens=1, completion_tokens=1, total_tokens=2)
        return SimpleNamespace(choices=[SimpleNamespace(message=SimpleNamespace(content=content),
                                                        finish_reason="stop")], usage=usage)

    client = SimpleNamespace(chat=SimpleNamespace(completions=SimpleNamespace(create=create)))
    cfg = load_config(run_batch.BASE_DIR / "configs" / "full_loop.toml")
    cfg["run"].update(answer_file=None, check=True, max_rounds=rounds, time_budget_s=budget)
    cfg["feedback"]["mode"] = mode
    cfg["output"].update(dir=tmp_path, log_file=tmp_path / "stats.jsonl")
    summary = run_loop(cfg, text, problem, RULES["Easy"], (INPUT / "Ontology.ttl").read_text(encoding="utf-8"),
                       {"expected_solvable": True}, client=client)
    rows = [json.loads(line) for line in (tmp_path / "stats.jsonl").read_text(encoding="utf-8").splitlines()]
    return summary, rows, seen


def test_blind_feedback_is_neutral_and_independent_of_the_check():
    for result in ({"conforms": True, "violations": [], "raw_report": ""},
                   {"conforms": False, "violations": [], "raw_report": ""}):
        assert verbalize(result, "blind") == SELF_REVIEW


def test_blind_loop_does_not_stop_on_a_valid_answer_and_scores_the_last(tmp_path):
    summary, rows, seen = blind_setup(tmp_path, ["not turtle", "correct", "not turtle"], budget=900.0)
    assert summary["rounds"] == 4 and summary["outcome"] == "failed"      # no checker: the valid round 2 is lost
    assert [r["round_outcome"] for r in rows] == ["failed", "solved", "failed", "failed"]
    assert all(r["evaluation_deferred"] for r in rows) and rows[-1]["stop_reason"] == "max_rounds"
    assert all(message == SELF_REVIEW for message in seen[1:])            # same neutral text every round


def test_blind_loop_stops_on_the_budget_and_self_still_refuses_one(tmp_path):
    summary, rows, _ = blind_setup(tmp_path / "blind", ["correct"], budget=0.0001)
    assert summary["rounds"] == 1 and rows[0]["stopped_by_budget"] is True
    with pytest.raises(ValueError):
        blind_setup(tmp_path / "self", ["correct"], budget=10.0, mode="self")


def test_deadline_rounds_keep_the_answer_in_hand_at_the_budget():
    base = {"expected_solvable": True, "time_budget_s": 10.0, "time_budget_basis": "problem"}
    rounds = [dict(base, round=1, elapsed_seconds=3.0, conforms=True, unsolvable=False, round_outcome="solved",
                   final=False, outcome=None),
              dict(base, round=2, elapsed_seconds=8.0, conforms=False, unsolvable=False, round_outcome="failed",
                   final=False, outcome=None),
              dict(base, round=3, elapsed_seconds=12.0, conforms=True, unsolvable=False, round_outcome="solved",
                   final=True, outcome="solved")]
    kept = e4_analysis.deadline_rounds(rounds)
    assert [r["round"] for r in kept] == [1, 2]
    assert kept[-1]["final"] and kept[-1]["outcome"] == "failed" and kept[-1]["stopped_by_budget"]
    late = e4_analysis.deadline_rounds([dict(rounds[2], round=1, elapsed_seconds=11.0)])
    assert len(late) == 1 and late[0]["elapsed_seconds"] == 11.0          # fails the strict budget check later


def test_empty_truncated_reply_counts_as_no_answer_not_as_violations(tmp_path):
    (tmp_path / "empty.txt").write_text("", encoding="utf-8")
    (tmp_path / "cut.txt").write_text("@prefix ex: <http://example.org/> .\nex:B1 ex:storedOn", encoding="utf-8")
    base = {"expected_solvable": True, "conforms": False, "unsolvable": False, "syntax_valid": 1,
            "n_violations": 8, "by_rule": {"Book Consistency": 1}}
    rounds = [dict(base, round=1, finish_reason="length", answer_file="empty.txt"),    # empty: marked
              dict(base, round=2, finish_reason="length", answer_file="cut.txt"),      # text kept: graded as is
              dict(base, round=3, finish_reason="stop", answer_file="empty.txt")]      # not truncated
    out, marked = e4_analysis.mark_truncated(rounds, tmp_path)
    assert marked == 1
    assert out[0]["syntax_valid"] == 0 and out[0]["by_rule"] == {} and out[0]["truncated_empty"]
    assert out[1] == rounds[1] and out[2] == rounds[2]


# ---------------------------------------------------------------- design

def test_held_out_cases_are_balanced_and_exclude_the_baseline():
    excluded = e4.baseline_case_ids()
    cases = e4.select_cases(instances(), excluded)
    again = e4.select_cases(instances(), excluded)
    by_id = {i["case_id"]: i for i in instances()}
    assert cases == again and len(cases) == 12 and not set(cases) & excluded
    for difficulty in ("Easy", "Medium", "Hard"):
        chosen = [by_id[c] for c in cases if by_id[c]["difficulty"] == difficulty]
        assert sum(i["solvable"] for i in chosen) == 2 and sum(not i["solvable"] for i in chosen) == 2
        assert all(i["passes_precheck"] for i in chosen)


def test_challengers_are_the_c_and_d_models_of_liu_xi():
    categories = e4.load_categories()
    assert e4.REFERENCE_MODEL == "qwen3.5-122b-thinking" and categories[e4.REFERENCE_MODEL] == "B"
    assert {categories[m] for m in e4.CHALLENGER_MODELS} <= {"C", "D"}
    assert e4.MAX_ROUNDS == 10 and e4.FEEDBACK_MODES == ("detailed", "minimal")


def test_a_and_b_challengers_are_refused():
    with pytest.raises(SystemExit):
        e4.main(["--dry-run", "--models", "qwen3.8-27b-thinking"])


def test_dry_run_creates_nothing(tmp_path, capsys):
    assert e4.main(["--dry-run", "--results-dir", str(tmp_path)]) == []
    assert not any(tmp_path.iterdir()) and "Held-out cases" in capsys.readouterr().out


# ---------------------------------------------------------------- runner + analysis (fake LLM)

CASES = ["easy_009", "easy_005", "medium_009", "medium_016"]
MODELS = ["qwen3.8-flash-next", "minicpm5-2b", "qwen3.6-36b"]
MODES = ("detailed", "minimal")


def test_fake_wrong_answers_break_rules():
    fake, by_id = FakeLLM(), {i["case_id"]: i for i in instances()}
    for case in CASES:
        instance = by_id[case]
        text = instance_to_problem_text(instance)
        problem = problem_from_text(text, RULES[instance["difficulty"]])
        result = check(fake.wrong(instance, text), problem, INPUT.parent / "shacl.ttl", INPUT / "Ontology.ttl")
        assert not result["conforms"] and not any(v["source"] == "parse" for v in result["violations"])


@pytest.fixture(scope="module")
def e4_run(tmp_path_factory):
    results = tmp_path_factory.mktemp("results")
    analysis = tmp_path_factory.mktemp("analysis")
    fake = FakeLLM(timeout_cases={"medium_016"}, reference_delay=1.0)
    factory = lambda base_url, timeout, max_retries: fake  # noqa: E731
    common = ["--results-dir", str(results), "--cases", *CASES, "--models", *MODELS, "--skip-model-check"]
    folders = e4.main(["--blocks", "1", *common], client_factory=factory)
    group_id = json.loads((folders[0] / "experiment.json").read_text(encoding="utf-8"))["e4"]["group_id"]
    folders += e4.main(["--blocks", "2", "--group", group_id, *common], client_factory=factory)
    out_dir = e4_analysis.analyse(results, group_id, analysis, plots=HAS_MATPLOTLIB)
    return {"results": results, "folders": folders, "group_id": group_id, "fake": fake, "out_dir": out_dir}


def rows_of(folder):
    return [json.loads(line) for line in (folder / "stats.jsonl").read_text(encoding="utf-8").splitlines()]


def test_runner_writes_one_folder_per_block_and_condition(e4_run):
    names = sorted(f.name.split("_e4_")[1] for f in e4_run["folders"])
    assert names == sorted(f"b{b}_{c}" for b in (1, 2) for c in ("reference", *MODES))
    for folder in e4_run["folders"]:
        experiment = json.loads((folder / "experiment.json").read_text(encoding="utf-8"))
        assert experiment["e4"]["group_id"] == e4_run["group_id"] and experiment["e4"]["status"] == "complete"
        assert experiment["case_ids"] == CASES and (folder / "summary.md").is_file()
        assert sorted(p.name for p in (folder / "problems").iterdir()) == sorted(f"{c}.txt" for c in CASES)


def test_budget_comes_from_the_reference_of_the_same_block(e4_run):
    by_name = {f.name.split("_e4_")[1]: f for f in e4_run["folders"]}
    for block in (1, 2):
        reference = {r["case_id"]: r for r in rows_of(by_name[f"b{block}_reference"])}
        assert all(r["max_rounds"] == 1 and r["round"] == 1 for r in reference.values())
        assert reference["medium_016"]["outcome"] == "llm_timeout"
        for mode in MODES:
            for row in rows_of(by_name[f"b{block}_{mode}"]):
                expected = (e4.REFERENCE_TIMEOUT_S if row["case_id"] == "medium_016"
                            else max(reference[row["case_id"]]["problem_seconds"], 0.01))
                assert row["time_budget_s"] == pytest.approx(expected)
                assert row["feedback_mode"] == mode and row["e4_block"] == block


def test_feedback_modes_reach_the_model(e4_run):
    by_name = {f.name.split("_e4_")[1]: f for f in e4_run["folders"]}
    detailed = [r for r in rows_of(by_name["b1_detailed"]) if r["model"] == "qwen3.8-flash-next" and r["final"]]
    minimal = [r for r in rows_of(by_name["b1_minimal"]) if r["model"] == "qwen3.8-flash-next" and r["final"]]
    # solvable: correct after feedback in round 2; unsolvable: UNSOLVABLE in round 2, confirmed in round 3
    assert all((r["round"], r["outcome"]) in ((2, "solved"), (3, "unsolvable_correct")) for r in detailed)
    assert all(r["round"] == 10 and r["outcome"] == "failed" for r in minimal)
    minicpm = [r for r in rows_of(by_name["b1_detailed"]) if r["model"] == "minicpm5-2b"]
    # UNSOLVABLE in round 1 asks for a confirmation; the second UNSOLVABLE ends the run
    assert [(r["round"], r["confirmation_requested"], r["final"]) for r in minicpm] == \
        [(1, True, False), (2, False, True)] * len(CASES)


def test_a_block_cannot_be_repeated_in_a_group(e4_run):
    with pytest.raises(SystemExit):
        e4.main(["--blocks", "1", "--group", e4_run["group_id"], "--results-dir", str(e4_run["results"]),
                 "--cases", *CASES, "--models", *MODELS, "--skip-model-check"],
                client_factory=lambda *a: e4_run["fake"])


def test_analysis_outputs_and_numbers(e4_run):
    out_dir = e4_run["out_dir"]
    assert out_dir.name == f"{e4_run['group_id']}_time_budget"
    names = ["report.md", "e4_runs.csv", "e4_conditions.csv", "e4_mode_effects.csv", "e4_difficulty.csv",
             "e4_anytime.csv", "e4_corrections.csv", "e4_correction_effects.csv", "e4_rules.csv"]
    if HAS_MATPLOTLIB:
        names += ["e4_btsr_vs_reference.png", "e4_anytime_curve.png", "e4_outcome_types.png",
                  "e4_correction_rates.png"]
    for name in names:
        assert (out_dir / name).is_file(), name
    data = e4_analysis.load_group(e4_run["results"], e4_run["group_id"])
    runs = e4_analysis.run_rows(data)
    assert len(runs) == 2 * len(CASES) * len(MODELS) * len(MODES)
    conditions = {(c["model"], c["feedback_mode"]): c for c in e4_analysis.condition_rows(runs)}
    flash_detailed = conditions[("qwen3.8-flash-next", "detailed")]
    assert flash_detailed["btsr1"] == 0 and flash_detailed["btsr_within_budget"] == 1
    # the reference timed out on the unsolvable medium case: 2/2 solvable, 1/2 unsolvable per block
    assert flash_detailed["btsr_reference"] == pytest.approx(0.75)
    assert flash_detailed["matched_reference"] and flash_detailed["wins"] == 2
    assert conditions[("qwen3.8-flash-next", "minimal")]["btsr_within_budget"] == 0
    minicpm = conditions[("minicpm5-2b", "detailed")]
    # the confirmation round after each UNSOLVABLE counts as a feedback round: 2 blocks x 4 cases
    assert minicpm["btsr_within_budget"] == pytest.approx(0.5) and minicpm["feedback_rounds"] == 2 * len(CASES)
    effects = {(e["model"], e["comparison"]): e for e in e4_analysis.mode_effect_rows(runs)}
    assert effects[("qwen3.8-flash-next", "detailed - minimal")]["btsr_budget_difference"] == pytest.approx(1)
    assert effects[("qwen3.8-flash-next", "detailed - minimal")]["round1_difference"] == pytest.approx(0)
    assert effects[("minicpm5-2b", "detailed - minimal")]["btsr_budget_difference"] == pytest.approx(0)
    report = (out_dir / "report.md").read_text(encoding="utf-8")
    assert "## 3. Logical correction and syntax recovery" in report and "qwen3.8-flash-next" in report


def test_logical_correction_and_syntax_recovery(e4_run):
    data = e4_analysis.load_group(e4_run["results"], e4_run["group_id"])
    runs = e4_analysis.run_rows(data)
    corrections = {(c["model"], c["feedback_mode"]): c for c in e4_analysis.correction_rows(runs)}
    qwen_d, qwen_m = corrections[("qwen3.6-36b", "detailed")], corrections[("qwen3.6-36b", "minimal")]
    # 2 solvable cases x 2 blocks are logical-correction opportunities
    assert (qwen_d["lc_opportunities"], qwen_d["lc_successes"], qwen_d["lc_within_budget"]) == (4, 4, 4)
    assert (qwen_m["lc_opportunities"], qwen_m["lc_successes"]) == (4, 0)
    # its UNSATISFIABLE answers on the unsolvable cases are syntax errors for the checker: never recovered
    assert qwen_d["lc_median_round"] == 2 and (qwen_d["sr_opportunities"], qwen_d["sr_successes"]) == (4, 0)
    flash_d, flash_m = corrections[("qwen3.8-flash-next", "detailed")], corrections[("qwen3.8-flash-next", "minimal")]
    assert (flash_d["sr_opportunities"], flash_d["sr_successes"], flash_d["lc_opportunities"]) == (8, 8, 0)
    assert (flash_m["sr_opportunities"], flash_m["sr_successes"], flash_m["sr_parseable_later"]) == (8, 0, 0)
    # same counts as Liu Xi's summarize_model()
    for model in MODELS:
        for mode in MODES:
            rows = [r for r in runs if r["model"] == model and r["feedback_mode"] == mode]
            lx = e4_analysis.pooled_liu_xi_metrics(rows)
            c = corrections[(model, mode)]
            assert c["lc_successes"] == len(lx["logical_correction_cases"])
            assert c["lc_opportunities"] == lx["logical_correction_opportunities"]
            assert c["sr_successes"] == len(lx["successful_syntax_recovery_cases"])
            assert c["sr_opportunities"] == lx["syntax_recovery_opportunities"]
    effects = {e["model"]: e for e in e4_analysis.correction_effect_rows(list(corrections.values()))}
    assert effects["qwen3.6-36b"]["lc_rate_difference"] == pytest.approx(1)
    rules = e4_analysis.rule_rows(runs)
    assert any(r["model"] == "all challengers" and r["feedback_mode"] == "detailed" and r["corrected_within_budget"]
               for r in rules)


def test_rescoring_accepts_unsolvable_variants(e4_run):
    assert e4_analysis.unsolvable_variant("UNSATISFIABLE: B7 has no shelf") == "UNSATISFIABLE"
    assert e4_analysis.unsolvable_variant("UNSOVABLE because") == "UNSOVABLE"
    assert e4_analysis.unsolvable_variant("`" * 3 + "turtle\nUNSOLVABLE\nreason") == "UNSOLVABLE"
    assert e4_analysis.unsolvable_variant("@prefix : <http://example.org/bookshelf#> .") is None
    original = e4_analysis.load_group(e4_run["results"], e4_run["group_id"], "original")
    rescored = e4_analysis.load_group(e4_run["results"], e4_run["group_id"], "rescored")
    before = {(c["model"], c["feedback_mode"]): c for c in e4_analysis.condition_rows(e4_analysis.run_rows(original))}
    after = {(c["model"], c["feedback_mode"]): c for c in e4_analysis.condition_rows(e4_analysis.run_rows(rescored))}
    for mode in MODES:
        # 2 unsolvable cases x 2 blocks: never identified by the checker, all identified after rescoring (round 1)
        assert before[("qwen3.6-36b", mode)]["unsolvable_identified"] == 0
        assert after[("qwen3.6-36b", mode)]["unsolvable_identified"] == 4
        assert before[("qwen3.8-flash-next", mode)]["btsr_within_budget"] == after[("qwen3.8-flash-next", mode)][
            "btsr_within_budget"]
    events = [e for e in rescored["rescored"] if e["model"] == "qwen3.6-36b"]
    assert len(events) == 2 * 2 * len(MODES) and all(e["round"] == 1 and e["word"] == "UNSATISFIABLE" for e in events)
    out_dir = e4_run["out_dir"]
    for name in ("e4_conditions_rescored.csv", "e4_corrections_rescored.csv", "e4_rescored_rounds.csv"):
        assert (out_dir / name).is_file(), name
    assert "### 2.1 Scoring check" in (out_dir / "report.md").read_text(encoding="utf-8")


def test_rescoring_final_answer_format_reads_last_line():
    variant = e4_analysis.unsolvable_variant
    assert variant("No shelf fits B7.\n\nUNSOLEVABLE\n", final_answer=True) == "UNSOLEVABLE"
    assert variant("Reasoning...\n**UNSATISFIABLE.**", final_answer=True) == "UNSATISFIABLE"
    assert variant("Reasoning...\n```text\nUNSOVLABLE\n```", final_answer=True) == "UNSOVLABLE"
    assert variant("UNSATISFIABLE at first sight\n```turtle\n:B1 :storedOn :S1 .\n```", final_answer=True) is None
    assert variant("Reasoning...\nThe problem is UNSATISFIABLE", final_answer=True) is None
    assert variant("UNSATISFIABLE: B7 has no shelf", final_answer=True) is None   # first word: previous format only


def test_add_a_challenger_reusing_the_reference(e4_run, tmp_path):
    import shutil
    results = tmp_path / "results"
    shutil.copytree(e4_run["results"], results)
    group = e4_run["group_id"]
    before = {f.name for f in results.iterdir()}
    fake = FakeLLM()
    new = e4.main(["--blocks", "1", "2", "--group", group, "--reuse-reference", "--results-dir", str(results),
                   "--cases", *CASES, "--models", "gemma4-12b", "--skip-model-check"], client_factory=lambda *a: fake)
    assert {f.name for f in results.iterdir()} - before == {f.name for f in new}
    assert sorted(f.name.split("_e4_")[1] for f in new) == sorted(f"b{b}_{m}_add" for b in (1, 2) for m in MODES)
    assert not any(call[0] == e4.REFERENCE_MODEL for call in fake.calls)   # the reference is not run again
    reference = {r["case_id"]: r for f in results.iterdir() if f.name.endswith("_e4_b1_reference")
                 for r in rows_of(f)}
    for row in rows_of(next(f for f in new if f.name.endswith("_e4_b1_detailed_add"))):
        expected = (e4.REFERENCE_TIMEOUT_S if row["case_id"] == "medium_016"
                    else max(reference[row["case_id"]]["problem_seconds"], 0.01))
        assert row["model"] == "gemma4-12b" and row["time_budget_s"] == pytest.approx(expected)
    models = {r["model"] for r in e4_analysis.run_rows(e4_analysis.load_group(results, group))}
    assert models == {*MODELS, "gemma4-12b"}
    with pytest.raises(SystemExit):   # adding the same model twice is refused
        e4.main(["--blocks", "1", "--group", group, "--reuse-reference", "--results-dir", str(results),
                 "--cases", *CASES, "--models", "gemma4-12b", "--skip-model-check"], client_factory=lambda *a: fake)


def test_blind_control_reuses_the_reference_and_reports_the_checker_value(e4_run, tmp_path):
    import shutil
    results = tmp_path / "results"
    shutil.copytree(e4_run["results"], results)
    group = e4_run["group_id"]
    fake = FakeLLM()
    new = e4.main(["--blocks", "1", "2", "--group", group, "--reuse-reference", "--modes", "blind",
                   "--results-dir", str(results), "--cases", *CASES, "--models", *MODELS, "--skip-model-check"],
                  client_factory=lambda *a: fake)   # same models as detailed/minimal: another mode never blocks
    assert sorted(f.name.split("_e4_")[1] for f in new) == ["b1_blind_add", "b2_blind_add"]
    assert not any(call[0] == e4.REFERENCE_MODEL for call in fake.calls)
    data = e4_analysis.load_group(results, group)
    runs = [r for r in e4_analysis.run_rows(data) if r["feedback_mode"] == "blind"]
    assert len(runs) == 2 * len(CASES) * len(MODELS) and not any(r["checker_in_loop"] for r in runs)
    flash = [r for r in runs if r["model"] == "qwen3.8-flash-next"]
    solvable = [r for r in flash if r["expected_solvable"]]
    # valid in round 2, overwritten later: last answer fails, oracle and majority (only parseable answer) succeed
    assert not any(r["success_within_budget"] for r in solvable)
    assert all(r["oracle_within_budget"] and r["majority_within_budget"] and r["lost_correct"] for r in solvable)
    assert all(r["success_within_budget"] for r in flash if not r["expected_solvable"])   # UNSOLVABLE in round 2
    effects = e4_analysis.mode_effect_rows(e4_analysis.run_rows(data))
    checker = {c["model"]: c for c in e4_analysis.checker_value_rows(e4_analysis.run_rows(data), effects)}
    assert checker["qwen3.8-flash-next"]["btsr_blind_last"] == pytest.approx(0.5)
    assert checker["qwen3.8-flash-next"]["btsr_blind_oracle"] == pytest.approx(1.0)
    assert checker["qwen3.8-flash-next"]["lost_correct_solvable"] == 4
    assert checker["minicpm5-2b"]["minimal_minus_blind"] == pytest.approx(0)   # UNSOLVABLE in round 1 everywhere
    out_dir = e4_analysis.analyse(results, group, tmp_path / "analysis", plots=False)
    assert (out_dir / "e4_checker_value.csv").is_file()
    assert "### 2.2 Checker value" in (out_dir / "report.md").read_text(encoding="utf-8")
