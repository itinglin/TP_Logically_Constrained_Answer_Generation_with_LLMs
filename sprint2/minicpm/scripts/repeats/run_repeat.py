"""Repeats of the two minicpm5-2b Loop 2 cells (n = 2 runs per cell).
Usage (cwd ~/tp_minicpm, PYTHONPATH=.):  python run_repeat.py main|flawed [--dry] [--workers N]
Same command as test 5 (run_test_plan.command); only the output folder differs (and --allow-unverified for the flawed bundle, as in x5)."""
import sys, socket, subprocess, time
from concurrent.futures import ThreadPoolExecutor
import run_test_plan as tp

MODEL = "minicpm5-2b"
which = sys.argv[1]
if "--attempts" in sys.argv:   # existing run_test_plan option semantics: how often a case may start in total
    tp.ATTEMPTS = int(sys.argv[sys.argv.index("--attempts") + 1])
workers = int(sys.argv[sys.argv.index("--workers") + 1]) if "--workers" in sys.argv else 3
if which == "main":
    EXTRA, BUNDLE, OUT = tp.STANDARD, tp.shared_shapes(), tp.RESULTS / "x8_repeat_main" / MODEL / "shared"
    ORIG_EXTRA, ORIG_OUT = tp.STANDARD, tp.RESULTS / "t5_standard" / MODEL / "shared"
else:
    EXTRA = [*tp.STANDARD, "--allow-unverified"]
    BUNDLE = tp.SHAPES / "results" / "2026-12-26_2103_tp1_JS_maki-chat" / "maki-chat" / "Hard" / "run2" / "final"
    OUT = tp.RESULTS / "x8_repeat_flawed" / MODEL / "shared"
    ORIG_EXTRA, ORIG_OUT = EXTRA, tp.RESULTS / "x5_flawed_makichat_run2" / MODEL / "shared"
cases = tp.final_cases()

if "--dry" in sys.argv:
    case, wording = cases[0]
    a = tp.command("generated_shacl_loop", EXTRA, MODEL, BUNDLE, case, wording, OUT)[1:]
    b = tp.command("generated_shacl_loop", ORIG_EXTRA, MODEL, BUNDLE, case, wording, ORIG_OUT)[1:]
    print("NEW :", " ".join(a)); print("ORIG:", " ".join(b))
    diff = [(x, y) for x, y in zip(a, b) if x != y]
    print("differing tokens:", diff, "same length:", len(a) == len(b))
    print(len(cases), "cases; bundle exists:", BUNDLE.is_dir(), "mapping:", (BUNDLE / "mapping_qwen3.8-27b-thinking.json").is_file())
    raise SystemExit(0)

MAXTRIES = int(sys.argv[sys.argv.index("--attempts") + 1]) if "--attempts" in sys.argv else tp.ATTEMPTS


def wait_net():
    """Operational gate: the laptop sleeps when its lid is closed; after waking, DNS is down for a few minutes and a started case dies at once."""
    while True:
        try:
            socket.getaddrinfo("maki.uni-mannheim.de", 443)
            return
        except OSError:
            time.sleep(20)


def run_case(case, wording):
    """Same as run_test_plan.answer (same command, one folder per attempt) but waits for the network before each attempt and allows MAXTRIES attempts."""
    done, tried = tp.attempts(OUT, case, wording)
    while not done and tried < MAXTRIES:
        wait_net()
        OUT.mkdir(parents=True, exist_ok=True)
        with open(OUT / "run.log", "a", encoding="utf-8") as log:
            subprocess.run(tp.command("generated_shacl_loop", EXTRA, MODEL, BUNDLE, case, wording, OUT), cwd=tp.ROOT, stdout=log,
                           stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL)
        done, now = tp.attempts(OUT, case, wording)
        if now == tried:
            print(f"{case}_{wording}: did not start, see {OUT / 'run.log'}", flush=True)
            return False
        tried = now
        if not done:
            time.sleep(30)
    return done


open_cases = [(c, w) for c, w in cases if not tp.attempts(OUT, c, w)[0]]
print(f"{len(cases)} cases, {len(open_cases)} to run, {workers} workers, at most {MAXTRIES} attempts per case", flush=True)
with ThreadPoolExecutor(workers) as pool:
    done = list(pool.map(lambda cw: run_case(*cw), open_cases))
failed = [f"{c}_{w}" for (c, w), ok in zip(open_cases, done) if not ok]
tp.write(OUT.parent / "failed.json", failed)
print(f"finished, {len(failed)} failed", flush=True)
raise SystemExit(1 if failed else 0)
