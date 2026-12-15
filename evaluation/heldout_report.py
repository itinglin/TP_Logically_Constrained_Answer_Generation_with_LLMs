"""Report independently rescored mapping-first held-out answers with one score."""

import json
from collections import Counter, defaultdict

from evaluation.analyze_saved_evaluation import answer_metrics, agreement, group_rows, read_csv
from evaluation.rule_violation_analysis import write_csv


def pair_answers(rows):
    keys = ("model", "problem_id", "wording", "shape_model", "shape_run", "temperature", "max_rounds", "feedback_mode")
    output = []
    j = [r for r in rows if r.get("experiment_family") == "J_mapping_first"]
    for left, right in (("A", "C"), ("C", "C+R")):
        arms = []
        for variant in (left, right):
            index = defaultdict(list)
            for row in j:
                if row["variant"] == variant:
                    index[tuple(row[k] for k in keys)].append(row)
            arms.append(index)
        groups = defaultdict(list)
        for key in arms[0].keys() & arms[1].keys():
            if len(arms[0][key]) != 1 or len(arms[1][key]) != 1:
                raise ValueError("Ambiguous held-out repetition; do not silently select one run")
            a, b = arms[0][key][0], arms[1][key][0]
            groups[(a["model"], a["problem_tier"])].append((a, b))
            groups[(a["model"], "all_available_descriptive")].append((a, b))
        for (model, tier), pairs in sorted(groups.items()):
            a, b = [p[0] for p in pairs], [p[1] for p in pairs]
            ma, mb = answer_metrics(a), answer_metrics(b)
            both = [(a, b) for a, b in pairs if a["task_correct"] is not None and b["task_correct"] is not None]
            output.append({"model": model, "problem_tier": tier, "left": left, "right": right,
                           "matched_pairs": len(pairs), "both_checked": len(both),
                           "left_H_complete": ma["H_complete"], "right_H_complete": mb["H_complete"],
                           "delta_H_complete": mb["H_complete"]-ma["H_complete"] if ma["H_complete"] is not None and mb["H_complete"] is not None else None,
                           "left_only_correct": sum(a["task_correct"] is True and b["task_correct"] is False for a, b in both),
                           "right_only_correct": sum(a["task_correct"] is False and b["task_correct"] is True for a, b in both)})
    return output


