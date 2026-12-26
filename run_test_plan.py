#!/usr/bin/env python3
"""Runs the pipeline test plan of 26 December 2026, one test at a time.

    python run_test_plan.py 0-loop1          # model check: one Loop 1 run per model
    python run_test_plan.py 0-loop2          # model check: five pilot problems per model
    python run_test_plan.py 1                # Loop 1, standard setup (2 and 3: the other Loop 1 tests)
    python run_test_plan.py pick             # the gold-confirmed test 1 run that tests 5, 6 and 7 share
    python run_test_plan.py 5                # Loop 2 (also 6, 7 and 8)
    python run_test_plan.py score 5          # gold scores, only after every answer of that test is written
    --dry-run    print what would run, call nothing
    --models     only these models (also for pick, if test 1 ran with only some models)
    --workers N  problems at the same time per model (default 2)
    --attempts N how often a run may start in total (default 2). A run that you interrupt counts as one attempt.

Loop 1 tests go through run_action_plan.sh, which also scores them. A run lost to a failed LLM call is repeated once. Loop 2 tests run one process per problem and
wording into loop_pipeline/results_test_plan/<setup>/<model>/<Loop 1 run>/. Starting a test again runs only what is
missing. A problem that fails for technical reasons (no result.json) is repeated once; after a second failure it
is listed in failed.json and counts as wrong.

Test 8 spreads the 84 cases evenly over the five Loop 1 runs of each model. The cases of a run that did not pass
the self gate (or was lost twice) are not answered: the model's first reply counts there, taken from the same case of test 5
(first_reply.json lists these cases).
"""
import argparse
import json
import os
import re
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from Problem_instance_generator.generate_instances import load_csv
from Problem_instance_generator.validate_problem_sets import DATASETS

ROOT = Path(__file__).resolve().parent
SHAPES = ROOT / "Shape synthesis loop"
RESULTS = ROOT / "loop_pipeline" / "results_test_plan"
PICKED = RESULTS / "shared_shapes.json"
CORE = ("maki-chat", "qwen3.8-27b", "qwen3.8-27b-thinking", "qwen3.5-122b", "gemma4-26b", "llama-3.3-70b")
WIDER = ("qwen3.8-27b-short", "qwen4-35b", "qwen3.6-36b", "qwen3.6-36b-thinking", "qwen3.5-122b-thinking",
         "gemma4-12b", "ministral-3-14b", "minicpm5-2b")
MAIN = CORE + WIDER
# Not in the main tests after test 0: used the whole token limit on thinking and wrote no SHACL.
OUT = ("gemma4-26b-thinking",)
MAPPING_MODEL = "qwen3.8-27b-thinking"   # call C, for scoring only
VERBALIZER = "qwen3.8-27b-thinking"   # test 6: rewrites the raw SHACL report in plain English
REPEATS = 5
# Without a limit MAKI stops every reply at 16384 tokens; thinking models then often end before they answer (test 0).
MAX_TOKENS = 32768
ATTEMPTS = 2
# Practice shapes for the model check: an earlier verified J run, the same for every model.
PRACTICE_SHAPES = SHAPES / "Loop1_output_J" / "qwen3.8-27b-thinking" / "free" / "Hard" / "run1"
PRACTICE_CASES = [(f"pi_{n:03d}", "pv1") for n in range(1, 6)]

