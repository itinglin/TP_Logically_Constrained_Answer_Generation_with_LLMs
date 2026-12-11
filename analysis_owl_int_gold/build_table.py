"""Build the C vs C+R gold table for the owl_free_1209_int runs (wordings pv1, pv2c, pv3b).

Two gold views are combined:
  * Eden's checker (rescore_loop2.py with the Call C mapping, written into result.json): full answer RDF.
  * Xi Liu's connected evaluation (evaluation_pipeline.py): placements only, on trusted problem facts;
    it does not support anonymous-book wordings (pv2c).
"""
import csv
import json
from collections import Counter, defaultdict
from pathlib import Path

RUNS = {
    ("maki-chat", "C"): ["results_owl_int_free/maki-chat/2026-12-11_013104_generated_shacl_5w0yprye",
                         "results_owl_int_free/maki-chat/2026-12-11_015018_generated_shacl_h5g4e8bc",
                         "results_owl_int_free/maki-chat/2026-12-11_021518_generated_shacl_d_35lpvw"],
    ("maki-chat", "C+R"): ["results_owl_int_free/maki-chat/2026-12-11_092234_revision_shacl_4oihhj42",
                           "results_owl_int_free/maki-chat/2026-12-11_100343_revision_shacl_xzfootmu",
                           "results_owl_int_free/maki-chat/2026-12-11_105153_revision_shacl_8jlw6fr5"],
    ("qwen3.8-27b-thinking", "C"): ["results_owl_int_free/qwen3.8-27b-thinking/2026-12-11_013104_generated_shacl_o6651iyj",
                                    "results_owl_int_free/qwen3.8-27b-thinking/2026-12-11_014736_generated_shacl_50gghcaz",
                                    "results_owl_int_free/qwen3.8-27b-thinking/2026-12-11_020840_generated_shacl_i8m4duaq"],
    ("qwen3.8-27b-thinking", "C+R"): ["results_owl_int_free/qwen3.8-27b-thinking/2026-12-11_092234_revision_shacl_300wzgnx",
                                      "results_owl_int_free/qwen3.8-27b-thinking/2026-12-11_094914_revision_shacl_0l0qlzvy",
                                      "results_owl_int_free/qwen3.8-27b-thinking/2026-12-11_101724_revision_shacl_359ovcgx"],
    ("qwen3.8-27b", "C+R"): ["results_owl_int_stress_free/qwen3.8-27b/2026-12-11_092234_revision_shacl_kevr5i7k",
                             "results_owl_int_stress_free/qwen3.8-27b/2026-12-11_103813_revision_shacl_j1si4rvk",
                             "results_owl_int_stress_free/qwen3.8-27b/2026-12-11_114806_revision_shacl_hs1vk1w2"],
}
BASE = Path("loop_pipeline")


def load(key):
    cases = {}
    for run in RUNS[key]:
        for f in sorted((BASE / run).glob("*/result.json")):
            d = json.loads(f.read_text(encoding="utf-8"))
            cases[(d["case_id"], d["variant"])] = d
    return cases


def xi_status():
    rows = csv.DictReader(open("analysis_owl_int_gold/connected_eval/per_final_results.csv", encoding="utf-8"))
    return {(r["model"], r["variant"], r["problem_id"], r["wording"]): r["validation_status"] for r in rows}


def main():
    xi = xi_status()
    out = []
    data = {k: load(k) for k in RUNS}
    out.append("| Model | Variant | n | Gold solved (solvable) | Unsolvable detected | False accept | False alarm / wrong UNSOLVABLE | Gold pending | Avg rounds | Xi: gold_pass / checked (pv1+pv3b) |")
    out.append("|---|---|---|---|---|---|---|---|---|---|")
    for key, cases in data.items():
        S = [c for c in cases.values() if c["expected_solvable"]]
        U = [c for c in cases.values() if not c["expected_solvable"]]
        pend = sum(bool(c.get("gold_pending")) for c in cases.values())
        solved = sum(c.get("outcome") == "solved" for c in S)
        det = sum(c.get("outcome") == "unsolvable_correct" for c in U)
        fa = sum(c.get("loop_vs_gold") == "false_accept" for c in S)
        alarm = sum(c.get("loop_vs_gold") == "false_alarm" or c.get("outcome") == "unsolvable_wrong" for c in S)
        rounds = sum(int(c.get("rounds") or 0) for c in cases.values()) / max(len(cases), 1)
        xs = Counter(v for (m, var, p, w), v in xi.items() if (m, var) == key and w in ("pv1", "pv3b")
                     and data[key].get((p, w), {}).get("expected_solvable"))
        checked = xs["gold_pass"] + xs["gold_fail"] + xs.get("identity_failure", 0) + xs.get("unsolvable_incorrect", 0)
        out.append(f"| {key[0]} | {key[1]} | {len(cases)} | {solved}/{len(S)} | {det}/{len(U)} | {fa} | {alarm} | {pend} | {rounds:.2f} | {xs['gold_pass']}/{checked} |")
    # paired C vs C+R on gold success (Eden checker), same problem and wording
    out.append("")
    out.append("| Model | Pairs | Both right | Only C right | Only C+R right | Neither |")
    out.append("|---|---|---|---|---|---|")
    for m in ("maki-chat", "qwen3.8-27b-thinking"):
        c, r = data[(m, "C")], data[(m, "C+R")]
        cnt = Counter()
        for k in c.keys() & r.keys():
            if c[k].get("gold_pending") or r[k].get("gold_pending"):
                continue
            ok = lambda d: d.get("outcome") in ("solved", "unsolvable_correct")
            cnt[(ok(c[k]), ok(r[k]))] += 1
        out.append(f"| {m} | {sum(cnt.values())} | {cnt[(True, True)]} | {cnt[(True, False)]} | {cnt[(False, True)]} | {cnt[(False, False)]} |")
    print("\n".join(out))


if __name__ == "__main__":
    main()
