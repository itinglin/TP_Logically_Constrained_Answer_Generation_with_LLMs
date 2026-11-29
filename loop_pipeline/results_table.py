"""Per-model results table over the last N completed experiments (default 4).

An experiment counts as completed when experiment.json has a "finished" timestamp; running
folders are skipped. Experiments are ordered by their "started" time. A run that stopped with an
error (e.g. APITimeoutError) still has a finished timestamp; only its finished cases are counted.

Columns (one row per model and experiment):
  solvable correct                      solved / solvable cases
  solvable correct (only hard problems) solved / solvable cases with difficulty Hard
  unsolvable identified                 correct UNSOLVABLE / unsolvable cases
  avg rounds per solved                 mean rounds used by the solved cases
  avg rounds per hard solved            the same, Hard cases only
  avg tokens per round                  mean total_tokens (prompt + completion) per round
  model LLM s                           sum of the LLM response time of every round
  avg LLM response s/round              mean LLM response time per round

Run from the repository root:
    python loop_pipeline/results_table.py                     # last 4 completed experiments
    python loop_pipeline/results_table.py -n 6 --tag baseline_shacl --csv out.csv --xlsx out.xlsx
"""

import argparse
import csv
import json
import sys
from pathlib import Path

if not __package__:   # run as a script (python loop_pipeline/results_table.py): make the repo root importable
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from loop_pipeline.summarize import (complete_runs, fmt, group_runs, load_rows, mean, round_llm_seconds,  # noqa: E402
                                     table)

RESULTS = Path(__file__).parent / "results"
HEADER = ["Model", "run_id", "solvable correct", "solvable correct (only hard problems)",
          "unsolvable identified", "avg rounds per solved", "avg rounds per hard solved",
          "avg tokens per round", "model LLM s", "avg LLM response s/round"]
DIGITS = [None, None, None, None, None, 2, 2, 0, 0, 1]   # display precision per column (None = as is)


def completed_experiments(results_dir, n, tag=None):
    """The last n experiment folders with a finished timestamp, oldest first."""
    found = []
    for exp_file in Path(results_dir).glob("*/experiment.json"):
        exp = json.loads(exp_file.read_text(encoding="utf-8"))
        if exp.get("finished") and (exp_file.parent / "stats.jsonl").is_file() \
                and (tag is None or tag in exp_file.parent.name):
            found.append((exp.get("started", ""), exp_file.parent, exp))
    found.sort(key=lambda item: item[0])
    return [(folder, exp) for _, folder, exp in found[-n:]]


def ratio(hits, total):
    return f"{hits}/{total}" if total else "-"


def experiment_rows(folder, exp):
    """Rows with raw values (numbers or None); finished cases only."""
    runs = complete_runs(group_runs(load_rows(folder / "stats.jsonl")))   # {(model, case): [rounds]}
    models = exp.get("models") or list(dict.fromkeys(m for m, _ in runs))
    rows = []
    for m in models:
        mine = [rs for (mm, _), rs in runs.items() if mm == m]
        if not mine:
            continue
        solvable = [rs for rs in mine if rs[0]["expected_solvable"]]
        unsolvable = [rs for rs in mine if not rs[0]["expected_solvable"]]
        hard = [rs for rs in solvable if rs[0]["difficulty"] == "Hard"]
        solved = [rs for rs in solvable if rs[-1]["outcome"] == "solved"]
        hard_solved = [rs for rs in hard if rs[-1]["outcome"] == "solved"]
        all_rounds = [r for rs in mine for r in rs]
        llm = [round_llm_seconds(r) for r in all_rounds]
        rows.append([
            m,
            exp.get("experiment_id", folder.name),
            ratio(len(solved), len(solvable)),
            ratio(len(hard_solved), len(hard)),
            ratio(sum(rs[-1]["outcome"] == "unsolvable_correct" for rs in unsolvable), len(unsolvable)),
            mean([rs[-1]["round"] for rs in solved]),
            mean([rs[-1]["round"] for rs in hard_solved]),
            mean([r.get("total_tokens") for r in all_rounds]),
            float(sum(s or 0 for s in llm)),
            mean(llm),
        ])
    return rows


def experiment_info(folder, exp):
    """One row for the Experiments sheet."""
    finished = len(complete_runs(group_runs(load_rows(folder / "stats.jsonl"))))
    planned = len(exp.get("models", [])) * len(exp.get("case_ids", []))
    errors = "; ".join(f"{k}: {v}" for k, v in exp.get("errors", {}).items())
    return [exp.get("experiment_id", folder.name), exp.get("feedback_mode"), exp.get("consistency"),
            exp.get("max_rounds"), exp.get("temperature"), exp.get("prompt_version"), exp.get("started"),
            exp.get("finished"), exp.get("wall_seconds"), f"{finished}/{planned}", errors or "-"]


INFO_HEADER = ["run_id", "feedback mode", "consistency", "max rounds", "temperature", "prompt version",
               "started", "finished", "wall-clock s", "cases finished", "errors"]


DECIMAL = ","   # decimal separator in the printed table and the CSV (German style: 1,29)