# test: [(tag, conditions of run_action_plan.sh, naming, difficulty, models, runs per model)]
LOOP1_TESTS = {
    "0-loop1": [("tp0", "JS", "free", "Hard", MAIN + OUT, 1)],
    "1": [("tp1", "JS", "free", "Hard", MAIN, REPEATS)],
    "2": [("tp2", "DS J JN", "free", "Hard", CORE, REPEATS)],
    "3": [("tp3fixed", "JS", "fixed", "Hard", CORE, REPEATS), ("tp3medium", "JS", "free", "Medium", CORE, REPEATS)],
}
STANDARD = ["--loop-mapping", "none"]
# test: {setup: (module, extra arguments)}; every setup changes one thing from test 5
LOOP2_TESTS = {
    "0-loop2": {"t0_practice": ("generated_shacl_loop", STANDARD)},
    "5": {"t5_standard": ("generated_shacl_loop", STANDARD)},
    "6": {"t6_raw_report": ("generated_shacl_loop", [*STANDARD, "--feedback-mode", "raw"]),
          "t6_plain_english": ("generated_shacl_loop", [*STANDARD, "--feedback-mode", "raw", "--verbalizer-model", VERBALIZER])},
    "7": {"t7_shacl_hidden": ("generated_shacl_loop", [*STANDARD, "--hide-shacl"]),
          "t7_mapping": ("generated_shacl_loop", ["--loop-mapping", "call_b"]),
          "t7_revision": ("revision_loop", STANDARD)},
    "8": {"t8_own_shapes": ("generated_shacl_loop", STANDARD)},
}


def safe(name):
    return re.sub(r"[^A-Za-z0-9._-]+", "_", name)


