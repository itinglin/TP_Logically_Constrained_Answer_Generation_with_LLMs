"""Join frozen evaluation and a fresh saved-data replay, keeping conditions separate."""

import argparse
import csv
import hashlib
import json
import shutil
import io
import subprocess
from collections import Counter, defaultdict
from pathlib import Path

from evaluation.analyze_saved_evaluation import answer_metrics, group_rows, read_csv
from evaluation.evaluation_pipeline import local_path, source_tree


def write_rows(path, rows):
    fields = list(dict.fromkeys(k for row in rows for k in row))
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def cohort(row):
    if row["dataset"] == "results_cross_validator":
        return row["episode_id"].split("/")[2]
    return row["dataset"]


def scored(rows, field):
    return answer_metrics([{**r, "task_correct": r.get(field)} for r in rows])


def append_loop1_export(output, source_ref):
    """Keep the newly published Loop 1 export separate from answer scoring."""
    commit = subprocess.check_output(["git", "rev-parse", source_ref], text=True).strip()
    hashes = {}
    for name in ("all_runs_flat.csv", "baseline_summary.csv", "histfull_summary.csv", "crossreph_summary.csv"):
        raw = subprocess.check_output(["git", "show", f"{commit}:Shape synthesis loop/analysis/{name}"])
        (output / ("loop1_" + name)).write_bytes(raw)
        hashes[name] = hashlib.sha256(raw).hexdigest()
    rows = list(csv.DictReader(io.StringIO((output / "loop1_all_runs_flat.csv").read_text())))
    unique = {(r["experiment_id"], r["model"], r["difficulty"]) for r in rows}
    if len(unique) != len(rows):
        raise ValueError("Duplicate Loop 1 experiment/model/difficulty records")
    verified = sum(r["verified"] == "1" for r in rows)
    note = ("### Additional Loop 1 natural-language-feedback experiments\n\n"
            f"Branch `origin/loop1-nl-gate-feedback`, commit `{commit}`, publishes **{len(rows)} synthesis records** "
            f"({len(rows)+1} CSV lines including the header), with {verified} verified flags and "
            f"{len(rows)-verified} non-verified/error flags. These are separate Loop 1 records, not additional Loop 2 answers. "
            "The flat export does not identify gate or naming, and some older token/time fields are zero. "
            "Its verified flags must not be relabelled as self-gate success, independent Gold rule correctness "
            "or confirmed zero cost without matching experiment metadata.\n\n"
            "[Raw export](loop1_all_runs_flat.csv), [baseline summary](loop1_baseline_summary.csv), "
            "[full-history summary](loop1_histfull_summary.csv) and [cross-rephraser summary](loop1_crossreph_summary.csv) "
            "are preserved separately. The study is relevant to Loop 1 feedback/efficiency; it supplies no new "
            "paired Loop 2 A/C/C+R result or independent Rules-OK-versus-Gold metric in this export.\n\n")
    report = output / "REPORT.md"
    report.write_text(report.read_text().replace("## Q2:", note + "## Q2:", 1))
    path = output / "run.json"
    manifest = json.loads(path.read_text())
    manifest["additional_loop1_export"] = {"source_commit": commit, "records": len(rows), "verified_flags": verified,
                                           "raw_export_sha256": hashes, "not_added_to_loop2_denominator": True}
    path.write_text(json.dumps(manifest, indent=2) + "\n")


