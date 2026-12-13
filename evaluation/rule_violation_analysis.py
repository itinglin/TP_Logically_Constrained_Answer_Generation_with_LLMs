"""Analyze saved Sprint 2 answers with existing local Gold checks; no LLM calls."""

import argparse
import copy
import csv
import hashlib
import importlib
import io
import json
import re
import subprocess
import sys
import tarfile
import tempfile
from collections import Counter, defaultdict
from pathlib import Path
from types import SimpleNamespace

ROOT = Path(__file__).resolve().parents[1]
VIEWS = ("trusted_decisions", "full_answer")
SNAPSHOT_PATHS = [
    "loop_pipeline/results_ac", "loop_pipeline/answer_loop",
    "loop_pipeline/loop_checker.py", "loop_pipeline/answer_generation.py",
    "loop_pipeline/expected_graph.py", "loop_pipeline/instances.py", "loop_pipeline/verbalizer.py",
    "loop_pipeline/shacl.ttl", "loop_pipeline/pipeline_input", "Problem_instance_generator",
    "Problem Sets", "Shape synthesis loop/concepts_easy.json",
    "Shape synthesis loop/concepts_medium.json", "Shape synthesis loop/concepts_hard.json",
]


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def write_csv(path, rows):
    if not rows:
        path.write_text("", encoding="utf-8")
        return
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def rule_ids(violations):
    """Use explicit Gold labels only. The hierarchy alias is documented in Gold SHACL."""
    result = set()
    for issue in violations:
        label = issue.get("rule", "")
        match = re.fullmatch(r"Rule ([1-9])", label)
        if match:
            result.add(int(match[1]))
        elif label == "Topic Hierarchy Consistency":
            # problem:TopicHierarchyShape explicitly checks Rule 9, in Gold shacl.ttl.
            result.add(9)
    return result


def encode_rules(values):
    return ";".join(str(value) for value in sorted(values))


def decode_rules(value):
    return {int(part) for part in value.split(";") if part}


def solvability_decision(claims_unsolvable, expected_solvable):
    """Rule 8 is a solver-backed response decision, never an RDF shape violation."""
    if type(expected_solvable) is not bool:
        return None, "unknown_solvability"
    if claims_unsolvable:
        return expected_solvable, "incorrect_unsolvable" if expected_solvable else "correct_unsolvable"
    return not expected_solvable, "missing_unsolvable_claim" if not expected_solvable else "no_unsolvable_claim"


def classify_check(result, applicable, view, expected_solvable):
    """Record checked-rule coverage separately from failures and non-rule issues."""
    violations = result.get("violations", [])
    violated = rule_ids(violations)
    checked = set()
    rule8_error, rule8_status = solvability_decision(result.get("unsolvable", False), expected_solvable)
    if 8 in applicable and rule8_error is not None:
        checked.add(8)
        if rule8_error:
            violated.add(8)
    labels = sorted({v.get("rule", "") for v in violations})
    non_rule = [label for label in labels if not re.fullmatch(r"Rule [1-9]", label)
                and label != "Topic Hierarchy Consistency"]
    error = result.get("analysis_error", "")
    if result.get("unsolvable"):
        status = "unsolvable_unchecked" if rule8_error is None else ("unsolvable_incorrect" if rule8_error else "unsolvable_correct")
    elif any(v.get("source") == "parse" for v in violations):
        status, error = "parse_failure", "malformed_rdf"
    elif result.get("analysis_error"):
        status = error
    elif result.get("raw_report"):
        checked |= applicable - {8}
        if view == "trusted_decisions":
            # Topic facts/hierarchy come from the problem, not from the answer.
            checked -= {1, 9}
        status = "gold_violations" if violated - {8} else ("gold_non_rule_violations" if non_rule else "gold_pass")
        error = "non_rule_consistency" if non_rule else ""
    else:
        status, error = "given_facts_failure", "given_facts_or_identity"
    violated &= checked
    return {
        "validation_status": status, "violated_rule_ids": encode_rules(violated),
        "checked_rule_ids": encode_rules(checked), "error_type": error,
        "rule8_status": rule8_status, "gold_non_rule_labels": ";".join(non_rule),
    }


