"""Plan or run a frozen mapping model comparison using existing evaluation code."""

import argparse
import hashlib
import json
import os
import time
import tomllib
from pathlib import Path

from evaluation import mapping_generator as mg
from evaluation import reliability as rel

DEFAULT_CONFIG = mg.ROOT / "evaluation/configs/model_comparison.toml"


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def repo_path(value):
    path = Path(value)
    return path if path.is_absolute() else mg.ROOT / path


def load_config(path=DEFAULT_CONFIG):
    with Path(path).open("rb") as handle:
        cfg = tomllib.load(handle)["comparison"]
    cfg = dict(cfg)
    for key in ("llm_config", "manifest", "baseline_run", "availability"):
        cfg[key] = repo_path(cfg[key])
    if cfg["repeats"] != 3 or len(cfg["models"]) != 2 or len(set(cfg["models"])) != 2:
        raise ValueError("The experiment requires two distinct candidates and three repetitions")
    cfg["llm"] = mg.load_llm_config(cfg["llm_config"])
    if cfg["llm"]["model"] in cfg["models"]:
        raise ValueError("Candidates must differ from the baseline model")
    return cfg


def expected_messages(source, reference):
    return [{"role": "system", "content": mg.SYSTEM_PROMPT},
            {"role": "user", "content": json.dumps({"source": source, "reference": reference}, ensure_ascii=False)}]


def audit_run(directory, cfg, settings, *, baseline=False):
    """Verify settings, hashes, exact messages and scores without writing to a run."""
    metadata = rel.parse_mapping_json((directory / "run.json").read_text())
    if metadata["mode"] != "live_llm" or metadata["repeats"] != cfg["repeats"]:
        raise ValueError("Run origin/repetitions do not match the live protocol")
    if metadata["llm"] != settings:
        raise ValueError("Run settings differ from the requested comparison settings")
    if metadata["manifest_sha256"] != sha(cfg["manifest"]):
        raise ValueError("Case manifest differs from the original experiment")
    reference_path, reference, cases = rel.load_cases(cfg["manifest"])
    if len(cases) != 7 or metadata["reference_sha256"] != sha(reference_path):
        raise ValueError("Seven-case reference ontology protocol does not match")
    if baseline and metadata.get("analysis_code_sha256") != sha(Path(rel.__file__)):
        raise ValueError("Baseline scoring implementation differs; direct reuse is not established")
    if baseline and metadata.get("prompt_sha256") != hashlib.sha256(mg.SYSTEM_PROMPT.encode()).hexdigest():
        raise ValueError("Baseline prompt differs; direct reuse is not allowed")
    snapshots = {case["id"]: case for case in metadata["cases"]}
    if set(snapshots) != {case["id"] for case in cases}:
        raise ValueError("Case IDs differ from the original experiment")
    rows = []
    for case in cases:
        snapshot = snapshots[case["id"]]
        if (snapshot["source_sha256"] != sha(case["source_path"])
                or snapshot["expected_sha256"] != sha(case["expected_path"])):
            raise ValueError(f"{case['id']}: source or expected mapping changed")
        for repeat in range(1, cfg["repeats"] + 1):
            trial = directory / case["id"] / f"run_{repeat:03d}"
            if json.loads((trial / "messages.json").read_text()) != expected_messages(case["source"], reference):
                raise ValueError(f"{case['id']} #{repeat}: exact prompt mismatch")
            row = json.loads((trial / "assessment.json").read_text())
            if row["model"] != settings["model"] or row["temperature"] != settings["temperature"]:
                raise ValueError("Trial model or temperature mismatch")
            raw_path = trial / "llm_response.txt"
            raw = raw_path.read_text() if raw_path.exists() else ""
            score = rel.assess_response(raw, case["source"], reference, case["expected_mapping"])
            stats_path = trial / "stats.json"
            stats = (json.loads(stats_path.read_text()) or {}) if stats_path.exists() else {}
            for key in ("prompt_tokens", "completion_tokens", "total_tokens", "seconds", "finish_reason"):
                if row.get(key) != stats.get(key):
                    raise ValueError(f"{case['id']} #{repeat}: saved API statistics disagree")
            if stats.get("finish_reason") != "stop":
                score.update(mapping_valid=0, decision_signature="")
            if any(row[key] != value for key, value in score.items()):
                raise ValueError(f"{case['id']} #{repeat}: saved scoring disagrees with current scoring")
            rows.append(row)
    if metadata.get("attempts") != len(rows):
        raise ValueError("Incomplete or unexpected trial count")
    return metadata, cases, rows


