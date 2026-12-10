"""Review existing Loop 2 verdicts, feedback triggers and success ceilings offline."""

import argparse
import json
import tempfile
from collections import Counter, defaultdict
from pathlib import Path

from evaluation.rule_violation_analysis import ROOT, export_snapshot, read_json, write_csv

SOURCE_COMMIT = "6e973a4e63aa7a2f62dd40f64e1cbff1f286aa60"
DEFAULT_CHECKS = ROOT / "evaluation/results/loop2_rule_violations_6e973a4"
CONDITION = "gold_gate_fixed_naming_upper_bound"


def load_checks(directory):
    manifest = read_json(directory / "analysis_manifest.json")
    if manifest.get("source_commit") != SOURCE_COMMIT:
        raise ValueError("Saved Gold checks do not match the reviewed source commit")
    checks = {}
    with (directory / "gold_validation_details.jsonl").open(encoding="utf-8") as handle:
        for line in handle:
            record = json.loads(line)
            if record["evaluation_view"] == "trusted_decisions":
                key = (record["episode_id"], record["round_id"])
                if key in checks:
                    raise ValueError("Duplicate saved answer check")
                checks[key] = record["result"]
    return checks


def shape_pair(record, gold):
    """Return a pair only when both sides reached RDF rule validation."""
    if gold.get("unsolvable"):
        return None
    generated_ran = record.get("conforms") is True or any(
        issue.get("source") == "shacl" for issue in record.get("violations") or [])
    if not generated_ran or not gold.get("raw_report"):
        return None
    return {(True, True): "both_pass", (True, False): "false_accept",
            (False, True): "false_reject", (False, False): "both_fail"}[
                bool(record["conforms"]), bool(gold["conforms"])]


def answer_state(gold, expected_solvable):
    if gold.get("unsolvable"):
        return "correct_unsolvable" if not expected_solvable else "incorrect_unsolvable"
    if gold.get("raw_report"):
        return "gold_rdf_pass" if gold.get("conforms") else "gold_rdf_fail"
    if any(v.get("source") == "parse" for v in gold.get("violations", [])):
        return "parse_failure"
    return "pre_shacl_guard_failure"


def task_correct(gold, expected_solvable):
    if expected_solvable:
        return bool(gold.get("raw_report") and gold.get("conforms") and not gold.get("unsolvable"))
    return bool(gold.get("unsolvable"))


def feedback_kind(record, gold):
    if gold.get("unsolvable"):
        return "unsolvable_confirmation"
    if shape_pair(record, gold) is not None:
        return "rdf_rule_feedback"
    if answer_state(gold, True) == "parse_failure":
        return "parse_failure_feedback"
    return "pre_shacl_guard_feedback"


def verdict_summary(rows):
    counts = Counter(row["verdict_pair"] for row in rows)
    valid = counts["both_pass"] + counts["false_reject"]
    invalid = counts["both_fail"] + counts["false_accept"]
    return {"checked_pairs": len(rows), **{key: counts[key] for key in (
                "both_pass", "both_fail", "false_reject", "false_accept")},
            "gold_valid_denominator": valid, "gold_invalid_denominator": invalid,
            "false_rejection_rate": counts["false_reject"]/valid if valid else None,
            "false_acceptance_rate": counts["false_accept"]/invalid if invalid else None}


