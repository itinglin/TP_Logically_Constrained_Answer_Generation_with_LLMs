"""Exploratory Gemma comparison. Run one self-verified, Gold-failed JS bundle on every case."""

import argparse
import hashlib
import os
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor

from rescore_loop2 import shape_dir_of
from sprint2.gemma.plan_tables import CASES, MAPPING_MODEL, MODEL, OUT, lines, tp

REPORT = OUT.parent / "extra_best_failed_js"
NEW = tp.ROOT / "loop_pipeline/results_extra/best_failed_js" / MODEL / "run2"
OLD = tp.RESULTS / "t8_own_shapes" / MODEL / "run2"
BUNDLE = tp.ROOT / "Shape synthesis loop/results/2026-12-26_2115_tp1_JS_gemma4-12b" / MODEL / "Hard/run2/final"
MAPPING = BUNDLE / f"mapping_{MAPPING_MODEL}.json"
MODULE, EXTRA = tp.LOOP2_TESTS["5"]["t5_standard"]


def check_selection():
    eligible = []
    for folder in tp.test1_runs(MODEL):
        if tp.accepted(folder):
            gold = tp.read(folder / "evaluation/evaluation.json")
            if gold["gold_gate_passed"] is False and gold["rules_total"] == 8:
                eligible.append(folder)
    if eligible != [BUNDLE]:
        raise ValueError("Recheck selection. Run 2 must be the only self-passed, Gold-failed JS candidate.")
    if tp.read(MAPPING)["terms"]["storedOn"] != "storedOn":
        raise ValueError("Unexpected placement mapping")
    for line in (REPORT / "original.sha256").read_text().splitlines():
        digest, name = line.split("  ", 1)
        if hashlib.sha256((tp.ROOT / name).read_bytes()).hexdigest() != digest:
            raise ValueError(f"Original input changed: {name}")


def check_result(path, key, bundle=BUNDLE):
    meta = tp.read(path)
    expected = dict(model=MODEL, case_id=key[0], variant=key[1], temperature=0.7,
                    max_rounds=5, naming="free", difficulty="Hard", mapping_source="own",
                    shacl_in_prompt=True, feedback_mode="detailed", feedback_history="last",
                    loop2_variant="C", consistency_check=True, answer_content="full_graph",
                    prompt_version="sprint2_answer_v3", revision=None, verbalizer_model=None)
    origin = shape_dir_of(meta)
    if origin is None or origin.resolve() != bundle or any(meta.get(k) != v for k, v in expected.items()):
        raise ValueError(f"Unexpected protocol at {path}")
    if meta["rounds"] != len(lines(path.with_name("stats.jsonl"))):
        raise ValueError(f"Incomplete stats at {path}")
    return meta


def existing():
    check_selection()
    expected = {key for label, folder, keys in tp.assignment("8", MODEL, CASES)
                if label == "run2" and folder == BUNDLE for key in keys}
    old, new = {}, {}
    for folder, found in ((OLD, old), (NEW, new)):
        for path in folder.glob("*/*/result.json"):
            r = tp.read(path)
            key = r["case_id"], r["variant"]
            if key not in CASES or key in found or path.parent.name != "_".join(key):
                raise ValueError(f"Unexpected or duplicate case at {path}")
            check_result(path, key)
            found[key] = path
    if set(old) != expected or len(old) != 17 or old.keys() & new.keys():
        raise ValueError("Expected 17 unique direct Test 8 episodes with no overlap")
    return old, new


def generate():
    old, new = existing()
    if not os.getenv("MAKI_API_KEY"):
        raise SystemExit("Set MAKI_API_KEY")
    NEW.mkdir(parents=True, exist_ok=True)

    def one(key):
        case, wording = key
        done, n = tp.attempts(NEW, case, wording)
        while not done and n < 2:
            args = tp.command(MODULE, EXTRA, MODEL, BUNDLE, case, wording, NEW)
            with (NEW / f"{case}_{wording}.log").open("a") as log:
                subprocess.run(args, cwd=tp.ROOT, stdout=log, stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL)
            done, after = tp.attempts(NEW, case, wording)
            if after == n:
                raise RuntimeError(f"No episode created for {key}")
            n = after
            if not done:
                print(time.ctime(), key, "interrupted", n, flush=True)
                time.sleep(300)
        print(time.ctime(), key, "complete" if done else "failed", flush=True)
        return done

    todo = [k for k in CASES if k not in old and k not in new]
    with ThreadPoolExecutor(2) as pool:
        failed = ["_".join(k) for k, ok in zip(todo, pool.map(one, todo)) if not ok]
    tp.write(NEW.parent / "failed.json", failed)
    print("Technical failures:", failed)


def score():
    old, new = existing()
    missing = set(CASES) - old.keys() - new.keys()
    if ({"_".join(k) for k in missing} != set(tp.read(NEW.parent / "failed.json"))
            or any(tp.attempts(NEW, *k) != (False, 2) for k in missing)):
        raise ValueError("Finish all attempts before Gold scoring")
    subprocess.run([sys.executable, "rescore_loop2.py", "--results", str(NEW),
                    "--mapping", str(MAPPING)], cwd=tp.ROOT, check=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("step", choices=["check", "run", "score"])
    step = parser.parse_args().step
    if step == "check":
        old, new = existing()
        print("Reused:", len(old), "new results:", len(new), "missing:", len(CASES)-len(old)-len(new))
    elif step == "run":
        generate()
    else:
        score()
