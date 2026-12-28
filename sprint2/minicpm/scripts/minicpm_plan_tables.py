# Copied unmodified from ~/tp_analysis/minicpm_plan_tables.py on 2026-12-28 for the sprint2_minicpm package (only these header lines were added).
"""Offline tables for the 26 December JS plan. Never change scores or request new model calls."""

import argparse
import csv
import json
import tempfile
from pathlib import Path
from statistics import mean

import run_test_plan as tp
from evaluation.evaluation_pipeline import Evaluator, MappingRegistry
from evaluation.rule_violation_analysis import rule_ids
from rescore_loop2 import shape_dir_of
from loop_pipeline.answer_loop.problems import ProblemCase

MODEL = "minicpm5-2b"
MAPPING_MODEL = "qwen3.8-27b-thinking"  # Pinned to the December 26 team plan.
OUT = Path.home() / "tp_minicpm_results" / "analysis"; OUT.mkdir(parents=True, exist_ok=True)
SOURCES = tp.load_csv(tp.DATASETS["final"]["source"])
INDEX = {row["case_id"]: row for row in SOURCES}
CASES = tp.final_cases()


def write(name, rows):
    fields = dict.fromkeys(k for row in rows for k in row)
    with (OUT / name).open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def lines(path):
    return [json.loads(line) for line in path.read_text().splitlines() if line.strip()]


def loop1():
    folders = tp.test1_runs(MODEL)
    if len(folders) != 5:
        raise ValueError("Check the run count before assigning cases")
    rows, rounds, assignments = [], [], []
    for i, folder in enumerate(folders, 1):
        row = dict(model=MODEL, run=i, self_pass=False, gold_pass=None, confirmed=False,
                   reason="technical_failure", tokens=0, mapping_tokens=None)
        if folder:
            status = tp.read(folder / "status.json")
            if (status["model"], status["naming"], status["gate"], status["generation"],
                status["rule9_shape"]) != (MODEL, "free", "self", "owl2shacl", False):
                raise ValueError(f"Different protocol at {folder}")
            exp = folder.parents[3] if folder.parent.name.startswith("run") else folder.parents[2]
            repeat = int(folder.parent.name[3:]) if folder.parent.name.startswith("run") else 1
            stats = [r for r in lines(exp / "stats.jsonl") if r.get("repeat") == repeat and "round" in r]
            if len(stats) != status["rounds"]:
                raise ValueError(f"Incomplete stats at {folder}")
            rounds.extend(dict(run=i, **{k: r.get(k) for k in ("round", "temperature", "passed",
                          "failed_stage", "total_tokens", "completion_tokens", "finish_reason", "seconds")})
                          for r in stats)
            score = folder / "evaluation/evaluation.json"
            gold = tp.read(score) if score.exists() else {}
            if gold and gold["ontology_checked"]:
                raise ValueError("Expected the behaviour-only scoring mode")
            mapping = folder / f"mapping_{MAPPING_MODEL}_call_c.json"
            if mapping.exists():
                m = tp.read(mapping)
                row.update(mapping_valid=m["valid"], mapping_rounds=m["rounds"],
                           mapping_tokens=sum((r.get("prompt_tokens") or 0) + (r.get("completion_tokens") or 0)
                                              for r in m["round_log"]))
            row.update(self_pass=status["verified"], gold_pass=gold.get("gold_gate_passed"),
                       confirmed=bool(status["verified"] and gold.get("gold_gate_passed")),
                       reason=gold.get("failed_stage") if gold else "no_gold_score",
                       rules_ok=gold.get("rules_ok") if gold.get("rules_total") else None,
                       rules_checked=gold.get("rules_total"), rounds=len(stats),
                       tokens=sum(r["total_tokens"] for r in stats),
                       seconds=round(sum(r["seconds"] for r in stats), 2),
                       bundle=folder.relative_to(tp.ROOT).as_posix(), **gold.get("verdicts", {}))
        rows.append(row)
    for label, folder, keys in tp.assignment("8", MODEL, CASES):
        for case, wording in keys:
            assignments.append(dict(case=case, wording=wording, tier=INDEX[case]["tier"],
                                    solvable=INDEX[case]["solvable"], run=label,
                                    source="own" if tp.accepted(folder) else "test5_first"))
    if len(assignments) != 84 or {(r["case"], r["wording"]) for r in assignments} != set(CASES):
        raise ValueError("Expected one assignment per problem and wording")
    write("test1_runs.csv", rows)
    write("test1_rounds.csv", rounds)
    write("test8_assignment.csv", assignments)
    print("Test 1", len(rows), "self", sum(r["self_pass"] for r in rows),
          "confirmed", sum(r["confirmed"] for r in rows),
          "Test 8 fallback", sum(r["source"] == "test5_first" for r in assignments))


