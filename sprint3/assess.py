"""Audit formal Gemma Loop 1 runs and select a bundle without using Hardest answers."""

import argparse
import json
from pathlib import Path
from statistics import mean
from rdflib import Graph

from .gemma import METHODS, MODEL, ROOT
from .compare import save, loop1_rounds
from summarize_action_plan import SYNTAX_STAGES
from evaluate_shapes import evaluate

RULES = [f"R{i}" for i in (1, 2, 3, 4, 5, 6, 7, 9)]


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def audit(bundle, folder, seed):
    if not all((bundle / name).is_file() for name in ("Ontology.ttl", "SHACL.ttl")):
        return {"failed_stage": "missing_bundle"}
    mapping = bundle / "mapping.json"
    if not mapping.is_file():
        mapping = folder.parent / "terms.json"
    if not mapping.is_file():
        # A and C have no inline mapping. Check the original files without guessing terms.
        for file, stage in (("Ontology.ttl", "ontology_syntax"), ("SHACL.ttl", "shacl_syntax")):
            try:
                Graph().parse(bundle / file, format="turtle")
            except (SyntaxError, ValueError):
                return {"failed_stage": stage}
        return {"failed_stage": "missing_term_mapping"}
    result = folder / "evaluation.json"
    if result.exists():
        return read(result)
    folder.mkdir(parents=True, exist_ok=True)
    with (folder / "gate.log").open("w") as stream:
        return evaluate(bundle, mapping, seeds=10, seed0=seed, jobs=2, out_dir=folder,
                        log=lambda msg="": print(msg, file=stream))


def collect(out):
    for method in METHODS:
        for path in sorted((out / "loop1" / method).glob("results_dir/*/experiment.json")):
            exp = read(path)
            if exp["models"] != [MODEL] or exp["repeats"] != 3 or exp["naming"] != "free":
                raise ValueError(f"Unexpected protocol at {path}")
            if not exp["results"]:
                continue
            log = [json.loads(line) for line in path.with_name("stats.jsonl").read_text().splitlines()]
            calls = sorted((out / "calls" / method).glob("*.json"))
            cursor = 0
            for result in exp["results"]:
                n = result["repeat"]
                stats = [r for r in log if "round" in r and r["repeat"] == n]
                if [r["round"] for r in stats] != list(range(1, result["rounds"] + 1)):
                    raise ValueError(f"Missing rounds for {method} {n}")
                bundle = path.parent / MODEL / "Hard" / f"run{n}" / "final"
                status = read(bundle / "status.json") if (bundle / "status.json").exists() else {}
                if result["outcome"] not in ("verified", "not_verified"):
                    raise ValueError(f"Review {method} run {n} before scoring: {result['outcome']}")
                verified = status["verified"]
                info = out / "shape_checks" / method / f"run{n}"
                dev = audit(bundle, info / "dev", 6000) if verified else {}
                gold = audit(bundle, info / "heldout", 9000)
                picked = next((r for r in stats if r["round"] == status["from_round"]), stats[-1])
                usage = []
                for r in stats:
                    primary = read(calls[cursor])["usage"]
                    if primary["total_tokens"] != r["total_tokens"]:
                        raise ValueError(f"Request ledger mismatch at {method} {n}")
                    usage.append(primary)
                    cursor += 1
                    if r.get("dual_completion_tokens") is not None:
                        usage.append(read(calls[cursor])["usage"])
                        cursor += 1
                yield dict(model=MODEL, method=method, repeat=n, gate=status["gate"],
                           verified=verified, outcome=result["outcome"], rounds=len(stats),
                           from_round=status["from_round"], selected_stage=picked.get("failed_stage") or "passed",
                           syntax_failed_rounds=sum(r.get("failed_stage") in SYNTAX_STAGES for r in stats),
                           spec_check_failures=sum(r.get("failed_stage") == "spec_check" for r in stats),
                           calls=len(usage), tokens=sum(u["total_tokens"] for u in usage),
                           completion_tokens=sum(u["completion_tokens"] for u in usage),
                           seconds=round(sum(u["seconds"] for u in usage), 2),
                           dev_rules_ok=dev.get("rules_ok") if dev.get("rules_total") == 8 else None,
                           dev_stage=dev.get("failed_stage"), gold_stage=gold.get("failed_stage"),
                           gold_pass=gold.get("gold_gate_passed"), rules_checked=gold.get("rules_total", 0),
                           rules_ok=gold.get("rules_ok") if gold.get("rules_total") == 8 else None,
                           **{key: gold.get("verdicts", {}).get(key) for key in RULES},
                           bundle=bundle.as_posix())
            if exp["finished"] and cursor != len(calls):
                raise ValueError(f"Unmatched API cost for method {method}")


def summarize(rows):
    for method in METHODS:
        group = [r for r in rows if r["method"] == method]
        if not group:
            continue
        def avg(k):
            values = [r[k] for r in group if r[k] is not None]
            return round(mean(values), 3) if values else None
        yield dict(model=MODEL, method=method, runs=len(group), verified=sum(r["verified"] for r in group),
                   verification_rate=avg("verified"), gold_evaluated=sum(r["gold_pass"] is not None for r in group),
                   gold_passed=sum(r["gold_pass"] is True for r in group),
                   trustworthy=sum(r["verified"] and r["gold_pass"] is True for r in group),
                   complete_rule_audits=sum(r["rules_checked"] == 8 for r in group),
                   mean_rules_ok=avg("rules_ok"), mean_rounds=avg("rounds"),
                   syntax_failed_rounds=sum(r["syntax_failed_rounds"] for r in group),
                   spec_check_failures=sum(r["spec_check_failures"] for r in group),
                   total_rounds=sum(r["rounds"] for r in group),
                   syntax_failure_rate=round(sum(r["syntax_failed_rounds"] for r in group) /
                                             sum(r["rounds"] for r in group), 5),
                   mean_completion_tokens=avg("completion_tokens"), mean_total_tokens=avg("tokens"),
                   total_tokens=sum(r["tokens"] for r in group), mean_llm_seconds=avg("seconds"))


def select(rows):
    if {(r["method"], r["repeat"]) for r in rows} != {(m, n) for m in METHODS for n in (1, 2, 3)} or len(rows) != 30:
        raise ValueError("Selection requires 30 distinct completed runs")
    candidates = [r for r in rows if r["verified"]]
    if any(r["dev_stage"] == "missing_term_mapping" for r in candidates):
        raise ValueError("Review terms for verified self-gate runs before selection")
    eligible = [r for r in candidates if r["dev_rules_ok"] is not None]
    if not eligible:
        return {"status": "no_eligible_bundle"}
    winner = min(eligible, key=lambda r: (-r["dev_rules_ok"], r["tokens"], r["rounds"], r["method"], r["repeat"]))
    return {"status": "selected", **{k: winner[k] for k in (
        "model", "method", "repeat", "bundle", "dev_rules_ok", "tokens", "rounds")}}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--select", action="store_true")
    args = parser.parse_args()
    out = args.out.resolve().relative_to(ROOT)
    rows = list(collect(out))
    save(out / "loop1_runs.csv", rows)
    save(out / "loop1_summary.csv", list(summarize(rows)))
    save(out / "loop1_rounds.csv", list(loop1_rounds(out)))
    print(f"{len(rows)} completed, {sum(r['verified'] for r in rows)} verified")
    if args.select:
        selection = select(rows)
        path = out / "validator_selection.json"
        if path.exists() and read(path) != selection:
            raise ValueError("An existing selection cannot be replaced")
        path.write_text(json.dumps(selection, indent=2) + "\n")
        print(selection)


if __name__ == "__main__":
    main()
