#!/usr/bin/env python3
"""Run Loop 1, Loop 2, or both from one TOML file.

    python run_pipeline.py configs/pipeline.toml
    python run_pipeline.py configs/pipeline.toml --dry-run     # validate and print what would run

[pipeline] run
    loop1  Loop 1 only: shape_loop.py with the Loop 1 config named in [loop1] (+ overrides)
    loop2  Loop 2 only, on saved inputs. [loop2] check chooses what checks every answer:
             python       the independent Python judge (solver.check_assignment), no SHACL
             shacl        the team's gold SHACL (loop_pipeline/shacl.ttl)
             loop1_shacl  the SHACL.ttl of a saved Loop 1 run ([loop2.loop1_run])
           [loop2] prompt_ontology (python / shacl only): "gold" (default, no Loop 1 run needed) or
           "loop1" (the ontology and SHACL of the saved run in [loop2.loop1_run])
    both   Loop 1, then Loop 2 on every Loop 1 run it just produced, checked by that run's SHACL
           (variant C; show_shacl = false gives A, revision = true gives C+R)

Every final answer still gets the gold score at the end (or later with rescore_loop2.py when
defer_gold = true). A record of the run is written to [pipeline] log_dir/{date}_{tag}.json.
Paths in the TOML are relative to the repository root.
"""
import argparse
import json
import sys
from datetime import datetime
from pathlib import Path

from loop_pipeline.maki_errors import format_maki_error, is_maki_error

try:
    import tomllib
except ModuleNotFoundError:   # Python < 3.11
    import tomli as tomllib

ROOT = Path(__file__).resolve().parent
SHAPES = ROOT / "Shape synthesis loop"
if str(SHAPES) not in sys.path:
    sys.path.insert(0, str(SHAPES))

RUN_MODES = ("loop1", "loop2", "both")
CHECKS = {"python": "python", "shacl": "gold", "loop1_shacl": "loop1"}   # TOML name -> runner check
LOOP1_GATES = ("syntax", "self", "gold")

KEYS = {
    "pipeline": {"run", "tag", "note", "log_dir"},
    "loop1": {"config", "models", "difficulties", "gate", "naming", "max_rounds", "repeats"},
    "loop2": {"model", "difficulty", "dataset", "cases", "variants", "max_rounds", "temperature", "max_tokens", "check",
              "prompt_ontology", "show_shacl", "revision", "allow_unverified", "use_trusted", "defer_gold", "loop_mapping",
              "mapping", "output_dir", "loop1_run"},
    "loop1_run": {"shape_model", "gate", "naming", "run", "bundle"},
}


class ConfigError(ValueError):
    pass


def _unknown(section, table):
    extra = set(table) - KEYS[section]
    if extra:
        raise ConfigError(f"[{section}]: unknown key(s) {', '.join(sorted(extra))} "
                          f"(allowed: {', '.join(sorted(KEYS[section]))})")


def _path(value):
    path = Path(value)
    return path if path.is_absolute() else ROOT / path


