"""Merge component-ablation exports and report final-answer metrics; no LLM calls."""
import argparse
from collections import Counter, defaultdict
import csv
import json
from pathlib import Path
import shutil
import sys

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from loop_pipeline.experiments.component_ablation import MODELS, VARIANTS, cell_path, fingerprint, write_json
from loop_pipeline.experiments.component_ablation_data import digest


def tree_digest(folder):
    return fingerprint({str(p.relative_to(folder)): digest(p) for p in sorted(folder.rglob("*")) if p.is_file()})


def read_sessions(inputs):
    sessions = {}
    contract_id = None
    for source in map(Path, inputs):
        manifests = [source / "run.json"] if (source / "run.json").is_file() else sorted(source.rglob("run.json"))
        if not manifests:
            raise ValueError(f"No component-ablation run.json found in {source}")
        for path in manifests:
            run = json.loads(path.read_text(encoding="utf-8"))
            if run["contract_id"] != fingerprint(run["contract"]):
                raise ValueError(f"Invalid provenance fingerprint: {path}")
            design = run["contract"]["configuration"]["ablation"]
            expected_repetitions = [{"repetition": n, "seed": s if design["sampling"] == "seeded" else None,
                                     "seed_label": s} for n, s in enumerate(design["seeds"], 1)]
            if (run["cases"] != run["contract"]["cases"] or run["repetitions"] != expected_repetitions
                    or not run["models"] or set(run["models"]) - set(MODELS)
                    or len(set(run["models"])) != len(run["models"])):
                raise ValueError(f"Run plan differs from frozen contract: {path}")
            if contract_id is not None and run["contract_id"] != contract_id:
                raise ValueError("Cannot combine different commits, datasets, prompts, dependencies or scientific settings")
            contract_id = run["contract_id"]
            key = run["session_id"]
            if Path(key).name != key:
                raise ValueError("Invalid session ID")
            if key in sessions:
                if tree_digest(sessions[key][0]) != tree_digest(path.parent):
                    raise ValueError(f"Conflicting copies of session {key}")
                continue  # An identical transferred session is counted only once.
            sessions[key] = (path.parent, run)
    # Reject overlapping jobs rather than silently choosing the latest repetition.
    owners = {}
    for key, (_, run) in sessions.items():
        for model in run["models"]:
            for rep in run["repetitions"]:
                for variant in VARIANTS:
                    for case in run["cases"]:
                        cell = (model, variant, rep["repetition"], case["case_id"])
                        if cell in owners:
                            raise ValueError(f"Duplicate logical trajectory {cell}; choose one source session explicitly")
                        owners[cell] = key
    return sessions


def merge(inputs, output):
    sessions = read_sessions(inputs)
    output = Path(output).resolve()
    if any(output == folder.resolve() or folder.resolve() in output.parents for folder, _ in sessions.values()):
        raise ValueError("Merge destination must be outside source sessions")
    output.mkdir(parents=True, exist_ok=False)
    for session_id, (folder, _) in sessions.items():
        shutil.copytree(folder, output / session_id)  # copytree never replaces an existing destination
    write_json(output / "merge.json", {"sessions": sorted(sessions),
                                       "contract_id": next(iter(sessions.values()))[1]["contract_id"]})
    return output