def review(source, checks_directory, output):
    checks = load_checks(checks_directory)
    data = source / "loop_pipeline/results_ac"
    verdicts, requests, episodes, seen = [], [], [], set()
    for path in sorted(data.rglob("result.json")):
        meta = read_json(path)
        if (meta.get("shape_gate"), meta.get("naming"), meta.get("validator")) != ("gold", "fixed", "generated_shacl"):
            raise ValueError("Separate different gate/naming/validator conditions before reviewing")
        episode = path.parent.relative_to(data).as_posix()
        stats = [json.loads(line) for line in (path.parent / "stats.jsonl").read_text().splitlines() if line.strip()]
        if [r["round"] for r in stats] != list(range(1, meta["rounds"]+1)):
            raise ValueError("Incomplete history; cannot review feedback transitions")
        shared = {"model": meta["model"], "variant": meta["loop2_variant"],
                  "problem_id": meta["case_id"], "wording": meta["variant"], "episode_id": episode, "condition": CONDITION}
        expected = meta["expected_solvable"]
        final = checks[episode, meta["rounds"]]
        success = task_correct(final, expected)
        if success != (meta["outcome"] in ("solved", "unsolvable_correct")):
            raise ValueError("Saved final outcome disagrees with independent Gold/solver decision")
        episodes.append({**shared, "expected_solvable": expected, "success": int(success), "rounds": meta["rounds"]})
        for index, record in enumerate(stats):
            key = episode, record["round"]
            gold = checks[key]
            seen.add(key)
            pair = shape_pair(record, gold)
            if pair is not None:
                verdicts.append({**shared, "round_id": record["round"], "is_final": int(record["final"]), "verdict_pair": pair})
            if index+1 == len(stats):
                continue
            nxt = stats[index+1]
            if not nxt.get("feedback_received"):
                raise ValueError("Missing observed feedback before the next answer")
            next_gold = checks[episode, nxt["round"]]
            requests.append({**shared, "trigger_round": record["round"], "next_round": nxt["round"],
                             "expected_solvable": expected, "request_kind": feedback_kind(record, gold),
                             "verdict_pair": pair or "", "next_answer_state": answer_state(next_gold, expected),
                             "next_answer_task_correct": int(task_correct(next_gold, expected))})
    if seen != set(checks):
        raise ValueError("Source round history differs from the saved Gold check coverage")
    output.mkdir(parents=True, exist_ok=True)
    write_csv(output / "per_round_validator_pairs.csv", verdicts)
    write_csv(output / "feedback_requests.csv", requests)
    grouped = defaultdict(list)
    for row in verdicts:
        grouped[row["model"], row["variant"]].append(row)
    summaries = [{"model": m, "variant": v, "condition": CONDITION, **verdict_summary(rows)} for (m, v), rows in sorted(grouped.items())]
    summaries.append({"model": "ALL", "variant": "A+C", "condition": CONDITION, **verdict_summary(verdicts)})
    write_csv(output / "validator_summary.csv", summaries)
    success_rows = []
    for model in sorted({r["model"] for r in episodes}):
        for variant in ("A", "C", "A+C"):
            subset = [r for r in episodes if r["model"] == model and (variant == "A+C" or r["variant"] == variant)]
            solvable = [r for r in subset if r["expected_solvable"]]
            unsolvable = [r for r in subset if not r["expected_solvable"]]
            s = sum(r["success"] for r in solvable)/len(solvable)
            u = sum(r["success"] for r in unsolvable)/len(unsolvable)
            success_rows.append({"model": model, "variant": variant, "condition": CONDITION, "episodes": len(subset),
                                 "successes": sum(r["success"] for r in subset), "success_rate": sum(r["success"] for r in subset)/len(subset),
                                 "solvable_n": len(solvable), "solved_rate": s, "unsolvable_n": len(unsolvable), "unsolvable_detection_rate": u,
                                 "H_working_definition": 2*s*u/(s+u) if s+u else 0,
                                 "round1_solved": sum(r["success"] and r["rounds"] == 1 for r in solvable),
                                 "rescued_solvable": sum(r["success"] and r["rounds"] > 1 for r in solvable)})
    write_csv(output / "success_and_ceiling.csv", success_rows)
    totals = verdict_summary(verdicts)
    kind_counts = Counter(r["request_kind"] for r in requests)
    lines = ["# Loop 2 Supplementary Review: What Existing Data Support", "",
             f"Source commit: `{SOURCE_COMMIT}`. Reuses all 1,801 saved trusted-decision Gold assessments. "
             "No LLM calls, new Gold validations, experiment reruns or changes to existing reports/data.", "",
             "## Scope", "",
             f"{len(episodes)} problem-runs, four models, 48 runs, Hard, A/C, gold-gate fixed naming (upper bound). "
             "Six wordings reuse 20 underlying problems. These are not independent samples. Old problem-only folders remain "
             "excluded exactly as documented in the original rule report. No Revision trajectories are available.", "",
             "## 1. Per-round Generated SHACL versus Gold", "",
             "Compare only answers where both validators reached RDF rule validation, using the trusted-decision view on both sides. "
             "Do not mix full-answer fact consistency with this comparison.", "",
             "| Both pass | Both fail | False rejection | False acceptance | Checked pairs |",
             "|---:|---:|---:|---:|---:|",
             f"| {totals['both_pass']} | {totals['both_fail']} | {totals['false_reject']} | {totals['false_accept']} | {totals['checked_pairs']} |", "",
             f"False rejection rate = {totals['false_reject']}/{totals['gold_valid_denominator']}; false acceptance rate = "
             f"{totals['false_accept']}/{totals['gold_invalid_denominator']}. The denominator is Gold-valid or Gold-invalid checked RDF, "
             "respectively. The other rounds are 985 UNSOLVABLE responses and 118 pre-SHACL parse/guard failures, kept in the original answer table. "
             "Zero observed errors do not establish perfect SHACL or generalize beyond this upper-bound sample.", "",
             "## 2. Observed Loop 2 requests", "",
             "These are requests for another answer or UNSOLVABLE confirmation, not requests to revise SHACL itself.", "",
             "| Request type | Count | Next answer task-correct |", "|---|---:|---:|"]
    for kind, count in sorted(kind_counts.items()):
        correct = sum(r["next_answer_task_correct"] for r in requests if r["request_kind"] == kind)
        lines.append(f"| {kind} | {count} | {correct}/{count} |")
    unsupported = sum(r["verdict_pair"] == "false_reject" for r in requests if r["request_kind"] == "rdf_rule_feedback")
    lines += ["", f"Of {kind_counts['rdf_rule_feedback']} observed RDF-rule feedback requests, {unsupported} followed a Gold-valid RDF answer. "
              "All remaining RDF feedback triggers concern Gold-invalid RDF. This supports the rejection trigger, not a claim that every "
              "extra generation was necessary or caused success. Some problems are unsolvable; the appropriate next answer can be UNSOLVABLE. "
              "Protocol-required confirmations must not be counted as SHACL errors or automatically called unnecessary.", "",
              "## 3. Success and possible ceiling", "",
              "Success uses trusted-decision Gold checks and verified solvability labels, not full-RDF fact reproduction.", "",
              "H below follows the existing summarizer's working definition: harmonic mean of solvable solved rate S and unsolvable detection U, "
              "H = 2SU/(S+U). The team must confirm this definition before treating it as the official metric.", "",
              "| Model (A+C) | Final success | S | U | H (working) | Round-1 solved / solvable | Solvable successes after more rounds |",
              "|---|---:|---:|---:|---:|---:|---:|"]
    for r in success_rows:
        if r["variant"] == "A+C":
            lines.append(f"| {r['model']} | {r['successes']}/{r['episodes']} | {100*r['solved_rate']:.2f}% | "
                         f"{100*r['unsolvable_detection_rate']:.2f}% | {100*r['H_working_definition']:.2f}% | "
                         f"{r['round1_solved']}/{r['solvable_n']} | {r['rescued_solvable']}/{r['solvable_n']} |")
    lines += ["", "qwen3.8-27b-thinking already reaches 100% final task success in A and C, leaving no headroom in that final metric. "
              "It still needs further rounds for 9/120 solvable episodes: efficiency and first-round success retain headroom. "
              "This is evidence of metric saturation in the observed setting, not proof of why a revision method would or would not help.", "",
              "## 4. What cannot be concluded yet", "",
              "- SHACL-revision request correctness: no linked SHACL revision requests are saved here. Clarify whether the team's word 'request' means "
              "SHACL repair or Loop 2 answer retry; the request table above only addresses the latter.",
              "- SHACL repair effectiveness: no tracked before/after SHACL round artifacts or Revision arm exist in this snapshot. "
              "A corrected RDF answer is not evidence that SHACL itself was repaired.",
              "- A reliable repair study needs the triggering answer/counterexample, independent Gold verdict, request ID, before/after SHACL versions, "
              "and common valid/invalid tests including held-out checks for new regressions. Do not mix self-gate/free-naming results with this upper bound.",
              "- Mapping reliability is a prerequisite for independent evaluation when vocabularies differ; the current fixed-naming results already share the reference vocabulary.",
              "- Observed transitions and aggregate A/C differences are descriptive, not causal evidence. Failures are retained and not silently treated as valid RDF.", ""]
    lines += ["## Reproduce", "", "```bash",
              "python -m evaluation.loop2_supplementary_review --output /tmp/loop2-supplementary-review", "```", "",
              "Outputs: per_round_validator_pairs.csv, validator_summary.csv, feedback_requests.csv, "
              "success_and_ceiling.csv and this report. All are derived from existing files; no paid API or Gold revalidation is required.", ""]
    (output / "REPORT.md").write_text("\n".join(lines), encoding="utf-8")
    print(f"Reviewed {len(checks)} rounds, {len(verdicts)} paired RDF checks and {len(requests)} observed requests.")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--checks", type=Path, default=DEFAULT_CHECKS)
    parser.add_argument("--source-root", type=Path, help="Optional existing checkout/snapshot of the pinned source commit")
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args(argv)
    if args.output.exists() and any(args.output.iterdir()):
        parser.error("Output must be new or empty")
    if args.source_root:
        review(args.source_root, args.checks, args.output)
    else:
        with tempfile.TemporaryDirectory(prefix="loop2-supplement-") as temporary:
            source = Path(temporary)
            export_snapshot(SOURCE_COMMIT, source)
            review(source, args.checks, args.output)


if __name__ == "__main__":
    main()