def load(path):
    """Read and validate the pipeline TOML. Returns the config with defaults filled in."""
    with open(path, "rb") as f:
        cfg = tomllib.load(f)
    extra = set(cfg) - {"pipeline", "loop1", "loop2"}
    if extra:
        raise ConfigError(f"unknown section(s) {', '.join(sorted(extra))} (use [pipeline], [loop1], [loop2])")
    pipe = cfg.setdefault("pipeline", {})
    _unknown("pipeline", pipe)
    pipe.setdefault("tag", "pipeline")
    pipe.setdefault("note", "")
    pipe.setdefault("log_dir", "pipeline_runs")
    mode = pipe.get("run")
    if mode not in RUN_MODES:
        raise ConfigError(f"[pipeline] run must be one of {', '.join(RUN_MODES)}, not {mode!r}")

    if mode in ("loop1", "both"):
        loop1 = cfg.get("loop1")
        if not loop1 or "config" not in loop1:
            raise ConfigError(f"run = \"{mode}\" needs [loop1] config = \"<Loop 1 TOML>\"")
        _unknown("loop1", loop1)
        if not _path(loop1["config"]).is_file():
            raise ConfigError(f"[loop1] config not found: {loop1['config']}")
        if loop1.get("gate", None) is not None and loop1["gate"] not in LOOP1_GATES:
            raise ConfigError(f"[loop1] gate must be one of {', '.join(LOOP1_GATES)}")
        if loop1.get("naming", None) is not None and loop1["naming"] not in ("fixed", "free"):
            raise ConfigError("[loop1] naming must be \"fixed\" or \"free\"")

    if mode in ("loop2", "both"):
        loop2 = cfg.get("loop2")
        if loop2 is None:
            raise ConfigError(f"run = \"{mode}\" needs a [loop2] section")
        _unknown("loop2", loop2)
        loop2.setdefault("model", "same" if mode == "both" else None)
        loop2.setdefault("check", "loop1_shacl")
        loop2.setdefault("prompt_ontology", "gold")
        loop2.setdefault("show_shacl", True)
        loop2.setdefault("revision", False)
        loop2.setdefault("allow_unverified", False)
        loop2.setdefault("use_trusted", False)
        loop2.setdefault("defer_gold", False)
        loop2.setdefault("loop_mapping", "call_b")
        loop2.setdefault("cases", [])
        loop2.setdefault("output_dir", "loop_pipeline/results")
        if loop2["check"] not in CHECKS:
            raise ConfigError(f"[loop2] check must be one of {', '.join(CHECKS)}, not {loop2['check']!r}")
        if loop2["prompt_ontology"] not in ("gold", "loop1"):
            raise ConfigError("[loop2] prompt_ontology must be \"gold\" or \"loop1\"")
        if loop2["loop_mapping"] not in ("call_b", "none"):
            raise ConfigError("[loop2] loop_mapping must be \"call_b\" or \"none\"")
        if mode == "both" and loop2["check"] != "loop1_shacl":
            raise ConfigError("run = \"both\": Loop 2 is checked by the SHACL Loop 1 has just produced, so "
                              "[loop2] check must be \"loop1_shacl\" (python / shacl are for run = \"loop2\")")
        if loop2["check"] != "loop1_shacl" and (loop2["revision"] or not loop2["show_shacl"]):
            raise ConfigError("[loop2] revision = true (C+R) and show_shacl = false (A) need check = \"loop1_shacl\"")
        if loop2["revision"] and not loop2["show_shacl"]:
            raise ConfigError("[loop2] revision = true (C+R) needs show_shacl = true")
        if mode == "loop2" and loop2["model"] in (None, "same"):
            raise ConfigError("run = \"loop2\" needs [loop2] model = \"<answering model>\"")
        if loop2.get("dataset") not in (None, "dev", "heldout", "pilot"):
            raise ConfigError("[loop2] dataset must be \"dev\", \"heldout\" or \"pilot\"")
        cases = loop2["cases"]
        if not isinstance(cases, list):
            raise ConfigError("[loop2] cases must be a list ([] = all cases)")
        variants = loop2.get("variants")
        if isinstance(variants, str):
            loop2["variants"] = [variants]
        elif variants is not None and not isinstance(variants, list):
            raise ConfigError("[loop2] variants must be a list such as [\"pv1\", \"pv2a\"] or \"all\"")

        needs_run = mode == "loop2" and (loop2["check"] == "loop1_shacl" or loop2["prompt_ontology"] == "loop1")
        run_sel = loop2.get("loop1_run")
        if run_sel:
            _unknown("loop1_run", run_sel)
        if needs_run:
            if not run_sel:
                raise ConfigError("[loop2.loop1_run] is needed: check = \"loop1_shacl\" or prompt_ontology = "
                                  "\"loop1\" reads a saved Loop 1 run")
            if not run_sel.get("bundle"):
                if not run_sel.get("shape_model"):
                    raise ConfigError("[loop2.loop1_run] needs shape_model (or bundle = \"<Loop 1 run folder>\")")
                run_sel.setdefault("gate", "self")
                run_sel.setdefault("naming", "fixed")
                run_sel.setdefault("run", "all")
                if run_sel["gate"] not in LOOP1_GATES:
                    raise ConfigError(f"[loop2.loop1_run] gate must be one of {', '.join(LOOP1_GATES)}")
                if run_sel["naming"] not in ("fixed", "free"):
                    raise ConfigError("[loop2.loop1_run] naming must be \"fixed\" or \"free\"")
                if loop2["revision"] and run_sel["gate"] != "self":
                    raise ConfigError("[loop2] revision = true (C+R) needs Loop 1 self-gate runs "
                                      "([loop2.loop1_run] gate = \"self\")")
            elif not _path(run_sel["bundle"]).is_dir():
                raise ConfigError(f"[loop2.loop1_run] bundle not found: {run_sel['bundle']}")
        elif run_sel and mode == "loop2":
            print("note: [loop2.loop1_run] is not used (check and prompt_ontology need no saved Loop 1 run)")
        if mode == "both" and loop2["revision"]:
            gate = cfg["loop1"].get("gate") or _loop1_gate(cfg["loop1"]["config"])
            if gate != "self":
                raise ConfigError("[loop2] revision = true (C+R) needs Loop 1 with the self gate "
                                  f"(the Loop 1 gate is {gate!r})")
    return cfg


