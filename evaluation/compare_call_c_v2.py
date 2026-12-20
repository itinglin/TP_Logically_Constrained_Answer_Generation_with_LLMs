"""Compare the Sprint 1 shortlist with the existing Call C baseline, without retries."""

import argparse
import hashlib
import json
import os
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from pathlib import Path

from rdflib import Graph, URIRef

from evaluation import call_c as cc, reliability as rel
from evaluation.mapping_generator import (
    ROOT, load_llm_config, validate_mapping_structure, validate_mapping_uris,
)
from evaluation.rdf_placements import STORED_ON, construct_placements
from evaluation.scoring_mapping import scoring_projection

DEFAULT_CONFIG = ROOT / "evaluation/configs/mapping.toml"

MODELS = ["qwen3.5-122b", "qwen3.5-122b-thinking", "qwen3.8-27b-thinking",
          "qwen3.6-36b-thinking", "qwen3.8-27b-short", "gemma4-12b"]


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def protocol():
    ref, _, cases = rel.load_cases()
    files = [ref, rel.DEFAULT_MANIFEST, cc.PROMPT, DEFAULT_CONFIG]
    for c in cases:
        files += [c["source_path"], c["expected_path"]]
        if cc.inventory(c["source_path"])["individuals"]:
            raise ValueError("This benchmark has no individual-level labels")
    cfg = load_llm_config(DEFAULT_CONFIG)
    cfg = {k: cfg[k] for k in ("base_url", "temperature", "timeout")}
    cfg["max_tokens"] = 8192
    lock = dict(models=MODELS, settings=cfg, repeats=3,
                cases=[c["id"] for c in cases], protocol=cc.PROTOCOL,
                priority=["placement accuracy", "full validity", "decision accuracy", "macro F1"],
                hashes={str(f.relative_to(ROOT)): hashlib.sha256(f.read_bytes()).hexdigest() for f in files})
    return lock, cases, ref


def generate(out, pilot=False):
    from openai import OpenAI
    lock, cases, ref = protocol()
    cfg = lock["settings"]
    if cfg["base_url"] != "https://maki.uni-mannheim.de/v1":
        raise ValueError("Unexpected endpoint")
    out.mkdir(parents=True, exist_ok=True)
    path = out / "protocol.json"
    if not path.exists():
        cc.write_json(path, lock)
    if read(path) != lock:
        raise ValueError("Protocol changed. Use a new directory.")
    client = OpenAI(api_key=os.environ["MAKI_API_KEY"], base_url=cfg["base_url"],
                    max_retries=0, timeout=cfg["timeout"])
    catalog = {m.id: getattr(m, "max_input_tokens", None) for m in client.models.list() if m.id in MODELS}
    if set(catalog) != set(MODELS):
        raise ValueError("Check missing models before launching: " + str(set(MODELS)-set(catalog)))
    if not (out / "availability.json").exists():
        cc.write_json(out / "availability.json", {"time": datetime.now(timezone.utc).isoformat(),
                                               "max_input_tokens": catalog})
    cc._existing_call_llm()

    def worker(model):
        for rep in range(1, lock["repeats"] + 1):
            for case in cases:
                if pilot and (case["id"] != "identity" or rep != 1):
                    continue
                dest = out / model / case["id"] / f"run_{rep:03d}"
                if (dest / "assessment.json").exists():
                    continue
                if dest.exists():
                    raise RuntimeError(f"Unfinished trial at {dest}. Inspect it before resuming.")
                try:
                    cc.run(Path(case["ontology"]), ref.relative_to(ROOT), dest,
                           llm={**cfg, "model": model}, client=client)
                    result = "valid"
                except Exception as exc:
                    result = type(exc).__name__
                    if not (dest / "assessment.json").exists():
                        raise
                    if not (dest / "llm_response.txt").exists():
                        print(model, case["id"], rep, result, "API failure. Pausing model.", flush=True)
                        return
                print(model, case["id"], rep, result, flush=True)

    with ThreadPoolExecutor(max_workers=6) as pool:
        list(pool.map(worker, MODELS))
    client.close()


