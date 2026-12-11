# Evaluation with PV2c completed

Start with [the integrated Q1-Q5 report](analysis/REPORT.md). This snapshot supersedes the earlier evaluation that had 78 pending finals. Earlier numerical results and original experiment files remain intact; navigation notices in the older reports point here.

## Coverage and resolution

- Source: `17e5621b5ca6f5271cbd2df66a1de988bd6858e5` (`loop2-ac-self`).
- All 1,180 problem-runs now have determined task outcomes; pending finals: **0**.
- Rechecked the 160 PV2c problem-runs, including their round histories. The 82 UNSOLVABLE outcomes remain determined independently by the solver.
- The 78 formerly pending RDF finals resolve to **73 Gold passes and 5 anonymous-profile/count failures**.
- Fixed naming: 55 passes / 3 failures. Free naming: 18 passes / 2 failures.
- All 58 fixed-naming outcomes agree with the original saved task verdicts. The 20 free-naming cases had no original Gold verdict.
- Every non-PV2c answer/final score remains unchanged. No LLM calls or generation reruns were performed.

The five failures omit a required normal book: Optics in hard_014 (three cases), or InorganicChemistry in hard_016 (two cases). They are explicit identity/count failures, not ordinary Gold shape violations or pending results.

## Main A/C comparison: all six wordings

Each arm contains 120 problem-runs over the same 20 underlying Hard problems. Wordings are correlated representations, not independent experiment repeats. H is computed from pooled As/Au, not by averaging per-wording H. C+R comparisons in the report remain pv1 only.

| Model | Naming | H(A) | H(C) |
|---|---|---:|---:|
| qwen3.8-27b | fixed | 97.44% | 93.33% |
| qwen3.8-27b-short | fixed | 93.98% | 85.44% |
| qwen3.8-27b-thinking | fixed | 100.00% | 100.00% |
| qwen3.8-27b-thinking | free | 96.55% | 98.31% |

## Method and evidence

The Call C model, temperature, exact system prompt and request structure are documented in [CALL_C_METHOD.md](../../CALL_C_METHOD.md) and near the start of the integrated report.

The adapter reuses the unchanged existing anonymous_book_facts matcher. Explicit class/property/value correspondences translate profile evidence; the matcher checks attributes and counts and accepts permutations of indistinguishable books. Trusted problem facts supply the final Gold graph. It does not invent books, repair attributes, fill placements or modify shelf capacities.

Free profile translation has a [separate scoped review](../../reviews/anonymous_profiles_2026-12-11.json), bound to mapping/ontology hashes. It is an assistant evidence review, not independent team confirmation or full ontology equivalence. Saved raw mapping responses and their earlier reviews are unchanged.

- [Resolution ledger](pending_resolution.csv): all 78 old pending cases and their new/saved verdicts.
- [Answer scores](analysis/answer_summary_all_wordings.csv): complete As, Au and H by condition.
- [Paired comparisons](analysis/paired_comparisons.csv): per-wording and explicitly labelled pooled Q2 rows.
- [Connected evidence](connected/REPORT.md): per-answer/per-final CSVs, Gold reports and identity/placement graphs.
- Each checked PV2c RDF has identity_profile.ttl and identity_alignment.json beside its derived artifacts.
- Free-vocabulary controlled full-fact SHACL assessment remains a separate limitation; answer scoring is complete.

## Offline replay

```bash
python -m evaluation.recheck_anonymous \
  --previous evaluation/results/evaluation_2026-12-11_17e5621b/connected \
  --output /tmp/anonymous-complete

python -m evaluation.analyze_saved_evaluation \
  --connected /tmp/anonymous-complete/connected \
  --output /tmp/anonymous-complete/analysis
```

Use a new output directory. Both commands are offline; no generation flags or API credentials are required.
