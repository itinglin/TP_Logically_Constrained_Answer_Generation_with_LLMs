"""Re-grade saved answers offline: what does checker v2 change compared with checker v1?

checker v2 (loop_checker.CHECKER_VERSION) grades the last complete graph of a reply even when it does
not parse, and treats an empty reply as a syntax error. checker v1 graded the fenced block with most
book/shelf subjects and skipped blocks that did not parse. This script reads experiment folders
(stats.jsonl, answers/, problems/), re-grades every saved round with both rules and reports

    - rounds where the two rules grade a different block,
    - rounds whose verdict (valid solution or not) changes,
    - runs whose final outcome changes,
    - empty replies (now "Turtle syntax", before "Given facts").

Nothing is written into the experiment folders. A changed verdict in a round that was not the last
one also means the original loop stopped too early (it saw "valid"); that cannot be replayed offline,
such runs are listed as "stopped on a verdict that v2 rejects".

Only rounds of the current prompt version are re-graded (older runs used another answer format).
The rules files and shacl.ttl of the working tree are used, so a folder made with older rules can
differ from its log for other reasons; the column "v1 differs from log" counts those rounds.

Run from the repository root:
    python loop_pipeline/rescore.py                                   # every folder in loop_pipeline/results
    python loop_pipeline/rescore.py loop_pipeline/results/<folder> [...] [--output report.md]
"""

import argparse
import sys
from collections import Counter
from pathlib import Path

if not __package__:   # run as a script (python loop_pipeline/rescore.py): make the repo root importable
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from loop_pipeline.answer_generation import PROMPT_VERSION, outcome, problem_from_text  # noqa: E402
from loop_pipeline.config import BASE_DIR  # noqa: E402
from loop_pipeline.loop_checker import (CHECKER_VERSION, check_graph, claims_unsolvable,  # noqa: E402
                                        extract_graph_block)
from loop_pipeline.summarize import load_rows, table  # noqa: E402

INPUT = BASE_DIR / "pipeline_input"
SHACL, ONTOLOGY = BASE_DIR / "shacl.ttl", INPUT / "Ontology.ttl"


def graded(text, problem, selection):
    """Which block a rule grades: its name, or "parse error"."""
    try:
        return extract_graph_block(text, problem, selection)[1]
    except Exception:
        return "parse error"


def rescore_folder(folder):
    """Counter of this folder and the list of changed rounds (dicts)."""
    folder = Path(folder)
    counts, changes, problems = Counter(), [], {}
    for row in load_rows(folder / "stats.jsonl"):
        answer_name = row.get("answer_file")
        if row.get("prompt_version") != PROMPT_VERSION or row.get("checker_version") == CHECKER_VERSION:
            counts["skipped (other prompt version, or graded with v2 already)"] += 1
            continue
        answer_file = folder / "answers" / answer_name if answer_name else None
        problem_file = folder / "problems" / f"{row.get('case_id')}.txt"
        rules_file = INPUT / str(row.get("rules_file"))
        if not (answer_file and answer_file.is_file() and problem_file.is_file() and rules_file.is_file()):
            counts["skipped (answer, problem or rules file missing)"] += 1
            continue
        key = (row["case_id"], row["rules_file"])
        if key not in problems:
            problems[key] = problem_from_text(problem_file.read_text(encoding="utf-8"),
                                              rules_file.read_text(encoding="utf-8"))
        problem, text = problems[key], answer_file.read_text(encoding="utf-8")
        counts["rounds"] += 1
        if claims_unsolvable(text):
            continue   # the UNSOLVABLE rule is the same in v1 and v2
        if not text.strip():
            counts["empty replies"] += 1
            continue   # not a valid solution under both rules; only the violation type changes
        old_block, new_block = graded(text, problem, "most_ids"), graded(text, problem, "final")
        if old_block == new_block:
            continue   # same block: same verdict
        counts["different block graded"] += 1
        consistency = row.get("consistency") or "python"
        old = check_graph(text, problem, SHACL, ONTOLOGY, consistency, "most_ids")
        new = check_graph(text, problem, SHACL, ONTOLOGY, consistency, "final")
        if row.get("conforms") is not None and old["conforms"] != row["conforms"]:
            counts["v1 differs from log"] += 1
        if old["conforms"] == new["conforms"]:
            continue
        counts["verdict changed"] += 1
        stopped_here = bool(row.get("final")) and row.get("stop_reason") in ("conforms", None)
        last_round = bool(row.get("final")) and not stopped_here
        counts["final outcome changed" if row.get("final") else "verdict changed in a non-final round"] += 1
        if stopped_here and old["conforms"]:
            counts["stopped on a verdict that v2 rejects"] += 1
        changes.append({
            "experiment": folder.name, "model": row.get("model"), "case": row.get("case_id"), "round": row.get("round"),
            "final": bool(row.get("final")), "blocks": f"{old_block} -> {new_block}",
            "v1": outcome(old, row.get("expected_solvable")), "v2": outcome(new, row.get("expected_solvable")),
            "more rounds were left": "yes" if stopped_here and row.get("round", 0) < row.get("max_rounds", 0)
                                     else "no" if (stopped_here or last_round) else "-",
        })
    return counts, changes


def report(folders):
    total, all_changes, rows = Counter(), [], []
    for folder in folders:
        counts, changes = rescore_folder(folder)
        total.update(counts)
        all_changes += changes
        if counts["rounds"]:
            rows.append([Path(folder).name, counts["rounds"], counts["empty replies"], counts["different block graded"],
                         counts["verdict changed"], counts["final outcome changed"], counts["v1 differs from log"]])
    out = [f"# Re-grading saved answers: checker v1 -> {CHECKER_VERSION}", "",
           f"Folders: {len(folders)} given, {len(rows)} with rounds of prompt version `{PROMPT_VERSION}`.", ""]
    out += [f"- **{name}**: {value}" for name, value in sorted(total.items())] + [""]
    header = ["experiment", "rounds", "empty replies", "different block", "verdict changed", "final outcome changed",
              "v1 differs from log"]
    out += ["## Per experiment (only folders where a different block is graded or a reply is empty)", "",
            table(header, [r for r in rows if r[2] or r[3]]) if any(r[2] or r[3] for r in rows) else "None.", ""]
    out += ["## Rounds whose verdict changes", ""]
    if all_changes:
        keys = list(all_changes[0])
        out += [table(keys, [[change[k] for k in keys] for change in all_changes]), ""]
    else:
        out += ["None.", ""]
    return "\n".join(out)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("folders", nargs="*", help="experiment folders (default: all of loop_pipeline/results)")
    parser.add_argument("--output", help="also write the report to this Markdown file")
    args = parser.parse_args()
    chosen = [Path(f) for f in args.folders] or sorted(p.parent for p in (BASE_DIR / "results").glob("*/stats.jsonl"))
    text = report(chosen)
    print(text)
    if args.output:
        Path(args.output).write_text(text + "\n", encoding="utf-8")