def placement_probe(raw, source, reference, expected):
    """Transform a known triple using the production placement-only policy."""
    placement, = [a for a in rel.assertions(expected) if a[2] == str(STORED_ON)]
    _, predicate, _, direction = placement
    book, shelf = URIRef("urn:probe:book"), URIRef("urn:probe:shelf")
    triple = (book, URIRef(predicate), shelf)
    graph = Graph()
    graph.add(triple[::-1] if direction == "inverse" else triple)
    try:
        projected, _, _ = scoring_projection(raw, source, reference, scope="placements")
    except ValueError as exc:
        return 0, 0, str(exc)
    try:
        result = construct_placements(graph, projected, {book: book}, {shelf: shelf})
    except ValueError as exc:
        return 1, 0, str(exc)
    if set(result) != {(book, STORED_ON, shelf)}:
        return 1, 0, "Incorrect placement triple"
    return 1, 1, ""


def assess(raw, source, reference, expected, finished):
    """Score the complete V2 contract and the placement path independently."""
    row = dict(json_parse_valid=0, json_valid=0, uri_valid=0, mapping_valid=0,
               decision_signature="", placement_usable=0, placement_correct=0,
               placement_error="Incomplete or missing response", transport="")
    mapping = None
    try:
        parsed, row["transport"] = cc.parse_response(raw)
        row["json_parse_valid"] = 1
        if isinstance(parsed, dict) and set(parsed) == set(cc.GROUPS):
            core = {g: parsed[g] for g in rel.GROUPS}
            individuals = dict(class_mappings=parsed["individual_mappings"], property_mappings=[])
            try:
                # Check URI membership even when direction or status is malformed.
                validate_mapping_uris(core, source, reference)
                validate_mapping_uris(individuals, dict(classes=source["individuals"], properties=[]),
                                      dict(classes=reference["individuals"], properties=[]))
                row["uri_valid"] = int(all(isinstance(parsed[g], list) for g in cc.GROUPS))
            except (KeyError, TypeError, ValueError):
                pass
            validate_mapping_structure(core)
            validate_mapping_structure(individuals)
            row["json_valid"] = 1
            if finished:
                mapping, _ = cc.validate_response(raw, source, reference)
    except ValueError:
        pass  # The original V2 assessment preserves the error message.
    if mapping is not None:
        row["mapping_valid"] = 1
        canonical = json.dumps(sorted(rel.decisions(mapping).items()))
        row["decision_signature"] = hashlib.sha256(canonical.encode()).hexdigest()
    if finished:
        row["placement_usable"], row["placement_correct"], row["placement_error"] = (
            placement_probe(raw, source, reference, expected))
    row.update(rel.score_mapping(mapping, expected))
    inverse = {a for a in rel.assertions(expected) if a[-1] == "inverse"}
    row["expected_inverse"] = len(inverse)
    row["correct_inverse"] = len(inverse & rel.assertions(mapping)) if mapping else 0
    row["exact"] = int(mapping is not None and rel.decisions(mapping) == rel.decisions(expected))
    return row


def summarize(model, rows):
    result = []
    for stats in rel.summarize_rows(rows):
        case_id = stats["case_id"]
        subset = [r for r in rows if case_id in ("ALL", r["case_id"])]
        counts = {k: sum(r[k] or 0 for r in subset) for k in (
            "placement_usable", "placement_correct", "exact", "correct_inverse", "expected_inverse",
            "correct_uncertain", "expected_uncertain", "correct_unmapped", "expected_unmapped",
            "prompt_tokens", "completion_tokens", "seconds")}
        counts["seconds"] = round(counts["seconds"], 2)
        result.append(dict(model=model, **stats, **counts,
                           placement_accuracy=counts["placement_correct"] / len(subset),
                           inverse_accuracy=rel._ratio(counts["correct_inverse"], counts["expected_inverse"]),
                           mean_seconds=round(counts["seconds"] / len(subset), 3),
                           stable_cases=sum(s["attempts"] == 3 and s["all_runs_identical"] == 1
                                            for s in result) if case_id == "ALL" else None))
    return result


