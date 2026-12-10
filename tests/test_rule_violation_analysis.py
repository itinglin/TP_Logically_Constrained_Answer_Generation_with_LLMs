"""Rule counts, denominators, failures and correction history; no network calls."""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from evaluation import rule_violation_analysis as analysis


def result(*labels, raw=True, unsolvable=False, parse=False):
    return {"conforms": not labels, "unsolvable": unsolvable,
            "raw_report": "Validation Report" if raw else "",
            "violations": [{"rule": label, "source": "parse" if parse else "shacl"} for label in labels]}


def row(episode, round_id, violated="", checked="2;3;4;5;6;7;8", final=False,
        complete=True, feedback=False, view="trusted_decisions", condition="upper_bound"):
    return {"episode_id": episode, "round_id": round_id, "violated_rule_ids": violated,
            "checked_rule_ids": checked, "is_final": int(final), "history_complete": int(complete),
            "feedback_received": int(feedback), "evaluation_view": view, "condition": condition}


def rule(summary, number, view="trusted_decisions", condition="upper_bound"):
    return next(s for s in summary if s["rule_id"] == number
                and s["evaluation_view"] == view and s["condition"] == condition)


def test_deduplicate_messages_without_guessing_generated_shape_labels():
    assessed = analysis.classify_check(result("Rule 3", "Rule 3", "Rule 4"), set(range(1,10)), "full_answer", True)
    assert assessed["violated_rule_ids"] == "3;4"
    assert analysis.rule_ids([{"rule": "Rule3Shape"}, {"rule": "Shape_Rule6_Book"}]) == set()
    assert analysis.rule_ids([{"rule": "Topic Hierarchy Consistency"}]) == {9}


def test_trusted_facts_do_not_measure_answer_topic_or_hierarchy_errors():
    assessed = analysis.classify_check(result(), set(range(1,10)), "trusted_decisions", True)
    assert analysis.decode_rules(assessed["checked_rule_ids"]) == {2,3,4,5,6,7,8}
    full = analysis.classify_check(result("Rule 1", "Rule 9"), set(range(1,10)), "full_answer", True)
    assert full["violated_rule_ids"] == "1;9"


def test_parse_failure_is_not_an_rdf_rule_violation():
    assessed = analysis.classify_check(result("Turtle syntax", raw=False, parse=True), set(range(1,10)), "full_answer", True)
    assert assessed["validation_status"] == "parse_failure"
    assert assessed["violated_rule_ids"] == ""
    assert assessed["checked_rule_ids"] == "8"


def test_unsolvable_uses_verified_label_and_has_no_rdf_checks():
    good = analysis.classify_check(result(raw=False, unsolvable=True), set(range(1,10)), "full_answer", False)
    bad = analysis.classify_check(result(raw=False, unsolvable=True), set(range(1,10)), "full_answer", True)
    assert good["validation_status"] == "unsolvable_correct"
    assert good["violated_rule_ids"] == ""
    assert bad["validation_status"] == "unsolvable_incorrect"
    assert bad["violated_rule_ids"] == bad["checked_rule_ids"] == "8"
    assert analysis.solvability_decision(False, False) == (True, "missing_unsolvable_claim")
    assert analysis.solvability_decision(True, None) == (None, "unknown_solvability")


def test_non_rule_consistency_is_not_guessed_into_rule_one():
    assessed = analysis.classify_check(result("Given facts", "Book Consistency"), set(range(1,10)), "full_answer", True)
    assert assessed["violated_rule_ids"] == ""
    assert assessed["validation_status"] == "gold_non_rule_violations"


def test_inapplicable_rules_are_not_checked():
    assessed = analysis.classify_check(result(), {1,2,3,4,8}, "full_answer", True)
    assert analysis.decode_rules(assessed["checked_rule_ids"]) == {1,2,3,4,8}


def test_final_rate_excludes_unchecked_finals_but_keeps_their_rows():
    rows = [row("ok",1,final=True), row("bad",1,"3",final=True),
            row("parse",1,checked="8",final=True), row("missing",1,checked="",final=True)]
    s = rule(analysis.summarize(rows),3)
    assert s["checked_answer_count"] == s["final_checked_count"] == 2
    assert s["final_violation_count"] == 1
    assert s["final_violation_rate"] == 0.5
    assert rule(analysis.summarize(rows),1)["final_violation_rate"] is None


def test_correction_requires_later_checked_final_and_complete_feedback_history():
    rows = [row("fixed",1,"3"),row("fixed",2,final=True,feedback=True),
            row("still",1,"3"),row("still",2,"3",final=True,feedback=True),
            row("parse_final",1,"3"),row("parse_final",2,checked="8",final=True,feedback=True),
            row("single",1,"3",final=True),
            row("incomplete",1,"3",complete=False),row("incomplete",3,final=True,feedback=True),
            row("no_feedback",1,"3"),row("no_feedback",2,final=True)]
    s=rule(analysis.summarize(rows),3)
    assert s["initially_violated"] == 6
    assert s["correction_eligible_count"] == 4
    assert s["successfully_corrected"] == s["still_violated_in_final"] == 2
    assert s["correction_rate"] == 0.5
    assert s["feedback_eligible_count"] == 2
    assert s["feedback_successfully_corrected"] == s["feedback_still_violated"] == 1
    assert s["initially_violated_without_checked_final"] == 1


def test_first_checked_answer_can_follow_parse_failure():
    rows=[row("later",1,checked="8"),row("later",2,"3",feedback=True),row("later",3,final=True,feedback=True)]
    s=rule(analysis.summarize(rows),3)
    assert s["correction_eligible_count"] == s["successfully_corrected"] == 1


def test_views_and_experiment_conditions_are_always_separate():
    rows=[row("one",1,"3",final=True),
          row("one",1,"1;9",checked="1;2;3;4;5;6;7;8;9",final=True,view="full_answer"),
          row("two",1,"4",final=True,condition="self_gate")]
    summary=analysis.summarize(rows)
    assert len(summary) == 27
    assert rule(summary,3)["round_level_violation_count"] == 1
    assert rule(summary,3,view="full_answer")["round_level_violation_count"] == 0
    assert rule(summary,4,condition="self_gate")["round_level_violation_count"] == 1


def test_repeated_problem_runs_are_retained():
    rows=[row("model/run1/hard_001",1,"3",final=True), row("model/run2/hard_001",1,"3",final=True)]
    s=rule(analysis.summarize(rows),3)
    assert s["round_level_violation_count"] == s["final_violation_count"] == 2
