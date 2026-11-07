"""Component ablation: frozen settings, selectable models, isolated result directories.

Use --dry-run to inspect the complete plan without credentials or network access.
"""
import argparse
from datetime import datetime, timezone
import hashlib
from importlib.metadata import version
import json
import os
from pathlib import Path
import platform
import subprocess
import sys
import time
import tomllib
from uuid import uuid4

ROOT = Path(__file__).resolve().parents[2]
BASE = ROOT / "loop_pipeline"
for path in (ROOT, BASE):
    if str(path) not in sys.path:
        sys.path.insert(0, str(path))

from loop_pipeline.answer_generation import build_system_prompt, run_loop
from loop_pipeline.experiments.component_ablation_data import digest, load_dataset
from loop_pipeline.run_batch import prepare

DEFAULT_CONFIG = BASE / "configs" / "component_ablation.toml"
MODELS = ("qwen3.8-27b-thinking", "gemma4-26b-thinking", "qwen3.8-flash-next",
          "qwen3.6-36b", "llama-3.3-70b")
VARIANTS = {"B1": (None, 1), "S1": ("self", 5), "B1.5": ("minimal", 5),
            "B2": ("raw", 5), "Ours": ("detailed", 5)}
SOURCE_FILES = (
    ".gitattributes",
    "loop_pipeline/answer_generation.py", "loop_pipeline/loop_checker.py",
    "loop_pipeline/verbalizer.py", "loop_pipeline/instances.py", "loop_pipeline/run_batch.py",
    "loop_pipeline/summarize.py", "Problem_instance_generator/solver.py",
    "Problem_instance_generator/generate_instances.py", "requirements.txt",
    "loop_pipeline/experiments/component_ablation.py",
    "loop_pipeline/experiments/component_ablation_data.py",
    "loop_pipeline/experiments/component_ablation_analysis.py",
)


