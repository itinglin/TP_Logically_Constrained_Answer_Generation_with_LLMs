"""Summarize connected evaluation and saved held-out tests without API calls."""

import argparse
import csv
import hashlib
import importlib
import json
import os
from collections import Counter, defaultdict
from pathlib import Path

from rdflib import Graph

from evaluation.evaluation_pipeline import answer_timeline, initial_bundle, local_path, source_tree
from evaluation.rule_violation_analysis import GoldAdapter, decode_rules, write_csv


def read_csv(path):
    with path.open(newline="", encoding="utf-8") as handle:
        return [{k: True if v == "True" else False if v == "False" else None if v == "" else v
                 for k, v in row.items()} for row in csv.DictReader(handle)]


def ratio(numerator, denominator):
    return numerator / denominator if denominator else None


def harmonic(a, b):
    if a is None or b is None:
        return None
    return 2 * a * b / (a + b) if a + b else 0.0


def answer_metrics(rows):
    """Never turn pending evaluation into an incorrect answer or a complete score."""
    checked = [r for r in rows if r["task_correct"] is not None]
    solvable = [r for r in checked if r["expected_solvable"]]
    unsolvable = [r for r in checked if not r["expected_solvable"]]
    s = ratio(sum(r["task_correct"] for r in solvable), len(solvable))
    u = ratio(sum(r["task_correct"] for r in unsolvable), len(unsolvable))
    pending = len(rows) - len(checked)
    return {"attempts": len(rows), "checked": len(checked), "pending": pending,
            "coverage": ratio(len(checked), len(rows)), "solvable_checked": len(solvable),
            "unsolvable_checked": len(unsolvable), "As_checked": s, "Au_checked": u,
            "H_checked": harmonic(s, u), "H_complete": harmonic(s, u) if not pending else None,
            "accuracy_checked": ratio(sum(r["task_correct"] for r in checked), len(checked))}


def group_rows(rows, keys):
    groups = defaultdict(list)
    for row in rows:
        groups[tuple(row[k] for k in keys)].append(row)
    return [(dict(zip(keys, key)), values) for key, values in sorted(groups.items())]


def agreement(rows):
    counts = Counter()
    for r in rows:
        gold, own = r.get("gold_conforms"), r.get("loop_conforms")
        if type(gold) is not bool or type(own) is not bool:
            counts["uncheckable"] += 1
        else:
            counts["both_pass" if own and gold else "both_fail" if not own and not gold
                   else "false_alarm" if gold else "false_accept"] += 1
    valid = counts["both_pass"] + counts["false_alarm"]
    invalid = counts["both_fail"] + counts["false_accept"]
    return {**{k: counts[k] for k in ("both_pass", "both_fail", "false_alarm", "false_accept", "uncheckable")},
            "gold_valid_checked": valid, "gold_invalid_checked": invalid,
            "false_alarm_rate": ratio(counts["false_alarm"], valid),
            "false_accept_rate": ratio(counts["false_accept"], invalid)}


def heldout_metrics(tests):
    valid = [t for t in tests if not t["expected"]]
    invalid = [t for t in tests if t["expected"]]
    return {"tests": len(tests), "valid_tests": len(valid), "invalid_tests": len(invalid),
            "correct_verdicts": sum(t["shacl_conforms"] == (not t["expected"]) for t in tests),
            "test_accuracy": ratio(sum(t["shacl_conforms"] == (not t["expected"]) for t in tests), len(tests)),
            "false_rejection_rate": ratio(sum(not t["shacl_conforms"] for t in valid), len(valid)),
            "false_acceptance_rate": ratio(sum(t["shacl_conforms"] for t in invalid), len(invalid))}


def compare_tests(before, after):
    """Compare only identical labelled cases; a better total may still hide regressions."""
    def keyed(tests):
        result = {(t["seed"], t["name"]): t for t in tests}
        if len(result) != len(tests):
            raise ValueError("Duplicate held-out test IDs")
        return result
    a, b = keyed(before), keyed(after)
    if a.keys() != b.keys() or any(a[k]["expected"] != b[k]["expected"] for k in a):
        raise ValueError("Before/after tests or independent labels differ")
    improved = regressed = 0
    for key in a:
        correct_a = a[key]["shacl_conforms"] == (not a[key]["expected"])
        correct_b = b[key]["shacl_conforms"] == (not b[key]["expected"])
        improved += not correct_a and correct_b
        regressed += correct_a and not correct_b
    return {"paired_tests": len(a), "improved_tests": improved, "regressed_tests": regressed,
            "net_correct_change": improved - regressed}


def metric_table(rows, keys):
    return [{**key, **answer_metrics(values)} for key, values in group_rows(rows, keys)]


def strict_fact_table(rows, keys):
    """Keep the old score beside strict scores and their independent coverage."""
    result = []
    for key, values in group_rows(rows, keys):
        strict = [{**r, "task_correct": r.get("strict_task_correct")} for r in values]
        statuses = Counter(r.get("fact_consistency_status", "not_checked") for r in values)
        errors = Counter(kind for r in values for kind in (r.get("fact_error_types") or "").split(";") if kind)
        result.append({**key, **answer_metrics(strict),
                       "assignment_correct": sum(r["task_correct"] is True for r in values),
                       "assignment_successes_strict_failed": sum(r["task_correct"] is True and
                                                                r.get("strict_task_correct") is False for r in values),
                       **{"fact_" + name: statuses[name] for name in ("pass", "fail", "uncheckable", "not_checked", "not_applicable")},
                       **{"answers_" + name: errors[name] for name in ("changed_fact", "changed_hierarchy", "multiple_values",
                                                                    "invented_book", "invented_shelf", "invented_topic")}})
    return result


def complete_request_ledger(choices, revisions):
    """Keep author requests that had no associated candidate/choice judgement."""
    rows = [{**r, "judgement_source": "saved_choice"} for r in choices]
    known = {(r["episode_id"], int(r["reply"])) for r in choices}
    fields = tuple(choices[0]) if choices else ("episode_id", "dataset", "model", "variant", "wording", "shape_run", "reply")
    for revision in revisions:
        if (revision["episode_id"], int(revision["reply"])) in known:
            continue
        row = {k: revision.get(k) for k in fields}
        row.update(choice="request", comparison_scope="no_associated_candidate_judgement", loop_conforms=None,
                   gold_conforms=None, right_choice=None, judgement="uncheckable",
                   judgement_source="revision_without_candidate_judgement")
        rows.append(row)
    return rows


