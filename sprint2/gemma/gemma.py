"""Isolated Gemma experiments using the project's existing loops."""

import argparse
import csv
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SHAPES = ROOT / "Shape synthesis loop"
sys.path.insert(0, str(SHAPES))
import shape_loop

MODEL = "gemma4-12b"
MODELS = (MODEL, "gemma4-26b-thinking")
METHODS = "ABCDEFGHIJ"
ARMS = ("A", "C", "CR")
WORDINGS = ("pv1", "pv2a", "pv3b")
PILOT = ("ho_067", "ho_068")


def cases():
    with (ROOT / "Problem_instance_generator/generated_data/heldout_instances.csv").open() as f:
        rows = [r for r in csv.DictReader(f) if r["tier"] == "Hardest"]
    ids = [r["case_id"] for r in rows]
    if ids != [f"ho_{i:03d}" for i in range(67, 93)] or sum(r["solvable"] == "True" for r in rows) != 13:
        raise ValueError("Unexpected Hardest problem inventory")
    return ids


def config(out, method, pilot, model=MODEL):
    template, = (SHAPES / "configs").glob(f"plan_{method}_*.toml")
    cfg = shape_loop.load_config(template)
    cfg["llm"]["model"] = [model]
    cfg["run"].update(naming="free", difficulties=["Hard"], repeats=1 if pilot else 3)
    cfg["gate"]["jobs"] = 2
    for key in ("results_dir", "loop1_dir", "loop1_self_dir", "loop1_syntax_dir"):
        cfg["output"][key] = out / "loop1" / method / key
    shape_loop.check_gate(cfg["run"])
    return template, cfg


def resume_queue(target, model, template):
    """Replay saved pilot replies locally before retrying a server queue timeout."""
    experiment, = (target / "results_dir").glob("*/experiment.json")
    meta = json.loads(experiment.read_text())
    records = [json.loads(line) for line in experiment.with_name("stats.jsonl").read_text().splitlines()]
    failed = records.pop()
    if (meta["models"] != [model] or meta["config"] != template.name or meta["note"] != "Pilot"
            or failed.get("outcome") != "error" or "queue_timeout" not in failed.get("error", "")
            or failed["round"] != len(records) + 1):
        raise ValueError("Expected a matching pilot stopped by a MAKI queue timeout")
    source = experiment.parent / model / "Hard"
    system = (source / "prompt_system.txt").read_text()
    replies = [(source / f"round{r['round']}_response.txt").read_text() for r in records]
    feedback = [(source / f"round{r['round']}_feedback.txt").read_text() for r in records]
    live = shape_loop.call_llm
    replayed = 0

    def replay(client, llm, messages, temperature):
        from openai import InternalServerError
        import time
        nonlocal replayed
        if messages[0]["content"] != system or llm["current_model"] != model:
            raise ValueError("Pilot model or prompt changed")
        if replayed and replayed <= len(records) and messages[-1]["content"] != feedback[replayed - 1]:
            raise ValueError("Replayed feedback changed")
        if replayed >= len(records):
            replayed += 1
            for attempt in range(3):
                try:
                    return live(client, llm, messages, temperature)
                except InternalServerError as exc:
                    if "queue_timeout" not in str(exc) or attempt == 2:
                        raise
                    print("MAKI queue timeout. Waiting before retrying the same round.")
                    time.sleep(30)
        old = records[replayed]
        if old["temperature"] != temperature:
            raise ValueError("Replay temperature changed")
        replayed += 1
        print(f"Replaying saved round {replayed} with original usage, no API call")
        return replies[replayed - 1], {k: old[k] for k in (
            "prompt_tokens", "completion_tokens", "total_tokens", "seconds", "finish_reason")}

    archive = target.parents[1] / "interruptions" / meta["experiment_id"]
    archive.parent.mkdir(parents=True, exist_ok=True)
    if archive.exists():
        raise FileExistsError(archive)
    target.rename(archive)
    return replay, f"Resumed {meta['experiment_id']} at round {failed['round']}"


def loop1(out, method, pilot, model=MODEL, resume=False):
    from openai import OpenAI
    from unittest.mock import patch
    from contextlib import nullcontext
    template, cfg = config(out, method, pilot, model)
    if cfg["llm"]["base_url"] != "https://maki.uni-mannheim.de/v1":
        raise ValueError("Unexpected MAKI base URL")
    target = out / "loop1" / method
    with OpenAI(api_key=os.environ["MAKI_API_KEY"], base_url=cfg["llm"]["base_url"],
                max_retries=0, timeout=cfg["llm"].get("timeout_s", 600)) as client:
        note = "Pilot" if pilot else "Family comparison"
        context = nullcontext()
        if resume:
            if not pilot or method not in ("D", "J"):
                raise ValueError("Queue recovery supports D and J pilots only")
            replay, note = resume_queue(target, model, template)
            context = patch.object(shape_loop, "call_llm", replay)
        target.mkdir(parents=True, exist_ok=False)
        with context:
            result = shape_loop.run_experiment(cfg, tag=f"gemma_{method}", config_name=template.name,
                                               note=note, client=client)
    if any(r["outcome"] == "error" for r in result["results"]):
        raise SystemExit("Loop 1 request failed. Check the saved stats before continuing.")