def summarize(rows, group_by=()):
    """Never merge evaluation views or experimental conditions."""
    required = ("evaluation_view", "condition")
    columns = tuple(dict.fromkeys((*required, *group_by)))
    groups = defaultdict(list)
    for row in rows:
        groups[tuple(row[name] for name in columns)].append(row)
    output = []
    for key, answers in sorted(groups.items()):
        episodes = defaultdict(list)
        for row in answers:
            episodes[row["episode_id"]].append(row)
        for rule in range(1, 10):
            checked = [r for r in answers if rule in decode_rules(r["checked_rule_ids"])]
            final = [r for r in checked if r["is_final"]]
            initially = eligible = corrected = remaining = no_final = 0
            feedback_eligible = feedback_corrected = feedback_remaining = 0
            for history in episodes.values():
                history = sorted(history, key=lambda r: r["round_id"])
                assessable = [r for r in history if rule in decode_rules(r["checked_rule_ids"])]
                if not assessable or rule not in decode_rules(assessable[0]["violated_rule_ids"]):
                    continue
                initially += 1
                first = assessable[0]
                last = next((r for r in reversed(history) if r["is_final"]), None)
                if last is None or rule not in decode_rules(last["checked_rule_ids"]):
                    no_final += 1
                    continue
                between = [r for r in history if first["round_id"] < r["round_id"] <= last["round_id"]]
                if not all(r["history_complete"] for r in history):
                    continue
                eligible += 1
                still = rule in decode_rules(last["violated_rule_ids"])
                remaining += still
                corrected += not still
                if between and all(r["feedback_received"] for r in between):
                    feedback_eligible += 1
                    feedback_corrected += not still
                    feedback_remaining += still
            final_bad = sum(rule in decode_rules(r["violated_rule_ids"]) for r in final)
            output.append({
                **dict(zip(columns, key)), "rule_id": rule,
                "all_answer_count": len(answers), "all_final_answer_count": sum(r["is_final"] for r in answers),
                "round_level_violation_count": sum(rule in decode_rules(r["violated_rule_ids"]) for r in checked),
                "checked_answer_count": len(checked), "final_violation_count": final_bad,
                "final_checked_count": len(final), "final_violation_rate": final_bad/len(final) if final else None,
                "initially_violated": initially, "correction_eligible_count": eligible,
                "successfully_corrected": corrected, "still_violated_in_final": remaining,
                "initially_violated_without_checked_final": no_final,
                "correction_rate": corrected/eligible if eligible else None,
                "feedback_eligible_count": feedback_eligible,
                "feedback_successfully_corrected": feedback_corrected,
                "feedback_still_violated": feedback_remaining,
                "feedback_correction_rate": feedback_corrected/feedback_eligible if feedback_eligible else None,
            })
    return output