def analyze(source, connected, output, report=True):
    connected_run = json.loads((connected / "run.json").read_text())
    finals = read_csv(connected / "per_final_results.csv")
    events = read_csv(connected / "per_answer_results.csv")
    episodes, inventory, by_episode = {}, [], defaultdict(list)
    for row in events:
        if row["event"] == "reply":
            by_episode[row["episode_id"]].append(row)
    for final in finals:
        episode = final["episode_id"]
        folder = local_path(source, episode)
        meta = json.loads((folder / "result.json").read_text())
        stats = [json.loads(s) for s in (folder / "stats.jsonl").read_text().splitlines() if s.strip()]
        episodes[episode] = (meta, stats)
        final.update(naming=meta["naming"], gate=meta["shape_gate"], verified=meta["shape_verified"],
                     temperature=meta["temperature"], max_rounds=meta["max_rounds"],
                     feedback_mode=meta["feedback_mode"], loop_conforms=meta.get("loop_conforms"))
        history = sorted(by_episode[episode], key=lambda r: int(r["round_id"]))
        generated = [r for r in history if r.get("is_new_answer") is True]
        first = generated[0] if generated else None
        first_round = int(first["round_id"]) if first else None
        later = [s for s in stats if first_round is not None and s["round"] > first_round]
        feedback = bool(later) and all(bool(s.get("feedback_received")) for s in later)
        revision = meta.get("revision") or {}
        rec = {**{k: final[k] for k in ("episode_id", "dataset", "model", "variant", "wording", "difficulty",
                                       "naming", "gate", "verified", "shape_model", "shape_run")},
               "run_folder": folder.parent.name, "rounds": meta["rounds"],
               "expected_solvable": final["expected_solvable"], "status": final["validation_status"],
               "task_correct": final["task_correct"], "first_task_correct": first["task_correct"] if first else None,
               **{k: final.get(k) for k in ("assignment_correct", "strict_task_correct", "fact_consistency_status", "fact_error_types")},
               "history_complete": len(stats) == meta["rounds"] == len(history),
               "feedback_eligible": feedback,
               "B_prompt_tokens": sum(s["prompt_tokens"] for s in stats) if all(s.get("prompt_tokens") is not None for s in stats) else None,
               "B_completion_tokens": sum(s["completion_tokens"] for s in stats) if all(s.get("completion_tokens") is not None for s in stats) else None,
               "B_total_tokens": sum(s["total_tokens"] for s in stats) if all(s.get("total_tokens") is not None for s in stats) else None,
               "B_calls": len(stats), "B_llm_seconds": meta.get("llm_seconds"), "problem_seconds": meta.get("problem_seconds"),
               "revision_tokens": revision.get("loop1_tokens", 0) if not revision or "loop1_tokens" in revision else None,
               "revision_seconds": revision.get("loop1_seconds", 0) if not revision or "loop1_seconds" in revision else None,
               "revision_requests": revision.get("n_requests", 0)}
        final["inventory"] = rec
        inventory.append(rec)
    write_csv(output / "case_metrics.csv", inventory)
    keys = ("dataset", "model", "naming", "variant", "wording", "shape_run")
    write_csv(output / "answer_summary.csv", metric_table(finals, keys))
    # All wordings are a descriptive aggregate, not independent experiment repeats.
    write_csv(output / "answer_summary_all_wordings.csv", metric_table(finals, tuple(k for k in keys if k != "wording")))
    if any("strict_task_correct" in r for r in finals):
        write_csv(output / "strict_fact_summary.csv", strict_fact_table(finals, keys))
        write_csv(output / "strict_fact_summary_all_wordings.csv", strict_fact_table(finals, tuple(k for k in keys if k != "wording")))
    write_csv(output / "operational_agreement.csv", [{**key, **agreement(values)} for key, values in group_rows(finals, keys)])
    costs, corrections, rules, normalization = [], [], [], []
    for key, values in group_rows(finals, keys):
        records = [r["inventory"] for r in values]
        candidates = [r for r in values if r["validation_status"] not in
                      ("unsolvable_correct", "unsolvable_incorrect", "missing_answer", "input_error")]
        converted = sum(r["validation_status"] in ("gold_pass", "gold_violations", "gold_validator_error") for r in candidates)
        normalization.append({**key, "scope": "final_answers", "rdf_candidates_attempted": len(candidates),
                              "successfully_converted": converted, "normalization_success_rate": ratio(converted, len(candidates)),
                              "conversion_failures_or_pending": len(candidates) - converted,
                              "input_errors_unknown_attempt": sum(r["validation_status"] == "input_error" for r in values)})
        cost = {**key, "problem_runs": len(records)}
        for field in ("rounds", "B_calls", "B_prompt_tokens", "B_completion_tokens", "B_total_tokens",
                      "B_llm_seconds", "problem_seconds", "revision_tokens", "revision_seconds"):
            available = [r[field] for r in records if r[field] is not None]
            cost.update({field + "_available": len(available), field + "_mean": ratio(sum(available), len(available))})
        costs.append(cost)
        initially = [r for r in records if r["first_task_correct"] is False and r["task_correct"] is not None and r["history_complete"]]
        eligible = [r for r in initially if r["feedback_eligible"]]
        corrections.append({**key, "initially_incorrect_evaluable": len(initially),
                            "corrected": sum(r["task_correct"] for r in initially),
                            "overall_correction_rate": ratio(sum(r["task_correct"] for r in initially), len(initially)),
                            "feedback_eligible": len(eligible), "feedback_corrected": sum(r["task_correct"] for r in eligible),
                            "feedback_correction_rate": ratio(sum(r["task_correct"] for r in eligible), len(eligible))})
        for rule in range(2, 8):
            checked_rounds = [r for f in values for r in by_episode[f["episode_id"]]
                              if r.get("is_new_answer") is True and rule in decode_rules(r.get("checked_rule_ids") or "")]
            checked_finals = [r for r in values if rule in decode_rules(r.get("checked_rule_ids") or "")]
            initial_bad, corrected, feedback_bad, feedback_corrected = 0, 0, 0, 0
            for final in values:
                generated = sorted((r for r in by_episode[final["episode_id"]] if r.get("is_new_answer") is True),
                                   key=lambda r: int(r["round_id"]))
                if not generated:
                    continue
                first = generated[0]
                if (rule not in decode_rules(first.get("checked_rule_ids") or "")
                        or rule not in decode_rules(first.get("violated_rule_ids") or "")
                        or final not in checked_finals or not final["inventory"]["history_complete"]):
                    continue
                initial_bad += 1
                fixed = rule not in decode_rules(final.get("violated_rule_ids") or "")
                corrected += fixed
                if final["inventory"]["feedback_eligible"]:
                    feedback_bad += 1
                    feedback_corrected += fixed
            rules.append({**key, "rule_id": rule, "round_checked": len(checked_rounds),
                          "round_violations": sum(rule in decode_rules(r["violated_rule_ids"] or "") for r in checked_rounds),
                          "final_checked": len(checked_finals),
                          "final_violations": sum(rule in decode_rules(r["violated_rule_ids"] or "") for r in checked_finals),
                          "final_violation_rate": ratio(sum(rule in decode_rules(r["violated_rule_ids"] or "") for r in checked_finals), len(checked_finals)),
                          "initially_violated_with_checked_final": initial_bad, "corrected": corrected,
                          "overall_correction_rate": ratio(corrected, initial_bad),
                          "feedback_eligible": feedback_bad, "feedback_corrected": feedback_corrected,
                          "feedback_correction_rate": ratio(feedback_corrected, feedback_bad)})
    write_csv(output / "cost_summary.csv", costs)
    write_csv(output / "normalization_summary.csv", normalization)
    write_csv(output / "answer_correction.csv", corrections)
    write_csv(output / "rule_violation_summary.csv", rules)
    ranking = []
    for key, values in group_rows(rules, ("dataset", "model", "naming", "variant", "shape_run", "rule_id")):
        n_round, n_final = sum(r["round_checked"] for r in values), sum(r["final_checked"] for r in values)
        bad_round, bad_final = sum(r["round_violations"] for r in values), sum(r["final_violations"] for r in values)
        ranking.append({**key, "wordings": "all_available_descriptive", "round_checked": n_round,
                        "round_violations": bad_round, "round_violation_rate": ratio(bad_round, n_round),
                        "final_checked": n_final, "final_violations": bad_final,
                        "final_violation_rate": ratio(bad_final, n_final)})
    write_csv(output / "rule_ranking.csv", ranking)
    write_csv(output / "rule8_decisions.csv", [{**key, "decision_checked": sum(r.get("rule8_error") is not None for r in values),
               "decision_errors": sum(r.get("rule8_error") is True for r in values)} for key, values in group_rows(finals, keys)])
    pairs = paired_comparisons(finals)
    write_csv(output / "paired_comparisons.csv", pairs)
    bundle_rows, test_rows, repair_rows = saved_shape_tests(source, episodes)
    write_csv(output / "loop1_bundles.csv", bundle_rows)
    write_csv(output / "shacl_test_results.csv", test_rows)
    write_csv(output / "revision_heldout_comparison.csv", repair_rows)
    shape_rules = []
    for bundle in bundle_rows:
        tests = [t for t in test_rows if t["bundle"] == bundle["bundle"]]
        for rule in (1, 2, 3, 4, 5, 6, 7, 9):
            cohort = [t for t in tests if t["target"] == "R" + str(rule) or t["name"] == "valid_base"]
            valid, invalid = ([t for t in cohort if t["expected_valid"] == v] for v in (True, False))
            complete = bool(valid and invalid)
            correct = sum(t["expected_valid"] == t["own_conforms"] for t in cohort)
            shape_rules.append({"bundle": bundle["bundle"], "model": bundle["model"], "naming": bundle["naming"],
                                "rule_id": rule, "cohort": "targeted_tests_plus_valid_bases", "checked_tests": len(cohort),
                                "correct_verdicts": correct, "test_accuracy": ratio(correct, len(cohort)),
                                "valid_tests": len(valid), "invalid_tests": len(invalid),
                                "test_available": complete, "strict_rule_pass": correct == len(cohort) if complete else None})
    write_csv(output / "shacl_rule_quality.csv", shape_rules)
    for bundle in bundle_rows:
        cohorts = [r for r in shape_rules if r["bundle"] == bundle["bundle"]]
        available = sum(r["test_available"] for r in cohorts)
        passed = sum(r["strict_rule_pass"] is True for r in cohorts)
        bundle.update(rules_applicable=len(cohorts), rules_tested=available, strict_rules_passed=passed,
                      rule_test_availability=ratio(available, len(cohorts)), strict_rule_coverage=ratio(passed, available))
    write_csv(output / "loop1_bundles.csv", bundle_rows)
    saved_choices = read_csv(connected / "choice_results.csv")
    revision_rows = read_csv(connected / "revision_results.csv")
    choice_rows = complete_request_ledger(saved_choices, revision_rows)
    write_csv(output / "complete_request_ledger.csv", choice_rows)
    choice_keys = ("dataset", "model", "variant", "wording", "shape_run")
    write_csv(output / "request_summary.csv", [{**key, **{name: sum(r["judgement"] == name for r in values)
               for name in ("right_request", "unneeded_request", "missed_request", "right_no_request", "uncheckable")}}
               for key, values in group_rows(choice_rows, choice_keys)])
    write_csv(output / "revision_summary.csv", [{**key, "author_invocations": len(values),
               "accepted": sum(r["accepted"] is True for r in values),
               **{name: sum(r["decision"] == name for r in values) for name in ("revised", "keep", "rejected")}}
               for key, values in group_rows(revision_rows, choice_keys)])
    controlled = controlled_fixed_checks(source, connected, finals, events, saved_choices, episodes)
    write_csv(output / "controlled_verdicts.csv", controlled)
    write_csv(output / "controlled_agreement.csv", [{**key, **agreement(values)} for key, values in
              group_rows([r for r in controlled if r["event"] == "final"], keys)])
    controlled_requests = []
    controlled_index = {(r["episode_id"], r["round_id"]): r for r in controlled if r["event"] == "reply"}
    for row in choice_rows:
        checked = controlled_index.get((row["episode_id"], int(row["reply"])))
        judgement = "uncheckable"
        if (row["judgement_source"] == "saved_choice" and checked
                and type(checked["loop_conforms"]) is bool and type(checked["gold_conforms"]) is bool):
            disagree = checked["loop_conforms"] != checked["gold_conforms"]
            judgement = ("right_request" if disagree else "unneeded_request") if row["choice"] == "request" else (
                "missed_request" if disagree else "right_no_request")
        candidate = checked if row["judgement_source"] == "saved_choice" else None
        controlled_requests.append({**row, "judgement": judgement, "comparison_scope": "controlled_fixed_trusted_facts",
                                    "loop_conforms": candidate["loop_conforms"] if candidate else None,
                                    "gold_conforms": candidate["gold_conforms"] if candidate else None,
                                    "right_choice": None if judgement == "uncheckable" else judgement in ("right_request", "right_no_request"),
                                    "control_status": candidate["status"] if candidate else "no_associated_candidate_judgement"})
    write_csv(output / "controlled_requests.csv", controlled_requests)
    write_csv(output / "controlled_request_summary.csv", [{**key, **{name: sum(r["judgement"] == name for r in values)
               for name in ("right_request", "unneeded_request", "missed_request", "right_no_request", "uncheckable")}}
               for key, values in group_rows(controlled_requests, choice_keys)])
    manifest = {"problem_runs": len(finals), "models": len({r["model"] for r in finals}),
                "runs": len({(r["dataset"], r["model"], r["inventory"]["run_folder"]) for r in finals}),
                "underlying_problems": len({r["problem_id"] for r in finals}),
                "generated_answers": sum(r.get("is_new_answer") is True for r in events if r["event"] == "reply"),
                "reply_events": sum(r["event"] == "reply" for r in events),
                "final_statuses": dict(Counter(r["validation_status"] for r in finals)),
                "dataset_counts": dict(Counter(r["dataset"] for r in finals)),
                "original_results_unchanged": connected_run["original_results_unchanged"],
                "source_commit": connected_run["source_commit"], "result_roots": connected_run["result_roots"],
                "connected_new_mapping_calls": connected_run["new_mapping_calls"], "analysis_llm_calls": 0,
                "protocol_sha256": hashlib.sha256((Path(__file__).parent / "EVALUATION_PROTOCOL.md").read_bytes()).hexdigest(),
                "analysis_code_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    (output / "analysis_manifest.json").write_text(json.dumps(manifest, indent=2) + "\n")
    if report:
        write_report(output, connected, finals, pairs, bundle_rows, repair_rows, manifest)
    print(json.dumps(manifest, indent=2))


def controlled_fixed_checks(source, connected, finals, events, choices, episodes):
    """Use identical trusted graphs for fixed-vocabulary own/gold comparisons."""
    gold = GoldAdapter(source)
    revision = importlib.import_module("loop_pipeline.answer_loop.revision")
    choice_keys = {(r["episode_id"], int(r["reply"])) for r in choices}
    by_episode = {r["episode_id"]: r for r in finals}
    timelines, cache, rows = {}, {}, []
    for row in events:
        if row["event"] != "final" and (row["episode_id"], int(row["round_id"])) not in choice_keys:
            continue
        final = by_episode[row["episode_id"]]
        episode = row["episode_id"]
        meta, _ = episodes[episode]
        result = {**{k: final[k] for k in ("dataset", "model", "variant", "wording", "naming", "shape_run")},
                  "episode_id": episode, "event": row["event"], "round_id": int(row["round_id"]),
                  "gold_conforms": row.get("gold_conforms"), "loop_conforms": None,
                  "status": "uncheckable_non_rdf_or_failed_conversion", "error": ""}
        rows.append(result)
        if row.get("gold_conforms") is None:
            continue
        if meta["naming"] != "fixed":
            result["status"] = "pending_full_fact_mapping_for_free_vocabulary"
            continue
        bundle = local_path(source, row["validation_bundle"])
        if row["event"] == "reply":
            if episode not in timelines:
                folder = local_path(source, episode)
                timelines[episode] = answer_timeline(source, folder, meta, revision.contains_answer, gold.lc.claims_unsolvable)[0]
            bundle = timelines[episode][int(row["round_id"])]["before_bundle"]
        try:
            graph = Graph().parse(connected / row["artifact_path"] / "gold_data.ttl", format="turtle")
            shape, ontology = bundle / "SHACL.ttl", bundle / "Ontology.ttl"
            key = (shape.read_bytes(), ontology.read_bytes(), frozenset(graph))
            if key not in cache:
                violations, _ = gold.lc.shacl_check(graph, shape, ontology, consistency="shacl")
                cache[key] = not violations
            result.update(loop_conforms=cache[key], status="checked_fixed_trusted_facts")
        except Exception as exc:
            result.update(status="controlled_validator_error", error=f"{type(exc).__name__}: {exc}")
        if len(rows) % 100 == 0:
            print(f"Controlled checks: {len(rows)} events", flush=True)
    return rows


def paired_comparisons(finals):
    contrasts = [("Q2", root, "A", root, "C") for root in ("results_ac_self", "results_ac_self_free")]
    contrasts += [("Q3", "results_ac_self", "C", "results_self", "C+R"),
                  ("Q3", "results_ac_self_free", "C", "results_self_free", "C+R")]
    contrasts += [("Q3_existing", root, "C", root, "C+R") for root in ("results_self_free", "results_stress_free")]
    output = []
    match_keys = ("model", "problem_id", "wording", "difficulty", "naming", "gate", "verified",
                  "shape_model", "shape_run", "temperature", "max_rounds", "feedback_mode")
    for question, left_root, left_variant, right_root, right_variant in contrasts:
        arms = []
        for root, variant in ((left_root, left_variant), (right_root, right_variant)):
            index = defaultdict(list)
            for row in finals:
                if row["dataset"] == root and row["variant"] == variant:
                    index[tuple(row[k] for k in match_keys)].append(row)
            arms.append(index)
        grouped = defaultdict(list)
        for key in arms[0].keys() & arms[1].keys():
            if len(arms[0][key]) != 1 or len(arms[1][key]) != 1:
                raise ValueError("Ambiguous experiment pairing; repetition IDs are required")
            a, b = arms[0][key][0], arms[1][key][0]
            grouped[(a["model"], a["naming"], a["wording"], a["shape_run"])].append((a, b))
        if question == "Q2":
            for (model, naming, wording, bundle), matched in list(grouped.items()):
                grouped[(model, naming, "all_available", bundle)].extend(matched)
        for (model, naming, wording, bundle), pairs in sorted(grouped.items()):
            a, b = ([p[i] for p in pairs] for i in (0, 1))
            ma, mb = answer_metrics(a), answer_metrics(b)
            both = [(x, y) for x, y in pairs if x["task_correct"] is not None and y["task_correct"] is not None]
            output.append({"question": question, "model": model, "naming": naming, "wording": wording, "shape_run": bundle,
                           "left_dataset": left_root, "left_variant": left_variant, "right_dataset": right_root, "right_variant": right_variant,
                           "matched_problems": len(pairs), "both_checked": len(both),
                           "left_H_checked": ma["H_checked"], "right_H_checked": mb["H_checked"],
                           "delta_H_complete": mb["H_complete"] - ma["H_complete"] if ma["H_complete"] is not None and mb["H_complete"] is not None else None,
                           "right_only_correct": sum(not x["task_correct"] and y["task_correct"] for x, y in both),
                           "left_only_correct": sum(x["task_correct"] and not y["task_correct"] for x, y in both),
                           "comparison_note": "Different batches; descriptive, not randomized" if left_root != right_root else "Matched settings; no causal claim"})
    return output


def saved_shape_tests(source, episodes):
    bundles = {initial_bundle(source, meta) for meta, _ in episodes.values()}
    bundle_rows, test_rows, repairs = [], [], []
    for bundle in sorted(bundles):
        status = json.loads((bundle / "status.json").read_text())
        report_path = bundle / "evaluation/report.json"
        report = json.loads(report_path.read_text()) if report_path.exists() else {}
        tests = report.get("tests", [])
        row = {"bundle": bundle.relative_to(source).as_posix(), "model": status["model"], "naming": status["naming"],
               "difficulty": status["difficulty"], "self_verified": status["verified"], "rounds": status["rounds"],
               "independent_status": "saved_heldout_tests" if tests else "unavailable", **heldout_metrics(tests)}
        bundle_rows.append(row)
        for test in tests:
            test_rows.append({"bundle": row["bundle"], "seed": test["seed"], "name": test["name"],
                              "target": test["target"], "expected_rules": ";".join(test["expected"]),
                              "expected_valid": not test["expected"], "own_conforms": test["shacl_conforms"]})
    for episode, (meta, _) in episodes.items():
        active = initial_bundle(source, meta)
        for revision in (meta.get("revision") or {}).get("revisions", []):
            if not revision["accepted"]:
                continue
            after = local_path(source, revision["files"])
            before_path, after_path = active / "evaluation/report.json", after / "evaluation/report.json"
            row = {"episode_id": episode, "model": meta["model"], "naming": meta["naming"], "revision": revision["revision"],
                   "before_bundle": active.relative_to(source).as_posix(), "after_bundle": after.relative_to(source).as_posix(),
                   "status": "uncheckable_missing_heldout_tests", "paired_tests": None, "improved_tests": None,
                   "regressed_tests": None, "net_correct_change": None}
            if before_path.exists() and after_path.exists():
                a, b = (json.loads(p.read_text()) for p in (before_path, after_path))
                if a.get("tests") and b.get("tests"):
                    try:
                        row.update(compare_tests(a["tests"], b["tests"]), status="checked_saved_heldout_tests")
                    except ValueError as exc:
                        row["status"] = str(exc)
            repairs.append(row)
            active = after
    return bundle_rows, test_rows, repairs


def call_c_method_lines(records, output, connected):
    """Describe the actual cached requests, independently of current defaults."""
    root = Path(__file__).resolve().parent
    def link(path):
        return os.path.relpath(path.resolve(), output.resolve()).replace(os.sep, "/")
    lines = ["## Call C: model, prompts and settings", "",
             "Call C is the independent ontology mapper, separate from the answering variant C. "
             "The settings below come from the selected cached artifacts, not just the current config. "
             "Loop 1/2 models are the experiment models listed in the result tables.", ""]
    if not records:
        return lines + ["No Call C artifact was used; reference-vocabulary cases use identity mapping.", ""]
    configurations = sorted({(str(r.get("llm", {}).get("model", "not recorded")),
                              str(r.get("llm", {}).get("temperature", "not recorded")),
                              str(r.get("llm", {}).get("max_tokens", "not recorded")),
                              str(r.get("llm", {}).get("timeout", "not recorded")),
                              str(r.get("llm", {}).get("base_url", "not recorded"))) for r in records})
    lines += ["| Mapping model ID | Temperature | Request max_tokens | Timeout (s) | API endpoint |",
              "|---|---:|---:|---:|---|"]
    lines += ["| " + " | ".join(row) + " |" for row in configurations]
    protocols = sorted({r.get("protocol", "not recorded") for r in records})
    hashes = sorted({r.get("hashes", {}).get("prompt", "not recorded") for r in records})
    lines += ["", "Prompt protocol: " + ", ".join(f"`{p}`" for p in protocols) + ".",
              "Recorded system-prompt SHA256: " + ", ".join(f"`{p}`" for p in hashes) + ".", "",
              f"The full system prompt is [call_c_v2.txt]({link(root / 'prompts/call_c_v2.txt')}). "
              "It requires full-URI class/property/individual correspondences, same/inverse direction, "
              "and mapped/uncertain/unmapped decisions. Uncertain/unmapped entries have null targets; "
              "matching local names alone are insufficient evidence. No prompt tuning was performed "
              "during this results analysis.", "",
              "The user message is JSON containing source and reference inventories (named classes, "
              "properties, individuals and their available labels/descriptions/types/domain/range/hierarchy), "
              "plus the source SHACL text. Expected mappings and Gold answer labels are not included. "
              "Each messages.json below contains the exact system and user messages used for that bundle.", "",
              "| Source ontology model | Exact archived request |", "|---|---|"]
    for r in records:
        parts = r.get("bundle", "unknown").split("/")
        label = parts[2] if len(parts) > 2 else parts[-1]
        directory = r.get("legacy_cache_directory", r["key"])
        candidates = [connected.parent / "mapping_cache" / directory / "messages.json",
                      connected / "mapping_cache" / directory / "messages.json"]
        path = next((p for p in candidates if p.exists()), None)
        request = f"[messages.json]({link(path)})" if path else f"`{directory}/messages.json` in the selected mapping cache"
        lines.append(f"| {label} | {request} |")
    lines += ["", "Call C makes one request per new exact input/config cache entry, with no automatic "
              "repair calls or SDK retries. This saved-results evaluation reused cached mappings and "
              "made zero new Call C requests. qwen3.5-122b is the recorded MAKI model ID and a provisional "
              "project choice, not a claim that model selection established it as universally best.", "",
              f"See [the complete Call C method]({link(root / 'CALL_C_METHOD.md')}) and "
              f"[configuration]({link(root / 'configs/mapping.toml')}). "
              "Strict full-mapping audit and later task-scoped scoring checks are separate from prompt generation.", ""]
    return lines


def write_report(output, connected, finals, pairs, bundles, repairs, manifest):
    def fmt(value):
        return "N/A" if value is None else f"{100 * value:.1f}%"
    def delta(value):
        return "N/A" if value is None else f"{100 * value:+.1f} pp"
    run = json.loads((connected / "run.json").read_text())
    mappings = json.loads((connected / "mapping_registry.json").read_text())
    overrides = sum(r.get("mapping_origin") == "reviewed_override" for r in mappings)
    fresh = sum(manifest["dataset_counts"].get(k, 0) for k in ("results_ac_self", "results_ac_self_free"))
    earlier = manifest["problem_runs"] - fresh
    lines = ["# Sprint 2 evaluation results", "", "## Scope and reproducibility", "",
             f"Source: Eden's loop2-ac-self commit `{run['source_commit']}`. "
             f"Analyzed {manifest['problem_runs']} problem-runs, {manifest['runs']} run folders, "
             f"{manifest['models']} models, {manifest['underlying_problems']} underlying Hard problems, "
             f"{manifest['generated_answers']} generated answers and {manifest['reply_events']} reply events.", "",
             f"The new A/C datasets add {fresh} problem-runs; the earlier C/C+R and stress datasets add {earlier}. "
             "All available wordings in these roots are retained. Wordings are not independent repetitions. "
             "The older 960 gold-gate A/C cases are outside this report and remain in their original reports. "
             "No generation experiments, paid calls or source-result rewrites were performed.", "",
             "| Dataset | Problem-runs |", "|---|---:|"]
    lines += [f"| {name} | {count} |" for name, count in sorted(manifest["dataset_counts"].items())]
    if any("strict_task_correct" in r for r in finals):
        statuses = Counter(r.get("fact_consistency_status", "not_checked") for r in finals)
        changed = sum(r["task_correct"] is True and r.get("strict_task_correct") is False for r in finals)
        pending = sum(r.get("strict_task_correct") is None for r in finals)
        lines += ["", "## Strict fact-consistency addendum", "",
                  "The Q1-Q5 tables retain the original assignment-only metrics. The additional strict "
                  "score requires assignment correctness and consistency of facts actually restated in the raw "
                  "answer. It checks capacity, shelfSize, collection, bookTopic, bookSize, isRare and series, "
                  "using original problem values/defaults. It rejects forbidden ParentTopic links, invented "
                  "books/shelves/topics and multiple values on single-valued attributes. Missing restatements "
                  "and omitted hierarchy edges are allowed. Correct UNSOLVABLE decisions still use the solver.", "",
                  f"Fact-audit statuses across {len(finals)} finals: {dict(sorted(statuses.items()))}. "
                  f"The strict audit rejects {changed} assignment successes; {pending} strict outcomes remain "
                  "uncheckable. A confirmed contradiction establishes failure even if another field has "
                  "unresolved mapping. These are fact diagnostics, not additional numbered Gold rule violations.", "",
                  "strict_fact_summary.csv and strict_fact_summary_all_wordings.csv preserve grouping, "
                  "strict As/Au/H and their own checked denominators/coverage. They do not overwrite "
                  "answer_summary.csv. A placement-only mapping review does not certify other property or "
                  "categorical-value mappings; unresolved consumed mappings remain visible. Inspect "
                  "fact_consistency.json and raw_answer.ttl in the connected artifacts for each audited answer.", ""]
    lines += ["", "Gold scores use RDFLib/SPARQL placement conversion plus original trusted problem facts. "
              "UNSOLVABLE decisions use the exact solver. H is the harmonic mean of solvable accuracy As "
              "and unsolvable accuracy Au. Missing either subgroup makes H unavailable. "
              "Pending evaluation is excluded only from explicitly labelled checked-denominator scores; "
              "H_complete is unavailable if any case is pending.", "",
              *call_c_method_lines(mappings, output, connected),
              "## Q1: self-test success and independent SHACL behaviour", "",
              f"These are the {len(bundles)} initial bundles actually used by the selected experiments, not every "
              f"Loop 1 attempt in the repository. {sum(b['self_verified'] for b in bundles)} passed their self gate. Existing held-out reports "
              f"are available for {sum(b['tests'] > 0 for b in bundles)} bundles; detailed counts are in loop1_bundles.csv. "
              "These saved reports were reused, not rerun or replaced. Free-bundle independent "
              "coverage is unavailable here.", "",
              "| Model | Naming | Self verified | Independent test accuracy | False rejection | False acceptance | Strict rules passed / tested |",
              "|---|---|---|---:|---:|---:|---:|"]
    lines += [f"| {b['model']} | {b['naming']} | {b['self_verified']} | {fmt(b['test_accuracy'])} | "
              f"{fmt(b['false_rejection_rate'])} | {fmt(b['false_acceptance_rate'])} | {b['strict_rules_passed']}/{b['rules_tested']} |" for b in bundles]
    lines += ["", "Passing own tests therefore does not establish independent rule correctness. "
              "shacl_rule_quality.csv uses each rule's targeted tests plus valid bases. Its strict pass "
              "requires every test in that cohort to pass and both valid/invalid tests to be available. "
              "This differs from the original gate's differential-mutation verdict; neither is silently "
              "substituted for the other. The optional proposed H_SHACL is not computed.", "",
              "## Q2: showing SHACL (A versus C)", "",
              "The main table pools all six wordings: 120 matched problem-runs per arm. These reuse "
              "20 underlying problems, not 120 independent instances. Per-wording results remain in CSV. "
              "Positive delta favours C. Complete H is shown only when every matched case is checked.", "",
              "| Model | Naming | Pairs checked | H(A), checked | H(C), checked | Complete H change |",
              "|---|---|---:|---:|---:|---:|"]
    for p in pairs:
        if p["question"] == "Q2" and p["wording"] == "all_available":
            lines.append(f"| {p['model']} | {p['naming']} | {p['both_checked']}/{p['matched_problems']} | "
                         f"{fmt(p['left_H_checked'])} | {fmt(p['right_H_checked'])} | {delta(p['delta_H_complete'])} |")
    lines += ["", "Mean Call B tokens per problem-run across all six wordings and all answer rounds:", "",
              "| Model | Naming | A tokens | C tokens |", "|---|---|---:|---:|"]
    cases = read_csv(output / "case_metrics.csv")
    for (model, naming, dataset) in sorted({(r["model"], r["naming"], r["dataset"]) for r in cases
                                           if r["dataset"] in ("results_ac_self", "results_ac_self_free")}):
        averages = []
        for variant in ("A", "C"):
            tokens = [int(r["B_total_tokens"]) for r in cases if r["dataset"] == dataset and r["model"] == model
                      and r["variant"] == variant and r["B_total_tokens"] is not None]
            averages.append(f"{sum(tokens)/len(tokens):,.0f}" if tokens else "N/A")
        lines.append(f"| {model} | {naming} | {averages[0]} | {averages[1]} |")
    lines += ["", "See cost_summary.csv for per-problem input/output tokens, calls, rounds, revision costs "
              "and time. Unknown usage stays unavailable. Shared synthesis and cached mapping costs are "
              "not repeated in these per-problem costs; no new Call C cost was incurred. Original shared "
              "Loop 1 token/time logs are unavailable in this selected artifact snapshot; they are not zero.", "",
              "## Q3 and Q5: revision benefit, request judgements and repair", "",
              "The following comparisons are pv1 only because C+R has no other wordings here; do not "
              "compare these H values directly with the six-wording Q2 table. They match model, problem, naming, starting bundle, temperature, "
              "round limit and feedback mode. The A/C and C+R batches were collected at different times. "
              "These are descriptive comparisons, not randomized effects. Existing free C/C+R comparisons "
              "are separately retained in paired_comparisons.csv rather than pooled as duplicates.", "",
              "| Model | Naming | Pairs checked | H(C), checked | H(C+R), checked | Complete H change |",
              "|---|---|---:|---:|---:|---:|"]
    for p in pairs:
        if p["question"] == "Q3" and p["wording"] == "pv1":
            lines.append(f"| {p['model']} | {p['naming']} | {p['both_checked']}/{p['matched_problems']} | "
                         f"{fmt(p['left_H_checked'])} | {fmt(p['right_H_checked'])} | {delta(p['delta_H_complete'])} |")
    fixed = next((p for p in pairs if p["question"] == "Q3" and p["model"] == "qwen3.8-27b-thinking" and p["naming"] == "fixed" and p["wording"] == "pv1"), None)
    free = next((p for p in pairs if p["question"] == "Q3" and p["naming"] == "free" and p["wording"] == "pv1"), None)
    if fixed and free and fixed["delta_H_complete"] is not None and free["delta_H_complete"] is not None:
        lines += ["", f"For the thinking model, the free-minus-fixed difference in C-to-C+R H change is "
                  f"{100 * (free['delta_H_complete'] - fixed['delta_H_complete']):.1f} percentage points. "
                  "Starting shape quality differs, and there is only one matched batch per arm; this "
                  "does not isolate a causal naming effect."]
    checked_repairs = [r for r in repairs if r["status"] == "checked_saved_heldout_tests"]
    revision_decisions = Counter(r["decision"] for r in read_csv(connected / "revision_results.csv"))
    lines += ["", "Author decisions across these separately recorded C+R conditions: " +
              ", ".join(f"{name} = {count}" for name, count in sorted(revision_decisions.items())) +
              ". Per-condition counts are in revision_summary.csv."]
    ledger = read_csv(output / "complete_request_ledger.csv")
    unjudged_requests = sum(r["judgement_source"] == "revision_without_candidate_judgement" for r in ledger)
    lines += ["", f"The complete request ledger additionally retains {unjudged_requests} author requests "
              "without an associated candidate/choice judgement. They are uncheckable in both request "
              "summaries, rather than disappearing from the request denominator. Saved no-request "
              "opportunities are retained too; this is not an exhaustive set of hypothetical requests."]
    lines += ["", f"Of {len(repairs)} accepted revisions, {len(checked_repairs)} fixed revisions have "
              f"matching saved held-out tests; {len(repairs) - len(checked_repairs)} revisions lack checkable matching tests. Before/after comparison "
              "tracks the active bundle, including successive accepted revisions on the same problem.", "",
              "| Model | Checked revisions | Improved test decisions | Regressed test decisions |",
              "|---|---:|---:|---:|"]
    for model in sorted({r["model"] for r in checked_repairs}):
        rs = [r for r in checked_repairs if r["model"] == model]
        lines.append(f"| {model} | {len(rs)} | {sum(r['improved_tests'] for r in rs)} | {sum(r['regressed_tests'] for r in rs)} |")
    lines += ["", "These are test-decision transitions per revision, not unique repaired rules or proof "
              "that feedback caused improvement. Operational request counts are in request_summary.csv; "
              "controlled candidate-specific request classification is available for converted fixed-vocabulary "
              "candidates in controlled_request_summary.csv; free-vocabulary candidates remain uncheckable. Answer correction "
              "and feedback-eligible correction are separate in answer_correction.csv; eligibility "
              "requires logged feedback on every subsequent reply. Neither is SHACL repair success.", "",
              "## Q4: operational own-SHACL versus gold agreement", "",
              "operational_agreement.csv gives both-pass, both-fail, false-alarm and false-accept counts "
              "for each model/variant/wording/condition. False alarms divide by checked Gold-valid RDF "
              "finals; false accepts divide by checked Gold-invalid RDF finals. Non-RDF and unchecked "
              "finals remain excluded with explicit counts. Own validation used the full answer while "
              "gold assignment scoring uses trusted facts, so disagreement alone is not a SHACL-defect "
              "label. controlled_agreement.csv additionally checks the identical trusted graph with the "
              "current own SHACL for fixed vocabulary. Request checks use the pre-request shapes, "
              "not a same-reply accepted revision. Free-vocabulary controlled checks require reviewed "
              "full-fact mapping and remain pending.", "",
              "| Model | Dataset | Variant | Scope | Gold-valid checked | Gold-invalid checked | False alarm | False accept |",
              "|---|---|---|---|---:|---:|---:|---:|"]
    for name, scope in (("operational_agreement.csv", "operational"), ("controlled_agreement.csv", "controlled")):
        for key, cohort in group_rows(read_csv(output / name), ("dataset", "model", "variant", "shape_run")):
            valid = sum(int(r["gold_valid_checked"]) for r in cohort)
            invalid = sum(int(r["gold_invalid_checked"]) for r in cohort)
            alarms = sum(int(r["false_alarm"]) for r in cohort)
            accepts = sum(int(r["false_accept"]) for r in cohort)
            lines.append(f"| {key['model']} | {key['dataset']} | {key['variant']} | {scope} | "
                         f"{valid} | {invalid} | {fmt(ratio(alarms, valid))} | {fmt(ratio(accepts, invalid))} |")
    lines += ["", "The agreement table pools available wordings within each listed condition; "
              "denominators are summed before computing rates. Wordings are correlated. "
              "Per-wording counts and all uncheckable cases remain in CSV."]
    lines += ["",
              "## Rule violations and retained failures", "",
              "rule_violation_summary.csv reports Rules 2-7 with actual checked denominators, distinct "
              "generated-round/final counts, and overall/feedback-eligible correction. Reused answers "
              "on revision-only replies and final-selection copies do not add generated-round counts. "
              "Rule 8 decisions are separate in rule8_decisions.csv. Rules 1/9 fact reproduction require "
              "a supplementary full-answer view, not these trusted-fact assignment scores. The table "
              "shows the leading round-level rule per condition across available wordings; ties retain "
              "the lowest rule ID. This is descriptive and is not an independence assumption.", "",
              "| Dataset | Model | Variant | Leading rule | Round violations / checked | Final violations / checked |",
              "|---|---|---|---:|---:|---:|"]
    ranking = read_csv(output / "rule_ranking.csv")
    for key, values in group_rows(ranking, ("dataset", "model", "variant", "shape_run")):
        available = [r for r in values if r["round_violation_rate"] is not None]
        if available:
            top = max(available, key=lambda r: (float(r["round_violation_rate"]), -int(r["rule_id"])))
            label = top['rule_id'] if int(top['round_violations']) else "None (no observed violations)"
            lines.append(f"| {key['dataset']} | {key['model']} | {key['variant']} | {label} | "
                         f"{top['round_violations']}/{top['round_checked']} | {top['final_violations']}/{top['final_checked']} |")
    lines += ["",
              "| Final status | Count |", "|---|---:|"]
    lines += [f"| {status} | {count} |" for status, count in sorted(manifest["final_statuses"].items())]
    pending_count = sum(r["task_correct"] is None for r in finals)
    lines += ["", f"Task evaluation has {pending_count} pending final answers. PV2c identity matching now "
              "reuses anonymous_book_facts after explicit profile translation; unmatched, missing, extra "
              "or changed profiles are failures, not repaired assignments. Free profile mappings have "
              "their own scoped evidence review, separate from the earlier placement review. "
              "case_metrics.csv and connected/gold_details.jsonl preserve failures. "
              "All difficulties are Hard; difficulty effects and independent-repeat variability cannot "
              "be estimated. No CQA score or new mapping reliability experiment is included.", "",
              "## PV2c completion and previous results", "",
              "The earlier snapshot skipped all PV2c RDF candidates before parsing. This snapshot "
              "independently checks those saved answers, including their round history, without "
              "generation calls. Original experimental verdicts are comparison evidence and do not "
              "replace the new checks. The non-PV2c scores/evidence remain unchanged. "
              "[pending_resolution.csv](../pending_resolution.csv) records every formerly pending final "
              "and its new status, plus the original scorer's verdict where available. The prior "
              "evaluation directory remains intact. Full-fact controlled checks for free naming are "
              "still a separate limitation; that does not make its answer-quality scores pending.", "",
              ]
    resolution_path = output.parent / "pending_resolution.csv"
    if resolution_path.exists():
        resolution = read_csv(resolution_path)
        lines += ["", "| Formerly pending scope | Gold pass | Identity/count failure | Still pending |",
                  "|---|---:|---:|---:|"]
        for root, naming in (("results_ac_self", "fixed"), ("results_ac_self_free", "free")):
            subset = [r for r in resolution if r["episode_id"].split("/")[1] == root]
            lines.append(f"| {naming} | {sum(r['new_status'] == 'gold_pass' for r in subset)} | "
                         f"{sum(r['new_status'] == 'identity_failure' for r in subset)} | "
                         f"{sum(r['new_task_correct'] is None for r in subset)} |")
        lines += ["", "All 58 fixed outcomes match their original saved task verdicts. The 20 free cases "
                  "had no saved Gold verdict. The five failures omit a required normal book: Optics "
                  "in hard_014 (three cases), or InorganicChemistry in hard_016 (two cases). "
                  "They remain failures rather than becoming invented books or assignments."]
    lines += ["", "## Mapping provenance", "",
              f"The connected run resolved {len(mappings)} mapping cache keys, with {overrides} separately "
              "reviewed override(s). Call C uses qwen3.5-122b at temperature 0; this run reuses cached "
              "mappings and makes no live requests. Placement-scoped reviews do not certify every "
              "ontology correspondence. An override preserves the original failed response and is "
              "not counted as unaided LLM success. See connected/mapping_registry.json and the separate "
              "mapping cache. PV2c profile evidence additionally reviews Book, bookTopic, bookSize, "
              "isRare, series, storedOn and size values against the saved source ontology; it does not "
              "approve full ontology equivalence. Fixed vocabulary uses identity mapping. normalization_summary.csv counts "
              "final RDF candidates entering conversion, including parse/mapping/identity failures and "
              "pending cases. UNSOLVABLE and missing answers are separate. A converted wrong placement "
              "is a conversion success and an answer failure.", "",
              "## Files and commands", "",
              "- [Connected evidence](../connected/REPORT.md), including per-answer/per-final CSVs and Gold graphs.",
              "- [Answer scores](answer_summary.csv) and [all-wording descriptive scores](answer_summary_all_wordings.csv).",
              "- [Matched comparisons](paired_comparisons.csv), [costs](cost_summary.csv) and [agreement](operational_agreement.csv).",
              "- [Controlled agreement](controlled_agreement.csv) and [controlled requests](controlled_request_summary.csv).",
              "- [Independent SHACL tests](shacl_test_results.csv), [per-rule SHACL quality](shacl_rule_quality.csv) and [repairs](revision_heldout_comparison.csv).",
              "- [Rule diagnostics](rule_violation_summary.csv), [decision errors](rule8_decisions.csv), [case ledger](case_metrics.csv).", "",
              "From the repository root, use new/empty output directories:", "", "```bash",
              "python -m evaluation.evaluation_pipeline --source-ref " + run["source_commit"] + " \\",
              "  --results " + " ".join(run["result_roots"]) + " \\",
              "  --mapping-cache evaluation/results/connected_evaluation_2026-12-09/mapping_cache \\",
              "  --output /tmp/latest-connected", "",
              "python -m evaluation.analyze_saved_evaluation \\",
              "  --connected /tmp/latest-connected --output /tmp/latest-analysis", "```", "",
              "Do not add --generate-missing or --run-loop2-model for this offline replay."]
    (output / "REPORT.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--connected", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--tables-only", action="store_true", help="Write reusable tables without the historical report narrative")
    args = parser.parse_args()
    run = json.loads((args.connected / "run.json").read_text())
    if not run["source_commit"]:
        parser.error("A pinned source_commit is required")
    if args.output.exists() and any(args.output.iterdir()):
        parser.error("Output must be new or empty")
    args.output.mkdir(parents=True, exist_ok=True)
    with source_tree(None, run["source_commit"], run["result_roots"]) as (source, _):
        analyze(source, args.connected, args.output, report=not args.tables_only)


if __name__ == "__main__":
    main()
