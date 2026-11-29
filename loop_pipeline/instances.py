"""Converter: generated instance (row of Problem_instance_generator/generated_data/*.csv) -> problem text for the LLM.

The problem text has the same format as pipeline_input/problem.txt, so answer_generation.parse_problem()
reads it back, and it is sent to the LLM as the user message:

    Books:
    - B1: topic Genetics, size Large, rare true, series Series1
    Shelves:
    - S1: capacity 3, size Oversized, collection Special

Attributes that are not given in the instance (None) are left out; the rules define their defaults.
The topic hierarchy is not part of the problem text: it is Rule 9 in rules_hard.txt.

Command line (writes one <case_id>.txt per instance):
    python loop_pipeline/instances.py Problem_instance_generator/generated_data/easy_instances.csv [--out problems/]
"""

import argparse
import re
import sys
from pathlib import Path

if not __package__:   # run as a script (python loop_pipeline/instances.py): make the repo root importable
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from Problem_instance_generator.generate_instances import load_csv, to_problem  # noqa: E402
from loop_pipeline.vocab import EX  # noqa: E402


def _number(item):
    """B10 -> 10, so books and shelves are listed as B1, B2, ..., B10."""
    return int(re.sub(r"\D", "", item["id"]) or 0)


def instance_to_problem_text(instance):
    lines = ["Books:"]
    for b in sorted(instance["books"], key=_number):
        parts = [f"topic {b['topic']}"]
        if b.get("size") is not None:
            parts.append(f"size {b['size']}")
        if b.get("isRare") is not None:
            parts.append(f"rare {str(b['isRare']).lower()}")
        if b.get("series") is not None:
            parts.append(f"series {b['series']}")
        lines.append(f"- {b['id']}: {', '.join(parts)}")
    lines += ["", "Shelves:"]
    for s in sorted(instance["shelves"], key=_number):
        parts = [f"capacity {s['capacity']}"]
        if s.get("size") is not None:
            parts.append(f"size {s['size']}")
        if s.get("collection") is not None:
            parts.append(f"collection {s['collection']}")
        lines.append(f"- {s['id']}: {', '.join(parts)}")
    return "\n".join(lines) + "\n"


def solution_to_turtle(problem, assignment):
    """A complete answer graph in the format the LLM is asked for (used by the tests)."""
    lines = [f"@prefix : <{EX}> .", ""]
    for book, attributes in problem["books"].items():
        parts = [":Book", f":bookTopic :{attributes['topic']}"]
        if "size" in attributes:
            parts.append(f":bookSize :{attributes['size']}")
        if "rare" in attributes:
            parts.append(f":isRare {str(attributes['rare']).lower()}")
        if "series" in attributes:
            parts.append(f":series :{attributes['series']}")
        if book in assignment:
            parts.append(f":storedOn :{assignment[book]}")
        lines.append(f":{book} a " + " ;\n    ".join(parts) + " .")
    for shelf, attributes in problem["shelves"].items():
        parts = [":Shelf", f":capacity {attributes['capacity']}"]
        if "size" in attributes:
            parts.append(f":shelfSize :{attributes['size']}")
        if "collection" in attributes:
            parts.append(f":collection :{attributes['collection']}")
        lines.append(f":{shelf} a " + " ;\n    ".join(parts) + " .")
    for topic, parents in problem.get("topics", {}).items():
        links = "".join(f" ;\n    :ParentTopic :{p}" for p in parents)
        lines.append(f":{topic} a :Topic{links} .")
    for series in sorted({b["series"] for b in problem["books"].values() if "series" in b}):
        lines.append(f":{series} a :Series .")
    return "\n".join(lines) + "\n"


def write_problem_files(csv_path, out_dir):
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    rows = load_csv(csv_path)
    for row in rows:
        (out_dir / f"{row['case_id']}.txt").write_text(instance_to_problem_text(row), encoding="utf-8")
    return len(rows)


__all__ = ["instance_to_problem_text", "solution_to_turtle", "load_csv", "to_problem", "write_problem_files"]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Convert generated instances to problem text files.")
    parser.add_argument("csv", help="CSV written by Problem_instance_generator/generate_instances.py")
    parser.add_argument("--out", default="problems", help="output folder (default: problems/)")
    args = parser.parse_args()
    n = write_problem_files(args.csv, args.out)
    print(f"{n} problem files written to {args.out}")
