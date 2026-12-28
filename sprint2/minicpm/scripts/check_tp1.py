# Copied unmodified from ~/check_tp1.py on 2026-12-28 for the sprint2_minicpm package (only these header lines were added).
"""Progress of test 1 (read-only). Usage: python ~/check_tp1.py [test-tag, default tp1]"""
import collections, glob, json, os, sys, time

tag = sys.argv[1] if len(sys.argv) > 1 else "tp1"
root = os.path.expanduser("~/tp_minicpm")
print(time.strftime("%H:%M:%S"), "test", tag)
for stats in sorted(glob.glob(f"{root}/Shape synthesis loop/results/*_{tag}_*/stats.jsonl")):
    folder = os.path.basename(os.path.dirname(stats))
    rows = [json.loads(l) for l in open(stats, encoding="utf-8") if l.strip()]
    runs = collections.OrderedDict()
    for r in rows:
        runs.setdefault(r.get("repeat"), []).append(r)
    age = (time.time() - os.path.getmtime(stats)) / 60
    print(f"\n{folder}  ({len(runs)} of 5 runs started, last update {age:.0f} min ago)")
    for k, v in runs.items():
        last = v[-1]
        state = ("verified" if last.get("outcome") == "verified" else
                 "not verified" if last.get("outcome") else "running")
        print(f"  run {k}: round {last.get('round')}/8, capped {sum(x.get('finish_reason') == 'length' for x in v)}, "
              f"last stage {last.get('failed_stage')}, {state}")
    # scoring (gold check) shows up as evaluation.json files
    n_eval = len(glob.glob(os.path.dirname(stats) + "/**/evaluation.json", recursive=True))
    print(f"  gold check files: {n_eval}")
summary = f"{root}/logs/action_plan/{tag}/summary.md"
print("\nsummary.md:", "exists" if os.path.exists(summary) else "not written yet (written when the whole test has finished)")