def number(value, digits):
    """1.2857 -> "1,29" ("-" for None); only numeric columns, so model names like qwen3.8 stay as they are."""
    return fmt(None if value is None else float(value), digits).replace(".", DECIMAL)


def formatted(row):
    return [v if d is None else number(v, d) for v, d in zip(row, DIGITS)]


def write_xlsx(path, rows, infos):
    from openpyxl import Workbook
    from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
    from openpyxl.utils import get_column_letter

    font, bold = Font(name="Arial", size=10), Font(name="Arial", size=10, bold=True, color="FFFFFF")
    fill = PatternFill("solid", fgColor="1F4E78")
    band = PatternFill("solid", fgColor="EEF3F8")
    thin = Border(bottom=Side(style="thin", color="BFBFBF"))
    number_formats = {5: "0.00", 6: "0.00", 7: "#,##0", 8: "#,##0", 9: "0.0"}

    wb = Workbook()
    ws = wb.active
    ws.title = "Results"
    ws.append(HEADER)
    for row in rows:
        ws.append(["-" if v is None else v for v in row])
    model_index = -1
    previous_model = None
    for row in ws.iter_rows(min_row=2):
        model = row[0].value
        if model != previous_model:
            model_index, previous_model = model_index + 1, model
        for c, cell in enumerate(row):
            cell.font, cell.border = font, thin
            if model_index % 2:
                cell.fill = band          # alternate shading per model block
            if c in number_formats and isinstance(cell.value, (int, float)):
                cell.number_format = number_formats[c]
            cell.alignment = Alignment(horizontal="left" if c < 2 else "right")
    widths = [24, 32, 11, 14, 12, 11, 12, 11, 10, 13]
    for c, (cell, width) in enumerate(zip(ws[1], widths), start=1):
        cell.font, cell.fill = bold, fill
        cell.alignment = Alignment(wrap_text=True, vertical="center", horizontal="center")
        ws.column_dimensions[get_column_letter(c)].width = width
    ws.row_dimensions[1].height = 42
    ws.freeze_panes = "C2"
    ws.auto_filter.ref = ws.dimensions

    notes = ["Notes",
             "x/y = correct / cases of that kind that finished in the run; '-' = no such case or nothing solved.",
             "avg tokens per round = prompt + completion tokens; the prompt includes the conversation so far.",
             "model LLM s / avg LLM response s/round = client-side response time (includes network and server queue).",
             "Runs that stopped with an error count only their finished cases (see the Experiments sheet)."]
    start = ws.max_row + 2
    for i, text in enumerate(notes):
        cell = ws.cell(row=start + i, column=1, value=text)
        cell.font = Font(name="Arial", size=10, bold=(i == 0), italic=(i > 0))

    wi = wb.create_sheet("Experiments")
    wi.append(INFO_HEADER)
    for info in infos:
        wi.append(info)
    for row in wi.iter_rows(min_row=2):
        for cell in row:
            cell.font, cell.border = font, thin
    for c, (cell, width) in enumerate(zip(wi[1], [32, 13, 12, 10, 11, 15, 26, 26, 12, 13, 40]), start=1):
        cell.font, cell.fill = bold, fill
        cell.alignment = Alignment(wrap_text=True, vertical="center", horizontal="center")
        wi.column_dimensions[get_column_letter(c)].width = width
    wi.freeze_panes = "A2"
    wb.save(path)


def main():
    parser = argparse.ArgumentParser(description="Per-model results table over the last completed experiments.")
    parser.add_argument("-n", type=int, default=4, help="number of completed experiments (default 4)")
    parser.add_argument("--tag", help="only experiment folders whose name contains this text")
    parser.add_argument("--results", default=RESULTS, help="results folder (default loop_pipeline/results)")
    parser.add_argument("--csv", help="also write the table to this CSV file")
    parser.add_argument("--xlsx", help="also write the table (+ an Experiments sheet) to this Excel file")
    parser.add_argument("--by-run", action="store_true", help="group rows by experiment instead of by model")
    args = parser.parse_args()

    experiments = completed_experiments(args.results, args.n, args.tag)
    if not experiments:
        raise SystemExit("No completed experiments found.")
    rows = [row for folder, exp in experiments for row in experiment_rows(folder, exp)]
    if not args.by_run:   # same model's experiments next to each other; experiment order is kept (stable sort)
        order = list(dict.fromkeys(row[0] for row in rows))
        rows.sort(key=lambda row: order.index(row[0]))

    print("Experiments: " + ", ".join(f"{folder.name} ({exp.get('feedback_mode')})" for folder, exp in experiments))
    print()
    print(table(HEADER, [formatted(r) for r in rows]))
    if args.csv:
        with open(args.csv, "w", newline="", encoding="utf-8") as f:
            # a decimal comma needs ";" as the field separator (what Excel expects in German locales)
            csv.writer(f, delimiter=";" if DECIMAL == "," else ",").writerows([HEADER, *(formatted(r) for r in rows)])
        print(f"\nWritten: {args.csv}")
    if args.xlsx:
        write_xlsx(args.xlsx, rows, [experiment_info(folder, exp) for folder, exp in experiments])
        print(f"Written: {args.xlsx}")


if __name__ == "__main__":
    main()
