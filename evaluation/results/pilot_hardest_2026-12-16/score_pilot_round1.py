# Direct gold check of the Hardest pilot (see README.md). Run from the repository root.
import json, re, sys, glob, collections
sys.path.insert(0, "Problem_instance_generator")
from generate_instances import load_csv, to_problem
from solver import check_assignment
inst = {r["case_id"]: r for r in load_csv(sys.argv[2])}
res = collections.defaultdict(list); rounds = []
for p in glob.glob(sys.argv[1] + "/*/pi_*/result.json"):
    d = json.load(open(p, encoding="utf-8")); i = inst[d["case_id"]]
    rounds.append(d["rounds"] if isinstance(d["rounds"], int) else len(d["rounds"]))
    t = open(p.replace("result.json", f"{d['model']}_round1.txt"), encoding="utf-8").read()
    pairs = re.findall(r"(B\d+)\s+(?:\S*:)?storedOn\s+(?:\S*:)?(S\d+)", t.split("### MAPPING")[-1])
    a = dict(pairs)
    if not a:  # UNSOLVABLE (or no answer)
        ok = not i["solvable"]
    else:
        ok = i["solvable"] and len(a) == len(i["books"]) and not check_assignment(to_problem(i), a)
    res[i["solvable"]].append(ok)
As = sum(res[True]) / len(res[True]); Au = sum(res[False]) / len(res[False])
print(f"round 1: solvable {sum(res[True])}/{len(res[True])}  unsolvable {sum(res[False])}/{len(res[False])}  H {2*As*Au/(As+Au) if As+Au else 0:.1%}; avg rounds {sum(rounds)/len(rounds):.2f}")
