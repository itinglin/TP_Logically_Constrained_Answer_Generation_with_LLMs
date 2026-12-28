"""Rebuild the post-recovery comparison without writing to Tests 5 or 8."""

import csv
import tempfile
from pathlib import Path

from sprint2.gemma.best_failed import CASES, OUT, lines, tp
from sprint2.gemma.best_failed_report import LABELS, REPORT as EXTRA, review, summarize
from sprint2.gemma.plan_tables import Evaluator, INDEX, MappingRegistry, ProblemCase, metrics
from sprint2.gemma.recovery import MAPPER, RAW, REPORT, ROOT, collect, targets


def read_rows(path):
    with path.open(newline="", encoding="utf-8") as file:
        for r in csv.DictReader(file):
            for field in ("correct", "solvable"):
                if r[field] not in ("True", "False"):
                    raise ValueError(f"Unscored row in {path}")
                r[field] = r[field] == "True"
            for field in ("rounds", "tokens"):
                r[field] = int(r[field])
            r["seconds"] = float(r["seconds"])
            yield r


def write(name, rows):
    with (REPORT / name).open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=dict.fromkeys(k for r in rows for k in r))
        writer.writeheader()
        writer.writerows(rows)


def main():
    recovered = collect()
    if {"_".join(k) for k in targets() if k not in recovered} != set(tp.read(ROOT / "failed.json")):
        raise ValueError("Unfinished recovery batch")
    REPORT.mkdir(exist_ok=True, parents=True)
    records = {(r["case"], r["wording"], r["condition"]): r for r in read_rows(EXTRA / "final_cases.csv")}
    t8 = {(r["case"], r["wording"]): r for r in read_rows(OUT / "test5_8_cases.csv")
          if r["test"] == "8" and r["stage"] == "final"}
    if set(t8) != set(CASES) or len(records) != 2 * len(CASES):
        raise ValueError("Incomplete original tables")
    name = "test5_after_recovery"
    bundle = tp.shared_shapes()
    rules = (tp.ROOT / "loop_pipeline/pipeline_input/rules_hard.txt").read_text()
    problems = {c.label: c for c in ProblemCase.load("Hard", INDEX, ("pv1", "pv3b"), rules)}
    pairs, updates = [], []
    with tempfile.TemporaryDirectory() as tmp:
        registry = MappingRegistry(tp.ROOT, Path(tmp) / "cache", {}, external_bundle=bundle,
                                   external_mapping=bundle / MAPPER)
        scorer = Evaluator(tp.ROOT, registry, Path(tmp) / "graphs")
        for key in CASES:
            left, right = (records[*key, label] for label in LABELS)
            left["condition"] = name
            if (left["status"] == "technical_failure") != (key in targets()):
                raise ValueError(f"Failure list mismatch for {key}")
            if key in recovered:
                path = recovered[key]
                problem = problems["_".join(key)]
                if path.with_name("problem.txt").read_text() != problem.text:
                    raise ValueError(f"Wrong problem at {path}")
                left = review(key, name, path, "recovery", bundle)
                logs = lines(path.with_name("stats.jsonl"))
                meta = tp.read(path)
                scores = [scorer.score(meta, problem, (path.parent / logs[i]["answer_file"]).read_text(),
                                       bundle, f"{problem.label}/{i+1}") for i in (0, len(logs)-1)]
                if scores[0]["task_correct"] is None or scores[1]["task_correct"] != left["correct"]:
                    raise ValueError(f"Check Gold replay for {key}")
                fallback = t8[key]["source"] == "test5_first"
                if fallback:
                    if t8[key]["status"] != "technical_failure":
                        raise ValueError(f"Refusing to overwrite an existing answer for {key}")
                    t8[key].update(status=scores[0]["validation_status"], correct=scores[0]["task_correct"],
                                   rounds=1, tokens=logs[0]["total_tokens"], seconds=logs[0]["elapsed_seconds"],
                                   path=left["path"], rules=scores[0]["violated_rule_ids"])
                updates.append(dict(**left, first_status=scores[0]["validation_status"],
                                    first_correct=scores[0]["task_correct"], test8_updated=fallback))
            if left["path"] and right["path"]:
                texts = [(tp.ROOT / r["path"]).with_name("problem.txt").read_text() for r in (left, right)]
                if texts[0] != texts[1]:
                    raise ValueError(f"Problem text mismatch for {key}")
            pairs.append((left, right))
    rows = summarize(pairs, labels=(name, LABELS[1]))
    rows.append(dict(condition="test8_after_recovery", scope="all", **metrics(list(t8.values()))))
    write("summary.csv", rows)
    write("recovered_cases.csv", updates)
    write("final_cases.csv", [r for pair in pairs for r in pair])
    write("test8_final.csv", [dict(r, test="8_after_recovery") for r in t8.values()])
    attempts = []
    for p in sorted(RAW.glob("*/*/problem.txt")):
        stats = p.with_name("stats.jsonl")
        replies = lines(stats) if stats.exists() else []
        attempts.append(dict(case_wording=p.parent.name, completed=p.with_name("result.json").exists(),
                             replies=len(replies), tokens=sum(r["total_tokens"] for r in replies),
                             length_stops=sum(r["finish_reason"] == "length" for r in replies),
                             folder=p.parent.relative_to(tp.ROOT).as_posix()))
    write("attempts.csv", attempts)
    for r in rows:
        if r["scope"] == "all":
            print(r)


if __name__ == "__main__":
    main()