def write_heldout_report(output, connected, finals, manifest):
    fmt = lambda x: "N/A" if x is None else f"{100*x:.1f}%"
    keys = ("experiment_family", "model", "variant", "shape_model", "shape_run")
    scores = [{**key, **answer_metrics(rows)} for key, rows in group_rows(finals, keys)]
    write_csv(output / "heldout_scorecard.csv", scores)
    pairs = pair_answers(finals)
    write_csv(output / "heldout_paired_comparisons.csv", pairs)
    agreements = [{**key, "scope": scope, **agreement([{**r, "loop_conforms": r.get(field)} for r in rows])}
                  for key, rows in group_rows(finals, keys)
                  for scope, field in (("whole_loop", "loop_conforms"), ("shacl_stage_only", "own_shacl_conforms"))]
    write_csv(output / "heldout_agreement.csv", agreements)
    registry = json.loads((connected / "mapping_registry.json").read_text())
    events = read_csv(connected / "per_answer_results.csv")
    replies = [r for r in events if r["event"] == "reply" and r.get("is_new_answer") is True]
    round_agreement = [{**key, **agreement([{**r, "loop_conforms": r.get("own_shacl_conforms")} for r in rows])}
                       for key, rows in group_rows(replies, ("experiment_family", "model", "variant"))]
    write_csv(output / "heldout_round_shacl_agreement.csv", round_agreement)
    pending = sum(r["task_correct"] is None for r in finals)
    lines = ["# Held-out mapping-first evaluation", "",
             f"Source data: `{manifest['source_commit']}`. Analyzed {len(finals)} saved problem-runs in "
             f"{manifest['runs']} physical run folders from {manifest['models']} answering models, "
             f"using {manifest['underlying_problems']} held-out problems. There are {manifest['generated_answers']} "
             "generated answer events; final selections are not additional generations. "
             "PV1/PV2a/PV3b are correlated wordings of the same problems. No paid calls or generation reruns.", "",
             "## Protocol and coverage", "",
             "One assignment score: independently mapped placements plus original trusted problem facts, "
             "checked by the unchanged Gold SHACL. UNSOLVABLE uses the exact solver. As and Au are "
             "solvable/unsolvable accuracy; H is their harmonic mean. Pending mapping/tool failures "
             "stay unknown. Complete H requires every case to be checked and both solvability groups.", "",
             "J mapping-first and the Gold-SHACL-in-loop upper bound are separate conditions. "
             "The raw shape_gate field says gold for both in these files; the report instead uses "
             "explicit bundle bindings, check and prompt_ontology to distinguish them. Original "
             "metadata is preserved. The J status files' published verification is recorded; it is "
             "not silently relabelled as self-gate success or proof of Gold equivalence.", "",
             "The held-out CSV contains 20 Hard and 10 Harder instances, balanced within each tier. "
             "All use the Hard rule set; problem_tier comes from the CSV, independently of the "
             "saved difficulty=Hard field. Earlier method-selection-panel results and their old "
             "strict scores are not pooled with this new experiment.", "",
             "## Independent Call C", "",
             "Call B's MAPPING is used only inside the generation loop. Gold parsing does not trust "
             "that declaration. The J bundles use saved independent namespace/terms Call C outputs "
             "from qwen3.5-122b, matched to their final logged responses. They are adapted to full-URI "
             "correspondences and checked in the consumed placement/profile scope. Call A's mapping.json "
             "is never an automatic evaluation input. Raw files and original responses are unchanged.", "",
             "These legacy calls use loop_pipeline/answer_loop/mapping_call.py, not call_c_v2. "
             "Their logs do not record actual temperature, token limit or original ontology input hashes. "
             "Temperature is unknown; the wrapper's default is not asserted as the actual setting. "
             "The manifest supplies an explicit post-hoc snapshot binding, not retroactive original "
             "request provenance. This limitation also applies to the semantic correctness of the mapping. "
             "Gold upper-bound cases use reference identity, with no Call C request. "
             f"Resolved mapping records: {len(registry)}; pending final outcomes: {pending}.", "",
             "## Answer quality", "",
             "| Condition | Model | Variant | Checked / attempts | As (n) | Au (n) | H complete |",
             "|---|---|---|---:|---:|---:|---:|"]
    for r in scores:
        lines.append(f"| {r['experiment_family']} | {r['model']} | {r['variant']} | {r['checked']}/{r['attempts']} | "
                     f"{fmt(r['As_checked'])} ({r['solvable_checked']}) | {fmt(r['Au_checked'])} ({r['unsolvable_checked']}) | {fmt(r['H_complete'])} |")
    lines += ["", "Per-wording and Hard/Harder scores, denominators and coverage are in answer_summary.csv "
              "and answer_summary_all_wordings.csv. The upper bound is not pooled into J performance. "
              "The Gold arm uses a fixed reference ontology and full-graph output; J uses its own ontology "
              "and placements-only output. Their H difference does not isolate validator quality and "
              "the Gold arm is not a mathematical upper bound on the different J task contract.", "",
              "## Matched A/C and C/C+R comparisons", "",
              "Same answering model, original J bundle, problem, wording, temperature, round limit and feedback mode. "
              "Positive delta favours the right arm. This is descriptive evidence from one problem panel, "
              "not a randomized causal effect or 90 independent problems.", "",
              "| Model | Left | Right | Both checked / pairs | Left H | Right H | H change | Left-only correct | Right-only correct |",
              "|---|---|---|---:|---:|---:|---:|---:|---:|"]
    for p in pairs:
        if p["problem_tier"] == "all_available_descriptive":
            change = "N/A" if p["delta_H_complete"] is None else f"{100*p['delta_H_complete']:+.1f} pp"
            lines.append(f"| {p['model']} | {p['left']} | {p['right']} | {p['both_checked']}/{p['matched_pairs']} | "
                         f"{fmt(p['left_H_complete'])} | {fmt(p['right_H_complete'])} | {change} | {p['left_only_correct']} | {p['right_only_correct']} |")
    lines += ["", "## Whole-loop versus SHACL-only agreement", "",
              "Whole-loop rejection includes mapping/parse/input failures. SHACL-only rows require that "
              "the saved validation actually reached SHACL. A mapping failure is not labelled a SHACL "
              "false alarm. UNSOLVABLE receives no invented SHACL verdict. False alarms divide by "
              "checked Gold-valid RDF answers; false accepts divide by checked Gold-invalid RDF answers.", "",
              "| Condition | Model | Variant | Scope | False alarms / valid | False accepts / invalid | Uncheckable |",
              "|---|---|---|---|---:|---:|---:|"]
    for r in agreements:
        lines.append(f"| {r['experiment_family']} | {r['model']} | {r['variant']} | {r['scope']} | "
                     f"{r['false_alarm']}/{r['gold_valid_checked']} | {r['false_accept']}/{r['gold_invalid_checked']} | {r['uncheckable']} |")
    lines += ["", "A zero denominator means an unavailable rate. Even correct fact construction and a "
              "correct mapping do not guarantee SHACL completeness; omitted or incorrect rule constraints "
              "can still allow false accepts. The J final RDF answers here are all Gold-valid, so their "
              "final false-accept rate is unavailable, not 0%. Any zero observed count is sample-specific.", "",
              "Generated-round SHACL comparisons below exclude duplicate final selections, revision-only "
              "replies, UNSOLVABLE and rounds that did not reach SHACL or could not be independently checked.", "",
              "| Condition | Model | Variant | False alarms / valid | False accepts / invalid | Uncheckable generated rounds |",
              "|---|---|---|---:|---:|---:|"]
    for r in round_agreement:
        lines.append(f"| {r['experiment_family']} | {r['model']} | {r['variant']} | "
                     f"{r['false_alarm']}/{r['gold_valid_checked']} | {r['false_accept']}/{r['gold_invalid_checked']} | {r['uncheckable']} |")
    lines += ["",
              "## Failures, revisions and limits", "",
              "Final statuses: " + str(dict(sorted(Counter(r['validation_status'] for r in finals).items()))) + ". "
              "Parse and identity failures remain unsuccessful answers, not numbered RDF rule violations. "
              "Mapping/tool failures remain explicit unknowns. Rule 8 is a solver-backed decision analysis, "
              "separate from Rule 2-7 RDF violation rankings. No missing rule IDs are guessed.", "",
              "choice_results.csv, complete_request_ledger.csv and revision_results.csv retain operational "
              "request judgements and author outcomes. Those are not automatically diagnoses of SHACL "
              "defects: graph construction can depend on Call B mapping. Missing candidate/shape evidence "
              "remains uncheckable. Accepted revision does not prove a repair; independent matching "
              "before/after tests are required. answer_correction.csv keeps overall and feedback-eligible "
              "answer correction separate. Future protocol variants must remain distinct.", "",
              "## Evidence", "",
              "See heldout_scorecard.csv, heldout_paired_comparisons.csv, heldout_agreement.csv, "
              "validation_stage_summary.csv, cost_summary.csv, rule_violation_summary.csv and case_metrics.csv. "
              "The connected output preserves every reply/final selection, raw RDF, placements, trusted "
              "Gold graphs, parse/identity failures and mapping provenance. The source experiments are unchanged. "
              "No strict restated-fact score or CQA score is added.", ""]
    (output / "REPORT.md").write_text("\n".join(lines))