def collect(sessions):
    cells = []
    for folder, run in sessions.values():
        for model in run["models"]:
            for rep in run["repetitions"]:
                for variant, (_, limit) in VARIANTS.items():
                    for case in run["cases"]:
                        directory = cell_path(folder, model, variant, rep["repetition"], case["case_id"])
                        result_path = directory / "result.json"
                        cell = {"model": model, "variant": variant, **rep, **case,
                                "status": "missing", "outcome": None, "rounds": [], "problem_seconds": None}
                        if result_path.is_file():
                            result = json.loads(result_path.read_text(encoding="utf-8"))
                            for key, expected in {"model": model, "variant": variant,
                                                  "repetition": rep["repetition"], "seed": rep["seed"],
                                                  "case_id": case["case_id"], "contract_id": run["contract_id"],
                                                  "expected_solvable": case["solvable"]}.items():
                                if result.get(key) != expected:
                                    raise ValueError(f"Mismatched {key} in {result_path}")
                            cell["status"] = result["status"]
                            cell["problem_seconds"] = result.get("problem_seconds")
                            if result["status"] == "complete":
                                stats_path = directory / "stats.jsonl"
                                if digest(stats_path) != result["stats_sha256"]:
                                    raise ValueError(f"Corrupt round log: {stats_path}")
                                rows = [json.loads(s) for s in stats_path.read_text(encoding="utf-8").splitlines() if s.strip()]
                                if (not rows or len(rows) > limit or
                                        [r["round"] for r in rows] != list(range(1, len(rows) + 1)) or
                                        [r["final"] for r in rows] != [False] * (len(rows) - 1) + [True] or
                                        rows[-1]["outcome"] != result["outcome"]):
                                    raise ValueError(f"Invalid round sequence: {stats_path}")
                                for row in rows:
                                    if any(row.get(k) != result.get(k) for k in (
                                            "model", "variant", "repetition", "seed", "case_id", "contract_id", "prompt_id")):
                                        raise ValueError(f"Round identity mismatch: {stats_path}")
                                cell.update(outcome=result["outcome"], rounds=rows)
                            elif result["status"] == "error":
                                # Include completed request usage preceding an API failure.
                                stats_path = directory / "stats.jsonl"
                                checksum = result.get("stats_sha256")
                                if not checksum:
                                    stats_path = directory / "stats_generation.jsonl"
                                    checksum = result.get("generation_sha256")
                                if checksum:
                                    if digest(stats_path) != checksum:
                                        raise ValueError(f"Corrupt partial round log: {stats_path}")
                                    cell["rounds"] = [json.loads(s) for s in stats_path.read_text(encoding="utf-8").splitlines() if s.strip()]
                            else:
                                raise ValueError(f"Invalid trajectory status: {result_path}")
                        cells.append(cell)
    # Ensure all variants/repetitions of a model/case used the same initial prompt.
    prompts = defaultdict(set)
    for cell in cells:
        if cell["rounds"]:
            prompts[cell["case_id"]].add(cell["rounds"][0]["prompt_id"])
    if any(len(values) != 1 for values in prompts.values()):
        raise ValueError("Initial prompts differ between variants or repetitions")
    return cells


def metric_row(model, variant, repetition, cells):
    solvable = [c for c in cells if c["solvable"]]
    unsolvable = [c for c in cells if not c["solvable"]]
    rounds = [r for c in cells for r in c["rounds"]]
    complete = [c for c in cells if c["status"] == "complete"]
    return {
        "model": model, "variant": variant, "repetition": repetition,
        "planned": len(cells), "complete": len(complete),
        "errors": sum(c["status"] == "error" for c in cells),
        "missing": sum(c["status"] == "missing" for c in cells),
        "solvable_n": len(solvable), "unsolvable_n": len(unsolvable),
        "SSR": sum(c["outcome"] == "solved" for c in solvable) / len(solvable),
        "FRR": sum(c["outcome"] == "unsolvable_wrong" for c in solvable) / len(solvable),
        "UDR": sum(c["outcome"] == "unsolvable_correct" for c in unsolvable) / len(unsolvable),
        "UDR-R": None, "udr_r_status": "pending: validated taxonomy and reason scoring required",
        "mean_rounds": sum(len(c["rounds"]) for c in complete) / len(complete) if complete else None,
        "prompt_tokens": sum(r.get("prompt_tokens") or 0 for r in rounds),
        "completion_tokens": sum(r.get("completion_tokens") or 0 for r in rounds),
        "total_tokens": sum(r.get("total_tokens") or 0 for r in rounds),
        "llm_seconds": round(sum(r.get("llm_seconds") or 0 for r in rounds), 4),
        "problem_seconds": round(sum(c["problem_seconds"] or 0 for c in cells), 4),
        "stop_reasons": dict(Counter(c["rounds"][-1]["stop_reason"] for c in complete)),
    }


