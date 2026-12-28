# Copied unmodified from ~/tp_analysis/cell_tables.py on 2026-12-28 for the sprint2_minicpm package (only these header lines were added).
"""One Loop 2 cell (all 84 cases, one bundle) -> the same long tables as plan_tables.loop2() (Gemma, test 5), plus
the first replies of cases without a result (interrupted attempts). Reads saved files only; no model calls.
Adapted from sprint2/gemma/plan_tables.py (git show origin/main:sprint2/gemma/plan_tables.py): model name, paths,
the bundle and the output folder are arguments; the scoring logic is unchanged.
usage: cell_tables.py --cell <.../minicpm5-2b/shared folder> --bundle <Loop 1 final folder> --label NAME [--out DIR]"""
import argparse, csv, json, tempfile
from pathlib import Path
from statistics import mean
import run_test_plan as tp
from evaluation.evaluation_pipeline import Evaluator, MappingRegistry
from evaluation.rule_violation_analysis import rule_ids
from rescore_loop2 import shape_dir_of
from loop_pipeline.answer_loop.problems import ProblemCase

MODEL = "minicpm5-2b"
MAPPING_MODEL = "qwen3.8-27b-thinking"
SOURCES = tp.load_csv(tp.DATASETS["final"]["source"])
INDEX = {row["case_id"]: row for row in SOURCES}
CASES = tp.final_cases()


def write(out, name, rows):
    fields = dict.fromkeys(k for row in rows for k in row)
    with (out / name).open("w", newline="", encoding="utf-8") as file:
        w = csv.DictWriter(file, fieldnames=fields); w.writeheader(); w.writerows(rows)


def lines(path):
    return [json.loads(l) for l in path.read_text(encoding="utf-8").splitlines() if l.strip()]


