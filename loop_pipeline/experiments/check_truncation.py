#!/usr/bin/env python3
"""Live check of an E4 group for rounds that hit the output-token limit (finish_reason = "length").

Can run while the experiment is still running (it only reads stats.jsonl). Prints progress, every
truncated round, and the largest completion-token counts per model, so you can see how close the models
get to [llm] max_tokens.

Run from the repository root:
    python loop_pipeline/experiments/check_truncation.py --group 2026-11-08_e4h
"""

import argparse
import json
from collections import defaultdict
from pathlib import Path

RESULTS_DIR = Path(__file__).resolve().parent.parent / "results"


def main(argv=None):
    parser = argparse.ArgumentParser(description="Find rounds that hit the output-token limit in an E4 group.")
    parser.add_argument("--group", required=True)
    parser.add_argument("--results-dir", default=str(RESULTS_DIR))
    args = parser.parse_args(argv)

    rows, limit = [], None
    for exp_file in sorted(Path(args.results_dir).glob("*/experiment.json")):
        experiment = json.loads(exp_file.read_text(encoding="utf-8"))
        if (experiment.get("e4") or {}).get("group_id") != args.group:
            continue
        limit = experiment["e4"].get("max_tokens")
        stats = exp_file.parent / "stats.jsonl"
        if stats.is_file():
            rows += [json.loads(line) for line in stats.read_text(encoding="utf-8").splitlines() if line.strip()]
    if not rows:
        raise SystemExit(f"No rows for group {args.group} yet.")

    cases = list(dict.fromkeys(r["case_id"] for r in rows))
    print(f"Group {args.group}: max_tokens = {limit or 'server default'}; {len(rows)} rounds logged; "
          f"problems started: {len(cases)} (latest {cases[-1]})")
    truncated = [r for r in rows if r.get("finish_reason") == "length"]
    print(f"\nRounds that hit the limit: {len(truncated)}")
    for r in truncated:
        print(f"  {r['case_id']:10} {r['model']:24} round {r['round']:>2}  {r.get('completion_tokens')} tokens")
    largest = defaultdict(int)
    for r in rows:
        largest[r["model"]] = max(largest[r["model"]], int(r.get("completion_tokens") or 0))
    print("\nLargest completion tokens per model:")
    for model, tokens in sorted(largest.items(), key=lambda kv: -kv[1]):
        share = f" ({100 * tokens / limit:.0f}% of the limit)" if limit else ""
        print(f"  {model:24} {tokens}{share}")


if __name__ == "__main__":
    main()
