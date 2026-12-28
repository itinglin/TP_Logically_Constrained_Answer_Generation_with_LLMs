"""Supplementary reruns for the 13 original Test 5 technical failures only."""

import argparse
import hashlib
import os
import subprocess
import sys
import time
import tomllib
from concurrent.futures import ThreadPoolExecutor

from sprint2.gemma.best_failed import MODEL, MODULE, EXTRA, OUT, check_result, tp
from sprint2.gemma.best_failed_report import SHARED

ROOT = tp.ROOT / "loop_pipeline/results_extra/test5_recovery" / MODEL
RAW = ROOT / "shared"
REPORT = OUT.parent / "test5_recovery"
MAPPER = "mapping_qwen3.8-27b-thinking.json"


def targets():
    bundle = tp.shared_shapes()
    pin = tomllib.loads((OUT / "plan.toml").read_text())["shared_validator"]
    for filename, key in [("SHACL.ttl", "shacl"), ("Ontology.ttl", "ontology"), (MAPPER, "mapping")]:
        if hashlib.sha256((bundle / filename).read_bytes()).hexdigest() != pin[key + "_sha256"]:
            raise ValueError(f"Different shared input: {filename}")
    failed = tp.read(SHARED / "failed.json")
    cases = [k for k in tp.final_cases() if "_".join(k) in failed]
    if len(cases) != 13 or len(failed) != 13:
        raise ValueError("Check original failure list")
    for k in cases:
        if tp.attempts(SHARED / "shared", *k) != (False, 2):
            raise ValueError(f"Unexpected original status for {k}")
    return cases


def collect():
    wanted = targets()
    results = {}
    for path in RAW.glob("*/*/result.json"):
        r = tp.read(path)
        key = r["case_id"], r["variant"]
        if key not in wanted or key in results:
            raise ValueError(f"Unexpected episode at {path}")
        check_result(path, key, tp.shared_shapes())
        for previous in (SHARED / "shared").glob(f"*/{path.parent.name}/problem.txt"):
            if previous.read_bytes() != path.with_name("problem.txt").read_bytes():
                raise ValueError(f"Problem text changed for {key}")
        results[key] = path
    return results


def generate():
    done = collect()
    if not os.environ.get("MAKI_API_KEY"):
        raise SystemExit("Set MAKI_API_KEY")
    RAW.mkdir(parents=True, exist_ok=True)

    def one(key):
        finished, n = tp.attempts(RAW, *key)
        while not finished and n < 2:
            args = tp.command(MODULE, EXTRA, MODEL, tp.shared_shapes(), *key, RAW)
            with (RAW / ("_".join(key) + ".log")).open("a") as log:
                subprocess.run(args, cwd=tp.ROOT, stdin=subprocess.DEVNULL, stdout=log, stderr=subprocess.STDOUT)
            finished, after = tp.attempts(RAW, *key)
            if n == after:
                raise RuntimeError(f"No episode started for {key}")
            n = after
            print(time.ctime(), key, "complete" if finished else "interrupted", flush=True)
            if not finished and n < 2:
                time.sleep(300)

    with ThreadPoolExecutor(2) as pool:
        list(pool.map(one, [k for k in targets() if k not in done]))
    results = collect()
    tp.write(ROOT / "failed.json", ["_".join(k) for k in targets() if k not in results])


def score():
    missing = set(targets()) - collect().keys()
    if ({"_".join(k) for k in missing} != set(tp.read(ROOT / "failed.json")) or
            any(tp.attempts(RAW, *key) != (False, 2) for key in missing)):
        raise ValueError("Complete the recovery batch before Gold scoring")
    subprocess.run([sys.executable, "rescore_loop2.py", "--results", str(RAW),
                    "--mapping", str(tp.shared_shapes() / MAPPER)], cwd=tp.ROOT, check=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("step", choices=("check", "run", "score"))
    step = parser.parse_args().step
    if step == "check":
        print(len(targets()), "original failures,", len(collect()), "recovered")
    elif step == "run":
        generate()
    else:
        score()