class GoldAdapter:
    """Reuse the source revision's parser, problem loader and Sprint 1 Gold checks."""

    def __init__(self, source_root):
        self.root = source_root.resolve()
        sys.path.insert(0, str(self.root))
        self.lc = importlib.import_module("loop_pipeline.loop_checker")
        self.checking = importlib.import_module("loop_pipeline.answer_loop.checking")
        self.problems = importlib.import_module("loop_pipeline.answer_loop.problems")
        self.vocabulary = importlib.import_module("loop_pipeline.answer_loop.vocabulary")
        for module in (self.lc, self.checking, self.problems):
            if not Path(module.__file__).resolve().is_relative_to(self.root):
                raise ValueError("Wrong pipeline module already imported; run analysis in a fresh Python process")
        self.cases, self.cache = {}, {}
        self.cache_hits = 0
        ontology = self.lc.load_graph(self.checking.GOLD_ONTOLOGY)
        self.schema_terms = {s for s, t in ontology.subject_objects(self.lc.RDF.type)
                             if str(t).endswith(("#Class", "#ObjectProperty", "#DatatypeProperty"))}

    def case(self, meta, saved_text):
        key = (meta["difficulty"], meta["case_id"], meta["variant"])
        rules_path = self.root / "loop_pipeline/pipeline_input" / f"rules_{key[0].lower()}.txt"
        rules = rules_path.read_text(encoding="utf-8")
        if key not in self.cases:
            self.cases[key] = self.problems.ProblemCase.load(key[0], [key[1]], [key[2]], rules)[0]
        case = self.cases[key]
        if case.text.strip() != saved_text.strip():
            raise ValueError("Saved problem text differs from the original case used by the checker")
        if case.expected_solvable != meta["expected_solvable"]:
            raise ValueError("Saved solvability label disagrees with the exact solver")
        applicable = {int(n) for n in re.findall(r"^#+\s*(\d+)\.", rules, re.MULTILINE)}
        if not applicable or not applicable <= set(range(1, 10)):
            raise ValueError("Cannot establish rule applicability from the difficulty rules file")
        return case, applicable

    def checker(self, meta, case):
        if meta.get("naming") != "fixed" or meta.get("mapping_source") != "none":
            raise ValueError("This analyzer requires fixed reference naming; free naming needs a reviewed mapping")
        bundle = SimpleNamespace(mapping_source="none", vocabulary=self.vocabulary.Vocabulary(self.lc.EX, {}))
        return self.checking.AnswerChecker(bundle, case)

    def shape_check(self, graph):
        key = frozenset(graph)
        if key not in self.cache:
            # Existing Gold rule shapes only. Consistency is handled by the existing
            # compare_with_problem in full_answer; trusted_decisions supplies true facts.
            self.cache[key] = self.lc.shacl_check(graph, self.checking.GOLD_SHACL,
                                                 self.checking.GOLD_ONTOLOGY, consistency="python")
        else:
            self.cache_hits += 1
        return copy.deepcopy(self.cache[key])

    def evaluate(self, checker, answer):
        graph, result, vocabulary = checker._parse(answer)
        if graph is None:
            return {view: copy.deepcopy(result) for view in VIEWS}
        # A foreign/undeclared schema term cannot silently become a Rule 2 failure.
        builtins = ("http://www.w3.org/",)
        from rdflib import URIRef

        unknown = {p for _, p, _ in graph if isinstance(p, URIRef)
                   and not str(p).startswith(builtins) and p not in self.schema_terms}
        unknown |= {o for _, p, o in graph if p == self.lc.RDF.type and isinstance(o, URIRef)
                    and not str(o).startswith(builtins) and o not in self.schema_terms}
        if unknown:
            result["analysis_error"] = "vocabulary_mismatch"
            result["unknown_schema_uris"] = sorted(map(str, unknown))
            return {view: copy.deepcopy(result) for view in VIEWS}
        results = {}
        for view in VIEWS:
            current = copy.deepcopy(result)
            try:
                if view == "trusted_decisions":
                    data, facts, issues = checker._decision_graph(graph, vocabulary)
                else:
                    data = vocabulary.translate(graph, to_gold=True)
                    facts, issues = checker.case.facts, []
                    if checker.anonymous:
                        facts, issues = self.checking.anonymous_book_facts(data, facts)
                if issues:
                    current["violations"] = [self.lc.violation("compare", "Given facts", None, message) for message in issues]
                else:
                    violations, report = self.shape_check(data)
                    if view == "full_answer":
                        violations = self.lc.compare_with_problem(data, facts) + violations
                    current.update(violations=violations, raw_report=report, conforms=not violations)
            except Exception as exc:
                current.update(analysis_error="gold_check_error", exception=f"{type(exc).__name__}: {exc}")
            results[view] = current
        return results


