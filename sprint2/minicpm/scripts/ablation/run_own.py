"""ABLATION Loop 2: minicpm5-2b answers all 84 cases with its own validator from the thinking-off Loop 1 test (worktree tp_minicpm_nothink).
Same command as test 5 (run_test_plan.command) plus --allow-unverified (the bundle did not pass its own gate). Loop 2 itself is unchanged (thinking on).
Run with cwd ~/tp_minicpm and PYTHONPATH=. ; '--dry' prints the command; '--probe N' runs only the first N cases into x6_probe."""
import os, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import run_test_plan as tp

tp.ATTEMPTS = int(os.environ.get("ATTEMPTS", tp.ATTEMPTS))   # restart after a laptop sleep: ATTEMPTS=4
MODEL = "minicpm5-2b"
EXTRA = [*tp.STANDARD, "--allow-unverified"]
BUNDLE = Path("C:/Users/<user>/tp_minicpm_nothink/Shape synthesis loop/results/2026-12-28_1801_tp1_JS_minicpm5-2b/minicpm5-2b/Hard/run1/final")
probe = int(sys.argv[sys.argv.index("--probe") + 1]) if "--probe" in sys.argv else 0
OUT = tp.RESULTS / ("x6_probe" if probe else "x6_own_nothink_validator") / MODEL / "shared"
cases = tp.final_cases()[:probe] if probe else tp.final_cases()
if "--dry" in sys.argv:
    print(" ".join(tp.command("generated_shacl_loop", EXTRA, MODEL, BUNDLE, *cases[0], OUT)[1:]))
    print(len(cases), "cases; bundle exists:", BUNDLE.is_dir(), "mapping:", (BUNDLE / "mapping_qwen3.8-27b-thinking.json").is_file())
    raise SystemExit(0)
open_cases = [(c, w) for c, w in cases if not tp.attempts(OUT, c, w)[0]]
print(f"{len(cases)} cases, {len(open_cases)} to run", flush=True)
with ThreadPoolExecutor(4) as pool:
    done = list(pool.map(lambda cw: tp.answer("generated_shacl_loop", EXTRA, MODEL, BUNDLE, cw[0], cw[1], OUT), open_cases))
failed = [f"{c}_{w}" for (c, w), ok in zip(open_cases, done) if not ok]
tp.write(OUT.parent / "failed.json", failed)
print(f"finished, {len(failed)} failed", flush=True)
raise SystemExit(1 if failed else 0)
