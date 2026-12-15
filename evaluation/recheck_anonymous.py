"""Recheck saved PV2c runs offline and merge them into a new evaluation snapshot."""

import argparse
import hashlib
import json
import shutil
import subprocess
import sys
from collections import Counter
from pathlib import Path
from types import SimpleNamespace

from evaluation.analyze_saved_evaluation import read_csv
from evaluation.evaluation_pipeline import summary_rows, write_report
from evaluation.rule_violation_analysis import write_csv


def write_rows(path, rows):
    fields = dict.fromkeys(k for row in rows for k in row)
    write_csv(path, [{k: row.get(k) for k in fields} for row in rows])


def recheck(previous, output):
    old_run = json.loads((previous / "run.json").read_text())
    old_finals = read_csv(previous / "per_final_results.csv")
    selected = {r["episode_id"] for r in old_finals if r["wording"] == "pv2c"}
    if not old_run["source_commit"] or not selected:
        raise ValueError("A pinned source and saved PV2c cases are required")
    if output.exists():
        raise ValueError("Output must be a new directory")
    output.mkdir(parents=True)
    connected = output / "connected"
    shutil.copytree(previous, connected)
    shutil.copytree(previous.parent / "mapping_cache", output / "mapping_cache")
    fresh = connected / "pv2c_recheck"
    roots = sorted({str(Path(episode).parent) for episode in selected})
    subprocess.run([sys.executable, "-B", "-u", "-m", "evaluation.evaluation_pipeline",
                    "--source-ref", old_run["source_commit"], "--results", *roots,
                    "--mapping-cache", str(output / "mapping_cache"), "--output", str(fresh)], check=True)
    fresh_run = json.loads((fresh / "run.json").read_text())
    new_finals = read_csv(fresh / "per_final_results.csv")
    if {r["episode_id"] for r in new_finals} != selected or fresh_run["new_mapping_calls"]:
        raise ValueError("Recheck scope differs or unexpected API usage was recorded")
    for name in ("per_answer_results.csv", "per_final_results.csv", "choice_results.csv", "revision_results.csv"):
        old = read_csv(previous / name)
        new = read_csv(fresh / name) if (fresh / name).stat().st_size else []
        for row in new:
            if row.get("artifact_path"):
                row["artifact_path"] = "pv2c_recheck/" + row["artifact_path"]
        kept = [r for r in old if r["episode_id"] not in selected]
        merged = kept + new
        write_rows(connected / name, merged)
        # Compare every original field after serialization, including duplicate events.
        if kept:
            fields = tuple(kept[0])
            before = Counter(tuple(r.get(k) for k in fields) for r in kept)
            after = Counter(tuple(r.get(k) for k in fields) for r in read_csv(connected / name)
                            if r["episode_id"] not in selected)
            assert before == after, f"Non-PV2c evidence changed in {name}"
    with (connected / "gold_details.jsonl").open("w") as handle:
        for path, is_new in ((previous / "gold_details.jsonl", False), (fresh / "gold_details.jsonl", True)):
            for line in path.open():
                row = json.loads(line)
                if not is_new and row["episode_id"] in selected:
                    continue
                if is_new and row.get("artifact_path"):
                    row["artifact_path"] = "pv2c_recheck/" + row["artifact_path"]
                handle.write(json.dumps(row) + "\n")
    records = {r["key"]: r for r in json.loads((previous / "mapping_registry.json").read_text())}
    records.update({r["key"]: r for r in json.loads((fresh / "mapping_registry.json").read_text())})
    (connected / "mapping_registry.json").write_text(json.dumps(list(records.values()), indent=2) + "\n")
    finals = read_csv(connected / "per_final_results.csv")
    summaries = summary_rows(finals)
    write_csv(connected / "summary.csv", summaries)
    run = {**old_run, "final_answers": len(finals), "new_mapping_calls": 0,
           "statuses": dict(Counter(r["validation_status"] for r in finals)),
           "gold_rdf_checked": sum(r["gold_conforms"] is not None for r in finals),
           "anonymous_rechecked_problem_runs": len(selected),
           "previous_run": str(previous), "previous_run_sha256": hashlib.sha256((previous / "run.json").read_bytes()).hexdigest(),
           "original_results_unchanged": True, "non_pv2c_scores_unchanged": True}
    old_index = {r["episode_id"]: r for r in old_finals if r["episode_id"] not in selected}
    new_index = {r["episode_id"]: r for r in finals if r["episode_id"] not in selected}
    assert old_index.keys() == new_index.keys()
    assert all(all(new_index[k].get(field) == value for field, value in row.items()) for k, row in old_index.items())
    write_resolution(previous, connected, output)
    (connected / "run.json").write_text(json.dumps(run, indent=2) + "\n")
    write_report(connected, finals, summaries, read_csv(connected / "choice_results.csv"),
                 read_csv(connected / "revision_results.csv"), SimpleNamespace(new_calls=0, records=records))
    print(json.dumps(run, indent=2))


def write_resolution(previous, connected, output):
    old_run = json.loads((previous / "run.json").read_text())
    old_finals = read_csv(previous / "per_final_results.csv")
    updated = {r["episode_id"]: r for r in read_csv(connected / "per_final_results.csv")}
    resolution = []
    for row in old_finals:
        if row["task_correct"] is not None:
            continue
        fresh_row = updated[row["episode_id"]]
        saved = json.loads(subprocess.check_output(
            ["git", "show", old_run["source_commit"] + ":" + row["episode_id"] + "/result.json"], text=True))
        saved_correct = saved.get("outcome") in ("solved", "unsolvable_correct") if not saved.get("gold_pending") else None
        resolution.append({**{k: row[k] for k in ("episode_id", "model", "variant", "wording", "problem_id")},
                           "previous_status": row["validation_status"], "new_status": fresh_row["validation_status"],
                           "new_task_correct": fresh_row["task_correct"], "new_gold_conforms": fresh_row["gold_conforms"],
                           "saved_outcome": saved.get("outcome"), "saved_task_correct": saved_correct,
                           "task_verdict_matches_original": fresh_row["task_correct"] == saved_correct if saved_correct is not None else None})
    write_rows(output / "pending_resolution.csv", resolution)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--previous", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    recheck(args.previous, args.output)


if __name__ == "__main__":
    main()