def model_row(model, *, planned, status, rows=None, directory=None, cases=None):
    """Original metrics plus strict abstention and inverse correspondence metrics."""
    fields = ("structure_validity_rate", "uri_validity_rate", "mapping_validity_rate",
              "request_success_rate", "micro_precision", "micro_recall", "micro_f1",
              "macro_precision", "macro_recall", "macro_f1", "mean_decision_accuracy",
              "unmapped_correct", "unmapped_expected", "unmapped_accuracy",
              "uncertain_correct", "uncertain_expected", "uncertain_accuracy",
              "inverse_correct", "inverse_generated", "inverse_expected", "inverse_precision",
              "inverse_recall", "inverse_f1", "prompt_tokens", "completion_tokens", "total_tokens",
              "runtime_recorded_trials", "total_llm_seconds", "mean_llm_seconds")
    result = {"model": model, "status": status, "planned_trials": planned,
              "observed_trials": len(rows) if rows else 0, **dict.fromkeys(fields)}
    if rows is None:
        return result
    overall = next(s for s in rel.summarize_rows(rows) if s["case_id"] == "ALL")
    result["structure_validity_rate"] = overall["json_validity_rate"]
    for key in fields:
        if key in overall:
            result[key] = overall[key]
    for category in ("unmapped", "uncertain"):
        result[f"{category}_correct"] = sum(r[f"correct_{category}"] for r in rows)
        result[f"{category}_expected"] = sum(r[f"expected_{category}"] for r in rows)
    by_id = {c["id"]: c for c in cases}
    inverse_correct = inverse_generated = inverse_expected = 0
    for row in rows:
        case = by_id[row["case_id"]]
        truth = {a for a in rel.assertions(case["expected_mapping"]) if a[-1] == "inverse"}
        inverse_expected += len(truth)
        raw_path = directory / row["case_id"] / f"run_{row['repeat']:03d}" / "llm_response.txt"
        prediction = set()
        if row["json_valid"]:
            # Match the existing scorer: reject the whole structurally invalid response.
            parsed = mg.validate_mapping_structure(mg.parse_mapping_json(raw_path.read_text()))
            prediction = {a for a in rel.assertions(parsed) if a[-1] == "inverse"}
        inverse_generated += len(prediction)
        inverse_correct += len(prediction & truth)
    ip = inverse_correct/inverse_generated if inverse_generated else 0.0
    ir = inverse_correct/inverse_expected if inverse_expected else 0.0
    result.update(inverse_correct=inverse_correct, inverse_generated=inverse_generated,
                  inverse_expected=inverse_expected, inverse_precision=ip, inverse_recall=ir,
                  inverse_f1=2*ip*ir/(ip+ir) if ip+ir else 0.0)
    for key in ("prompt_tokens", "completion_tokens", "total_tokens"):
        known = [r[key] for r in rows if r.get(key) is not None]
        result[key] = sum(known) if known else None
    runtimes = [r["seconds"] for r in rows if r.get("seconds") is not None]
    result.update(runtime_recorded_trials=len(runtimes), total_llm_seconds=sum(runtimes) if runtimes else None,
                  mean_llm_seconds=sum(runtimes)/len(runtimes) if runtimes else None)
    return result


def protocol_lock(cfg):
    ref, _, cases = rel.load_cases(cfg["manifest"])
    files = [cfg["manifest"], ref, cfg["llm_config"], Path(mg.__file__), Path(rel.__file__),
             mg.ROOT / "Shape synthesis loop/shape_loop.py"]
    files += [p for case in cases for p in (case["source_path"], case["expected_path"])]
    return {"models": cfg["models"], "repeats": cfg["repeats"], "llm": cfg["llm"],
            "baseline_run": str(cfg["baseline_run"].relative_to(mg.ROOT)),
            "hashes": {str(p.relative_to(mg.ROOT)): sha(p) for p in files},
            "baseline_metadata_sha256": sha(cfg["baseline_run"] / "run.json"),
            "comparison_code_sha256": sha(Path(__file__)),
            "baseline_artifacts": {p.relative_to(cfg["baseline_run"]).as_posix(): sha(p)
                                   for case in cases
                                   for p in sorted((cfg["baseline_run"] / case["id"]).glob("run_*/*"))
                                   if p.is_file()}}