def fingerprint(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def write_json(path, value):
    # Exclusive creation: a repeated command cannot replace an existing artifact.
    with Path(path).open("x", encoding="utf-8") as stream:
        json.dump(value, stream, indent=2, ensure_ascii=False)
        stream.write("\n")


def load_settings(config=DEFAULT_CONFIG, models=None, output_dir=None, execution_config=None):
    config = Path(config).resolve()
    cfg = tomllib.loads(config.read_text(encoding="utf-8"))
    if set(cfg) != {"input", "llm", "ablation", "execution"}:
        raise ValueError("Use the component-ablation config; run/time-budget overrides are not supported")
    execution = dict(cfg["execution"])
    if execution_config:
        local = tomllib.loads(Path(execution_config).read_text(encoding="utf-8"))
        if set(local) != {"execution"} or set(local["execution"]) - {"models", "output_dir"}:
            raise ValueError("Local config may only set [execution] models and output_dir")
        execution.update(local["execution"])
    chosen = models if models is not None else execution["models"]
    if not isinstance(chosen, list) or not chosen or len(set(chosen)) != len(chosen) or set(chosen) - set(MODELS):
        raise ValueError(f"Select a nonempty, nonduplicated subset of {MODELS}")
    if cfg["llm"]["temperature"] != 0.7 or set(cfg["llm"]) != {"temperature", "base_url"}:
        raise ValueError("The shared LLM settings must be base_url and temperature=0.7")
    design = cfg["ablation"]
    if set(design) != {"dataset_manifest", "sampling", "seeds", "request_timeout_s"}:
        raise ValueError("Unknown or missing ablation settings")
    seeds = design["seeds"]
    if (design["sampling"] not in {"seeded", "independent"} or len(seeds) != 3
            or len(set(seeds)) != 3 or any(type(s) is not int or not 0 <= s < 2**31 for s in seeds)):
        raise ValueError("Use seeded/independent sampling and exactly three distinct nonnegative integer seeds")
    if design["request_timeout_s"] <= 0:
        raise ValueError("request_timeout_s must be positive (request timeout, not a trajectory budget)")
    manifest_path = (BASE / design["dataset_manifest"]).resolve()
    manifest, instances = load_dataset(manifest_path)
    inp = cfg["input"]
    if set(inp) != {"ontology_file", "shacl_file", "rules_files"} or set(inp["rules_files"]) != {"Easy", "Medium", "Hard"}:
        raise ValueError("Exactly one ontology, checker and rules file per difficulty are required")
    resolved = {k: (BASE / inp[k]).resolve() for k in ("ontology_file", "shacl_file")}
    resolved["rules_files"] = {d: (BASE / p).resolve() for d, p in inp["rules_files"].items()}
    return {"shared": {k: cfg[k] for k in ("input", "llm", "ablation")},
            "input": resolved, "models": chosen, "instances": instances, "manifest": manifest,
            "manifest_path": manifest_path, "config_path": config,
            "output_dir": Path(output_dir or execution["output_dir"]).expanduser().resolve()}


def provenance(settings):
    def git(*args):
        return subprocess.check_output(["git", "-C", str(ROOT), *args], text=True).strip()

    files = {p: digest(ROOT / p) for p in SOURCE_FILES}
    for path in [settings["input"]["ontology_file"], settings["input"]["shacl_file"],
                 *settings["input"]["rules_files"].values(), settings["manifest_path"],
                 settings["manifest_path"].parent / settings["manifest"]["csv"], settings["config_path"]]:
        relative = str(path.relative_to(ROOT))
        # The normalized config below excludes per-computer model/output selections.
        if path != settings["config_path"]:
            files[relative] = digest(path)
    paths = [*files, str(settings["config_path"].relative_to(ROOT))]
    dirty = bool(git("status", "--porcelain", "--untracked-files=all", "--", *paths))
    contract = {
        "schema_version": 1, "git_commit": git("rev-parse", "HEAD"),
        "source_sha256": files, "configuration": settings["shared"],
        "dataset_id": settings["manifest"]["dataset_id"],
        "dataset_sha256": settings["manifest"]["csv_sha256"],
        "cases": settings["manifest"]["cases"],
        "variants": {v: {"feedback_mode": m, "max_rounds": k} for v, (m, k) in VARIANTS.items()},
        "evaluation": {"answer": "last", "unsolvable": "last non-empty line is exactly UNSOLVABLE (case-insensitive; Markdown emphasis, trailing period and fence-only lines ignored); confirmed by a second consecutive UNSOLVABLE or in the last round",
                       "error_policy": "failures stay in denominators; incomplete reports require opt-in",
                       "udr_r": settings["manifest"]["udr_r_status"]},
        "packages": {p: version(p) for p in ("openai", "rdflib", "pyshacl", "owlrl")},
    }
    return contract, dirty


def cell_path(session, model, variant, repetition, case_id):
    return Path(session) / "models" / model / variant / f"repetition-{repetition:02d}" / case_id


def plan(settings):
    contract, dirty = provenance(settings)
    return {"contract": contract, "contract_id": fingerprint(contract), "git_dirty": dirty,
            "models": settings["models"], "cases": settings["manifest"]["cases"],
            "repetitions": [{"repetition": n, "seed": seed if settings["shared"]["ablation"]["sampling"] == "seeded" else None,
                             "seed_label": seed}
                            for n, seed in enumerate(settings["shared"]["ablation"]["seeds"], 1)],
            "trajectory_count": len(settings["models"]) * len(VARIANTS) * 3 * len(settings["instances"]),
            "sampling": settings["shared"]["ablation"]["sampling"]}


def run(settings, client_factory=None):
    study = plan(settings)
    if study["git_dirty"]:
        raise ValueError("Commit the shared source/config/dataset before execution; --dry-run permits inspection")
    design = settings["shared"]["ablation"]
    if client_factory is None:
        from openai import OpenAI
        key = os.environ.get("MAKI_API_KEY")
        if not key:
            raise ValueError("Set MAKI_API_KEY; --dry-run needs no credentials")

        def client_factory():
            return OpenAI(base_url=settings["shared"]["llm"]["base_url"], api_key=key,
                          timeout=design["request_timeout_s"], max_retries=0)

    session_id = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S.%fZ") + "_" + uuid4().hex
    session = settings["output_dir"] / session_id
    session.mkdir(parents=True, exist_ok=False)
    study.update(session_id=session_id, python=platform.python_version())
    write_json(session / "run.json", study)
    ontology = settings["input"]["ontology_file"].read_text(encoding="utf-8")
    failures = 0
    print(f"Session: {session}\nTrajectories: {study['trajectory_count']} ({study['sampling']})")
    status = "interrupted"
    try:
        client = client_factory()
        # No silent retries or automatic seed fallback: a retry is a new execution.
        for model in settings["models"]:
            for repetition in study["repetitions"]:
                for instance in settings["instances"]:
                    instance = dict(instance, source_file=settings["manifest"]["csv"])
                    text, problem, rules = prepare(instance, {"input": settings["input"]})
                    prompt_id = fingerprint([build_system_prompt(rules, ontology), text])
                    for variant, (mode, rounds) in VARIANTS.items():
                        folder = cell_path(session, model, variant, repetition["repetition"], instance["case_id"])
                        folder.mkdir(parents=True, exist_ok=False)
                        (folder / "problem.txt").write_text(text, encoding="utf-8")
                        info = {"run_id": session_id, "model": model, "variant": variant,
                                "case_id": instance["case_id"], "difficulty": instance["difficulty"],
                                "expected_solvable": instance["solvable"], "temperature": 0.7,
                                "feedback_mode": mode, "max_rounds": rounds, "precheck": False,
                                "dataset_id": study["contract"]["dataset_id"],
                                "contract_id": study["contract_id"], "git_commit": study["contract"]["git_commit"],
                                "prompt_id": prompt_id, "sampling": study["sampling"], **repetition}
                        llm = dict(settings["shared"]["llm"], model=model)
                        if repetition["seed"] is not None:
                            llm["seed"] = repetition["seed"]
                        cfg = {"input": settings["input"], "llm": llm,
                               "run": {"check": True, "precheck": False, "answer_file": None,
                                       "max_rounds": rounds},
                               "feedback": {"mode": mode or "detailed"},
                               "output": {"dir": folder / "answers", "log_file": folder / "stats.jsonl"}}
                        started = time.perf_counter()
                        try:
                            summary = run_loop(cfg, text, problem, rules, ontology, info, client=client)
                            result = {**info, "status": "complete", "outcome": summary["outcome"],
                                      "problem_seconds": summary["problem_seconds"],
                                      "rounds": summary["rounds"], "stats_sha256": digest(folder / "stats.jsonl")}
                        except Exception as error:
                            failures += 1
                            result = {**info, "status": "error", "error": f"{type(error).__name__}: {error}",
                                      "stop_reason": "execution_error", "problem_seconds": round(time.perf_counter() - started, 4),
                                      "stats_sha256": digest(folder / "stats.jsonl") if (folder / "stats.jsonl").exists() else None,
                                      "generation_sha256": digest(folder / "stats_generation.jsonl")
                                      if (folder / "stats_generation.jsonl").exists() else None}
                        write_json(folder / "result.json", result)
        status = "complete_with_errors" if failures else "complete"
    finally:
        write_json(session / "finished.json", {"status": status, "failed_trajectories": failures,
                                               "finished": datetime.now(timezone.utc).isoformat()})
    return session


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", type=Path, default=DEFAULT_CONFIG)
    parser.add_argument("--execution-config", type=Path, help="local TOML containing only [execution]")
    parser.add_argument("--models", nargs="+", choices=MODELS)
    parser.add_argument("--output-dir", type=Path)
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args(argv)
    settings = load_settings(args.config, args.models, args.output_dir, args.execution_config)
    if args.dry_run:
        print(json.dumps(plan(settings), indent=2))
        return None
    session = run(settings)
    print(f"Saved: {session}")
    if json.loads((session / "finished.json").read_text(encoding="utf-8"))["status"] != "complete":
        raise SystemExit("Execution contains errors; inspect result.json files before analysis")
    return session


if __name__ == "__main__":
    main()