def report(inputs, output, models=None, allow_incomplete=False):
    sessions = read_sessions(inputs)
    cells = collect(sessions)
    expected_models = list(models or MODELS)
    if len(set(expected_models)) != len(expected_models) or set(expected_models) - set(MODELS):
        raise ValueError("Invalid report model selection")
    absent_models = set(expected_models) - {c["model"] for c in cells}
    if absent_models:
        raise ValueError(f"Missing expected models: {sorted(absent_models)}; use --models for an intentional subset")
    cells = [c for c in cells if c["model"] in expected_models]
    incomplete = sum(c["status"] != "complete" for c in cells)
    if incomplete and not allow_incomplete:
        raise ValueError(f"{incomplete} error/missing trajectories; inspect results or use --allow-incomplete")
    groups = defaultdict(list)
    for cell in cells:
        groups[cell["model"], cell["variant"], "all"].append(cell)
        groups[cell["model"], cell["variant"], str(cell["repetition"])].append(cell)
    metrics = [metric_row(*key, group) for key, group in sorted(groups.items())]
    output = Path(output)
    output.mkdir(parents=True, exist_ok=False)
    contract = next(iter(sessions.values()))[1]["contract"]
    write_json(output / "metrics.json", {"contract": contract, "models": expected_models,
                                        "incomplete": incomplete, "metrics": metrics})
    with (output / "metrics.csv").open("x", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(metrics[0]))
        writer.writeheader()
        writer.writerows({**row, "stop_reasons": json.dumps(row["stop_reasons"], sort_keys=True)} for row in metrics)
    lines = ["# Component Ablation Study", "",
             f"Commit: `{contract['git_commit']}`; dataset: `{contract['dataset_id']}`.", "",
             "SSR/FRR use all planned solvable cases; UDR uses all planned unsolvable cases.",
             "Final means the last answer, including S1; no best-of-rounds selection.",
             "UDR-R: **pending**. No validated infeasibility taxonomy or reason scorer is available.",
             f"Sampling: **{contract['configuration']['ablation']['sampling']}**. "
             "Seed submission does not guarantee that the server honors it.",
             f"Error/missing trajectories: **{incomplete}**. They remain in the denominators.", "",
             "| Model | Variant | Complete/planned | SSR | FRR | UDR | UDR-R |",
             "|---|---|---:|---:|---:|---:|---|"]
    for row in metrics:
        if row["repetition"] == "all":
            lines.append(f"| {row['model']} | {row['variant']} | {row['complete']}/{row['planned']} | "
                         f"{row['SSR']:.3f} | {row['FRR']:.3f} | {row['UDR']:.3f} | pending |")
    lines += ["", "Per-repetition metrics, tokens, latency and stopping counts: `metrics.csv` / `metrics.json`.",
              "Round outcomes and full violations remain in each source trajectory's `stats.jsonl`."]
    (output / "report.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    return metrics


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    actions = parser.add_subparsers(dest="action", required=True)
    for name in ("merge", "report"):
        action = actions.add_parser(name)
        action.add_argument("inputs", type=Path, nargs="+")
        action.add_argument("--out", type=Path, required=True, help="new, nonexisting destination")
        if name == "report":
            action.add_argument("--models", nargs="+", choices=MODELS)
            action.add_argument("--allow-incomplete", action="store_true")
    args = parser.parse_args(argv)
    if args.action == "merge":
        merge(args.inputs, args.out)
    else:
        report(args.inputs, args.out, args.models, args.allow_incomplete)
    print(f"Saved: {args.out}")


if __name__ == "__main__":
    main()
