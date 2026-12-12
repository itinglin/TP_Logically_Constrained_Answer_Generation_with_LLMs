"""
Aggregate all experiment results into summary CSVs for analysis.
Outputs:
  analysis/baseline_summary.csv      - 10-rep NL vs control, per model+difficulty
  analysis/histfull_summary.csv      - same for history=full
  analysis/crossreph_summary.csv     - 12 cross-model rephraser combos
  analysis/all_runs_flat.csv         - every individual run (one row per model+difficulty per experiment)
"""

import json, csv, os, re
from pathlib import Path
from collections import defaultdict

RESULTS = Path("results")
OUT = Path("analysis")
OUT.mkdir(exist_ok=True)

MODELS = ["maki-chat", "qwen3.8-27b-short", "qwen3.8-27b-thinking", "qwen3.8-27b"]
DIFFS  = ["Easy", "Medium", "Hard"]

def load_all():
    rows = []
    for exp_dir in sorted(RESULTS.iterdir()):
        ej = exp_dir / "experiment.json"
        if not ej.exists():
            continue
        with open(ej, encoding="utf-8") as f:
            exp = json.load(f)
        tag = exp.get("experiment_id", exp_dir.name)
        nl  = exp.get("nl_feedback", False)
        reph = exp.get("rephraser_model")
        hist = exp.get("history", "last")
        for r in exp.get("results", []):
            rows.append({
                "experiment_id": tag,
                "nl_feedback": nl,
                "rephraser_model": reph or "",
                "history": hist,
                "model": r["model"],
                "difficulty": r["difficulty"],
                "outcome": r["outcome"],
                "rounds": r["rounds"],
                "verified": 1 if r["outcome"] == "verified" else 0,
                "total_llm_tokens": r.get("total_llm_tokens") or 0,
                "total_nl_tokens": r.get("total_nl_tokens") or 0,
                "total_llm_seconds": r.get("total_llm_seconds") or 0,
                "total_nl_seconds": r.get("total_nl_seconds") or 0,
                "stage_sequence": "|".join(r.get("stage_sequence") or []),
            })
    return rows

def classify(row):
    tag = row["experiment_id"]
    if "pilot" in tag:
        return "pilot"
    if "baseline" in tag:
        return "baseline"
    if "histfull" in tag:
        return "histfull"
    if "xreph" in tag:
        return "crossreph"
    return "other"

def write_csv(path, fieldnames, rows):
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames)
        w.writeheader()
        w.writerows(rows)
    print(f"  wrote {path} ({len(rows)} rows)")

def avg(vals):
    return round(sum(vals) / len(vals), 3) if vals else None

def summarise_group(group_rows, key_fields):
    """Group rows by key_fields and compute mean rounds, verified rate, token stats."""
    buckets = defaultdict(list)
    for r in group_rows:
        k = tuple(r[f] for f in key_fields)
        buckets[k].append(r)
    out = []
    for k, rs in sorted(buckets.items()):
        entry = dict(zip(key_fields, k))
        entry["n"]                  = len(rs)
        entry["verified"]           = sum(r["verified"] for r in rs)
        entry["verify_rate"]        = round(entry["verified"] / entry["n"], 3)
        entry["avg_rounds"]         = avg([r["rounds"] for r in rs])
        entry["avg_llm_tokens"]     = avg([r["total_llm_tokens"] for r in rs])
        entry["avg_nl_tokens"]      = avg([r["total_nl_tokens"] for r in rs])
        entry["avg_llm_seconds"]    = avg([r["total_llm_seconds"] for r in rs])
        entry["avg_nl_seconds"]     = avg([r["total_nl_seconds"] for r in rs])
        out.append(entry)
    return out

all_rows = load_all()

# flat dump of everything
flat_fields = ["experiment_id","nl_feedback","rephraser_model","history","model","difficulty",
               "outcome","rounds","verified","total_llm_tokens","total_nl_tokens",
               "total_llm_seconds","total_nl_seconds","stage_sequence"]
write_csv(OUT / "all_runs_flat.csv", flat_fields, all_rows)

for phase, label in [("baseline","baseline"), ("histfull","histfull"), ("crossreph","crossreph")]:
    phase_rows = [r for r in all_rows if classify(r) == phase]
    if not phase_rows:
        print(f"  no rows for phase={phase}")
        continue

    if phase in ("baseline", "histfull"):
        summary = summarise_group(phase_rows, ["model", "difficulty", "nl_feedback"])
        fields = ["model","difficulty","nl_feedback","n","verified","verify_rate",
                  "avg_rounds","avg_llm_tokens","avg_nl_tokens","avg_llm_seconds","avg_nl_seconds"]
    else:  # crossreph
        summary = summarise_group(phase_rows, ["model", "rephraser_model", "difficulty"])
        fields = ["model","rephraser_model","difficulty","n","verified","verify_rate",
                  "avg_rounds","avg_llm_tokens","avg_nl_tokens","avg_llm_seconds","avg_nl_seconds"]

    write_csv(OUT / f"{label}_summary.csv", fields, summary)

print("Done.")