def collect(source_root, output, provenance):
    data_root = source_root / "loop_pipeline/results_ac"
    if not data_root.is_dir():
        raise ValueError(f"Missing input directory: {data_root}")
    tools = GoldAdapter(source_root)
    rows, inventory, exclusions = [], [], []
    problem_folders = sorted(p.parent for p in data_root.rglob("problem.txt"))
    result_folders = {p.parent for p in data_root.rglob("result.json")}
    for folder in problem_folders:
        if folder not in result_folders:
            exclusions.append({"path": folder.relative_to(source_root).as_posix(),
                               "reason": "problem_only_no_result_or_round_metadata", "answer_count": 0})
    details = (output / "gold_validation_details.jsonl").open("w", encoding="utf-8")
    try:
        for index, folder in enumerate(sorted(result_folders), 1):
            relative = folder.relative_to(data_root)
            meta = read_json(folder / "result.json")
            records = [json.loads(line) for line in (folder / "stats.jsonl").read_text(encoding="utf-8").splitlines() if line.strip()] if (folder / "stats.jsonl").exists() else []
            run_id = relative.parts[1] if len(relative.parts) > 2 else ""
            known_rounds = {r["round"]: r for r in records}
            final_round = meta.get("rounds")
            if type(final_round) is not int or final_round < 1:
                raise ValueError(f"Missing explicit final round: {relative}")
            complete = (len(known_rounds) == len(records) == final_round
                        and set(known_rounds) == set(range(1, final_round + 1))
                        and sum(r.get("final") is True for r in records) == 1
                        and known_rounds.get(final_round, {}).get("final") is True
                        and all((folder / r["answer_file"]).is_file() for r in records))
            input_error = ""
            last_record = known_rounds.get(final_round, {})
            last_path = folder / last_record["answer_file"] if last_record.get("answer_file") else None
            if last_path and last_path.is_file() and last_path.read_text(encoding="utf-8") != meta.get("answer"):
                complete = False
                input_error = "Final round file differs from result.json answer"
            case = checker = None
            applicable = set()
            try:
                case, applicable = tools.case(meta, (folder / "problem.txt").read_text(encoding="utf-8"))
                checker = tools.checker(meta, case)
            except (OSError, ValueError, KeyError) as exc:
                input_error = str(exc)
            condition = f"shape_gate={meta.get('shape_gate', 'unknown')}|naming={meta.get('naming', 'unknown')}|validator={meta.get('validator', 'unknown')}|mapping={meta.get('mapping_source', 'unknown')}"
            inventory.append({"model": meta.get("model", ""), "run_id": run_id,
                              "problem_id": meta.get("case_id", ""), "difficulty": meta.get("difficulty", ""),
                              "variant": meta.get("loop2_variant", ""), "wording": meta.get("variant", ""),
                              "condition": condition, "rounds": final_round, "history_complete": int(complete),
                              "saved_final_gold": int(isinstance(meta.get("gold_result"), dict)),
                              "input_error": input_error})
            for round_id in sorted(set(known_rounds) | set(range(1, final_round + 1))):
                record = known_rounds.get(round_id, {})
                is_final = round_id == final_round
                answer_path = folder / record["answer_file"] if record.get("answer_file") else None
                answer = answer_path.read_text(encoding="utf-8") if answer_path and answer_path.is_file() else (meta.get("answer") if is_final else None)
                if is_final and answer is not None and answer != meta.get("answer"):
                    complete = False
                    input_error = "Final round file differs from result.json answer"
                if answer is None or not answer.strip():
                    checks = {view: {"analysis_error": "missing_answer"} for view in VIEWS}
                elif input_error:
                    checks = {view: {"analysis_error": "input_error"} for view in VIEWS}
                else:
                    checks = tools.evaluate(checker, answer)
                for view, result in checks.items():
                    expected = case.expected_solvable if case else None
                    assessment = classify_check(result, applicable if answer else set(), view, expected)
                    if result.get("analysis_error") in ("missing_answer", "input_error"):
                        assessment.update(checked_rule_ids="", violated_rule_ids="", rule8_status="not_checked")
                    stored = meta.get("gold_result") if is_final else None
                    match = None
                    if (view == "trusted_decisions" and isinstance(stored, dict)
                            and result.get("raw_report") and stored.get("raw_report")):
                        match = int((rule_ids(stored.get("violations", [])) & set(range(2, 8)))
                                    == (decode_rules(assessment["violated_rule_ids"]) & set(range(2, 8))))
                    row = {
                        "model": meta.get("model", ""), "run_id": run_id,
                        "problem_id": meta.get("case_id", ""), "difficulty": meta.get("difficulty", ""),
                        "variant": meta.get("loop2_variant", ""), "wording": meta.get("variant", ""),
                        "condition": condition, "evaluation_view": view,
                        "episode_id": relative.as_posix(), "round_id": round_id, "is_final": int(is_final),
                        **assessment, "expected_solvable": expected, "history_complete": int(complete),
                        "feedback_received": int(bool(record.get("feedback_received"))),
                        "generated_feedback_labels": ";".join(sorted({v.get("rule", "") for v in (record.get("violations") or [])})),
                        "shape_model": meta.get("shape_model", ""), "shape_experiment": meta.get("shape_experiment", ""),
                        "saved_final_outcome": meta.get("outcome", "") if is_final else "",
                        "saved_gold_rule_ids": encode_rules(rule_ids(stored.get("violations", []))) if isinstance(stored, dict) else "",
                        "saved_gold_rule_set_matches": match,
                        "source_answer": answer_path.relative_to(source_root).as_posix() if answer_path and answer_path.exists() else "result.json:answer" if answer else "",
                        "input_error": input_error,
                        "answer_present": int(answer is not None and bool(answer.strip())),
                    }
                    rows.append(row)
                    details.write(json.dumps({"episode_id": row["episode_id"], "round_id": round_id,
                                              "evaluation_view": view, "result": result}, ensure_ascii=False) + "\n")
            if index % 20 == 0:
                print(f"Analyzed {index}/{len(result_folders)} problem-runs; unique Gold graphs={len(tools.cache)}", flush=True)
    finally:
        details.close()
    write_csv(output / "per_answer_results.csv", rows)
    write_csv(output / "problem_inventory.csv", inventory)
    write_csv(output / "excluded_inputs.csv", exclusions)
    summary = summarize(rows)
    write_csv(output / "rule_violation_summary.csv", summary)
    grouped = []
    for dimension in ("model", "variant", "difficulty", "wording"):
        for result in summarize(rows, (dimension,)):
            grouped.append({"group_by": dimension, "group_value": result.pop(dimension), **result})
    write_csv(output / "rule_violation_by_group.csv", grouped)
    runs = defaultdict(list)
    for problem in inventory:
        runs[(problem["model"], problem["run_id"])].append(problem)
    run_rows = [{"model": model, "run_id": run, "problems": len(problems),
                 "answers": sum(p["rounds"] for p in problems), "variant": problems[0]["variant"],
                 "wording": problems[0]["wording"], "condition": problems[0]["condition"]} for (model, run), problems in sorted(runs.items())]
    write_csv(output / "run_inventory.csv", run_rows)
    provenance.update(models=len({r["model"] for r in inventory}), runs=len(runs),
                      problem_runs=len(inventory), answers=len(rows)//len(VIEWS), excluded_problem_only_folders=len(exclusions),
                      unique_gold_graphs=len(tools.cache), gold_cache_hits=tools.cache_hits)
    (output / "analysis_manifest.json").write_text(json.dumps(provenance, indent=2) + "\n", encoding="utf-8")
    write_report(output, rows, summary, inventory, run_rows, exclusions, provenance)
    return rows, summary


