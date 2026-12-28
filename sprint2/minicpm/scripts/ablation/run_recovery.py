"""Task A: rerun the 4 cases of t5_standard_makichat_shacl that have no result.json, same settings as test 5,
maki-chat test 1 run 1 bundle, new output folder. Run with cwd ~/tp_minicpm and PYTHONPATH=."""
import sys
from concurrent.futures import ThreadPoolExecutor
import run_test_plan as tp

MODEL = "minicpm5-2b"
BUNDLE = tp.SHAPES / "results" / "2026-12-26_2103_tp1_JS_maki-chat" / "maki-chat" / "Hard" / "run1" / "final"
OUT = tp.RESULTS / "x5_makichat_recovery" / MODEL / "shared"
cases = [("fi_020", "pv1"), ("fi_020", "pv3b"), ("fi_023", "pv1"), ("fi_023", "pv3b")]
if "--dry" in sys.argv:
    print(" ".join(tp.command("generated_shacl_loop", tp.STANDARD, MODEL, BUNDLE, *cases[0], OUT)[1:]))
    print("bundle:", BUNDLE.is_dir(), "mapping:", (BUNDLE / "mapping_qwen3.8-27b-thinking.json").is_file())
    raise SystemExit(0)
open_cases = [(c, w) for c, w in cases if not tp.attempts(OUT, c, w)[0]]
print(len(open_cases), "to run", flush=True)
with ThreadPoolExecutor(4) as pool:
    done = list(pool.map(lambda cw: tp.answer("generated_shacl_loop", tp.STANDARD, MODEL, BUNDLE, cw[0], cw[1], OUT), open_cases))
failed = [f"{c}_{w}" for (c, w), ok in zip(open_cases, done) if not ok]
tp.write(OUT.parent / "failed.json", failed)
print(f"finished, {len(failed)} failed", flush=True)
raise SystemExit(1 if failed else 0)
