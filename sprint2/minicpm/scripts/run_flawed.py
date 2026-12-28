# Copied unmodified from ~/tp_analysis/run_flawed.py on 2026-12-28 for the sprint2_minicpm package (only these header lines were added).
"""Flawed-validator counterpart: minicpm5-2b answers all 84 cases with the maki-chat test 1 run 2 bundle.
Same command as test 5 (run_test_plan.command), other bundle, other output folder.
Run with cwd ~/tp_minicpm and PYTHONPATH=. ; 'python run_flawed.py --dry' prints the first command only."""
import sys
from concurrent.futures import ThreadPoolExecutor
import run_test_plan as tp

MODEL = "minicpm5-2b"
# The bundle is not verified (failed its own gate), so the loader needs the existing flag --allow-unverified; nothing else differs from test 5.
EXTRA = [*tp.STANDARD, "--allow-unverified"]
BUNDLE = tp.SHAPES / "results" / "2026-12-26_2103_tp1_JS_maki-chat" / "maki-chat" / "Hard" / "run2" / "final"
OUT = tp.RESULTS / "x5_flawed_makichat_run2" / MODEL / "shared"
cases = tp.final_cases()

if "--dry" in sys.argv:
    case, wording = cases[0]
    print(" ".join(tp.command("generated_shacl_loop", EXTRA, MODEL, BUNDLE, case, wording, OUT)[1:]))
    print("MAIN:", " ".join(tp.command("generated_shacl_loop", tp.STANDARD, MODEL, tp.shared_shapes(), case, wording,
                                       tp.RESULTS / "t5_standard" / MODEL / "shared")[1:]))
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