def metrics(rows):
    checked = [r for r in rows if r["correct"] is not None]
    solved = [r for r in checked if r["solvable"]]
    impossible = [r for r in checked if not r["solvable"]]
    s = mean(r["correct"] for r in solved) if solved else None
    u = mean(r["correct"] for r in impossible) if impossible else None
    h = None if None in (s, u) else (2*s*u/(s+u) if s+u else 0)
    return dict(attempts=len(rows), scored=len(checked), correct=sum(r["correct"] for r in checked),
                S_n=len(solved), S=s, U_n=len(impossible), U=u, H=h,
                false_unsolvable=sum(r["status"] == "unsolvable_incorrect" for r in solved),
                technical_failures=sum(r["status"] == "technical_failure" for r in rows),
                fallback=sum(r["source"] == "test5_first" for r in rows),
                mean_rounds=mean(r["rounds"] for r in rows), tokens=sum(r["tokens"] for r in rows),
                seconds=round(sum(r["seconds"] for r in rows), 2))


def loop2(own_only=False):
    """Assess first replies independently. Match each final to the team's saved Gold outcome."""
    if not own_only:
        shared = tp.shared_shapes()
        if not tp.accepted(shared) or not tp.read(shared / "evaluation/evaluation.json")["gold_gate_passed"]:
            raise ValueError("The shared validator needs both checks")
    rules = (tp.ROOT / "loop_pipeline/pipeline_input/rules_hard.txt").read_text()
    cases = {c.label: c for c in ProblemCase.load("Hard", INDEX, ("pv1", "pv3b"), rules)}
    results, histories = {}, []
    for test in (("8",) if own_only else ("5", "8")):
        base = tp.RESULTS / next(iter(tp.LOOP2_TESTS[test])) / MODEL
        failed = set(tp.read(base / "failed.json"))
        fallback = set(tp.read(base / "first_reply.json")) if test == "8" else set()
        for label, bundle, part in tp.assignment(test, MODEL, CASES):
            use_first = test == "8" and not tp.accepted(bundle)
            with tempfile.TemporaryDirectory() as tmp:
                if not use_first:
                    mapping = bundle / f"mapping_{MAPPING_MODEL}.json"
                    registry = MappingRegistry(tp.ROOT, Path(tmp)/"cache", {}, external_bundle=bundle,
                                               external_mapping=mapping)
                    scorer = Evaluator(tp.ROOT, registry, Path(tmp)/"graphs")
                for case, wording in part:
                    name = f"{case}_{wording}"
                    problem = cases[name]
                    if (name in fallback) != use_first:
                        raise ValueError(f"Unexpected fallback for {name}")
                    if use_first:
                        if own_only:
                            continue
                        r = dict(results["5", name, "first"], test=test, validator=label, source="test5_first")
                        results[test, name, "first"] = r
                        results[test, name, "final"] = dict(r, stage="final")
                        continue
                    files = list((base / label).glob(f"*/{name}/result.json"))
                    info = dict(test=test, case=case, wording=wording, tier=INDEX[case]["tier"],
                                solvable=problem.expected_solvable, validator=label,
                                source="shared" if test == "5" else "own")
                    if not files and name in failed:
                        for stage in ("first", "final"):
                            results[test, name, stage] = dict(info, stage=stage, status="technical_failure",
                                correct=False, rounds=0, tokens=0, seconds=0)
                        continue
                    path, = files
                    meta = tp.read(path)
                    logs = lines(path.with_name("stats.jsonl"))
                    if (origin := shape_dir_of(meta)) is None or origin.resolve() != bundle.resolve():
                        raise ValueError(f"Different validator at {path}")
                    if (meta["model"], meta["mapping_source"], meta["case_id"], meta["variant"],
                        meta["temperature"], meta["max_rounds"], meta["shacl_in_prompt"], meta["rounds"]) != (
                            MODEL, "own", case, wording, 0.7, 5, True, len(logs)):
                        raise ValueError(f"Unexpected setup at {path}")
                    if path.with_name("problem.txt").read_text() != problem.text:
                        raise ValueError(f"Problem text mismatch at {path}")
                    info.update(path=path.relative_to(tp.ROOT).as_posix())
                    scores = []
                    for n, log in enumerate(logs, 1):
                        answer = (path.parent / log["answer_file"]).read_text()
                        check = scorer.score(meta, problem, answer, bundle, f"{name}/{n}")
                        scores.append(check)
                        histories.append(dict(**info, round=n, is_final=n == len(logs),
                            tokens=log["total_tokens"], finish_reason=log["finish_reason"],
                            status=check["validation_status"], correct=check["task_correct"],
                            checked_rules=check.get("checked_rule_ids"), rules=check.get("violated_rule_ids")))
                    checked = scores[0]
                    results[test, name, "first"] = dict(info, stage="first", status=checked["validation_status"],
                        correct=checked["task_correct"], rounds=1, tokens=logs[0]["total_tokens"],
                        seconds=logs[0]["elapsed_seconds"], rules=checked.get("violated_rule_ids", ""))
                    gold = meta.get("gold_result") or {}
                    status = {"unsolvable_correct": "unsolvable_correct", "unsolvable_wrong": "unsolvable_incorrect"}.get(
                        meta["outcome"], gold.get("evaluation_status", "pending"))
                    results[test, name, "final"] = dict(info, stage="final", status=status,
                        correct=None if meta["gold_pending"] else meta["outcome"] in ("solved", "unsolvable_correct"),
                        rounds=len(logs), tokens=sum(r["total_tokens"] for r in logs),
                        seconds=meta["problem_seconds"], rules=";".join(map(str, sorted(
                            rule_ids(gold.get("violations", [])) & set(range(2, 8))))))
                    if results[test, name, "final"]["correct"] != scores[-1]["task_correct"]:
                        raise ValueError(f"Saved final and independent replay disagree at {path}")
    rows = list(results.values())
    if own_only:
        if len(rows) != 2 * (len(CASES) - len(fallback)):
            raise ValueError("Missing own-validator cases")
        if rows:
            write("test8_direct_rounds.csv", histories)
            write("test8_direct_cases.csv", rows)
            write("test8_direct_summary.csv", [
                dict(model=MODEL, stage=stage, scope="direct_only", **metrics([r for r in rows if r["stage"] == stage]))
                for stage in ("first", "final")])
        print(len(rows)//2, "direct cases,", len(fallback), "need Test 5")
        return
    if len(rows) != 336:
        raise ValueError("Expected first and final results for 84 cases in each test")
    write("test5_8_cases.csv", rows)
    write("generated_rounds.csv", histories)
    summary = []
    for test in ("5", "8"):
        for stage in ("first", "final"):
            group = [r for r in rows if (r["test"], r["stage"]) == (test, stage)]
            for scope in ("all", "pv1", "pv3b", "Hard", "Hardest"):
                part = [r for r in group if scope in ("all", r["tier"], r["wording"])]
                summary.append(dict(model=MODEL, test=test, stage=stage, scope=scope, **metrics(part)))
    write("test5_8_summary.csv", summary)
    for r in summary:
        if r["scope"] == "all":
            print(r)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--loop2", action="store_true", help="Also read scored Tests 5 and 8")
    mode.add_argument("--own-only", action="store_true", help="Read just the directly generated Test 8 cases")
    args = parser.parse_args()
    loop1()
    if args.loop2 or args.own_only:
        loop2(args.own_only)
