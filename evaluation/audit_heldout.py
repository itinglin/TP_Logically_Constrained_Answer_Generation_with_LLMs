"""Audit the saved held-out Gold ledgers and replay exceptional finals offline."""

import argparse
import csv
import json
from collections import Counter, defaultdict
from pathlib import Path
from tempfile import TemporaryDirectory

from evaluation.analyze_saved_evaluation import agreement, answer_metrics, group_rows, ratio, read_csv
from evaluation.evaluation_pipeline import ROOT, main as replay
from evaluation.rule_violation_analysis import decode_rules, rule_ids
from loop_pipeline.answer_loop.problems import ProblemCase
from loop_pipeline.loop_checker import claims_unsolvable

RESULTS = ROOT / "evaluation/results"
SOURCES = ("heldout_short_run3_2026-12-15", "heldout_step2_verbalizer_2026-12-16",
           "heldout_step3_thinkingJ_2026-12-16", "heldout_hardest_step1_2026-12-16",
           "heldout_hardest_step2_2026-12-16")
FIELDS = ("validation_status", "task_correct", "gold_conforms", "checked_rule_ids", "violated_rule_ids",
          "expected_solvable", "model", "variant", "wording", "problem_id", "problem_tier", "is_new_answer")
RULES = {2: "Exactly one shelf", 3: "Compatible topics", 4: "Shelf capacity", 5: "Large books",
         6: "Rare books", 7: "Series together and exclusive"}


def save(path, rows):
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def signature(row):
    return tuple(row.get(field) if row.get(field) != "" else None for field in FIELDS)


def load_ledger(folder):
    """Require matching per-answer, per-final and explicit Gold violation records."""
    episodes = defaultdict(list)
    with (folder / "gold_details.jsonl").open(encoding="utf-8") as handle:
        for line, row in zip(handle, read_csv(folder / "per_answer_results.csv"), strict=True):
            detail = json.loads(line)
            key = row["episode_id"]
            if (signature(row) != signature(detail) or key != detail["episode_id"] or
                    row["event"] != detail["event"] or str(row.get("round_id")) != str(detail.get("round_id"))):
                raise ValueError(f"Gold detail mismatch: {key}")
            checked = decode_rules(row.get("checked_rule_ids") or "")
            bad = decode_rules(row.get("violated_rule_ids") or "")
            issues = (detail.get("details") or {}).get("violations", [])
            if row.get("gold_conforms") is not None:
                if (checked != set(RULES) or bad != rule_ids(issues) or bool(issues) == row["gold_conforms"]
                        or any(not rule_ids([issue]) for issue in issues)):
                    raise ValueError(f"Unmatched Gold rule evidence: {key}")
            elif checked or bad:
                raise ValueError(f"Unchecked RDF has rule labels: {key}")
            episodes[key].append(row)
    finals = read_csv(folder / "per_final_results.csv")
    if len(finals) != len(episodes) or {row["episode_id"] for row in finals} != set(episodes):
        raise ValueError(f"Incomplete finals: {folder}")
    for final in finals:
        rows = episodes[final["episode_id"]]
        if [row["event"] for row in rows] != ["reply"] * (len(rows)-1) + ["final"] or signature(rows[-1]) != signature(final):
            raise ValueError(f"Conflicting final: {final['episode_id']}")
    return episodes


def recheck(episodes, folder):
    selected = sorted(key for key, rows in episodes.items() if rows[-1]["validation_status"] not in
                      ("gold_pass", "unsolvable_correct", "unsolvable_incorrect"))
    if not selected:
        return []
    if not folder.exists():
        replay(["--source-root", str(ROOT), "--results", *selected, "--reuse-equivalent-ontology-mappings",
                "--output", str(folder)])
    checked = load_ledger(folder)
    if set(checked) != set(selected):
        raise ValueError("Replay must cover exactly the exceptional episodes")
    changes = []
    for key, rows in checked.items():
        original = episodes[key]
        before, after = original[-1]["validation_status"], rows[-1]["validation_status"]
        if [signature(row) for row in original] != [signature(row) for row in rows]:
            if (before, after) != ("input_error", "missing_answer"):
                raise ValueError(f"Unexpected replay difference: {key}")
            episodes[key] = rows
        changes.append(dict(episode_id=key, saved_status=before, replay_status=after,
                            saved_correct=original[-1]["task_correct"], replay_correct=rows[-1]["task_correct"],
                            violated_rule_ids=rows[-1].get("violated_rule_ids")))
    return changes