def _loop1_gate(config):
    with open(_path(config), "rb") as f:
        return tomllib.load(f).get("run", {}).get("gate", "gold")


# ------------------------------------------------------------------ Loop 1

def loop1_config(loop1):
    import shape_loop
    cfg = shape_loop.load_config(_path(loop1["config"]))
    llm, run = cfg["llm"], cfg["run"]
    if loop1.get("models"):
        llm["model"] = [loop1["models"]] if isinstance(loop1["models"], str) else list(loop1["models"])
    for key in ("difficulties", "gate", "naming", "max_rounds", "repeats"):
        if loop1.get(key) is not None:
            run[key] = loop1[key]
    shape_loop.check_gate(run)
    return cfg


def run_loop1(cfg):
    import shape_loop
    pipe, loop1 = cfg["pipeline"], cfg["loop1"]
    return shape_loop.run_experiment(loop1_config(loop1), pipe["tag"], pipe["note"],
                                     config_name=Path(loop1["config"]).name)


# ------------------------------------------------------------------ Loop 2

def loop2_argv(loop2, *, difficulty, model, variant=None, bundle=None, allow_unverified=False):
    """The answer-loop command line for one Loop 2 run (runner.py validates it)."""
    argv = ["--difficulty", difficulty, "--model", model, "--output-dir", str(_path(loop2["output_dir"]))]
    if loop2["cases"]:
        for case in loop2["cases"]:
            argv += ["--case", case]
    else:
        argv.append("--all-cases")
    if loop2.get("dataset"):
        argv += ["--dataset", loop2["dataset"]]
    if variant:
        argv += ["--variant", variant]
    for key, flag in (("max_rounds", "--max-rounds"), ("temperature", "--temperature"),
                      ("max_tokens", "--max-tokens")):
        if loop2.get(key) is not None:
            argv += [flag, str(loop2[key])]
    if loop2["check"] != "loop1_shacl":
        argv += ["--prompt-ontology", loop2["prompt_ontology"]]
    if not loop2["show_shacl"]:
        argv.append("--hide-shacl")
    if loop2["defer_gold"]:
        argv.append("--defer-gold")
    argv += ["--loop-mapping", loop2["loop_mapping"]]
    if loop2.get("mapping"):
        argv += ["--mapping", str(_path(loop2["mapping"]))]
    if bundle is not None:
        argv += ["--bundle", str(bundle)]
    elif loop2["check"] == "loop1_shacl" or loop2["prompt_ontology"] == "loop1":
        sel = loop2.get("loop1_run") or {}
        if sel.get("bundle"):
            argv += ["--bundle", str(_path(sel["bundle"]))]
        elif sel:
            argv += ["--shape-model", sel["shape_model"], "--shape-gate", sel["gate"], "--naming", sel["naming"],
                     "--shape-run", sel["run"]]
    if allow_unverified or loop2["allow_unverified"]:
        argv.append("--allow-unverified")
    if loop2["use_trusted"]:
        argv.append("--use-trusted")
    return argv


def run_loop2(loop2, argv):
    """Run Loop 2 once per configured wording. Returns the output folders."""
    from loop_pipeline.answer_loop import runner
    check, revisable = CHECKS[loop2["check"]], loop2["revision"]
    outputs = []
    for variant in loop2.get("variants") or [None]:
        full = argv + (["--variant", variant] if variant else [])
        parser = runner.build_parser(check, revisable)
        args = parser.parse_args(full)
        prepared = runner.prepare(args, parser, check, revisable)
        out = runner.run(args, prepared, check, revisable)
        outputs.append(str(out))
        if (Path(out) / "maki_error.json").is_file():
            # Model hit a MAKI/connection error on this wording; skip remaining wordings for it.
            break
    return outputs