def matched_pairs(rows):
    """Use complete observed 20-problem panels; retain partial runs elsewhere."""
    complete = [r for r in rows if r["run_panel_complete"]]
    contrasts = [("owl_revision", "results_owl_int_free", "C", "results_owl_int_free", "C+R"),
                 ("cross_validator", "llm_shacl", "C", "owl_int", "C")]
    output = []
    for label, left, lv, right, rv in contrasts:
        arms = []
        keys = ("model", "problem_id", "wording", "difficulty", "temperature", "max_rounds", "feedback_mode",
                "shape_model", "naming", "verified", "check", "prompt_ontology")
        if label == "owl_revision":
            keys += ("shape_run",)
        for name, variant in ((left, lv), (right, rv)):
            index = defaultdict(list)
            for row in complete:
                if row["cohort"] == name and row["variant"] == variant:
                    index[tuple(row[k] for k in keys)].append(row)
            arms.append(index)
        groups = defaultdict(list)
        for key in arms[0].keys() & arms[1].keys():
            if len(arms[0][key]) != 1 or len(arms[1][key]) != 1:
                raise ValueError("Ambiguous pairing: repetition identifiers are required")
            a, b = arms[0][key][0], arms[1][key][0]
            groups[(a["model"], a["wording"])].append((a, b))
            groups[(a["model"], "all_available_descriptive")].append((a, b))
        for (model, wording), pairs in sorted(groups.items()):
            for field in ("task_correct", "strict_task_correct"):
                a, b = [p[0] for p in pairs], [p[1] for p in pairs]
                ma, mb = scored(a, field), scored(b, field)
                both = [(x, y) for x, y in pairs if x.get(field) is not None and y.get(field) is not None]
                output.append({"comparison": label, "model": model, "wording": wording, "score": field,
                               "left_cohort": left, "left_variant": lv, "right_cohort": right, "right_variant": rv,
                               "matched_pairs": len(pairs), "both_checked": len(both),
                               "left_H_complete": ma["H_complete"], "right_H_complete": mb["H_complete"],
                               "delta_H_complete": mb["H_complete"] - ma["H_complete"]
                               if ma["H_complete"] is not None and mb["H_complete"] is not None else None,
                               "left_only_correct": sum(x[field] is True and y[field] is False for x, y in both),
                               "right_only_correct": sum(x[field] is False and y[field] is True for x, y in both),
                               "left_mean_B_tokens": sum(r["B_total_tokens"] for r in a) / len(a)
                               if all(r["B_total_tokens"] is not None for r in a) else None,
                               "right_mean_B_tokens": sum(r["B_total_tokens"] for r in b) / len(b)
                               if all(r["B_total_tokens"] is not None for r in b) else None})
    return output