def percent(value):
    return "N/A" if value is None else f"{100*value:.1f}%"


def write_report(output, rows, summary, inventory, runs, exclusions, provenance):
    lines = ["# Loop 2 Rule Violation Analysis", "",
             f"Source commit: `{provenance.get('source_commit', 'working tree')}`. No LLM calls or experiment reruns.", "",
             f"Analyzed {len(runs)} runs from {len({r['model'] for r in inventory})} models, {len(inventory)} problem-runs and "
             f"{len(rows)//len(VIEWS)} saved answer rounds. Each answer has two clearly separated evaluation views.", "",
             "## Scope and input inspection", "",
             "| Model | Runs | Problems per run | Problem-runs | Answer rounds |", "|---|---:|---|---:|---:|"]
    for model in sorted({r["model"] for r in runs}):
        subset = [r for r in runs if r["model"] == model]
        lines.append(f"| {model} | {len(subset)} | {','.join(map(str, sorted({r['problems'] for r in subset})))} | {sum(r['problems'] for r in subset)} | {sum(r['answers'] for r in subset)} |")
    lines += ["", "All available results are Hard, A/C, gold-gate fixed-naming upper-bound experiments. "
              "No Revision or self-gate results were found. Six wordings (pv1, pv2a, pv2b, pv2c, pv3a, pv3b) "
              "reuse the same 20 underlying Hard problems: 960 problem-runs are not 960 independent problems.", "",
              "`result.json` identifies the model, problem, difficulty, wording, pipeline variant, shape gate/model and final round. "
              "`stats.jsonl` records each round, generated-validator violations and feedback received before the next answer. "
              "Round files preserve the raw replies; `result.answer` preserves the final reply. Final `gold_result` is saved "
              "for RDF replies; UNSOLVABLE is scored against the solver instead. Generated feedback is never used as Gold truth.", "",
              f"{len(exclusions)} old problem-only folders have no model/result/round metadata; they are retained in `excluded_inputs.csv`, outside the scored sample.", "",
              "## Gold checks and denominators", "",
              "Existing source-revision code is reused: AnswerChecker parsing/anonymous-book handling, ProblemCase.load "
              "(including exact-solver label verification), Sprint 1 compare_with_problem, and shacl_check with the reference "
              "Ontology.ttl and Gold rule shapes from shacl.ttl. Fixed naming is checked for undeclared/foreign schema terms. "
              "No mapping is invented; unsupported free naming is recorded as an input error.", "",
              "- trusted_decisions: existing decision extraction plus trusted problem facts, then Gold rule SHACL. "
              "Rules 1 and 9 are not scored because their facts are supplied by the checker. This matches the placement focus of saved final Gold scores.",
              "- full_answer: the complete parsed RDF graph, checked by Sprint 1 rule SHACL and compare_with_problem. "
              "This additionally checks Rule 1 and the answer's Rule 9 links; fact consistency errors remain separate categories.",
              "- Rule 8 is a separate solver-backed UNSOLVABLE decision: false claims on solvable problems and missing claims on unsolvable problems. "
              "It is not a SHACL violation; it can be checked even when RDF parsing fails. Explanation quality is not scored.",
              "- Rules are applicable when explicitly listed in the problem difficulty's rules file. Conditional rules with no triggering instance are included "
              "when their validation suite runs (vacuous satisfaction is possible). Parse, identity, vocabulary and input failures do not count as checked RDF rules. "
              "They remain in the answer table; final rates are conditional on assessable finals, not all attempts.",
              "- Each rule counts once per answer regardless of message count. Full-answer non-rule consistency labels are not guessed into Rules 1-9. "
              "The explicit Topic Hierarchy Consistency label is assigned to Rule 9, as documented by problem:TopicHierarchyShape in Gold SHACL.",
              "- Correction rate follows the requested first-checked to final-checked definition, with complete history required. "
              "A single-round violation has the same first/final answer and counts as still violated. Unchecked finals are not assumed corrected. "
              "Additional feedback_correction_rate columns restrict to a later final and recorded feedback for every intervening answer. "
              "Neither rate proves that feedback caused a correction.", ""]
    for view in VIEWS:
        selected = [s for s in summary if s["evaluation_view"] == view]
        lines += [f"## Rule ranking: {view}", "", "All rows below are explicitly limited to the gold-gate fixed-naming upper-bound condition.", "",
                  "| Rank | Rule | Round violations / checked | Final violations / checked | Final rate | Initially violated | Corrected / eligible | Still violated / eligible | Correction rate |",
                  "|---:|---:|---:|---:|---:|---:|---:|---:|---:|"]
        for rank, s in enumerate(sorted(selected, key=lambda r: (-r["round_level_violation_count"], r["rule_id"])), 1):
            lines.append(f"| {rank} | {s['rule_id']} | {s['round_level_violation_count']}/{s['checked_answer_count']} | "
                         f"{s['final_violation_count']}/{s['final_checked_count']} | {percent(s['final_violation_rate'])} | "
                         f"{s['initially_violated']} | {s['successfully_corrected']}/{s['correction_eligible_count']} | "
                         f"{s['still_violated_in_final']}/{s['correction_eligible_count']} | {percent(s['correction_rate'])} |")
        current = [r for r in rows if r["evaluation_view"] == view]
        statuses = Counter(r["validation_status"] for r in current)
        lines += ["", "Validation status counts: " + ", ".join(f"{key}={value}" for key, value in sorted(statuses.items())) + ".", ""]
        rdf = [s for s in selected if s["rule_id"] != 8 and s["checked_answer_count"]]
        if rdf:
            top = max(rdf, key=lambda r: r["round_level_violation_count"])
            final_top = max(rdf, key=lambda r: r["final_violation_count"])
            eligible = [s for s in rdf if s["feedback_eligible_count"]]
            lines.append(f"Most frequent RDF rule: Rule {top['rule_id']} ({top['round_level_violation_count']} answer rounds). "
                         f"Most frequent in checked finals: Rule {final_top['rule_id']} ({final_top['final_violation_count']}).")
            if eligible:
                hardest = min(eligible, key=lambda r: (r["feedback_correction_rate"], -r["feedback_eligible_count"]))
                lines.append(f"Lowest observed RDF-rule resolution rate among feedback-eligible histories: Rule {hardest['rule_id']} "
                             f"({hardest['feedback_successfully_corrected']}/{hardest['feedback_eligible_count']}); small denominators limit ranking strength. "
                             "The ranking table uses the requested overall correction definition; feedback-only counts are in the CSV.")
            lines.append("")
        unmeasured = [str(s["rule_id"]) for s in selected if not s["checked_answer_count"]]
        no_correction = [str(s["rule_id"]) for s in selected if s["initially_violated"] and not s["correction_eligible_count"]]
        if unmeasured:
            lines += ["No measured answer-rule checks for Rule(s) " + ", ".join(unmeasured) + "; N/A is not a zero violation rate.", ""]
        if no_correction:
            lines += ["Correction rate is unavailable for initially violated Rule(s) " + ", ".join(no_correction)
                      + ": no initially violated episode has an assessable final for that rule.", ""]
    lines += ["## Differences by model and pipeline variant", "",
              "The table uses trusted_decisions and sums rule-answer incidences; an answer can contribute to several rules. "
              "Rule 8 is shown separately. Conditions are held to gold-gate fixed naming; shapes differ by model.", "",
              "| Model | Variant | Answer rounds | RDF rule incidences | Final RDF incidences | Rule 8 errors | Final Rule 8 errors |",
              "|---|---|---:|---:|---:|---:|---:|"]
    for key, answers in sorted(_group(rows, ("model", "variant"), view="trusted_decisions").items()):
        rdf_count = lambda items: sum(len(decode_rules(r["violated_rule_ids"]) - {8}) for r in items)
        final = [r for r in answers if r["is_final"]]
        lines.append(f"| {key[0]} | {key[1]} | {len(answers)} | {rdf_count(answers)} | {rdf_count(final)} | "
                     f"{sum(8 in decode_rules(r['violated_rule_ids']) for r in answers)} | {sum(8 in decode_rules(r['violated_rule_ids']) for r in final)} |")
    agreements = [r["saved_gold_rule_set_matches"] for r in rows if r["saved_gold_rule_set_matches"] is not None]
    lines += ["", "Full rule-level breakdowns by model, pipeline variant, wording and difficulty are in `rule_violation_by_group.csv`. "
              "Only Hard exists, so no difficulty comparison is possible. No Revision comparison is possible. "
              "Round frequencies have different exposure when models stop at different rounds; counts are not comparative probabilities.", "",
              "qwen3.8-27b-thinking has the fewest observed placement-rule incidences and no final placement/Rule 8 errors in either A or C. "
              "This is limited to the trusted-decision view; it does not imply perfect full-RDF fact reproduction. "
              "A/C differences vary by model, so these counts do not establish a general advantage from showing SHACL.", "",
              f"Trusted-decision final recheck vs saved final Gold: {sum(agreements)}/{len(agreements)} comparable finals have identical Rule 2-7 sets. "
              "Parse/identity failures and UNSOLVABLE have no comparable SHACL rule set.", "",
              "## Limitations and outputs", "",
              "- This is a local Git snapshot, not a claim about the latest remote data. Source commit and hashes are in analysis_manifest.json.",
              "- Gold checks use existing parser behavior (best-coverage fenced graph, latest on ties, default-prefix recovery), not a newly invented parser.",
              "- trusted_decisions cannot measure Rule 1 or 9 errors in supplied facts. full_answer can, but inaccurate restated facts can also affect its other rule results; separate fact errors must be read alongside these counts.",
              "- Valid RDF with no matching SHACL targets can satisfy rule shapes vacuously; missing/changed facts are reported separately by the Gold consistency checks.",
              "- Ambiguous anonymous-book identity, invalid vocabulary, missing files and parse failures remain explicit; they are not successful validations.",
              "- Repeated prompts/runs are retained as separate episodes, not deduplicated to the latest successful answer. Six wordings share underlying instances.",
              "- Generated SHACL errors and labels such as Rule3Shape are preserved only as generated_feedback_labels, not interpreted as Gold Rule IDs.",
              "- Statistical or causal claims are not made from correction rates, especially when eligibility is sparse.", "",
              "Files: per_answer_results.csv; rule_violation_summary.csv; rule_violation_by_group.csv; run_inventory.csv; "
              "problem_inventory.csv; excluded_inputs.csv; gold_validation_details.jsonl; analysis_manifest.json.", ""]
    (output / "REPORT.md").write_text("\n".join(lines), encoding="utf-8")


