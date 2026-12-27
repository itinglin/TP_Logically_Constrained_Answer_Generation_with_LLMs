"""Produce comparable per-arm, per-wording and per-rule tables from one saved experiment."""

import argparse
import csv
import json
from collections import Counter
from pathlib import Path

from evaluation.rule_violation_analysis import decode_rules
from .compare import ARMS, audit_replies, indexed, save, summarize
from .gemma import MODEL, ROOT, WORDINGS, cases


def read(path):
    with path.open(encoding="utf-8") as file:
        return list(csv.DictReader(file))


def score(data, arm, wording):
    rows = {k: v for k, v in data.items() if k[2] == arm and wording in ("all", k[1])}
    result = summarize(rows, arm)
    n = len(rows)
    checked = [r for r in rows.values() if r["task_correct"] in ("True", "False")]
    result.update(wording=wording, coverage=len(checked)/n, pending=n-len(checked),
                  correct_per_attempt=result["correct"]/n)
    for name, label in (("S", "True"), ("U", "False")):
        subset = [r for r in checked if r["expected_solvable"] == label]
        result[name + "_correct"] = sum(r["task_correct"] == "True" for r in subset)
        result[name + "_denominator"] = len(subset)
    revisions = [(json.loads((ROOT / r["episode_id"] / "result.json").read_text())["revision"] or {})
                 for r in rows.values()]
    comparable = [r for r in rows.values() if r.get("own_shacl_conforms") in ("True", "False")
                  and r["gold_conforms"] in ("True", "False")]
    result.update(mean_rounds=result["answer_rounds"]/n,
                  mean_tokens=(result["answer_tokens"]+result["revision_tokens"])/n,
                  mean_seconds=result["loop2_seconds"]/n,
                  revisions_applied=sum(r.get("n_revised", 0) for r in revisions),
                  rdf_checked=sum(r["gold_conforms"] in ("True", "False") for r in rows.values()),
                  rdf_invalid=sum(r["gold_conforms"] == "False" for r in rows.values()),
                  shacl_vs_gold_checked=len(comparable),
                  false_accepts=sum(r["own_shacl_conforms"] == "True" and r["gold_conforms"] == "False"
                                    for r in comparable),
                  false_alarms=sum(r["own_shacl_conforms"] == "False" and r["gold_conforms"] == "True"
                                   for r in comparable))
    return result


def rules(rows):
    for arm in ARMS:
        for scope in ("new_reply", "final"):
            group = [r for r in rows if r["variant"] == arm and
                     (r["event"] == "final" if scope == "final" else
                      r["event"] == "reply" and r.get("is_new_answer") == "True")]
            for rule in range(2, 8):
                relevant = [r for r in group if rule in decode_rules(r.get("checked_rule_ids", ""))]
                count = sum(rule in decode_rules(r["violated_rule_ids"]) for r in relevant)
                yield dict(model=MODEL, arm=arm, scope=scope, rule_id=rule, checked=len(relevant),
                           violations=count, rate=count/len(relevant) if relevant else None)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    out = args.out
    folder = out / "evaluation"
    keys = {(p, w, a) for p in cases() for w in WORDINGS for a in ARMS}
    data = indexed(folder, keys, MODEL)
    selection = json.loads((out / "validator_selection.json").read_text())
    bundle = selection["bundle"]
    for case in cases():
        for wording in WORDINGS:
            texts = set()
            for arm in ARMS:
                row = data[case, wording, arm]
                path = ROOT / row["episode_id"]
                meta = json.loads((path / "result.json").read_text())
                if (meta["shape_bundle"], meta["shape_model"], meta["shape_verified"],
                    meta["shacl_in_prompt"], meta["answer_content"], bool(meta["max_revision_requests"])) != (
                        bundle, MODEL, True, arm != "A", "placements_only", arm == "C+R"):
                    raise ValueError(f"Different protocol at {path}")
                texts.add((path / "problem.txt").read_text())
            if len(texts) != 1:
                raise ValueError(f"Problem text changed between arms at {case} {wording}")
    summary = [score(data, arm, w) for w in ("all", *WORDINGS) for arm in ARMS]
    for row in summary:
        row.update(shape_method=selection["method"], shape_repeat=selection["repeat"], tier="Hardest")
    original = {(r["variant"], r["wording"]): r for r in read(folder / "summary.csv")}
    for row in summary[3:]:
        reference = original[row["arm"], row["wording"]]
        for field in ("S", "U", "H", "S_denominator", "U_denominator", "attempts"):
            expected = float(reference[field]) if reference[field] else None
            if row[field] != expected:
                raise ValueError(f"Different {field} for {row['arm']} {row['wording']}")
    answers = read(folder / "per_answer_results.csv")
    first = {r["episode_id"]: r["validation_status"] for r in answers
             if r["event"] == "reply" and r["round_id"] == "1"}
    transitions = Counter((r["variant"], r["expected_solvable"], first.get(r["episode_id"], "unknown"),
                           r["validation_status"]) for r in data.values())
    save(out / "first_to_final.csv",
         [dict(arm=a, expected_solvable=s, first=start, final=end, attempts=n)
          for (a, s, start, end), n in sorted(transitions.items())])
    save(out / "loop2_summary.csv", summary)
    save(out / "episode_audit.csv", list(audit_replies(data)))
    save(out / "rule_violations.csv", list(rules(answers)))
    counts = Counter((r["variant"], r["validation_status"]) for r in data.values())
    save(out / "final_status.csv", [dict(arm=arm, status=status, attempts=n)
                                    for (arm, status), n in sorted(counts.items())])
    for row in summary[:3]:
        print(row)


if __name__ == "__main__":
    main()
