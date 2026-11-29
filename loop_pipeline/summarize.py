"""Write summary.md for one experiment folder (results/{experiment_id}/).

Reads stats.jsonl (+ experiment.json if present) and writes five tables:
  1. outcome per model and case (with the number of rounds used)
  2. per model: solved / solvable, unsolved, correct UNSOLVABLE / unsolvable, syntactically valid rounds,
     tokens, total pipeline time (model_times in experiment.json) and LLM response time (total and per round)
  3. number of violations per round with fixed/new counts, e.g. 33 -> 12 (-25/+4) -> 8 (-6/+2),
     and the most frequent rules
  4. every round: syntax, violations, which violations were fixed / new, tokens, response time
  5. per model and problem: total LLM response time and end-to-end problem time

Older stats.jsonl files without the newer fields (syntax_valid, fixed_violations, ...) show "-" there.

Incomplete runs: a (model, case) whose latest run has no final row (the experiment was interrupted
or a request failed with on_llm_error = "raise") has no outcome. All reports (this file, extract.py,
results_table.py) use is_complete() and leave such runs out of every ratio and average; summary.md
shows them as "incomplete" in table 1 and counts them per model in table 2. A run that ended with
the outcome "llm_error" is complete and counts as not solved / not identified.

Run from the repository root:
    python loop_pipeline/summarize.py loop_pipeline/results/2026-10-18_1300_first_run
"""

import argparse
import json
from collections import Counter, defaultdict
from pathlib import Path

DIFFICULTY_ORDER = {"Easy": 0, "Medium": 1, "Hard": 2}
SHORT = {"solved": "solved", "unsolvable_correct": "UNSOLVABLE ok", "unsolvable_wrong": "UNSOLVABLE wrong",
         "failed": "failed", "checker_mismatch": "CHECKER BUG", "llm_timeout": "LLM timeout",
         "llm_error": "LLM error", None: "incomplete"}


def is_complete(rounds):
    """A run is complete when its last round is final (then it has an outcome)."""
    return bool(rounds) and bool(rounds[-1].get("final"))


def complete_runs(runs):
    """group_runs() without the incomplete runs."""
    return {pair: rounds for pair, rounds in runs.items() if is_complete(rounds)}


def completed_pairs(rows):
    """{(model, case_id)} whose latest run is complete (run_batch --resume skips them)."""
    return set(complete_runs(group_runs(rows)))


def unsolvable_label(r):
    """UNSOLVABLE? = the loop asked for a confirmation; UNSOLVABLE = counted (confirmed or last round)."""
    return "UNSOLVABLE?" if r.get("confirmation_requested") else "UNSOLVABLE"


def format_rows(models, runs):
    """Rows of the answer-format table, or [] for experiments before prompt version final_answer_v1."""
    rows = []
    for m in models:
        mine = [rs for (mm, _), rs in runs.items() if mm == m]
        rounds = [r for rs in mine for r in rs]
        followed = [r["format_followed"] for r in rounds if r.get("format_followed") is not None]
        if not followed and not any("confirmation_requested" in r for r in rounds):
            continue
        requested = withdrawn = withdrawn_solved = 0
        for rs in mine:
            for r, nxt in zip(rs, rs[1:]):
                if r.get("confirmation_requested"):
                    requested += 1
                    if not nxt.get("unsolvable"):
                        withdrawn += 1
                        withdrawn_solved += rs[-1].get("outcome") == "solved"
        rows.append([m, f"{sum(followed)}/{len(followed)}" if followed else "-", requested, withdrawn,
                     withdrawn_solved])
    return rows


def load_rows(stats_file):
    return [json.loads(line) for line in Path(stats_file).read_text(encoding="utf-8").splitlines() if line.strip()]


