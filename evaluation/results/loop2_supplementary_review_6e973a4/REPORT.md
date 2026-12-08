# Loop 2 Supplementary Review: What Existing Data Support

Source commit: `6e973a4e63aa7a2f62dd40f64e1cbff1f286aa60`. Reuses all 1,801 saved trusted-decision Gold assessments. No LLM calls, new Gold validations, experiment reruns or changes to existing reports/data.

## Scope

960 problem-runs, four models, 48 runs, Hard, A/C, gold-gate fixed naming (upper bound). Six wordings reuse 20 underlying problems. These are not independent samples. Old problem-only folders remain excluded exactly as documented in the original rule report. No Revision trajectories are available.

## 1. Per-round Generated SHACL versus Gold

Compare only answers where both validators reached RDF rule validation, using the trusted-decision view on both sides. Do not mix full-answer fact consistency with this comparison.

| Both pass | Both fail | False rejection | False acceptance | Checked pairs |
|---:|---:|---:|---:|---:|
| 450 | 248 | 0 | 0 | 698 |

False rejection rate = 0/450; false acceptance rate = 0/248. The denominator is Gold-valid or Gold-invalid checked RDF, respectively. The other rounds are 985 UNSOLVABLE responses and 118 pre-SHACL parse/guard failures, kept in the original answer table. Zero observed errors do not establish perfect SHACL or generalize beyond this upper-bound sample.

## 2. Observed Loop 2 requests

These are requests for another answer or UNSOLVABLE confirmation, not requests to revise SHACL itself.

| Request type | Count | Next answer task-correct |
|---|---:|---:|
| parse_failure_feedback | 43 | 10/43 |
| pre_shacl_guard_feedback | 58 | 17/58 |
| rdf_rule_feedback | 241 | 139/241 |
| unsolvable_confirmation | 499 | 475/499 |

Of 241 observed RDF-rule feedback requests, 0 followed a Gold-valid RDF answer. All remaining RDF feedback triggers concern Gold-invalid RDF. This supports the rejection trigger, not a claim that every extra generation was necessary or caused success. Some problems are unsolvable; the appropriate next answer can be UNSOLVABLE. Protocol-required confirmations must not be counted as SHACL errors or automatically called unnecessary.

## 3. Success and possible ceiling

Success uses trusted-decision Gold checks and verified solvability labels, not full-RDF fact reproduction.

H below follows the existing summarizer's working definition: harmonic mean of solvable solved rate S and unsolvable detection U, H = 2SU/(S+U). The team must confirm this definition before treating it as the official metric.

| Model (A+C) | Final success | S | U | H (working) | Round-1 solved / solvable | Solvable successes after more rounds |
|---|---:|---:|---:|---:|---:|---:|
| maki-chat | 228/240 | 92.50% | 97.50% | 94.93% | 85/120 | 26/120 |
| qwen3.8-27b | 223/240 | 90.83% | 95.00% | 92.87% | 73/120 | 36/120 |
| qwen3.8-27b-short | 227/240 | 91.67% | 97.50% | 94.49% | 76/120 | 34/120 |
| qwen3.8-27b-thinking | 240/240 | 100.00% | 100.00% | 100.00% | 111/120 | 9/120 |

qwen3.8-27b-thinking already reaches 100% final task success in A and C, leaving no headroom in that final metric. It still needs further rounds for 9/120 solvable episodes: efficiency and first-round success retain headroom. This is evidence of metric saturation in the observed setting, not proof of why a revision method would or would not help.

## 4. What cannot be concluded yet

- SHACL-revision request correctness: no linked SHACL revision requests are saved here. Clarify whether the team's word 'request' means SHACL repair or Loop 2 answer retry; the request table above only addresses the latter.
- SHACL repair effectiveness: no tracked before/after SHACL round artifacts or Revision arm exist in this snapshot. A corrected RDF answer is not evidence that SHACL itself was repaired.
- A reliable repair study needs the triggering answer/counterexample, independent Gold verdict, request ID, before/after SHACL versions, and common valid/invalid tests including held-out checks for new regressions. Do not mix self-gate/free-naming results with this upper bound.
- Mapping reliability is a prerequisite for independent evaluation when vocabularies differ; the current fixed-naming results already share the reference vocabulary.
- Observed transitions and aggregate A/C differences are descriptive, not causal evidence. Failures are retained and not silently treated as valid RDF.

## Reproduce

```bash
python -m evaluation.loop2_supplementary_review --output /tmp/loop2-supplementary-review
```

Outputs: per_round_validator_pairs.csv, validator_summary.csv, feedback_requests.csv, success_and_ceiling.csv and this report. All are derived from existing files; no paid API or Gold revalidation is required.