def loop2_jobs(cfg, experiment=None):
    """(description, argv) for every Loop 2 run, and the Loop 1 runs that were skipped."""
    loop2 = cfg["loop2"]
    if experiment is None:   # run = "loop2"
        return [("saved inputs", loop2_argv(loop2, difficulty=loop2.get("difficulty", "Hard"),
                                            model=loop2["model"]))], []
    jobs, skipped = [], []
    for result in experiment["results"]:
        name = f"{result['model']} / {result['difficulty']} run {result.get('repeat', 1)}"
        if not result.get("published_dir"):
            reason = f"MAKI/connection error: {result['error']}" if result.get("error") else "no published Loop 1 files"
            skipped.append({**result, "reason": reason})
        elif not result.get("verified") and not loop2["allow_unverified"]:
            skipped.append({**result, "reason": "Loop 1 did not pass its gate (allow_unverified = false)"})
        else:
            model = result["model"] if loop2["model"] == "same" else loop2["model"]
            difficulty = loop2.get("difficulty") or result["difficulty"]
            if difficulty != result["difficulty"]:
                skipped.append({**result, "reason": f"[loop2] difficulty is {difficulty}"})
                continue
            jobs.append((name, loop2_argv(loop2, difficulty=difficulty, model=model,
                                          bundle=Path(result["published_dir"]),
                                          allow_unverified=not result.get("verified"))))
    return jobs, skipped


# ------------------------------------------------------------------ main

def run_pipeline(cfg, dry_run=False):
    mode = cfg["pipeline"]["run"]
    record = {"started": datetime.now().isoformat(timespec="seconds"), "config": cfg, "loop1_experiment": None,
              "loop2": [], "skipped": [], "skipped_models": []}
    experiment = None
    if mode in ("loop1", "both"):
        if dry_run:
            print(f"Loop 1: {cfg['loop1']['config']} with overrides "
                  f"{ {k: v for k, v in cfg['loop1'].items() if k != 'config'} }")
        else:
            experiment = run_loop1(cfg)
            record["loop1_experiment"] = experiment.get("experiment_id")
            record["skipped_models"].extend(experiment.get("skipped_models") or [])
    if mode in ("loop2", "both"):
        if mode == "both" and dry_run:
            print(f"Loop 2: on every Loop 1 run just produced, check = loop1_shacl, model = {cfg['loop2']['model']}")
        else:
            jobs, record["skipped"] = loop2_jobs(cfg, experiment)
            for name, reason in ((s["model"], s["reason"]) for s in record["skipped"]):
                print(f"Loop 2 skips {name}: {reason}")
            for name, argv in jobs:
                print(f"\n=== Loop 2 ({name}): {' '.join(argv)}")
                if dry_run:
                    continue
                try:
                    outputs = run_loop2(cfg["loop2"], argv)
                except Exception as exc:
                    if not is_maki_error(exc):
                        raise
                    reason = format_maki_error(exc)
                    print(f"WARNING: MAKI/connection error during Loop 2 ({name}) — skipping: {reason}")
                    record["skipped_models"].append({"stage": "loop2", "input": name, "reason": reason})
                    continue
                for out_dir in outputs:
                    err_file = Path(out_dir) / "maki_error.json"
                    if err_file.is_file():
                        record["skipped_models"].append({"stage": "loop2", "input": name,
                                                         **json.loads(err_file.read_text(encoding="utf-8"))})
                record["loop2"].append({"input": name, "argv": argv, "outputs": outputs})
    record["finished"] = datetime.now().isoformat(timespec="seconds")
    if not dry_run:
        log_dir = _path(cfg["pipeline"]["log_dir"])
        log_dir.mkdir(parents=True, exist_ok=True)
        log_file = log_dir / f"{datetime.now():%Y-%m-%d_%H%M%S}_{cfg['pipeline']['tag']}.json"
        log_file.write_text(json.dumps(record, indent=2, default=str), encoding="utf-8")
        print(f"\nPipeline record: {log_file}")
    return record


def main(argv=None):
    ap = argparse.ArgumentParser(description="Run Loop 1, Loop 2 or both from one TOML file.")
    ap.add_argument("config", type=Path, help="pipeline TOML, e.g. configs/pipeline.toml")
    ap.add_argument("--dry-run", action="store_true", help="validate the config and print what would run")
    args = ap.parse_args(argv)
    try:
        cfg = load(args.config)
    except ConfigError as exc:
        ap.error(f"{args.config}: {exc}")
    return run_pipeline(cfg, dry_run=args.dry_run)


if __name__ == "__main__":
    main()
