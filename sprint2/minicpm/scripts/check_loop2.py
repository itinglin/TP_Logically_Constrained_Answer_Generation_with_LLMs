# Copied unmodified from ~/check_loop2.py on 2026-12-28 for the sprint2_minicpm package (only these header lines were added).
"""Progress of a Loop 2 test (read-only). Usage: python ~/check_loop2.py [setup, default t5_standard] [model]"""
import collections, glob, json, os, sys, time

setup = sys.argv[1] if len(sys.argv) > 1 else "t5_standard"
model = sys.argv[2] if len(sys.argv) > 2 else "minicpm5-2b"
base = os.path.expanduser(f"~/tp_minicpm/loop_pipeline/results_test_plan/{setup}/{model}")
total = 84
folders = [p for p in glob.glob(base + "/*/*/*_pv*") if os.path.isdir(p)]
done, outcomes, rounds, capped, tokens, newest = {}, collections.Counter(), 0, 0, 0, 0
for f in folders:
    case = os.path.basename(f)
    result = os.path.join(f, "result.json")
    stats = os.path.join(f, "stats.jsonl")
    if os.path.isfile(stats):
        newest = max(newest, os.path.getmtime(stats))
    if os.path.isfile(result):
        r = json.load(open(result, encoding="utf-8"))
        done[case] = r
        outcomes[r.get("loop_outcome") or r.get("outcome")] += 1
    if os.path.isfile(stats):
        for l in open(stats, encoding="utf-8"):
            if l.strip():
                x = json.loads(l)
                if x.get("prompt_tokens") is not None:
                    rounds += 1
                    capped += x.get("finish_reason") == "length"
                    tokens += x.get("total_tokens") or 0
print(time.strftime("%H:%M:%S"), setup, model)
print(f"finished {len(done)} of {total} cases ({100 * len(done) / total:.0f}%), started folders {len(folders)}")
print(f"rounds so far {rounds}, capped {capped} ({100 * capped / max(rounds, 1):.0f}%), tokens {tokens:,}")
print("loop outcomes (by the loop's own check, before the gold score):")
for k, v in outcomes.most_common():
    print(f"   {k}: {v}")
if newest:
    print(f"last file update {(time.time() - newest) / 60:.0f} min ago")
fails = os.path.join(base, "failed.json")
print("failed.json:", "exists" if os.path.exists(fails) else "no failed cases listed")