def loop2(out, bundle, arm, pilot, model=MODEL, *, episode=None):
    from loop_pipeline.answer_loop import runner
    from loop_pipeline.answer_loop.vocabulary import ShapeBundle

    bundle = bundle.resolve().relative_to(ROOT)
    status = ShapeBundle.load(bundle, "Hard", folder_mapping=False).status
    if status["naming"] != "free":
        raise ValueError("This comparison requires a verified free-naming bundle")
    target = out / "loop2"
    target.mkdir(parents=True, exist_ok=True)
    # Pin all three arms to one bundle and one dataset.
    manifest = target / "selection.json"
    selection = {"bundle": bundle.as_posix(), "pilot": pilot, "answer_model": model}
    if not manifest.exists():
        with manifest.open("x") as f:
            json.dump(selection, f, indent=2)
    if json.loads(manifest.read_text()) != selection:
        raise ValueError("Use a new output directory for a different selection")

    ids = PILOT if pilot else cases()
    wordings = WORDINGS[:1] if pilot else WORDINGS
    if episode is not None:
        case_id, wording = episode
        if case_id not in ids or wording not in wordings:
            raise ValueError(f"Outside the requested set: {episode}")
        ids, wordings = [case_id], [wording]
    for wording in wordings:
        dest = target / arm / wording
        dest.mkdir(parents=True, exist_ok=episode is not None)
        argv = ["--difficulty", "Hard", "--dataset", "heldout", "--variant", wording,
                "--shape-gate", status["gate"], "--naming", "free", "--bundle", str(bundle),
                "--shape-model", status["model"], "--model", model, "--temperature", "0.7",
                "--max-rounds", "5", "--loop-mapping", "call_b", "--defer-gold",
                "--output-dir", str(dest)]
        for case in ids:
            argv.extend(["--case", case])
        if arm == "A":
            argv.append("--hide-shacl")
        try:
            runner.main(check="loop1", revisable=arm == "CR", argv=argv)
        finally:
            # The saved-data evaluator needs an explicit path for custom bundles.
            pattern = f"*/{case_id}_{wording}/result.json" if episode else "*/*/result.json"
            for path in dest.glob(pattern):
                meta = json.loads(path.read_text())
                if Path(meta["shape_dir"]).resolve() != bundle.resolve():
                    raise ValueError(f"Unexpected shape origin in {path}")
                meta["shape_bundle"] = meta["shape_dir"] = bundle.as_posix()
                path.write_text(json.dumps(meta, indent=2, ensure_ascii=False) + "\n")
                stats = path.with_name("stats.jsonl")
                stats.write_text(stats.read_text().replace(json.dumps(str(bundle.resolve())),
                                                           json.dumps(bundle.as_posix())))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("stage", choices=("plan", "loop1", "loop2"))
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--model", choices=MODELS, default=MODEL)
    parser.add_argument("--method", choices=list(METHODS))
    parser.add_argument("--arm", choices=ARMS)
    parser.add_argument("--bundle", type=Path)
    parser.add_argument("--pilot", action="store_true")
    parser.add_argument("--resume-queue", action="store_true", help="Resume a D or J pilot after a queue timeout")
    args = parser.parse_args()
    if Path.cwd() != ROOT:
        parser.error("Run from the repository root")
    out = args.out.resolve().relative_to(ROOT)
    if any(m in out.parts and m != args.model for m in MODELS):
        parser.error("Output directory belongs to a different model")
    if args.stage == "plan":
        from loop_pipeline.answer_loop.problems import ProblemCase
        rules = (ROOT / "loop_pipeline/pipeline_input/rules_hard.txt").read_text()
        problems = ProblemCase.load("Hard", cases(), WORDINGS, rules, dataset="heldout")
        for m in METHODS:
            template, cfg = config(out, m, False, args.model)
            print(m, template.name, cfg["run"]["gate"], cfg["run"]["repeats"])
        print(f"{len(problems)} cases x {len(ARMS)} arms = {len(problems)*len(ARMS)} formal episodes")
    elif args.stage == "loop1":
        if not args.method:
            parser.error("Choose one Loop 1 method with --method")
        loop1(out, args.method, args.pilot, args.model, args.resume_queue)
    elif args.stage == "loop2":
        if not args.arm or not args.bundle:
            parser.error("Choose --arm and --bundle for Loop 2")
        loop2(out, args.bundle, args.arm, args.pilot, args.model)


if __name__ == "__main__":
    main()
