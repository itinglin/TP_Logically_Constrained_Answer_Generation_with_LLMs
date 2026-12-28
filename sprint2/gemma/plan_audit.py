"""Audit Test 5 attempts and matched Test 5/8 cases after running plan_tables."""

import csv
import tempfile
from collections import defaultdict
from pathlib import Path

from sprint2.gemma.plan_tables import (CASES, INDEX, MAPPING_MODEL, MODEL, OUT, Evaluator, MappingRegistry,
                                 ProblemCase, lines, metrics, tp, write)


def attempts():
    base = tp.RESULTS / "t5_standard" / MODEL
    failed = set(tp.read(base / "failed.json"))
    rows = []
    for case, wording in CASES:
        name = f"{case}_{wording}"
        folders = sorted((base / "shared").glob(f"*/{name}"))
        results = [p for p in folders if (p / "result.json").is_file()]
        if len(results) != int(name not in failed) or (not results and len(folders) != 2):
            raise ValueError(f"Check Test 5 attempts for {name}")
        for i, folder in enumerate(folders, 1):
            log = folder / "stats.jsonl"
            replies = lines(log) if log.is_file() else []
            rows.append(dict(case=case, wording=wording, attempt=i, completed=folder in results,
                             exhausted=name in failed, replies=len(replies),
                             logged_tokens=sum(r["total_tokens"] for r in replies),
                             length_stops=sum(r["finish_reason"] == "length" for r in replies),
                             folder=folder.relative_to(tp.ROOT).as_posix()))
    write("test5_attempts.csv", rows)
    return rows


def partial_replies(audit):
    """Inspect saved first replies from interrupted Test 5 cases without changing either score."""
    bundle = tp.shared_shapes()
    fallback = set(tp.read(tp.RESULTS / "t8_own_shapes" / MODEL / "first_reply.json"))
    rules = (tp.ROOT / "loop_pipeline/pipeline_input/rules_hard.txt").read_text()
    problems = {c.label: c for c in ProblemCase.load("Hard", INDEX, ("pv1", "pv3b"), rules)}
    rows = []
    with tempfile.TemporaryDirectory() as tmp:
        registry = MappingRegistry(tp.ROOT, Path(tmp) / "cache", {}, external_bundle=bundle,
                                   external_mapping=bundle / f"mapping_{MAPPING_MODEL}.json")
        scorer = Evaluator(tp.ROOT, registry, Path(tmp) / "graphs")
        for r in audit:
            if not r["exhausted"] or not r["replies"]:
                continue
            folder = tp.ROOT / r["folder"]
            meta = lines(folder / "stats.jsonl")[0]
            case = problems[folder.name]
            if (Path(meta["shape_dir"]).resolve() != bundle or meta["round"] != 1
                    or (folder / "problem.txt").read_text() != case.text):
                raise ValueError(f"Unexpected first reply at {folder}")
            answer = (folder / meta["answer_file"]).read_text()
            check = scorer.score(meta, case, answer, bundle, f"{folder.name}/{r['attempt']}")
            rows.append(dict(case=r["case"], wording=r["wording"], attempt=r["attempt"],
                             test8_fallback=folder.name in fallback, status=check["validation_status"],
                             correct=check["task_correct"], folder=r["folder"]))
    if rows:
        write("interrupted_first_replies.csv", rows)


def matched():
    cases = defaultdict(dict)
    with (OUT / "test5_8_cases.csv").open(newline="", encoding="utf-8") as file:
        for r in csv.DictReader(file):
            if r["stage"] != "final":
                continue
            pair = cases[r["case"], r["wording"]]
            if r["test"] in pair or r["correct"] not in ("True", "False"):
                raise ValueError(f"Duplicate or pending case {r}")
            pair[r["test"]] = dict(r, correct=r["correct"] == "True", solvable=r["solvable"] == "True",
                                   tokens=int(r["tokens"]), rounds=int(r["rounds"]), seconds=float(r["seconds"]))
    if set(cases) != set(CASES) or any(set(p) != {"5", "8"} for p in cases.values()):
        raise ValueError("Both tests must cover the same cases and wordings")
    pairs = [p for p in cases.values() if all(r["status"] != "technical_failure" for r in p.values())]
    rows = []
    for scope in ("all", "own", "test5_first"):
        group = [p for p in pairs if scope == "all" or p["8"]["source"] == scope]
        for test, other in (("5", "8"), ("8", "5")):
            rows.append(dict(scope=scope, test=test,
                             only_this_test_correct=sum(p[test]["correct"] and not p[other]["correct"]
                                                        for p in group),
                             **metrics([p[test] for p in group])))
    write("matched_finals.csv", rows)


if __name__ == "__main__":
    audit = attempts()
    print("Test 5 logged tokens across all attempts", sum(row["logged_tokens"] for row in audit))
    matched()
    partial_replies(audit)