def metrics(rows):
    checked = [r for r in rows if r["correct"] is not None]
    solved = [r for r in checked if r["solvable"]]
    imp = [r for r in checked if not r["solvable"]]
    s = mean(r["correct"] for r in solved) if solved else None
    u = mean(r["correct"] for r in imp) if imp else None
    h = None if None in (s, u) else (2*s*u/(s+u) if s+u else 0)
    return dict(attempts=len(rows), scored=len(checked), correct=sum(r["correct"] for r in checked), S_n=len(solved), S=s,
                U_n=len(imp), U=u, H=h, false_unsolvable=sum(r["status"] == "unsolvable_incorrect" for r in solved),
                technical_failures=sum(r["status"] == "technical_failure" for r in rows),
                mean_rounds=mean(r["rounds"] for r in rows), tokens=sum(r["tokens"] for r in rows))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cell", type=Path, required=True)
    ap.add_argument("--bundle", type=Path, required=True)
    ap.add_argument("--label", required=True)
    ap.add_argument("--out", type=Path, default=Path.home() / "tp_minicpm_results/analysis_extra")
    a = ap.parse_args()
    out = a.out / a.label; out.mkdir(parents=True, exist_ok=True)
    cell, bundle = a.cell.resolve(), (tp.ROOT / a.bundle).resolve()
    failed_file = cell.parent / "failed.json"
    failed = set(tp.read(failed_file)) if failed_file.is_file() else set()
    rules = (tp.ROOT / "loop_pipeline/pipeline_input/rules_hard.txt").read_text()
    problems = {c.label: c for c in ProblemCase.load("Hard", INDEX, ("pv1", "pv3b"), rules)}
    rows, histories, interrupted, attempts = [], [], [], []
    with tempfile.TemporaryDirectory() as tmp:
        registry = MappingRegistry(tp.ROOT, Path(tmp) / "cache", {}, external_bundle=bundle,
                                   external_mapping=bundle / f"mapping_{MAPPING_MODEL}.json")
        scorer = Evaluator(tp.ROOT, registry, Path(tmp) / "graphs")
        for case, wording in CASES:
            name = f"{case}_{wording}"
            problem = problems[name]
            folders = sorted(cell.glob(f"*/{name}"))
            files = [f / "result.json" for f in folders if (f / "result.json").is_file()]
            for n, f in enumerate(folders, 1):
                log = f / "stats.jsonl"
                reps = lines(log) if log.is_file() else []
                attempts.append(dict(case=case, wording=wording, attempt=n, completed=(f / "result.json").is_file(),
                                     replies=len(reps), logged_tokens=sum(r["total_tokens"] for r in reps),
                                     length_stops=sum(r["finish_reason"] == "length" for r in reps), folder=f.name))
            info = dict(case=case, wording=wording, tier=INDEX[case]["tier"], solvable=problem.expected_solvable,
                        validator=a.label, source="shared")
            if not files:
                for stage in ("first", "final"):
                    rows.append(dict(info, stage=stage, status="technical_failure", correct=False, rounds=0, tokens=0, seconds=0))
                # score the first reply of each interrupted attempt (sensitivity only; not used in the table above)
                for n, f in enumerate(folders, 1):
                    log = f / "stats.jsonl"
                    if not log.is_file() or not lines(log):
                        continue
                    meta = lines(log)[0]
                    if Path(meta["shape_dir"]).resolve() != bundle or meta["round"] != 1 or (f / "problem.txt").read_text() != problem.text:
                        continue
                    chk = scorer.score(meta, problem, (f / meta["answer_file"]).read_text(), bundle, f"{name}/int{n}")
                    interrupted.append(dict(case=case, wording=wording, attempt=n, status=chk["validation_status"],
                                            correct=chk["task_correct"], folder=f.name))
                continue
            if len(files) != 1:
                raise ValueError(f"{name}: {len(files)} result files")
            path = files[0]
            meta = tp.read(path)
            logs = lines(path.with_name("stats.jsonl"))
            if (o := shape_dir_of(meta)) is None or o.resolve() != bundle:
                raise ValueError(f"Different validator at {path}")
            if (meta["model"], meta["mapping_source"], meta["case_id"], meta["variant"], meta["temperature"], meta["max_rounds"],
                    meta["shacl_in_prompt"], meta["rounds"]) != (MODEL, "own", case, wording, 0.7, 5, True, len(logs)):
                raise ValueError(f"Unexpected setup at {path}")
            if path.with_name("problem.txt").read_text() != problem.text:
                raise ValueError(f"Problem text mismatch at {path}")
            info.update(path=path.relative_to(tp.ROOT).as_posix())
            scores = []
            for n, log in enumerate(logs, 1):
                chk = scorer.score(meta, problem, (path.parent / log["answer_file"]).read_text(), bundle, f"{name}/{n}")
                scores.append(chk)
                histories.append(dict(**info, round=n, is_final=n == len(logs), tokens=log["total_tokens"],
                                      finish_reason=log["finish_reason"], status=chk["validation_status"], correct=chk["task_correct"],
                                      checked_rules=chk.get("checked_rule_ids"), rules=chk.get("violated_rule_ids"),
                                      loop_conforms=log.get("conforms"), loop_by_rule=";".join(sorted(log.get("by_rule") or {}))))
            c0 = scores[0]
            rows.append(dict(info, stage="first", status=c0["validation_status"], correct=c0["task_correct"], rounds=1,
                             tokens=logs[0]["total_tokens"], seconds=logs[0]["elapsed_seconds"], rules=c0.get("violated_rule_ids", "")))
            gold = meta.get("gold_result") or {}
            status = {"unsolvable_correct": "unsolvable_correct", "unsolvable_wrong": "unsolvable_incorrect"}.get(
                meta["outcome"], gold.get("evaluation_status", "pending"))
            rows.append(dict(info, stage="final", status=status,
                             correct=None if meta["gold_pending"] else meta["outcome"] in ("solved", "unsolvable_correct"),
                             rounds=len(logs), tokens=sum(r["total_tokens"] for r in logs), seconds=meta["problem_seconds"],
                             rules=";".join(map(str, sorted(rule_ids(gold.get("violations", [])) & set(range(2, 8))))),
                             loop_vs_gold=meta.get("loop_vs_gold") or "", final_feedback=";".join(sorted(logs[-1].get("by_rule") or {}))))
            if rows[-1]["correct"] != scores[-1]["task_correct"]:
                raise ValueError(f"Saved final and independent replay disagree at {path}")
    if len({(r["case"], r["wording"]) for r in rows}) != 84 or len(failed) != sum(r["status"] == "technical_failure" for r in rows) // 2:
        raise ValueError("Cases or failed.json do not match")
    write(out, "cases.csv", rows); write(out, "rounds.csv", histories); write(out, "attempts.csv", attempts)
    if interrupted: write(out, "interrupted_first_replies.csv", interrupted)
    summary = []
    for stage in ("first", "final"):
        g = [r for r in rows if r["stage"] == stage]
        for scope in ("all", "pv1", "pv3b", "Hard", "Hardest"):
            summary.append(dict(label=a.label, stage=stage, scope=scope, **metrics([r for r in g if scope in ("all", r["tier"], r["wording"])])))
    write(out, "summary.csv", summary)
    for r in summary:
        if r["scope"] == "all": print(r)


if __name__ == "__main__":
    main()