def _group(rows, keys, view):
    grouped = defaultdict(list)
    for row in rows:
        if row["evaluation_view"] == view:
            grouped[tuple(row[k] for k in keys)].append(row)
    return grouped


def export_snapshot(commit, destination):
    """Read tracked source/data without checkout, merge, or changes to the pipelines."""
    archive = subprocess.check_output(["git", "archive", "--format=tar", commit, *SNAPSHOT_PATHS], cwd=ROOT)
    with tarfile.open(fileobj=io.BytesIO(archive)) as tar:
        for member in tar.getmembers():
            if not (destination / member.name).resolve().is_relative_to(destination.resolve()) or member.issym() or member.islnk():
                raise ValueError("Unsafe archive member")
        # Explicit checks above support Python 3.11 as well as newer tarfile versions.
        for member in tar.getmembers():
            if hasattr(tarfile, "data_filter"):
                tar.extract(member, destination, filter="data")
            else:
                tar.extract(member, destination)


def summarize_saved(output):
    """Regenerate summaries/report from saved checks; no validation or network calls."""
    def load(name, numeric):
        with (output / name).open(encoding="utf-8", newline="") as handle:
            records = list(csv.DictReader(handle))
        for record in records:
            for key in numeric:
                if key in record:
                    record[key] = int(record[key]) if record[key] != "" else None
        return records

    rows = load("per_answer_results.csv", ("round_id", "is_final", "history_complete", "feedback_received", "saved_gold_rule_set_matches", "answer_present"))
    inventory = load("problem_inventory.csv", ("rounds", "history_complete", "saved_final_gold"))
    runs = load("run_inventory.csv", ("problems", "answers"))
    exclusions = load("excluded_inputs.csv", ("answer_count",))
    summary = summarize(rows)
    write_csv(output / "rule_violation_summary.csv", summary)
    grouped = []
    for dimension in ("model", "variant", "difficulty", "wording"):
        for record in summarize(rows, (dimension,)):
            grouped.append({"group_by": dimension, "group_value": record.pop(dimension), **record})
    write_csv(output / "rule_violation_by_group.csv", grouped)
    provenance = read_json(output / "analysis_manifest.json")
    provenance["analysis_code_sha256"] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    (output / "analysis_manifest.json").write_text(json.dumps(provenance, indent=2) + "\n", encoding="utf-8")
    write_report(output, rows, summary, inventory, runs, exclusions, provenance)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    source = parser.add_mutually_exclusive_group()
    source.add_argument("--source-root", type=Path, default=None, help="Checkout containing results_ac and its original checker code")
    source.add_argument("--git-ref", help="Read a local Git ref/commit in an isolated temporary snapshot")
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--summarize-only", action="store_true", help="Rebuild summaries from existing per-answer checks, without validating again")
    args = parser.parse_args(argv)
    if args.summarize_only:
        if args.git_ref or args.source_root:
            parser.error("--summarize-only uses saved checks; omit source options")
        summarize_saved(args.output)
        print(f"Rebuilt {args.output / 'REPORT.md'} from saved checks")
        return
    if args.output.exists() and any(args.output.iterdir()):
        parser.error("Output directory must be new or empty")
    args.output.mkdir(parents=True, exist_ok=True)
    provenance = {"analysis_version": "1", "paid_api_calls": 0, "views": VIEWS}
    with tempfile.TemporaryDirectory(prefix="loop2-rule-analysis-") as temporary:
        source_root = (args.source_root or ROOT).resolve()
        if not args.git_ref:
            provenance["source_root"] = str(source_root)
        if args.git_ref:
            commit = subprocess.check_output(["git", "rev-parse", "--verify", args.git_ref + "^{commit}"], cwd=ROOT, text=True).strip()
            source_root = Path(temporary)
            export_snapshot(commit, source_root)
            provenance.update(source_git_ref=args.git_ref, source_commit=commit)
        for name in ("loop_pipeline/shacl.ttl", "loop_pipeline/pipeline_input/Ontology.ttl",
                     "loop_pipeline/loop_checker.py", "loop_pipeline/answer_loop/checking.py",
                     "Problem_instance_generator/generated_data/hard_instances.csv"):
            provenance.setdefault("input_hashes", {})[name] = hashlib.sha256((source_root / name).read_bytes()).hexdigest()
        collect(source_root, args.output, provenance)
    print(f"Wrote {args.output / 'REPORT.md'}")


if __name__ == "__main__":
    main()
