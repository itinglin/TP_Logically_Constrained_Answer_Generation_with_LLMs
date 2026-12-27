"""Join the Gemma finals to the same Hardest episodes in the archived Qwen baseline."""

import argparse
import csv
import json
from pathlib import Path

from .gemma import PILOT, ROOT, WORDINGS, cases

BASE = ROOT / "evaluation/results/heldout_hardest_step1_2026-12-16/qwen3.8-27b-thinking"
ARMS = ("A", "C", "C+R")


def loop1_rounds(out):
    """Keep the API stop reason and saved response separate from validation errors."""
    for stats in sorted((out / "loop1").glob("*/results_dir/*/stats.jsonl")):
        for r in map(json.loads, stats.read_text().splitlines()):
            if "round" not in r:
                continue
            folder = stats.parent / r["model"] / r["difficulty"]
            if r["repeats"] > 1:
                folder /= f"run{r['repeat']}"
            reply = folder / f"round{r['round']}_response.txt"
            yield dict(model=r["model"], method=stats.parents[2].name, repeat=r["repeat"],
                       round=r["round"], temperature=r["temperature"],
                       completion_tokens=r.get("completion_tokens"), total_tokens=r.get("total_tokens"),
                       finish_reason=r.get("finish_reason"),
                       reply_bytes=reply.stat().st_size if reply.exists() else None,
                       failed_stage=r.get("failed_stage"), passed=r.get("passed"), outcome=r.get("outcome"))


def loop1_costs(out):
    """Include failed attempts and keep H's auxiliary usage separate."""
    for stats in sorted((out / "loop1").glob("*/results_dir/*/stats.jsonl")):
        log = [json.loads(line) for line in stats.read_text().splitlines()]
        experiment = json.loads(stats.with_name("experiment.json").read_text())
        for result in experiment["results"]:
            calls = [r for r in log if "round" in r and r["repeat"] == result["repeat"]]
            yield dict(method=stats.parents[2].name, repeat=result["repeat"], outcome=result["outcome"],
                       rounds=result["rounds"], last_failed_stage=calls[-1].get("failed_stage"),
                       prompt_tokens=sum(r.get("prompt_tokens") or 0 for r in calls),
                       completion_tokens=sum(r.get("completion_tokens") or 0 for r in calls),
                       generation_tokens=sum(r.get("total_tokens") or 0 for r in calls),
                       generation_seconds=round(sum(r.get("seconds") or 0 for r in calls), 2),
                       dual_completion_tokens=sum(r.get("dual_completion_tokens") or 0 for r in calls),
                       dual_seconds=round(sum(r.get("dual_seconds") or 0 for r in calls), 2))