def condition(meta):
    if meta["shape_model"] == "gold":
        return "gold_" + meta["answer_content"]
    if meta["shape_run"] == "run3":
        return "exploratory_own_J_run3"
    if meta["model"] != meta["shape_model"]:
        if meta["shape_model"] != "qwen3.8-27b-thinking" or not meta.get("verbalizer_model"):
            raise ValueError("Unknown transferred bundle setting")
        return "thinking_J_verbalizer"
    return "own_J_verbalizer" if meta.get("verbalizer_model") else "own_J"


def inventory(episodes):
    raw = {path.parent.relative_to(ROOT).as_posix() for path in (ROOT / "loop_pipeline/results_bundle").rglob("result.json")}
    if raw != set(episodes):
        raise ValueError(f"Unscored or stale episodes: {sorted(raw ^ set(episodes))[:5]}")
    tiers = {row["case_id"]: row["tier"] for row in read_csv(ROOT / "Problem_instance_generator/generated_data/heldout_instances.csv")}
    rules = (ROOT / "loop_pipeline/pipeline_input/rules_hard.txt").read_text(encoding="utf-8")
    ids = sorted({rows[-1]["problem_id"] for rows in episodes.values()})
    cases = {(case.case_id, case.variant): case for case in ProblemCase.load("Hard", ids, ["pv1", "pv2a", "pv3b"], rules)}
    finals = []
    for key, rows in sorted(episodes.items()):
        folder = ROOT / key
        final = rows[-1]
        meta = json.loads((folder / "result.json").read_text(encoding="utf-8"))
        stats = [json.loads(line) for line in (folder / "stats.jsonl").read_text(encoding="utf-8").splitlines() if line.strip()]
        case = cases[meta["case_id"], meta["variant"]]
        if (case.text.strip() != (folder / "problem.txt").read_text(encoding="utf-8").strip()
                or case.expected_solvable != meta["expected_solvable"] or final["expected_solvable"] != case.expected_solvable
                or final["problem_tier"] != tiers[case.case_id] or final["problem_id"] != case.case_id
                or final["wording"] != case.variant or final["variant"] != meta["loop2_variant"]
                or any(final[field] != meta[field] for field in ("model", "shape_model", "shape_run"))):
            raise ValueError(f"Problem or condition mismatch: {key}")
        numbers = list(range(1, meta["rounds"] + 1))
        if [item["round"] for item in stats] != numbers or [int(row["round_id"]) for row in rows[:-1]] != numbers:
            raise ValueError(f"Incomplete history: {key}")
        claim = claims_unsolvable(meta["answer"])
        if (claim != final["validation_status"].startswith("unsolvable_") or
                final["task_correct"] != (not case.expected_solvable if claim else
                                          case.expected_solvable and final["gold_conforms"] is True)):
            raise ValueError(f"Final outcome mismatch: {key}")
        for row in rows:
            row["checked"] = decode_rules(row.get("checked_rule_ids") or "")
            row["bad"] = decode_rules(row.get("violated_rule_ids") or "")
        generated = [row for row in rows[:-1] if row["is_new_answer"]]
        later = stats[int(generated[0]["round_id"]):] if generated else []
        final.update(setting=condition(meta), arm=final["variant"] + ("+V" if meta.get("verbalizer_model") else ""),
                     generated=generated, replies=len(stats), feedback=bool(later) and all(item.get("feedback_received") for item in later),
                     reached_shacl=any(row["loop_validation_stage"] == "shacl_checked" for row in generated))
        finals.append(final)
    return finals