def prepare(cfg, output):
    """Default operation is offline planning; no SDK or generation is invoked."""
    metadata, cases, rows = audit_run(cfg["baseline_run"], cfg, cfg["llm"], baseline=True)
    lock = protocol_lock(cfg)
    availability = json.loads(cfg["availability"].read_text())
    available = {m["id"] for m in availability["models"]}
    if set(cfg["models"]) - available:
        raise ValueError("A candidate is absent from the verified authenticated catalog")
    output = Path(output)
    if output.resolve().is_relative_to(cfg["baseline_run"].resolve()):
        raise ValueError("Cannot write into the original Qwen experiment")
    if output.exists() and any(output.iterdir()):
        raise ValueError("Comparison output must be new or empty")
    output.mkdir(parents=True, exist_ok=True)
    trials = len(cases) * cfg["repeats"]
    results = [model_row(cfg["llm"]["model"], planned=trials, status="reused_verified",
                         rows=rows, directory=cfg["baseline_run"], cases=cases)]
    results += [model_row(model, planned=trials, status="pending_approval") for model in cfg["models"]]
    plan = {"status": "awaiting_approval", "new_completion_calls_executed": 0,
            "baseline_reuse_verified": True, "planned_new_completion_calls": trials*len(cfg["models"]),
            "proxy_prompt_tokens": results[0]["prompt_tokens"]*len(cfg["models"]),
            "proxy_completion_tokens": results[0]["completion_tokens"]*len(cfg["models"]),
            "proxy_total_tokens": results[0]["total_tokens"]*len(cfg["models"]),
            "configured_completion_token_cap": trials*len(cfg["models"])*cfg["llm"]["max_tokens"],
            "monetary_cost_estimate": None, "cost_note": "No MAKI per-token tariff was available; no zero-cost claim.",
            "availability_checked_at": availability["checked_at"], "candidate_wall_seconds": {}}
    save(output, results, plan, lock)
    return results, plan, lock


def save(output, results, plan, lock):
    rel._write_csv(output / "model_comparison.csv", results)
    rel._write_json(output / "comparison_plan.json", plan)
    rel._write_json(output / "protocol_lock.json", lock)
    pct = lambda x: "N/A" if x is None else f"{100*x:.2f}%"
    number = lambda x: "N/A" if x is None else f"{x:,.2f}" if isinstance(x, float) else f"{x:,}"
    lines = ["# Mapping Model Comparison", "", f"Status: **{plan['status']}**. New completion calls executed: {plan['new_completion_calls_executed']}.", "",
             "## Frozen protocol and baseline reuse", "",
             "Seven existing ontology cases, three independent repetitions per model. The same mapping prompt, "
             "expected mappings, extraction, validator, sampling settings and scorer are reused unchanged. No schema-constrained "
             "API response format, prompt repair, retries or model-specific prompt is added.", "",
             f"Shared settings: temperature {lock['llm']['temperature']}, max_tokens {lock['llm']['max_tokens']}, timeout {lock['llm']['timeout']} seconds.", "",
             "Qwen reuse was verified against its requested settings, all 21 exact saved messages, manifest/reference/source/expected hashes, "
             "and the original scoring code hash and assessments. The original run is read-only. Requested configuration is comparable; "
             "the service does not pin backend revisions, and the historical baseline is not interleaved with new models.", "",
             "## Candidates and availability", "",
             "`llama-3.3-70b` and `gemma4-26b` were both listed by authenticated MAKI GET /v1/models and reported up "
             "by the public status service. They are alternative model families already present in project configurations. "
             "This is a candidate rationale, not evidence that either is best at ontology mapping. Listing does not prove a generation "
             "will succeed or that every requested parameter is supported. Temperature 0 is sent unchanged; unsupported settings are "
             "recorded as failed attempts, without automatic parameter changes or extra retry calls.", "",
             "## Cost and calls", "",
             f"Planned new requests: **{plan['planned_new_completion_calls']}** (2 models x 7 cases x 3 repetitions). Qwen is not rerun.", "",
             f"Using the measured Qwen usage only as a proxy: {plan['proxy_prompt_tokens']:,} input + {plan['proxy_completion_tokens']:,} output "
             f"= **{plan['proxy_total_tokens']:,} tokens** for both candidates. Tokenizers and completion lengths differ; this is not a forecast guarantee. "
             f"The configured combined output-token cap is {plan['configured_completion_token_cap']:,}, excluding input. Candidate runtime is unknown before measurement.", "",
             "No per-token MAKI tariff was found in the model catalog or checked official documentation, so monetary cost cannot be estimated. "
             "Local hosting and the absence of per-key cost budgets do not establish free usage.", "",
             "## Results", "",
             "Pending cells are not zero scores. Structure validity is the existing JSON contract metric; URI membership is checked independently. "
             "Micro/macro F1, mean per-trial decision accuracy and whole-response rejection follow the original scorer.", "",
             "| Model | Status | Structure | URI | Micro F1 | Macro F1 | Decision accuracy | Tokens | Total LLM seconds |",
             "|---|---|---:|---:|---:|---:|---:|---:|---:|"]
    for r in results:
        cells = ([pct(r[key]) for key in ("structure_validity_rate", "uri_validity_rate", "micro_f1", "macro_f1", "mean_decision_accuracy")]
                 + [number(r["total_tokens"]), number(r["total_llm_seconds"])]) if r["observed_trials"] else ["pending"]*7
        lines.append(f"| {r['model']} | {r['status']} | " + " | ".join(cells) + " |")
    lines += ["", "| Model | Unmapped correct / expected | Uncertain correct / expected | Inverse correct / expected | Inverse F1 |", "|---|---:|---:|---:|---:|"]
    for r in results:
        counts = ["pending" if r[f"{k}_expected"] is None else f"{r[f'{k}_correct']}/{r[f'{k}_expected']}" for k in ("unmapped", "uncertain", "inverse")]
        inverse_f1 = pct(r["inverse_f1"]) if r["observed_trials"] else "pending"
        lines.append(f"| {r['model']} | {' | '.join(counts)} | {inverse_f1} |")
    lines += ["", "## Interpretation and selection", ""]
    for r in results:
        if r["observed_trials"]:
            lines.append(f"- {r['model']}: usable mapping validity {pct(r['mapping_validity_rate'])}; "
                         f"unmapped accuracy {pct(r['unmapped_accuracy'])}, uncertain accuracy {pct(r['uncertain_accuracy'])}, "
                         f"inverse recall {pct(r['inverse_recall'])}. These are observations, not a superiority claim.")
        else:
            lines.append(f"- {r['model']}: not run; mapping strengths and weaknesses remain unknown.")
    lines += ["", "High Micro F1 does not guarantee a valid mapping.json for every case. Before looking at new results, prioritize "
              "full mapping validity, then decision accuracy (including unmapped/uncertain), then Macro F1; inspect inverse errors, "
              "token use and runtime as additional tradeoffs. There is no model-selection conclusion while candidates remain pending. "
              "This is a small development comparison, not held-out evidence of a universal best model.", "",
              "Token and LLM-time totals cover recorded responses only; unknown usage for transport failures is not assumed to be zero. "
              "New-run wall time is recorded separately in comparison_plan.json. Invalid outputs receive the original strict scoring; "
              "unmapped/uncertain status accuracy therefore gives no partial credit to a structurally invalid response. Inverse scores "
              "require exact source, target and inverse direction. All failures and raw responses are retained.", "",
              "Sources: [MAKI models](https://maki.uni-mannheim.de/docs/en/guides/models/), "
              "[MAKI key budgets](https://maki.uni-mannheim.de/docs/en/guides/api-keys/#budget). "
              "Availability evidence is in evaluation/comparison/availability.json.", ""]
    (output / "REPORT.md").write_text("\n".join(lines), encoding="utf-8")


