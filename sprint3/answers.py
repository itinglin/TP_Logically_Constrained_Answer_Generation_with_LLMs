"""Run one formal, same-model Loop 2 matrix on the frozen Gemma validator."""

import argparse
import hashlib
import json
import time
from concurrent.futures import ProcessPoolExecutor
from contextlib import redirect_stdout, redirect_stderr
from pathlib import Path

from . import gemma


def tasks():
    for case in gemma.cases():
        for wording in gemma.WORDINGS:
            for arm in gemma.ARMS:
                yield arm, case, wording


def lock_bundle(out):
    selection = json.loads((out / "validator_selection.json").read_text())
    if selection["status"] != "selected" or selection["model"] != gemma.MODEL:
        raise ValueError("A verified, selected Gemma bundle is required")
    bundle = Path(selection["bundle"])
    if not bundle.resolve().is_relative_to((out / "loop1").resolve()):
        raise ValueError("Validator must belong to this sweep")
    status = json.loads((bundle / "status.json").read_text())
    if status["model"] != gemma.MODEL or not status["verified"] or status["naming"] != "free":
        raise ValueError("Unexpected validator")
    hashes = {name: hashlib.sha256((bundle / name).read_bytes()).hexdigest()
              for name in ("Ontology.ttl", "SHACL.ttl", "status.json")}
    pin = out / "bundle_hashes.json"
    if not pin.exists():
        with pin.open("x") as f:
            json.dump(hashes, f, indent=2)
    if json.loads(pin.read_text()) != hashes:
        raise ValueError("The frozen validator changed")
    return bundle


def episode(item):
    out, bundle, (arm, case, wording) = item
    name = f"{arm}_{case}_{wording}"
    folder = out / "loop2" / arm / wording
    existing = list(folder.glob(f"*/{case}_{wording}/result.json"))
    if existing:
        if len(existing) != 1:
            raise ValueError(f"Duplicate episode {name}")
        saved = json.loads(existing[0].read_text())
        if saved["model"] != gemma.MODEL or saved.get("shape_bundle") != bundle.as_posix():
            raise ValueError(f"Inconsistent episode {name}")
        return "saved"
    if list(folder.glob(f"*/{case}_{wording}/stats.jsonl")):
        return f"incomplete: {name}"
    log = out / "logs" / "answers" / f"{name}.txt"
    with log.open("a", buffering=1) as stream, redirect_stdout(stream), redirect_stderr(stream):
        try:
            gemma.loop2(out, bundle, arm, False, episode=(case, wording))
        except (Exception, SystemExit) as exc:
            print(f"Stopped with {type(exc).__name__}")
            return f"interrupted: {name} ({type(exc).__name__})"
    if len(list(folder.glob(f"*/{case}_{wording}/result.json"))) != 1:
        return f"missing: {name}"
    return "completed"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--plan", action="store_true")
    args = parser.parse_args()
    out = args.out.resolve().relative_to(gemma.ROOT)
    if Path.cwd() != gemma.ROOT:
        parser.error("Use the repository root")
    matrix = list(tasks())
    print(f"{len(matrix)} episodes, {len(set(matrix))} unique")
    if args.plan:
        return
    bundle = lock_bundle(out)
    (out / "logs/answers").mkdir(parents=True, exist_ok=True)
    (out / "loop2").mkdir(exist_ok=True)
    pin = out / "loop2/selection.json"
    selection = {"bundle": bundle.as_posix(), "pilot": False, "answer_model": gemma.MODEL}
    if not pin.exists():
        with pin.open("x") as f:
            json.dump(selection, f, indent=2)
    if json.loads(pin.read_text()) != selection:
        parser.error("Conflicting Loop 2 experiment")
    problems = []
    with ProcessPoolExecutor(max_workers=args.workers) as pool:
        for i, status in enumerate(pool.map(episode, [(out, bundle, task) for task in matrix]), 1):
            if status not in ("saved", "completed"):
                problems.append(status)
                print(status, flush=True)
            if i % 9 == 0:
                print(time.ctime(), i, "processed,", len(problems), "pending", flush=True)
    if problems:
        raise SystemExit(f"Review {len(problems)} incomplete episodes before scoring")


if __name__ == "__main__":
    main()