def rule_metrics(finals, rule):
    rounds = [row for final in finals for row in final["generated"] if rule in row["checked"]]
    checked = [final for final in finals if rule in final["checked"]]
    initial = [final for final in finals if final["generated"] and rule in final["generated"][0]["bad"]]
    paired = [final for final in initial if rule in final["checked"]]
    feedback = [final for final in paired if final["feedback"]]
    fixed = sum(rule not in final["bad"] for final in paired)
    fixed_feedback = sum(rule not in final["bad"] for final in feedback)
    bad_rounds = sum(rule in row["bad"] for row in rounds)
    bad_finals = sum(rule in row["bad"] for row in checked)
    return dict(rule_id=rule, rule=RULES[rule], round_checked=len(rounds), round_violations=bad_rounds,
                round_rate=ratio(bad_rounds, len(rounds)), final_checked=len(checked), final_violations=bad_finals,
                final_rate=ratio(bad_finals, len(checked)), final_bad_solvable=sum(rule in row["bad"] and row["expected_solvable"] for row in checked),
                initially_violated=len(initial), final_not_checked=len(initial)-len(paired), paired=len(paired),
                corrected=fixed, still_violated=len(paired)-fixed, correction_rate=ratio(fixed, len(paired)),
                feedback_eligible=len(feedback), feedback_corrected=fixed_feedback,
                feedback_correction_rate=ratio(fixed_feedback, len(feedback)))


def summarize(finals):
    statuses = Counter(row["validation_status"] for row in finals)
    false_claims = [row for row in finals if row["validation_status"] == "unsolvable_incorrect"]
    no_claim = [row for row in finals if not row["expected_solvable"] and row["validation_status"] != "unsolvable_correct"]
    metrics = answer_metrics(finals)
    return {**metrics, "correct": sum(row["task_correct"] is True for row in finals),
            "false_unsolvable": len(false_claims), "false_unsolvable_rate": ratio(len(false_claims), metrics["solvable_checked"]),
            "false_unsolvable_never_reached_shacl": sum(not row["reached_shacl"] for row in false_claims),
            "no_correct_claim_on_unsolvable": len(no_claim), "rdf_on_unsolvable": sum(bool(row["checked"]) for row in no_claim),
            "gold_violations": statuses["gold_violations"], "parse_failure": statuses["parse_failure"],
            "missing_answer": statuses["missing_answer"], "replies": sum(row["replies"] for row in finals),
            "new_answer_events": sum(len(row["generated"]) for row in finals)}


