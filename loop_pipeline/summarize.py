"""Write summary.md for one experiment folder (results/{experiment_id}/).

Reads stats.jsonl (+ experiment.json if present) and writes three tables:
  1. outcome per model and case (with the number of rounds used)
  2. per model: solved / solvable, correct UNSOLVABLE / unsolvable, tokens, time
  3. number of violations per round, e.g. 33 -> 12 -> 8, and the most frequent rules

Run from the repository root:
    python loop_pipeline/summarize.py loop_pipeline/results/2026-10-18_1300_first_run
"""

import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

DIFFICULTY_ORDER = {"Easy": 0, "Medium": 1, "Hard": 2}
SHORT = {"solved": "solved", "unsolvable_correct": "UNSOLVABLE ok", "unsolvable_wrong": "UNSOLVABLE wrong",
         "failed": "failed", "checker_mismatch": "CHECKER BUG", None: "incomplete"}


def load_rows(stats_file):
    return [json.loads(line) for line in Path(stats_file).read_text(encoding="utf-8").splitlines() if line.strip()]


def group_runs(rows):
    """{(model, case_id): [round rows sorted by round]}; a re-run of the same pair keeps only the latest run_id."""
    runs = defaultdict(list)
    for r in rows:
        runs[(r["model"], r["case_id"], r["run_id"])].append(r)
    latest = {}
    for (model, case_id, run_id), rounds in sorted(runs.items(), key=lambda kv: kv[0][2]):
        latest[(model, case_id)] = sorted(rounds, key=lambda r: r["round"])
    return latest


def table(header, rows):
    lines = ["| " + " | ".join(header) + " |", "|" + "---|" * len(header)]
    lines += ["| " + " | ".join(str(c) for c in row) + " |" for row in rows]
    return "\n".join(lines)


def summarize(exp_dir):
    exp_dir = Path(exp_dir)
    stats_file = exp_dir / "stats.jsonl"
    exp_file = exp_dir / "experiment.json"
    experiment = json.loads(exp_file.read_text(encoding="utf-8")) if exp_file.is_file() else {}
    out = [f"# Experiment {experiment.get('experiment_id', exp_dir.name)}", ""]

    if experiment:
        keys = ["note", "started", "finished", "max_rounds", "temperature", "feedback_mode", "precheck", "case_ids"]
        out += [f"- **{k}**: {experiment[k]}" for k in keys if experiment.get(k) not in (None, "", [])]
        for model, error in experiment.get("errors", {}).items():
            out.append(f"- **error** {model}: {error}")
        out.append("")

    if not stats_file.is_file():
        return "\n".join(out + ["No stats.jsonl in this folder."])

    runs = group_runs(load_rows(stats_file))
    models = list(dict.fromkeys(m for m, _ in runs))
    cases = sorted({c for _, c in runs}, key=lambda c: (DIFFICULTY_ORDER.get(c.split("_")[0].capitalize(), 9), c))
    solvable = {c: rounds[0]["expected_solvable"] for (_, c), rounds in runs.items()}

    # 1. outcome per model and case
    header = ["model"] + [f"{c} ({'solv' if solvable[c] else 'unsolv'})" for c in cases]
    rows = []
    for m in models:
        row = [m]
        for c in cases:
            rounds = runs.get((m, c))
            row.append(f"{SHORT[rounds[-1]['outcome']]} (r{rounds[-1]['round']})" if rounds else "-")
        rows.append(row)
    out += ["## 1. Outcome per case (rN = rounds used)", "", table(header, rows), ""]

    # 2. per model
    rows = []
    for m in models:
        mine = [(c, rs) for (mm, c), rs in runs.items() if mm == m]
        sol = [rs for c, rs in mine if solvable[c]]
        uns = [rs for c, rs in mine if not solvable[c]]
        solved = [rs for rs in sol if rs[-1]["outcome"] == "solved"]
        avg_rounds = f"{sum(rs[-1]['round'] for rs in solved) / len(solved):.1f}" if solved else "-"
        first_round = sum(1 for rs in solved if rs[-1]["round"] == 1)
        tokens = sum((r["completion_tokens"] or 0) for _, rs in mine for r in rs)
        seconds = sum((r["seconds"] or 0) for _, rs in mine for r in rs)
        rows.append([m, f"{len(solved)}/{len(sol)}", first_round, avg_rounds,
                     f"{sum(rs[-1]['outcome'] == 'unsolvable_correct' for rs in uns)}/{len(uns)}",
                     sum(rs[-1]["outcome"] == "unsolvable_wrong" for rs in sol), tokens, round(seconds)])
    header = ["model", "solved", "solved in r1", "avg rounds (solved)", "UNSOLVABLE correct",
              "gave up on solvable", "completion tokens", "seconds"]
    out += ["## 2. Per model", "", table(header, rows), ""]

    # 3. violations per round and most frequent rules
    rows = []
    for m in models:
        for c in cases:
            rounds = runs.get((m, c))
            if not rounds:
                continue
            trend = " -> ".join("UNSOLVABLE" if r["unsolvable"] else str(r["n_violations"]) for r in rounds)
            rules = Counter()
            for r in rounds:
                rules.update(r["by_rule"] or {})
            rows.append([m, c, trend, ", ".join(f"{k} x{v}" for k, v in rules.most_common(3)) or "-"])
    out += ["## 3. Violations per round", "", table(["model", "case", "violations per round", "top rules (all rounds)"], rows), ""]
    return "\n".join(out)


def write_summary(exp_dir):
    text = summarize(exp_dir)
    (Path(exp_dir) / "summary.md").write_text(text + "\n", encoding="utf-8")
    return text


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("Usage: python loop_pipeline/summarize.py <experiment folder>")
    print(write_summary(sys.argv[1]))
