# Saved-experiment evaluation, 11 December 2026

> Superseded by the [PV2c-complete evaluation](../evaluation_2026-12-11_17e5621b_pv2c/README.md), with zero pending task outcomes. This historical snapshot is retained.

Start with [the Q1-Q5 results report](analysis/REPORT.md).

- Evaluation method: [EVALUATION_PROTOCOL.md](../../EVALUATION_PROTOCOL.md), published to main in `6b39c4c6`.
- Scope: 960 newly available A/C problem-runs plus 220 existing C/C+R and stress problem-runs.
- No Loop 1/2 experiments were rerun, no new LLM requests were made, and original results were not rewritten.

The source branch was fetched and read through a pinned Git archive. Its thousands
of raw files were not merged over main. Existing Gold, solver and parser code
comes from that experiment snapshot. The only change to the connected runner is
report labelling: actual wordings, shape-run IDs and conditional H are visible.
Answer scoring is unchanged.

## Outputs

| Folder | Contents |
|---|---|
| [analysis](analysis/REPORT.md) | Q1-Q5 report, case ledger, answer scores, paired comparisons, costs, normalization, rule rates, correction and SHACL diagnostics |
| [connected](connected/REPORT.md) | Per-answer/per-final results, raw Gold reports and converted/trusted RDF graphs |
| mapping_cache | Separate copy of existing mapping artifacts, including the preserved failed full mapping and reviewed override |

There are 1,180 problem-runs, 59 run folders, four models and 20 underlying Hard
problems. The evaluator checks 1,102 task outcomes; 78 anonymous-identity cases
remain pending. All six available wordings are retained, but wordings are not
independent repetitions. Fixed/free, verified/stress and pipeline variants remain
separate. The older gold-gate A/C dataset is outside this report.

The request ledger retains all 97 author invocations, including 75 without an
associated candidate/choice judgement. Controlled full-fact checks cover fixed
vocabulary only. Missing free-vocabulary coverage is explicit. No CQA score is
computed.

See the report for the two replay commands. Both use saved results and a cached
mapping; do not enable generation flags. [analysis_manifest.json](analysis/analysis_manifest.json)
records the source commit and hashes of the protocol and analysis code.
