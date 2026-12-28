"""Offline comparison of the exploratory single-validator condition with Test 5."""

import csv
from collections import Counter

from sprint2.gemma.best_failed import (BUNDLE, CASES, MODEL, NEW, REPORT, check_result,
                                 existing, lines, tp)
from sprint2.gemma.plan_tables import INDEX, metrics, rule_ids

SHARED = tp.RESULTS / "t5_standard" / MODEL
LABELS = ("test5_shared_qwen", "extra_best_failed_js")


def save(name, rows):
    with (REPORT / name).open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)


def review(key, label, path, source, bundle):
    case, wording = key
    base = dict(condition=label, case=case, wording=wording, tier=INDEX[case]["tier"],
                solvable=INDEX[case]["solvable"], source=source)
    if path is None:
        return dict(**base, correct=False, status="technical_failure", rounds=0, tokens=0,
                    seconds=0, loop_vs_gold="", rules="", length_stops=0, final_feedback="", path="")
    r = check_result(path, key, bundle)
    if r["gold_pending"] or r["outcome"] is None or r["expected_solvable"] != base["solvable"]:
        raise ValueError(f"Unresolved Gold score at {path}")
    gold = r["gold_result"] or {}
    status = {"unsolvable_wrong": "unsolvable_incorrect",
              "unsolvable_correct": "unsolvable_correct"}.get(r["outcome"], gold.get("evaluation_status"))
    if not status:
        raise ValueError(f"No status at {path}")
    rules = rule_ids(gold.get("violations", []))
    logs = lines(path.with_name("stats.jsonl"))
    return dict(**base, correct=r["outcome"] in ("solved", "unsolvable_correct"), status=status,
                rounds=r["rounds"], tokens=sum(log["total_tokens"] for log in logs),
                seconds=r["problem_seconds"], loop_vs_gold=r["loop_vs_gold"] or "",
                rules=";".join(map(str, sorted(rules))),
                length_stops=sum(log["finish_reason"] == "length" for log in logs),
                final_feedback=";".join(sorted(logs[-1].get("by_rule") or {})),
                path=path.relative_to(tp.ROOT).as_posix())


def summarize(pairs, labels=LABELS):
    rows = []
    for group in ("all", "matched", "matched_new", "matched_reused", "matched_Hard", "matched_Hardest",
                  "matched_pv1", "matched_pv3b"):
        subset = [p for p in pairs if group == "all" or (
            all(r["status"] != "technical_failure" for r in p) and
            (group == "matched" or group[8:] in (p[1]["source"], p[1]["tier"], p[1]["wording"])))]
        if not subset:
            continue
        for i, label in enumerate(labels):
            group_rows = [p[i] for p in subset]
            rows.append(dict(condition=label, scope=group,
                             only_here_correct=sum(p[i]["correct"] and not p[1-i]["correct"] for p in subset),
                             **metrics(group_rows)))
    return rows


def main():
    old, new = existing()
    shared = {}
    for p in (SHARED / "shared").glob("*/*/result.json"):
        m = tp.read(p)
        key = m["case_id"], m["variant"]
        if key in shared:
            raise ValueError("Duplicate Test 5 case")
        shared[key] = p
    for results, root in ((shared, SHARED), (old | new, NEW.parent)):
        failed = set(tp.read(root / "failed.json"))
        if set(results) - set(CASES) or {"_".join(k) for k in CASES if k not in results} != failed:
            raise ValueError(f"Incomplete run at {root}")
    folder = tp.shared_shapes()
    pairs = []
    for k in CASES:
        left, right = shared.get(k), (old | new).get(k)
        if left and right and left.with_name("problem.txt").read_bytes() != right.with_name("problem.txt").read_bytes():
            raise ValueError(f"Different problem text for {k}")
        pairs.append((review(k, LABELS[0], left, "shared", folder),
                      review(k, LABELS[1], right, "reused" if k in old else "new", BUNDLE)))
    rows = [r for pair in pairs for r in pair]
    save("final_cases.csv", rows)
    summary = summarize(pairs)
    save("summary.csv", summary)
    attempts = []
    for p in sorted(NEW.glob("*/*/problem.txt")):
        stats = p.with_name("stats.jsonl")
        replies = lines(stats) if stats.exists() else []
        attempts.append(dict(case_wording=p.parent.name, completed=p.with_name("result.json").exists(),
                             replies=len(replies), tokens=sum(r["total_tokens"] for r in replies),
                             length_stops=sum(r["finish_reason"] == "length" for r in replies),
                             folder=p.parent.relative_to(tp.ROOT).as_posix()))
    save("new_attempts.csv", attempts)
    for r in summary[:4]:
        print(r)
    print("New logged tokens", sum(r["tokens"] for r in attempts))
    for label in LABELS:
        print(label, Counter(r["status"] for r in rows if r["condition"] == label))


if __name__ == "__main__":
    main()