def token_efficiency(trials):
    """Post-hoc ratios for the full set and each leave-one-case-out subset."""
    rows = []
    for omitted in [None, *sorted({t["case_id"] for t in trials})]:
        for model in sorted({t["model"] for t in trials}):
            subset = [t for t in trials if t["model"] == model and t["case_id"] != omitted]
            if not subset:
                continue
            # Include tokens from failed outputs. Unknown usage makes ratios unavailable.
            tokens = (sum(t["total_tokens"] for t in subset)
                      if all(t["total_tokens"] is not None for t in subset) else None)
            exact = sum(t["exact"] for t in subset)
            placed = sum(t["placement_correct"] for t in subset)
            rows.append(dict(omitted_case=omitted or "", model=model, attempts=len(subset),
                             total_tokens=tokens, exact=exact, placement_correct=placed,
                             tokens_per_exact=tokens / exact if tokens is not None and exact else None,
                             tokens_per_placement=tokens / placed if tokens is not None and placed else None))
    return rows


def score(out):
    """Replay saved completions locally. Never contact MAKI in this mode."""
    lock, cases, ref = protocol()
    if read(out / "protocol.json") != lock:
        raise ValueError("Inputs or settings differ from the saved protocol")
    reference = cc.inventory(ref)
    trials, by_case, totals = [], [], []
    prompt = cc.PROMPT.read_text(encoding="utf-8")
    sources = {c["id"]: cc.inventory(c["source_path"]) for c in cases}
    for model in lock["models"]:
        rows = []
        for case in cases:
            source = sources[case["id"]]
            context = json.dumps(dict(source=source, reference=reference), ensure_ascii=False)
            expected_messages = [{"role": "system", "content": prompt},
                                 {"role": "user", "content": context}]
            for rep in range(1, lock["repeats"] + 1):
                d = out / model / case["id"] / f"run_{rep:03d}"
                if not (d / "assessment.json").exists():
                    continue
                a = read(d / "assessment.json")
                messages = read(d / "messages.json")
                if (a["llm"] != dict(lock["settings"], model=model) or a["attempted_calls"] != 1
                        or a["mode"] != "live" or a["protocol"] != lock["protocol"]
                        or messages != expected_messages):
                    raise ValueError(f"Trial protocol mismatch in {d}")
                stats = read(d / "stats.json") if (d / "stats.json").exists() else {}
                p = d / "llm_response.txt"
                row = dict(model=model, case_id=case["id"], repeat=rep, mode=a["mode"],
                           response_received=int(p.exists()), validation_error=a.get("error", ""))
                for k in ("finish_reason", "prompt_tokens", "completion_tokens", "total_tokens", "seconds"):
                    row[k] = stats.get(k)
                row.update(assess(p.read_text(encoding="utf-8") if p.exists() else "", source, reference,
                                  case["expected_mapping"], row["finish_reason"] == "stop"))
                if row["mapping_valid"] != a["mapping_valid"]:
                    raise ValueError(f"Validation changed in {d}")
                rows.append(row)
        if rows:
            summary = summarize(model, rows)
            trials.extend(rows)
            by_case.extend(summary[:-1])
            totals.append(summary[-1])
    expected = len(MODELS) * len(cases) * lock["repeats"]
    print(f"Scored {len(trials)}/{expected} attempts")
    prefix = "" if len(trials) == expected else "partial_"
    for name, rows in (("per_trial", trials), ("by_case", by_case), ("model_comparison", totals)):
        rel._write_csv(out / f"{prefix}{name}.csv", rows)
    if len(trials) == expected:
        rel._write_csv(out / "token_efficiency.csv", token_efficiency(trials))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("out", type=Path)
    parser.add_argument("mode", choices=["pilot", "run", "score"])
    args = parser.parse_args()
    if args.mode == "score":
        score(args.out)
    else:
        generate(args.out, args.mode == "pilot")