def integrate(source, previous, connected, tables, output):
    old_run, new_run = [json.loads((p / "run.json").read_text()) for p in (previous, connected)]
    old, fresh = [read_csv(p / "per_final_results.csv") for p in (previous, connected)]
    all_rows = []
    snapshots = ((old, old_run["source_commit"]), (fresh, new_run["source_commit"]))
    for rows, commit in snapshots:
        all_rows += [{**r, "source_commit": commit, "cohort": cohort(r),
                      "run_folder": str(Path(r["episode_id"]).parent)} for r in rows]
    if len({r["episode_id"] for r in all_rows}) != len(all_rows):
        raise ValueError("Overlapping episodes must be reconciled before merging")
    run_counts = Counter(r["run_folder"] for r in all_rows)
    panel = len({r["problem_id"] for r in all_rows})
    for r in all_rows:
        r.update(run_problem_count=run_counts[r["run_folder"]], run_panel_complete=run_counts[r["run_folder"]] == panel)
    rows_by_id = {r["episode_id"]: r for r in all_rows}
    upstream, raw_hashes = [], {}
    for final in fresh:
        row = rows_by_id[final["episode_id"]]
        folder = local_path(source, final["episode_id"])
        path = folder / "result.json"
        meta = json.loads(path.read_text())
        raw_hashes[final["episode_id"]] = hashlib.sha256(path.read_bytes()).hexdigest()
        stats = [json.loads(s) for s in (folder / "stats.jsonl").read_text().splitlines() if s.strip()]
        row.update({k: meta[k] for k in ("temperature", "max_rounds", "feedback_mode", "naming")})
        row.update(verified=meta["shape_verified"], check=meta.get("check"), prompt_ontology=meta.get("prompt_ontology"))
        row["B_total_tokens"] = sum(s["total_tokens"] for s in stats) if all(s.get("total_tokens") is not None for s in stats) else None
        saved = meta.get("gold_result") or {}
        upstream.append({"episode_id": row["episode_id"], "original_result_sha256": raw_hashes[row["episode_id"]],
                         "saved_gold_pending": meta.get("gold_pending"), "saved_outcome": meta.get("outcome"),
                         "saved_gold_conforms": meta.get("gold_conforms"), "saved_report_conforms": saved.get("conforms"),
                         "saved_mapping_path": meta.get("gold_mapping_file"),
                         "independent_status": row["validation_status"], "independent_gold_conforms": row["gold_conforms"],
                         "rdf_verdict_disagreement": saved.get("conforms") != row["gold_conforms"]
                         if type(saved.get("conforms")) is bool and type(row["gold_conforms"]) is bool else None})
    keys = ("dataset", "cohort", "model", "variant", "wording", "difficulty", "condition", "shape_model", "shape_run", "source_commit")
    summaries = [{**key, "score": field, **scored(values, field)} for key, values in group_rows(all_rows, keys)
                 for field in ("task_correct", "strict_task_correct")]
    descriptive = [{**key, "score": field, **scored(values, field)}
                   for key, values in group_rows(all_rows, tuple(k for k in keys if k != "wording"))
                   for field in ("task_correct", "strict_task_correct")]
    runs = [{**key, "wordings": ";".join(sorted({r['wording'] for r in values})),
             "problem_runs": len(values), "observed_panel_size": panel,
             "panel_complete": len(values) == panel} for key, values in
            group_rows(all_rows, ("dataset", "cohort", "model", "run_folder", "variant", "shape_run"))]
    pairs = matched_pairs([rows_by_id[r["episode_id"]] for r in fresh])
    requests = []
    for row in read_csv(connected / "revision_results.csv"):
        before, gold = row.get("loop_before"), row.get("gold_conforms")
        requests.append({**row, "judgement": "uncheckable" if type(before) is not bool or type(gold) is not bool
                         else "right_request" if before != gold else "unneeded_request",
                         "scope": "operational_pre_revision_verdict_vs_trusted_assignment_gold"})
    for name, values in (("per_final_results.csv", all_rows), ("score_summary.csv", summaries),
                         ("score_summary_all_wordings.csv", descriptive), ("run_inventory.csv", runs),
                         ("new_paired_comparisons.csv", pairs), ("upstream_gold_comparison.csv", upstream),
                         ("new_request_audit.csv", requests)):
        write_rows(output / name, values)
    for path in tables.iterdir():
        if path.suffix == ".csv" and path.name != "paired_comparisons.csv":
            shutil.copyfile(path, output / ("new_" + path.name))
    manifest = {"old_snapshot": str(previous), "new_connected": str(connected), "old_commit": old_run["source_commit"],
                "new_commit": new_run["source_commit"], "old_problem_runs": len(old), "new_problem_runs": len(fresh),
                "total_problem_runs": len(all_rows), "run_folders": len(runs), "observed_problem_panel": panel,
                "new_raw_result_hashes": raw_hashes, "new_llm_calls": new_run["new_mapping_calls"],
                "original_results_unchanged": new_run["original_results_unchanged"],
                "new_statuses": dict(Counter(r["validation_status"] for r in fresh)),
                "new_fact_statuses": dict(Counter(r["fact_consistency_status"] for r in fresh)),
                "new_strict_successes_rejected": sum(r["task_correct"] is True and r["strict_task_correct"] is False for r in fresh),
                "new_strict_pending": sum(r["strict_task_correct"] is None for r in fresh)}
    (output / "run.json").write_text(json.dumps(manifest, indent=2) + "\n")
    write_report(output, all_rows, fresh, runs, descriptive, pairs, requests, manifest)
    return manifest