def execute(cfg, output, approved_plan):
    """Explicit opt-in only. Do not invoke this before experiment approval."""
    approved = json.loads((approved_plan / "protocol_lock.json").read_text())
    if approved != protocol_lock(cfg):
        raise ValueError("Frozen protocol changed since approval; no requests sent")
    if not os.environ.get("MAKI_API_KEY"):
        raise ValueError("Set MAKI_API_KEY before the approved live experiment")
    # Catalog lookup is not a generation probe. The existing runner creates its
    # own clients so actual runs retain mode=live_llm, rather than injected_client.
    from openai import OpenAI

    with OpenAI(base_url=cfg["llm"]["base_url"], api_key=os.environ["MAKI_API_KEY"], max_retries=0, timeout=30) as client:
        listed = {model.id for model in client.models.list().data}
    if set(cfg["models"]) - listed:
        raise ValueError("A selected model is no longer listed; no completions sent")
    results, plan, lock = prepare(cfg, output)
    plan["status"] = "running"
    for index, model in enumerate(cfg["models"], 1):
        directory = Path(output) / model
        settings = {**cfg["llm"], "model": model}
        started = time.perf_counter()
        rel.run_suite(cfg["manifest"], directory, repeats=cfg["repeats"], llm=settings)
        plan["candidate_wall_seconds"][model] = round(time.perf_counter()-started, 3)
        _, cases, rows = audit_run(directory, cfg, settings)
        results[index] = model_row(model, planned=len(rows), status="completed", rows=rows, directory=directory, cases=cases)
        plan["new_completion_calls_executed"] += len(rows)
        if protocol_lock(cfg) != lock:
            raise ValueError("Protocol changed during the experiment; stop before the next model")
        save(Path(output), results, plan, lock)
    plan["status"] = "completed"
    save(Path(output), results, plan, lock)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", type=Path, default=DEFAULT_CONFIG)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--run", action="store_true", help="Send live completions only after explicit approval")
    parser.add_argument("--approved-plan", type=Path, help="Previously reviewed plan directory; required with --run")
    args = parser.parse_args(argv)
    try:
        cfg = load_config(args.config)
        if args.run:
            if args.approved_plan is None:
                raise ValueError("--run requires --approved-plan; default behavior is offline planning")
            execute(cfg, args.output, args.approved_plan)
        else:
            prepare(cfg, args.output)
    except (OSError, ValueError, KeyError) as exc:
        parser.exit(1, f"Model comparison stopped: {exc}\n")
    print(f"Wrote {args.output / 'model_comparison.csv'}")


if __name__ == "__main__":
    main()
