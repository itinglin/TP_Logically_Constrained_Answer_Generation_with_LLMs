# Direct gold check of the pilot: final :storedOn placements (call B mapping) + problem facts, checked by the
# exact rule checker; UNSOLVABLE checked by the exact solver.
import json, re, sys, glob, collections
sys.path.insert(0, "Problem_instance_generator")
from generate_instances import load_csv, to_problem
from solver import check_assignment
inst = {r["case_id"]: r for r in load_csv("Problem_instance_generator/generated_data/pilot_instances.csv")}
res = collections.defaultdict(list)
for p in glob.glob(sys.argv[1] + "/*/pi_*/result.json"):
    d = json.load(open(p, encoding="utf-8")); cid = d["case_id"]; i = inst[cid]
    text = d["answer"] or ""
    if "UNSOLVABLE" in text.split("```")[-1] or (d.get("outcome") or "").startswith("unsolvable"):
        ok = not i["solvable"]; kind = "UNSOLVABLE"
    else:
        so = (d.get("answer_mapping") or {}).get("terms", {}).get("storedOn", "storedOn")
        pairs = re.findall(r":?(B\d+)\s+(?:\S*:)?" + re.escape(so) + r"\s+(?:\S*:)?(S\d+)", text)
        a = {b: s for b, s in pairs}
        missing = set(x["id"] for x in i["books"]) - a.keys()
        errs = check_assignment(to_problem(i), a) if not missing else [("missing", sorted(missing))]
        ok = i["solvable"] and not errs; kind = "assignment" + ("" if not errs else f" ERR {errs[:2]}")
    res[i["solvable"]].append(ok)
    if not ok: print(cid, d["variant"], kind, "loop:", d.get("loop_outcome"))
As = sum(res[True]) / len(res[True]); Au = sum(res[False]) / len(res[False])
print(f"solvable {sum(res[True])}/{len(res[True])}  unsolvable {sum(res[False])}/{len(res[False])}  H {2*As*Au/(As+Au):.1%}")