def read(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def write(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")


def final_cases():
    ids = [row["case_id"] for row in load_csv(DATASETS["final"]["source"])]
    return [(case, wording) for case in ids for wording in DATASETS["final"]["variants"]]


def finals(tag, condition, model, difficulty):
    """The finished runs of one model in a Loop 1 test, in the order they ran. A run lost to a failed LLM call has
    no final folder."""
    folder = f"results/*_{tag}_{condition}_{safe(model)}/{safe(model)}/{difficulty}"
    return sorted([*SHAPES.glob(f"{folder}/run*/final"), *SHAPES.glob(f"{folder}/final")])


def started(tag, condition, model):
    return len(list(SHAPES.glob(f"results/*_{tag}_{condition}_{safe(model)}")))


def test1_runs(model):
    """The five test 1 runs of a model; None for a run that failed for technical reasons twice."""
    folders = finals("tp1", "JS", model, "Hard")
    if len(folders) < REPEATS and started("tp1", "JS", model) < ATTEMPTS:
        raise SystemExit(f"{model}: expected {REPEATS} test 1 runs, found {len(folders)}. Start test 1 again.")
    return folders + [None] * (REPEATS - len(folders))


def accepted(folder):
    return folder is not None and read(folder / "status.json").get("verified") is True


def pick(models=MAIN):
    """The first test 1 run (core models first, in the order of MAIN) that its gate and the gold check both accept."""
    for model in (m for m in MAIN if m in models):
        for folder in filter(accepted, test1_runs(model)):
            evaluation = folder / "evaluation" / "evaluation.json"
            if evaluation.is_file() and read(evaluation).get("gold_gate_passed"):
                return folder
    raise SystemExit("No test 1 run passed both the self gate and the gold check")


def shared_shapes():
    if not PICKED.is_file():
        raise SystemExit("Run 'python run_test_plan.py pick' first")
    return ROOT / read(PICKED)["shapes"]


def assignment(test, model, cases):
    """[(folder name for the results, Loop 1 folder, its cases)] for one model. Test 8: case i belongs to run i mod 5, per wording, so every
    run gets a mix of both wordings and no problem meets the same run twice."""
    if test == "0-loop2":
        return [("practice", PRACTICE_SHAPES, cases)]
    if test != "8":
        return [("shared", shared_shapes(), cases)]
    ids = list(dict.fromkeys(case for case, _ in cases))
    runs = test1_runs(model)
    return [(f"run{number + 1}", folder, [(c, w) for c, w in cases
                                          if (ids.index(c) + (0 if w == "pv1" else 2)) % REPEATS == number])
            for number, folder in enumerate(runs)]


def attempts(out, case, wording):
    """(finished, number of attempts) of one case; each attempt has its own folder."""
    folders = list(out.glob(f"*/{case}_{wording}"))
    return any((f / "result.json").is_file() for f in folders), len(folders)


def command(module, extra, model, folder, case, wording, out):
    return [sys.executable, "-m", f"loop_pipeline.answer_loop.{module}", "--shape-gate", "self", "--naming", "free",
            "--difficulty", "Hard", "--model", model, "--bundle", str(folder), "--case", case, "--variant", wording,
            "--max-rounds", "5", "--max-tokens", str(MAX_TOKENS), "--defer-gold", "--output-dir", str(out), *extra]


def answer(module, extra, model, folder, case, wording, out):
    """Runs one case until it has a result, at most ATTEMPTS times in total. Returns True when it has one."""
    done, tried = attempts(out, case, wording)
    while not done and tried < ATTEMPTS:
        out.mkdir(parents=True, exist_ok=True)
        with open(out / "run.log", "a", encoding="utf-8") as log:
            subprocess.run(command(module, extra, model, folder, case, wording, out), cwd=ROOT, stdout=log,
                           stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL)
        done, now = attempts(out, case, wording)
        if now == tried:   # nothing was started (e.g. a wrong setting): repeating cannot help
            print(f"{model} {case}_{wording}: did not start, see {out / 'run.log'}")
            return False
        tried = now
    return done


def run_loop2(test, models, workers, dry_run):
    cases = PRACTICE_CASES if test == "0-loop2" else final_cases()

    def one_model(job):
        setup, module, extra, model = job
        base = RESULTS / setup / safe(model)
        todo, first_reply = [], []
        for label, folder, part in assignment(test, model, cases):
            if test == "8" and not accepted(folder):
                first_reply += [f"{c}_{w}" for c, w in part]
            else:
                todo += [(folder, c, w, base / label) for c, w in part]
        open_cases = [t for t in todo if not attempts(t[3], t[1], t[2])[0]]
        print(f"{setup} {model}: {len(todo)} cases, {len(open_cases)} to run, {len(first_reply)} use the first reply")
        if dry_run:
            if open_cases:
                folder, c, w, out = open_cases[0]
                print(f"  {model}, for example: " + " ".join(command(module, extra, model, folder, c, w, out)[1:]))
            return True
        if test == "8":
            write(base / "first_reply.json", first_reply)
        with ThreadPoolExecutor(workers) as pool:
            done = list(pool.map(lambda t: answer(module, extra, model, *t), open_cases))
        failed = [f"{t[1]}_{t[2]}" for t, ok in zip(open_cases, done) if not ok]
        write(base / "failed.json", failed)
        print(f"{setup} {model}: finished, {len(failed)} failed")
        return not failed

    ok = True
    for setup, (module, extra) in LOOP2_TESTS[test].items():   # the models side by side, the setups in turn
        with ThreadPoolExecutor(len(models)) as pool:
            ok &= all(list(pool.map(one_model, [(setup, module, extra, m) for m in models])))
    return ok


def run_loop1(test, models, parallel, dry_run):
    """Starts what is missing. A run lost to a failed LLM call is repeated once, in a second pass."""
    for attempt in range(1, ATTEMPTS + 1):
        groups = {}   # (job, condition, number of missing runs): models
        for job in LOOP1_TESTS[test]:
            tag, conditions, _, difficulty, planned, repeats = job
            for condition in conditions.split():
                for model in (m for m in planned if m in models):
                    missing = repeats - len(finals(tag, condition, model, difficulty))
                    if missing > 0 and started(tag, condition, model) < ATTEMPTS:
                        groups.setdefault((job, condition, missing), []).append(model)
        if groups and attempt > 1:
            time.sleep(60)   # the experiment folders are named by the minute
        for (job, condition, missing), chosen in groups.items():
            tag, _, naming, difficulty, _, _ = job
            settings = {"TAG": tag, "CONDITIONS": condition, "NAMING": naming, "DIFFICULTIES": difficulty,
                        "MODELS": " ".join(chosen), "REPEATS": str(missing), "PARALLEL_MODELS": str(parallel),
                        "LOOP1_ROOT": "Loop1_output_test_plan", "MAPPING_MODEL": MAPPING_MODEL, "PY": sys.executable,
                        "MAX_TOKENS": str(MAX_TOKENS), "SCORE_JOBS": "2",
                        # The gold check lists ontology differences from our concept list, but still tests the SHACL.
                        "SCORE_ARGS": "--behaviour-only"}
            print(" ".join(f"{k}={v!r}" for k, v in settings.items())
                  + f" bash run_action_plan.sh   # {len(chosen) * missing} runs")
            if not dry_run:
                subprocess.run(["bash", "run_action_plan.sh"], cwd=ROOT, env={**os.environ, **settings})
        if dry_run:
            return True
    lost = {f"{tag} {condition} {model}": repeats - len(finals(tag, condition, model, difficulty))
            for tag, conditions, _, difficulty, planned, repeats in LOOP1_TESTS[test]
            for condition in conditions.split() for model in planned if model in models}
    lost = {name: number for name, number in lost.items() if number > 0}
    write(RESULTS / f"loop1_test_{test}_lost_runs.json", lost)
    print(f"Test {test}: " + (f"lost runs {lost}" if lost else "all runs finished"))
    return not lost


def score(test, models, dry_run):
    """rescore_loop2.py for every Loop 1 run used, with the call C mapping written for that run."""
    cases = PRACTICE_CASES if test == "0-loop2" else final_cases()
    ok, jobs = True, []
    for setup in LOOP2_TESTS[test]:
        for model in models:
            for label, folder, _ in assignment(test, model, cases):
                out = RESULTS / setup / safe(model) / label
                if not out.is_dir():
                    continue
                mapping = next((folder / n for n in (f"mapping_{MAPPING_MODEL}.json", "mapping_callC.json", "mapping.json")
                                if (folder / n).is_file()), None)
                if mapping is None:
                    print(f"{setup} {model} {label}: no mapping, not scored")
                    ok = False
                    continue
                args = [sys.executable, "rescore_loop2.py", "--results", str(out), "--mapping", str(mapping)]
                print(" ".join(args[1:]))
                jobs.append(args)
    if not dry_run:
        with ThreadPoolExecutor(2) as pool:
            ok &= all(list(pool.map(lambda args: subprocess.run(args, cwd=ROOT).returncode == 0, jobs)))
    return ok


def main(argv=None):
    global ATTEMPTS
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("step", choices=[*LOOP1_TESTS, *LOOP2_TESTS, "pick", "score"])
    parser.add_argument("test", nargs="?", choices=list(LOOP2_TESTS), help="for score")
    parser.add_argument("--models", nargs="+", choices=MAIN + OUT)
    parser.add_argument("--workers", type=int, default=2)
    parser.add_argument("--parallel-models", type=int, default=6, help="Loop 1: models at the same time")
    parser.add_argument("--attempts", type=int, default=ATTEMPTS)
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args(argv)
    ATTEMPTS = args.attempts
    if (args.step == "score") != (args.test is not None):
        parser.error("use 'score TEST', and a second test only with score")
    if args.step == "pick":
        folder = pick(args.models or MAIN)
        print(folder)
        if not args.dry_run:
            if PICKED.is_file() and read(PICKED)["shapes"] != str(folder.relative_to(ROOT)):
                raise SystemExit(f"{PICKED} already names another run")
            write(PICKED, {"shapes": str(folder.relative_to(ROOT))})
        return 0
    if not args.dry_run and args.step != "score" and not os.environ.get("MAKI_API_KEY"):
        raise SystemExit("Set MAKI_API_KEY first")
    test = args.test or args.step
    if test in LOOP1_TESTS:
        return 0 if run_loop1(test, args.models or MAIN + OUT, args.parallel_models, args.dry_run) else 1
    planned = MAIN + OUT if test == "0-loop2" else CORE if test in ("6", "7") else MAIN
    models = [m for m in planned if m in (args.models or planned)]
    if args.step == "score":
        return 0 if score(test, models, args.dry_run) else 1
    return 0 if run_loop2(test, models, args.workers, args.dry_run) else 1


if __name__ == "__main__":
    raise SystemExit(main())