def save(path, rows):
    if rows:
        with path.open("w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=rows[0])
            writer.writeheader()
            writer.writerows(rows)


def indexed(folder, keys, model):
    result = {}
    with (folder / "per_final_results.csv").open() as f:
        for r in csv.DictReader(f):
            key = r["problem_id"], r["wording"], r["variant"]
            if key not in keys:
                if folder != BASE:
                    raise ValueError(f"Unexpected episode {key}")
                continue
            if key in result or r["model"] != model or r["problem_tier"] != "Hardest":
                raise ValueError(f"Duplicate or unexpected record for {key}")
            result[key] = r
    if keys != result.keys():
        raise ValueError(f"Missing {len(keys - result.keys())} episodes in {folder}")
    return result


def audit_replies(rows):
    """Keep evaluator statuses alongside the actual saved reply sizes."""
    for key in sorted(rows):
        row = rows[key]
        folder = ROOT / row["episode_id"]
        meta = json.loads((folder / "result.json").read_text())
        logs = [json.loads(line) for line in (folder / "stats.jsonl").read_text().splitlines()]
        sizes = [(folder / r["answer_file"]).stat().st_size for r in logs]
        yield dict(answer_model=row["model"], problem_id=key[0], wording=key[1], arm=key[2],
                   expected_solvable=row["expected_solvable"], rounds=len(logs),
                   empty_replies=sizes.count(0),
                   truncated_replies=sum(r.get("finish_reason") == "length" for r in logs),
                   all_replies_empty=bool(sizes) and not any(sizes) and meta["answer"] in (None, ""),
                   final_status=row["validation_status"], task_correct=row["task_correct"],
                   answer_tokens=sum(r["total_tokens"] for r in logs),
                   revision_tokens=(meta.get("revision") or {}).get("loop1_tokens", 0),
                   episode_id=row["episode_id"])


def summarize(rows, arm):
    group = [r for r in rows.values() if r["variant"] == arm]
    checked = [r for r in group if r["task_correct"] in ("True", "False")]
    correct = sum(r["task_correct"] == "True" for r in checked)
    rates = []
    for label in ("True", "False"):
        subset = [r for r in checked if r["expected_solvable"] == label]
        rates.append(sum(r["task_correct"] == "True" for r in subset) / len(subset) if subset else None)
    s, u = rates
    h = None if None in rates else (2*s*u/(s+u) if s+u else 0)
    tokens = revisions = rounds = truncated = requests = 0
    seconds = 0.0
    for r in group:
        path = ROOT / r["episode_id"]
        meta = json.loads((path / "result.json").read_text())
        if (meta["feedback_mode"], meta["mapping_source"], meta["temperature"], meta["max_rounds"],
                meta["feedback_history"], meta.get("verbalizer_model")) != ("detailed", "call_b", 0.7, 5, "last", None):
            raise ValueError(f"Different protocol at {path}")
        logs = [json.loads(line) for line in (path / "stats.jsonl").read_text().splitlines()]
        if len(logs) != meta["rounds"]:
            raise ValueError(f"Incomplete stats at {path}")
        rounds += len(logs)
        truncated += sum(log.get("finish_reason") == "length" for log in logs)
        requests += (meta["revision"] or {}).get("n_requests", 0)
        tokens += sum(log["total_tokens"] for log in logs)
        revisions += (meta["revision"] or {}).get("loop1_tokens", 0)
        seconds += meta["problem_seconds"]
    return dict(answer_model=group[0]["model"], shape_model=group[0]["shape_model"], arm=arm,
                attempts=len(group), checked=len(checked), correct=correct, S=s, U=u, H=h,
                false_unsolvable=sum(r["validation_status"] == "unsolvable_incorrect" for r in group),
                answer_rounds=rounds, truncated_rounds=truncated, revision_requests=requests,
                answer_tokens=tokens, revision_tokens=revisions,
                loop2_seconds=round(seconds, 2), tokens_per_correct=round((tokens+revisions)/correct, 1)
                if correct and len(checked) == len(group) else None)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--peer", type=Path, help="Include another Gemma run with the same starting bundle")
    args = parser.parse_args()
    out = args.out
    save(out / "loop1_costs.csv", list(loop1_costs(out)))
    if not (out / "loop2/selection.json").exists():
        return
    selection = json.loads((out / "loop2/selection.json").read_text())
    pilot = selection["pilot"]
    keys = {(p, w, a) for p in (PILOT if pilot else cases())
            for w in (WORDINGS[:1] if pilot else WORDINGS) for a in ARMS}
    trial = indexed(out / "evaluation", keys, selection["answer_model"])
    baseline = indexed(BASE, keys, BASE.name)
    datasets = [trial, baseline]
    if args.peer:
        peer = json.loads((args.peer / "loop2/selection.json").read_text())
        if (peer["pilot"], peer["bundle"]) != (pilot, selection["bundle"]):
            raise ValueError("The other Gemma run requires the same dataset and starting validator")
        other = indexed(args.peer / "evaluation", keys, peer["answer_model"])
        datasets.insert(1, other)
        for key in keys:
            folders = [ROOT / data[key]["episode_id"] for data in datasets]
            if len({(p / "problem.txt").read_text() for p in folders}) != 1:
                raise ValueError(f"Different problem text for {key}")
            meta = [json.loads((p / "result.json").read_text()) for p in folders]
            for field in ("prompt_version", "checker_version", "expected_solvable"):
                if len({record[field] for record in meta}) != 1:
                    raise ValueError(f"Different {field} for {key}")
        save(out / "loop1_rounds.csv", [*loop1_rounds(out), *loop1_rounds(args.peer)])
        save(out / "episode_audit.csv", [row for data in datasets for row in audit_replies(data)])
    rows = [summarize(data, arm) for arm in ARMS for data in datasets]
    save(out / "comparison.csv", rows)


if __name__ == "__main__":
    main()