def group_runs(rows):
    """{(model, case_id): [round rows sorted by round]}; a re-run of the same pair keeps only the latest run_id."""
    runs = defaultdict(list)
    last_position = {}
    for position, r in enumerate(rows):
        key = (r["model"], r["case_id"], r["run_id"])
        runs[key].append(r)
        last_position[key] = position
    latest_keys = {}
    for key in runs:
        pair = key[:2]
        if pair not in latest_keys or last_position[key] > last_position[latest_keys[pair]]:
            latest_keys[pair] = key
    return {pair: sorted(runs[key], key=lambda r: r["round"]) for pair, key in latest_keys.items()}


def fmt(value, digits=1):
    return "-" if value is None else f"{value:.{digits}f}" if isinstance(value, float) else str(value)


def mean(values):
    values = [v for v in values if v is not None]
    return sum(values) / len(values) if values else None


def round_llm_seconds(row):
    """Per-round LLM latency, accepting both the explicit and legacy field names."""
    explicit = row.get("llm_seconds")
    return row.get("seconds") if explicit is None else explicit


def names(items, limit=4):
    """["Rule 4 @ S1", ...] -> "Rule 4 @ S1, ... (+2 more)"; None (not logged) -> "-"."""
    if items is None:
        return "-"
    shown = ", ".join(items[:limit]) or "none"
    return shown + (f" (+{len(items) - limit} more)" if len(items) > limit else "")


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
        keys = ["note", "started", "finished", "max_rounds", "temperature", "feedback_mode", "precheck",
                "prompt_version", "checker_version", "case_ids"]
        out += [f"- **{k}**: {experiment[k]}" for k in keys if experiment.get(k) not in (None, "", [])]
        wall_seconds = experiment.get("wall_seconds", experiment.get("seconds"))
        if wall_seconds is not None:
            out.insert(3, f"- **wall-clock seconds**: {wall_seconds}")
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
            label = SHORT.get(rounds[-1].get("outcome"), rounds[-1].get("outcome")) if rounds else None
            row.append(f"{label} (r{rounds[-1]['round']})" if rounds else "-")
        rows.append(row)
    out += ["## 1. Outcome per case (rN = rounds used)", "", table(header, rows), ""]

    # 2. per model; total s = wall-clock time of the whole pipeline (experiment.json), LLM s = response time only
    model_times = experiment.get("model_times", {})
    rows = []
    for m in models:
        every = [(c, rs) for (mm, c), rs in runs.items() if mm == m]
        mine = [(c, rs) for c, rs in every if is_complete(rs)]   # incomplete runs have no outcome
        sol = [rs for c, rs in mine if solvable[c]]
        uns = [rs for c, rs in mine if not solvable[c]]
        solved = [rs for rs in sol if rs[-1]["outcome"] == "solved"]
        avg_rounds = fmt(mean([rs[-1]["round"] for rs in solved]))
        first_round = sum(1 for rs in solved if rs[-1]["round"] == 1)
        all_rounds = [r for _, rs in mine for r in rs]
        syntax = [r["syntax_valid"] for r in all_rounds if r.get("syntax_valid") is not None]
        tokens = sum((r.get("completion_tokens") or 0) for r in all_rounds)
        seconds = sum((round_llm_seconds(r) or 0) for r in all_rounds)
        problem_llm_seconds = [sum((round_llm_seconds(r) or 0) for r in rs) for _, rs in mine]
        model_time = model_times.get(m, {})
        batch_seconds = model_time.get("batch_seconds", model_time.get("seconds"))
        rows.append([m, f"{len(solved)}/{len(sol)}", len(sol) - len(solved), len(every) - len(mine),
                     first_round, avg_rounds,
                     f"{sum(rs[-1]['outcome'] == 'unsolvable_correct' for rs in uns)}/{len(uns)}",
                     sum(rs[-1]["outcome"] == "unsolvable_wrong" for rs in sol),
                     f"{sum(syntax)}/{len(syntax)}" if syntax else "-",
                     tokens, fmt(mean([r.get("total_tokens") for r in all_rounds]), 0),
                     fmt(batch_seconds, 0), round(seconds), fmt(mean(problem_llm_seconds)),
                     fmt(mean([round_llm_seconds(r) for r in all_rounds]))])
    header = ["model", "solved", "unsolved", "incomplete", "solved in r1", "avg rounds (solved)", "UNSOLVABLE correct",
              "gave up on solvable", "syntax valid rounds", "completion tokens", "avg tokens/round",
              "model batch e2e s", "model LLM s", "avg problem LLM s", "avg LLM response s/round"]
    out += ["## 2. Per model", "", table(header, rows), ""]

    rows = format_rows(models, runs)
    if rows:
        header = ["model", "rounds with final answer format", "UNSOLVABLE confirmations asked",
                  "UNSOLVABLE withdrawn", "withdrawn, then solved"]
        out += ["### Answer format and UNSOLVABLE confirmations", "", table(header, rows), ""]

    # 3. violations per round and most frequent rules
    rows = []
    for m in models:
        for c in cases:
            rounds = runs.get((m, c))
            if not rounds:
                continue
            steps = []
            for r in rounds:
                step = (unsolvable_label(r) if r.get("unsolvable") else
                        "LLM error" if r.get("outcome") == "llm_error" else fmt(r.get("n_violations")))
                if r.get("fixed") is not None:
                    step += f" (-{r['fixed']}/+{r['new']})"
                steps.append(step)
            trend = " -> ".join(steps)
            rules = Counter()
            for r in rounds:
                rules.update(r.get("by_rule") or {})
            rows.append([m, c, trend, ", ".join(f"{k} x{v}" for k, v in rules.most_common(3)) or "-"])
    out += ["## 3. Violations per round (-fixed/+new compared with the previous round)", "",
            table(["model", "case", "violations per round", "top rules (all rounds)"], rows), ""]

    # 4. every round
    rows = []
    for m in models:
        for c in cases:
            for r in runs.get((m, c), []):
                rows.append([m, c, r["round"], fmt(r.get("syntax_valid")),
                             unsolvable_label(r) if r.get("unsolvable") else
                             "LLM error" if r.get("outcome") == "llm_error" else fmt(r.get("n_violations")),
                             names(r.get("fixed_violations")), names(r.get("new_violations")),
                             fmt(r.get("prompt_tokens")), fmt(r.get("completion_tokens")),
                             fmt(round_llm_seconds(r))])
    header = ["model", "case", "round", "syntax valid", "violations", "fixed", "new",
              "prompt tokens", "completion tokens", "LLM response s"]
    out += ["## 4. Per round", "", table(header, rows), ""]

    # 5. per-problem timing. LLM time is recoverable from legacy rows; end-to-end time is new.
    rows = []
    for m in models:
        for c in cases:
            rounds = runs.get((m, c))
            if not rounds:
                continue
            llm_seconds = sum((round_llm_seconds(r) or 0) for r in rounds)
            rows.append([m, c, len(rounds), fmt(llm_seconds), fmt(rounds[-1].get("problem_seconds"))])
    out += ["## 5. Per problem timing", "",
            table(["model", "case", "rounds", "LLM s", "problem e2e s"], rows), ""]
    return "\n".join(out).rstrip()


def write_summary(exp_dir, output_file=None):
    """Generate a summary, optionally writing it outside the source experiment folder."""
    text = summarize(exp_dir)
    output_file = Path(output_file) if output_file else Path(exp_dir) / "summary.md"
    output_file.parent.mkdir(parents=True, exist_ok=True)
    output_file.write_text(text + "\n", encoding="utf-8")
    return text


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Generate an experiment summary.")
    parser.add_argument("experiment_dir", help="folder containing experiment.json and stats.jsonl")
    parser.add_argument("--output", help="optional output path; default: <experiment_dir>/summary.md")
    args = parser.parse_args()
    print(write_summary(args.experiment_dir, args.output))
