"""Write table.tsv for one or more experiment folders: one row per model, ready to paste into (German) Excel.

Columns (tab-separated, decimal comma, "–" = nothing to average):
    Model
    Easy/Medium/Hard solved        solvable instances of that level with a valid solution
    Easy/Medium/Hard avg rounds    mean number of rounds over the solved runs only (1 = solved without feedback)
    Unsolvable recognized          answered UNSOLVABLE on an unsolvable instance
    Easy/Medium/Hard avg s         mean LLM response time (all rounds of a run) over the solved runs only

Only the last run of each (model, case) counts (see summarize.group_runs), and only if it is
complete (summarize.is_complete): an interrupted run has no outcome and is left out.

Run from the repository root:
    python loop_pipeline/extract.py loop_pipeline/results/2026-10-25_0118_baseline [more folders ...]
    -> loop_pipeline/results/2026-10-25_0118_baseline/table.tsv
"""

import sys
from collections import Counter
from pathlib import Path

if not __package__:   # run as a script (python loop_pipeline/extract.py): make the repo root importable
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from loop_pipeline.summarize import complete_runs, group_runs, load_rows, round_llm_seconds  # noqa: E402

LEVELS = ("Easy", "Medium", "Hard")
HEADER = ["Model",
          "Easy solved", "Easy avg rounds", "Medium solved", "Medium avg rounds", "Hard solved", "Hard avg rounds",
          "Unsolvable recognized", "Easy avg s", "Medium avg s", "Hard avg s"]


def extract(exp_dir):
    """[(model, Counter, solved)] in run order; the Counter has (level, "solved"/"total") and ("unsolvable", ...)
    keys, solved is {level: [(seconds, rounds) of each solved run]}."""
    counts, solved = {}, {}
    for (model, _), rounds in complete_runs(group_runs(load_rows(Path(exp_dir) / "stats.jsonl"))).items():
        last = rounds[-1]
        c = counts.setdefault(model, Counter())
        t = solved.setdefault(model, {level: [] for level in LEVELS})
        if last["expected_solvable"]:
            c[last["difficulty"], "total"] += 1
            if last.get("outcome") == "solved":
                c[last["difficulty"], "solved"] += 1
                t[last["difficulty"]].append((sum(round_llm_seconds(r) or 0 for r in rounds), last["round"]))
        else:
            c["unsolvable", "total"] += 1
            c["unsolvable", "solved"] += last.get("outcome") == "unsolvable_correct"
    return [(model, c, solved[model]) for model, c in counts.items()]


def average(values):
    """Mean with one decimal and a decimal comma; 2.0 -> "2", no values -> "–"."""
    if not values:
        return "–"
    mean = round(sum(values) / len(values), 1)
    return str(int(mean)) if mean == int(mean) else f"{mean:.1f}".replace(".", ",")


def table(exp_dir):
    rows = [HEADER]
    for model, c, t in extract(exp_dir):
        row = [model]
        for level in LEVELS:
            row += [c[level, "solved"], average([n for _, n in t[level]])]
        row.append(c["unsolvable", "solved"])
        row += [average([s for s, _ in t[level]]) for level in LEVELS]
        rows.append(row)
    return "\n".join("\t".join(str(v) for v in row) for row in rows) + "\n"


def write_table(exp_dir):
    text = table(exp_dir)
    (Path(exp_dir) / "table.tsv").write_text(text, encoding="utf-8")
    return text


if __name__ == "__main__":
    if len(sys.argv) < 2:
        raise SystemExit("Usage: python loop_pipeline/extract.py <experiment folder> [more folders ...]")
    for exp_dir in sys.argv[1:]:
        print(f"== {Path(exp_dir).name}\n{write_table(exp_dir)}")