def tables(finals, output):
    scores, rules, verdicts = [], [], []
    for fields in [("setting",), ("setting", "problem_tier"), ("setting", "model", "arm"),
                   ("setting", "model", "arm", "problem_tier"), ("setting", "model", "arm", "problem_tier", "wording")]:
        for group, values in group_rows(finals, fields):
            key = {field: group.get(field, "all") for field in ("setting", "model", "arm", "problem_tier", "wording")}
            scores.append({**key, **summarize(values)})
            rules.extend({**key, **rule_metrics(values, rule)} for rule in RULES)
            for scope, rows in [("final", values), ("round", [row for item in values for row in item["generated"]])]:
                counts = agreement([{"loop_conforms": row.get("own_shacl_conforms"), "gold_conforms": row["gold_conforms"]} for row in rows])
                verdicts.append({**key, "scope": scope, **counts})
    save(output / "scores.csv", scores)
    save(output / "rules.csv", rules)
    save(output / "shacl_agreement.csv", verdicts)
    columns = ("setting", "model", "arm", "problem_tier", "problem_id", "wording", "expected_solvable", "episode_id")
    errors = []
    for final in finals:
        for row in [*final["generated"], final]:
            if row["task_correct"] is not True:
                errors.append({**{field: final[field] for field in columns},
                               **{field: row.get(field) for field in ("event", "round_id", "validation_status", "violated_rule_ids",
                                                                     "loop_validation_stage", "own_shacl_conforms", "gold_conforms")}})
    save(output / "errors.csv", errors)
    counts = []
    for fields in [(), ("problem_tier",), ("problem_tier", "problem_id")]:
        for group, values in group_rows(finals, fields):
            totals = summarize(values)
            counts.append({"problem_tier": group.get("problem_tier", "all"), "problem_id": group.get("problem_id", "all"),
                           **{name: totals[name] for name in ("attempts", "correct", "pending", "solvable_checked", "unsolvable_checked",
                              "false_unsolvable", "false_unsolvable_never_reached_shacl", "rdf_on_unsolvable", "gold_violations",
                              "parse_failure", "missing_answer", "replies", "new_answer_events")},
                           "round_rdf_checked": sum(bool(row["checked"]) for final in values for row in final["generated"]),
                           "final_rdf_checked": sum(bool(final["checked"]) for final in values),
                           **{f"{scope}_R{rule}": sum(rule in row["bad"] for final in values for row in
                              (final["generated"] if scope == "round" else [final])) for scope in ("round", "final") for rule in RULES}})
    save(output / "inventory.csv", counts)


def historical(output):
    """Keep the old selection panel and fixed Gold-gate runs outside held-out scores."""
    old = read_csv(RESULTS / "evaluation_2026-12-13_latest/per_final_results.csv")
    for row in read_csv(RESULTS / "loop2_rule_violations_6e973a4/per_answer_results.csv"):
        if row["is_final"] == "1" and row["evaluation_view"] == "trusted_decisions":
            old.append({**row, "dataset": "results_ac", "episode_id": "loop_pipeline/results_ac/" + row["episode_id"],
                        "task_correct": row["saved_final_outcome"] in ("solved", "unsolvable_correct")})
    raw = {path.parent.relative_to(ROOT).as_posix() for path in (ROOT / "loop_pipeline").glob("results*/**/result.json")
           if "results_bundle" not in path.parts}
    ids = {row["episode_id"] for row in old}
    if len(ids) != len(old) or raw - ids:
        raise ValueError("Duplicate or uncovered historical episode")
    summary = []
    for group, values in group_rows(old, ("dataset", "model", "variant", "shape_model", "condition")):
        summary.append({**group, "in_current_tree": sum(row["episode_id"] in raw for row in values),
                        **answer_metrics(values), "correct": sum(row["task_correct"] is True for row in values),
                        "false_unsolvable": sum(row["validation_status"] == "unsolvable_incorrect" for row in values),
                        "rdf_checked": sum(bool(decode_rules(row["checked_rule_ids"] or "") & set(RULES)) for row in values),
                        **{f"rule_{rule}": sum(rule in decode_rules(row["violated_rule_ids"] or "") for row in values) for rule in RULES}})
    save(output / "historical.csv", summary)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--recheck", type=Path, help="Use an existing exceptional-case replay, or create it here")
    args = parser.parse_args()
    episodes = {}
    for source in SOURCES:
        for path in sorted((RESULTS / source).rglob("per_final_results.csv")):
            batch = load_ledger(path.parent)
            if episodes.keys() & batch.keys():
                raise ValueError(f"Duplicate episodes in {path}")
            episodes.update(batch)
    with TemporaryDirectory() as temporary:
        changes = recheck(episodes, args.recheck or Path(temporary) / "replay")
    finals = inventory(episodes)
    args.output.mkdir(parents=True, exist_ok=True)
    if changes:
        save(args.output / "recheck.csv", changes)
    tables(finals, args.output)
    historical(args.output)
    print(len(finals), "held-out finals;", len({row['problem_id'] for row in finals}), "problems;",
          len({Path(key).parent for key in episodes}), "run folders")


if __name__ == "__main__":
    main()