def write_report(output, all_rows, fresh, runs, summaries, pairs, requests, manifest):
    fmt = lambda value: "N/A" if value is None else f"{100*value:.1f}%"
    new_ids = {r["episode_id"] for r in fresh}
    new_rows = [r for r in all_rows if r["episode_id"] in new_ids]
    fresh_runs = [r for r in runs if r["run_folder"] in {f["run_folder"] for f in new_rows}]
    lines = ["# Sprint 2 integrated evaluation: latest saved experiments", "",
             f"Combines {manifest['old_problem_runs']} previously audited problem-runs with **{manifest['new_problem_runs']} newly replayed results**: "
             f"{manifest['total_problem_runs']} problem-runs in {manifest['run_folders']} run folders over the same "
             f"{manifest['observed_problem_panel']} underlying Hard problems. Wordings/runs are correlated, not independent problem samples.", "",
             f"Old snapshot: `{manifest['old_commit']}`; new experimental snapshot: `{manifest['new_commit']}`. "
             "Original artifacts and published scores are preserved. No new paid calls or generation experiments. "
             "The old 960 gold-gate A/C upper-bound cases stay separate in their original report. "
             "The new held-out problem files and prompt-v3 code are not completed experiments in these result roots.", "",
             "## New data and scoring coverage", "",
             "| Dataset / cohort | Problem-runs | Run folders | Partial run folders |", "|---|---:|---:|---:|"]
    for key, values in group_rows(new_rows, ("dataset", "cohort")):
        rs = [r for r in fresh_runs if r["dataset"] == key["dataset"] and r["cohort"] == key["cohort"]]
        lines.append(f"| {key['dataset']} / {key['cohort']} | {len(values)} | {len(rs)} | {sum(not r['panel_complete'] for r in rs)} |")
    lines += ["", "All partial runs are retained in descriptive summaries. Pairwise comparisons use complete observed "
              "20-problem panels to avoid selecting one of several repeated partial attempts. No condition is pooled "
              "across verification status, shape bundle, model, naming, variant or source snapshot.", "",
              "Call C: **qwen3.5-122b, temperature 0, maximum 16,384 output tokens**. Original caches for three "
              "owl2shacl ontologies were recovered from `origin/loop1-owl2shacl`, commit `694e778d`, "
              "rather than generated again. Input hashes/configuration and scoped correspondence checks are applied. "
              "The original failed maki full mapping remains failed; its usable operational correspondences are "
              "logged as automatic scoring projections, not full OWL equivalence or human overrides. "
              "One revised ontology is RDF-isomorphic to its initial ontology; the opt-in scoped reuse "
              "transfers its ontology correspondences, with no shape-to-rule transfer or new full-bundle certification. "
              "See [the exact Call C method](../../CALL_C_METHOD.md) and [mapping registry](mapping_registry.json).", "",
              "Assignment quality uses mapped placements plus trusted problem facts and the existing Gold SHACL. "
              "UNSOLVABLE uses the exact solver. Strict quality additionally checks restated facts, hierarchy and "
              "invented entities before projection. Missing mappings remain unknown, not zero scores. "
              "As/Au are solvable/unsolvable accuracy; H is their harmonic mean. H_complete is unavailable "
              "when any outcome is pending. All CSVs retain checked denominators and coverage.", "",
              "| New cohort | Model | Variant | Score | Attempts | Checked (S/U) | As checked | Au checked | H complete | Pending |",
              "|---|---|---|---|---:|---:|---:|---:|---:|---:|"]
    for r in summaries:
        if r["source_commit"] != manifest["new_commit"]:
            continue
        lines.append(f"| {r['cohort']} | {r['model']} | {r['variant']} | {'assignment' if r['score']=='task_correct' else 'strict'} | "
                     f"{r['attempts']} | {r['checked']} ({r['solvable_checked']}/{r['unsolvable_checked']}) | "
                     f"{fmt(r['As_checked'])} | {fmt(r['Au_checked'])} | {fmt(r['H_complete'])} | {r['pending']} |")
    lines += ["", f"New final fact audits: {manifest['new_fact_statuses']}. "
              f"Strict scoring rejects {manifest['new_strict_successes_rejected']} assignment successes; "
              f"{manifest['new_strict_pending']} new strict outcomes are pending. The previous 15 unknown "
              "strict outcomes remain unknown in the combined ledger; the historical assignment scores are unchanged."]
    lines += ["", "## Q1: self-test success and independent rule quality", "",
              "The earlier [Q1-Q5 report](../evaluation_2026-12-11_17e5621b_pv2c/analysis/REPORT.md) retains "
              "the fixed/free LLM-written-SHACL comparison and available held-out rule tests. "
              "The new owl2shacl runs use free naming: maki-chat and thinking bundles are self-verified; "
              "qwen3.8-27b is explicitly an unverified stress condition. Self verification does not establish "
              "Gold rule correctness. new_loop1_bundles.csv records available independent tests; "
              "missing tests do not become zero rule quality.", "",
              "## Q2: showing SHACL (A versus C)", "",
              "The prior matched six-wording A/C results are preserved in score_summary.csv and the earlier "
              "Q1-Q5 report. The new owl2shacl and cross-validator runs have no A arm, so they cannot "
              "establish an additional A-versus-C effect. They must not be substituted into the earlier A/C pairs.", "",
              "| Existing A/C cohort | Model | Score | H(A) complete | H(C) complete |",
              "|---|---|---|---:|---:|"]
    old_ac = [r for r in summaries if r["source_commit"] == manifest["old_commit"] and
              r["cohort"] in ("results_ac_self", "results_ac_self_free")]
    for key, values in group_rows(old_ac, ("cohort", "model", "score")):
        a = next((r for r in values if r["variant"] == "A"), None)
        c = next((r for r in values if r["variant"] == "C"), None)
        if a and c:
            lines.append(f"| {key['cohort']} | {key['model']} | {key['score']} | {fmt(a['H_complete'])} | {fmt(c['H_complete'])} |")
    lines += ["",
              "## Q3: revision benefit and cross-validator comparison", "",
              "The table uses matched complete panels; positive H change favours the right arm. "
              "C/C+R use the same starting owl bundle and intersecting wordings. Cross-validator compares "
              "maki-chat C with the thinking model's LLM-written versus owl2shacl validators; the answering "
              "model is held fixed, but ontologies/validators differ together. These are descriptive, not randomized effects.", "",
              "| Comparison | Model | Score | Pairs checked | Left H complete | Right H complete | H change | Left-only correct | Right-only correct |",
              "|---|---|---|---:|---:|---:|---:|---:|---:|"]
    for p in pairs:
        if p["wording"] == "all_available_descriptive":
            change = "N/A" if p["delta_H_complete"] is None else f"{100*p['delta_H_complete']:+.1f} pp"
            lines.append(f"| {p['comparison']} | {p['model']} | {p['score']} | {p['both_checked']}/{p['matched_pairs']} | "
                         f"{fmt(p['left_H_complete'])} | {fmt(p['right_H_complete'])} | "
                         f"{change} | "
                         f"{p['left_only_correct']} | {p['right_only_correct']} |")
    counts = Counter(r["judgement"] for r in requests)
    lines += ["", f"New revision requests: {len(requests)}; operational judgements: {dict(sorted(counts.items()))}. "
              "These use explicitly saved pre-revision candidate verdicts paired with independently scored answers. "
              "Missing associated candidates remain uncheckable. Missed-request frequency is unavailable when "
              "explicit no-request opportunities were not saved; it is not assumed zero. new_request_audit.csv "
              "retains every request. new_revision_summary.csv preserves author revised/keep/rejected outcomes.", "",
              "new_answer_correction.csv keeps overall and feedback-eligible correction separate. "
              "Neither correction nor acceptance proves that SHACL was repaired. Independent matching "
              "before/after tests are required; their availability is in new_revision_heldout_comparison.csv.", "",
              "## Q4: own-SHACL versus Gold", "",
              "new_operational_agreement.csv reports per-condition false alarms and false accepts with "
              "Gold-valid/Gold-invalid checked RDF denominators. UNSOLVABLE and parse failures do not "
              "receive invented SHACL verdicts. Own validation may use full RDF while assignment Gold uses "
              "trusted facts, so disagreement alone is not proof of a SHACL defect. Free-vocabulary controlled "
              "full-fact comparisons remain uncheckable in new_controlled_verdicts.csv. "
              "upstream_gold_comparison.csv preserves the original saved verdicts and discrepancies without "
              "mixing them into the independent scoring denominator.", "",
              "| New cohort | Model | Variant | False alarms / Gold-valid | False accepts / Gold-invalid |",
              "|---|---|---|---:|---:|"]
    agreements = read_csv(output / "new_operational_agreement.csv")
    for key, values in group_rows(agreements, ("dataset", "model", "variant", "shape_run")):
        counts = {k: sum(int(r[k]) for r in values) for k in
                  ("false_alarm", "false_accept", "gold_valid_checked", "gold_invalid_checked")}
        name = next(r["cohort"] for r in new_rows if all(r[k] == key[k] for k in key))
        lines.append(f"| {name} | {key['model']} | {key['variant']} | "
                     f"{counts['false_alarm']}/{counts['gold_valid_checked']} | {counts['false_accept']}/{counts['gold_invalid_checked']} |")
    lines += ["", "Zero denominators mean unavailable rates. Counts pool wordings descriptively within each condition.", "",
              "## Q5: revision with an unknown schema", "",
              "The new owl2shacl runs are free naming only. They add free-schema revision evidence, but no "
              "matched fixed-naming owl2shacl C/C+R comparison. They therefore do not isolate a naming effect. "
              "The earlier fixed/free analysis remains separately available.", "",
              "## Diagnostics, costs and limits", "",
              "new_rule_violation_summary.csv and new_rule_ranking.csv count each Rule 2-7 once per answer, "
              "with per-rule checked denominators. Rule 8 decision errors stay in new_rule8_decisions.csv. "
              "Restated-fact findings are separate in new_strict_fact_summary.csv; no missing Rule IDs are guessed. "
              "new_cost_summary.csv records Call B rounds/tokens/time and revision costs; recovered shared "
              "Call C requests are not charged again per answer. Matched token means are also in new_paired_comparisons.csv.", "",
              "| New cohort | Model | Variant | Leading round rule | Round violations / checked | Final violations / checked |",
              "|---|---|---|---|---:|---:|"]
    ranking = read_csv(output / "new_rule_ranking.csv")
    for key, values in group_rows(ranking, ("dataset", "model", "variant", "shape_run")):
        eligible = [r for r in values if int(r["round_checked"])]
        if not eligible:
            continue
        top = max(eligible, key=lambda r: (float(r["round_violation_rate"]), -int(r["rule_id"])))
        name = next(r["cohort"] for r in new_rows if all(r[k] == key[k] for k in key))
        rule = top["rule_id"] if int(top["round_violations"]) else "none observed"
        lines.append(f"| {name} | {key['model']} | {key['variant']} | {rule} | "
                     f"{top['round_violations']}/{top['round_checked']} | {top['final_violations']}/{top['final_checked']} |")
    lines += ["", "Leading-rule ties select the lowest Rule ID; all rates and correction denominators remain in CSV. "
              "No causal feedback conclusion follows from this ranking.", "",
              "Incomplete runs, uncertain mappings, identity/parse failures and all round histories remain in the "
              "ledgers. The same small Hard problem panel and one starting bundle per model limit generalization. "
              "No new difficulty comparison, CQA score or causal feedback claim is made. The older summaries "
              "under analysis/owl_int_free labelled naming as fixed and treated pending Gold outcomes as "
              "zero solved; this report instead uses saved free-naming metadata and explicit pending coverage.", "",
              "## Evidence and replay", "",
              "- [All final results](per_final_results.csv), [per-wording scores](score_summary.csv), "
              "[descriptive all-wording scores](score_summary_all_wordings.csv), [run inventory](run_inventory.csv).",
              "- [New comparisons](new_paired_comparisons.csv), [raw fact/Gold evidence](new_gold_details.jsonl), "
              "[new reply/final ledger](new_per_answer_results.csv), [run provenance](run.json).",
              "- [Previous strict addendum](../strict_facts_2026-12-13/REPORT.md) and "
              "[previous Q1-Q5 analysis](../evaluation_2026-12-11_17e5621b_pv2c/analysis/REPORT.md).", "",
              "See [REPRODUCE.md](REPRODUCE.md) for the exact offline commands. Full RDF artifacts are "
              "regenerated locally; raw experiments and historical reports are not rewritten.", ""]
    (output / "REPORT.md").write_text("\n".join(lines))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--previous", type=Path, required=True)
    parser.add_argument("--connected", type=Path, required=True)
    parser.add_argument("--tables", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--loop1-ref", help="Optional pinned ref containing the separate natural-language-feedback export")
    args = parser.parse_args()
    if args.output.exists() and any(args.output.iterdir()):
        parser.error("Output must be new or empty")
    args.output.mkdir(parents=True, exist_ok=True)
    run = json.loads((args.connected / "run.json").read_text())
    with source_tree(None, run["source_commit"], run["result_roots"]) as (source, _):
        result = integrate(source, args.previous, args.connected, args.tables, args.output)
    if args.loop1_ref:
        append_loop1_export(args.output, args.loop1_ref)
    print(json.dumps({k: v for k, v in result.items() if k != "new_raw_result_hashes"}, indent=2))


if __name__ == "__main__":
    main()
