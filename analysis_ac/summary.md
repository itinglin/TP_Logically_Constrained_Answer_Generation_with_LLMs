# Loop 2: A (SHACL hidden) vs C (SHACL visible)

Source: `loop_pipeline/results_ac`. 48 complete runs, 960 problem runs. Setting: Hard, gold-gate fixed-naming Loop 1 bundles (upper-bound setting), one run per condition, temperature 0.7. The six wordings are paired representations of the same 20 instances, not independent samples.

## 1. A vs C per model (all wordings pooled)

| Model | Variant | n | Success | Solved (solvable) | Detected (unsolvable) | H | Round-1 solved | Rescued by feedback | Avg rounds |
|---|---|---|---|---|---|---|---|---|---|
| maki-chat | C | 120 | 95% | 92% | 98% | 95% | 75% | 17% | 1.52 |
| maki-chat | A | 120 | 95% | 93% | 97% | 95% | 67% | 27% | 1.57 |
| qwen3.8-27b | C | 120 | 92% | 90% | 95% | 92% | 58% | 32% | 1.65 |
| qwen3.8-27b | A | 120 | 93% | 92% | 95% | 93% | 63% | 28% | 1.48 |
| qwen3.8-27b-short | C | 120 | 96% | 93% | 98% | 96% | 67% | 27% | 1.67 |
| qwen3.8-27b-short | A | 120 | 93% | 90% | 97% | 93% | 60% | 30% | 1.60 |
| qwen3.8-27b-thinking | C | 120 | 100% | 100% | 100% | 100% | 93% | 7% | 1.07 |
| qwen3.8-27b-thinking | A | 120 | 100% | 100% | 100% | 100% | 92% | 8% | 1.08 |

## 2. Paired A vs C (same model, wording and problem)

Success in both / only C / only A / neither, with an exact McNemar test on the discordant pairs (treat p-values as indicative: the six wordings of one instance are not independent).

| Model | Pairs | Both | Only C | Only A | Neither | McNemar p |
|---|---|---|---|---|---|---|
| maki-chat | 120 | 109 | 5 | 5 | 1 | 1.000 |
| qwen3.8-27b | 120 | 106 | 5 | 6 | 3 | 1.000 |
| qwen3.8-27b-short | 120 | 108 | 7 | 4 | 1 | 0.549 |
| qwen3.8-27b-thinking | 120 | 120 | 0 | 0 | 0 | 1.000 |

## 3. maki-chat: by wording

| Wording | Variant | n | Success | Solved | Detected | H | Round-1 solved | Rescued | Avg rounds | Failed | Unsolvable wrong |
|---|---|---|---|---|---|---|---|---|---|---|---|
| pv1 | C | 20 | 100% | 100% | 100% | 100% | 90% | 10% | 1.10 | 0 | 0 |
| pv1 | A | 20 | 95% | 100% | 90% | 95% | 70% | 30% | 1.30 | 1 | 0 |
| pv2a | C | 20 | 90% | 90% | 90% | 90% | 80% | 10% | 1.20 | 1 | 1 |
| pv2a | A | 20 | 85% | 70% | 100% | 82% | 60% | 10% | 1.70 | 1 | 2 |
| pv2b | C | 20 | 95% | 90% | 100% | 95% | 80% | 10% | 1.50 | 1 | 0 |
| pv2b | A | 20 | 95% | 100% | 90% | 95% | 70% | 30% | 1.30 | 1 | 0 |
| pv2c | C | 20 | 90% | 80% | 100% | 89% | 70% | 10% | 2.10 | 2 | 0 |
| pv2c | A | 20 | 95% | 90% | 100% | 95% | 60% | 30% | 1.90 | 1 | 0 |
| pv3a | C | 20 | 95% | 90% | 100% | 95% | 70% | 20% | 1.30 | 0 | 1 |
| pv3a | A | 20 | 100% | 100% | 100% | 100% | 70% | 30% | 1.60 | 0 | 0 |
| pv3b | C | 20 | 100% | 100% | 100% | 100% | 60% | 40% | 1.90 | 0 | 0 |
| pv3b | A | 20 | 100% | 100% | 100% | 100% | 70% | 30% | 1.60 | 0 | 0 |

## 3. qwen3.8-27b: by wording

| Wording | Variant | n | Success | Solved | Detected | H | Round-1 solved | Rescued | Avg rounds | Failed | Unsolvable wrong |
|---|---|---|---|---|---|---|---|---|---|---|---|
| pv1 | C | 20 | 95% | 100% | 90% | 95% | 70% | 30% | 1.30 | 1 | 0 |
| pv1 | A | 20 | 100% | 100% | 100% | 100% | 70% | 30% | 1.40 | 0 | 0 |
| pv2a | C | 20 | 90% | 80% | 100% | 89% | 60% | 20% | 1.90 | 1 | 1 |
| pv2a | A | 20 | 95% | 90% | 100% | 95% | 70% | 20% | 1.30 | 0 | 1 |
| pv2b | C | 20 | 100% | 100% | 100% | 100% | 60% | 40% | 1.40 | 0 | 0 |
| pv2b | A | 20 | 85% | 80% | 90% | 85% | 60% | 20% | 1.40 | 1 | 2 |
| pv2c | C | 20 | 85% | 80% | 90% | 85% | 50% | 30% | 2.00 | 2 | 1 |
| pv2c | A | 20 | 95% | 90% | 100% | 95% | 70% | 20% | 1.60 | 1 | 0 |
| pv3a | C | 20 | 90% | 90% | 90% | 90% | 80% | 10% | 1.20 | 1 | 1 |
| pv3a | A | 20 | 90% | 90% | 90% | 90% | 70% | 20% | 1.30 | 1 | 1 |
| pv3b | C | 20 | 95% | 90% | 100% | 95% | 30% | 60% | 2.10 | 0 | 1 |
| pv3b | A | 20 | 95% | 100% | 90% | 95% | 40% | 60% | 1.90 | 1 | 0 |

## 3. qwen3.8-27b-short: by wording

| Wording | Variant | n | Success | Solved | Detected | H | Round-1 solved | Rescued | Avg rounds | Failed | Unsolvable wrong |
|---|---|---|---|---|---|---|---|---|---|---|---|
| pv1 | C | 20 | 95% | 90% | 100% | 95% | 90% | 0% | 1.40 | 1 | 0 |
| pv1 | A | 20 | 90% | 80% | 100% | 89% | 70% | 10% | 1.30 | 0 | 2 |
| pv2a | C | 20 | 100% | 100% | 100% | 100% | 90% | 10% | 1.10 | 0 | 0 |
| pv2a | A | 20 | 95% | 90% | 100% | 95% | 50% | 40% | 1.70 | 0 | 1 |
| pv2b | C | 20 | 100% | 100% | 100% | 100% | 100% | 0% | 1.00 | 0 | 0 |
| pv2b | A | 20 | 90% | 90% | 90% | 90% | 60% | 30% | 1.40 | 1 | 1 |
| pv2c | C | 20 | 85% | 80% | 90% | 85% | 40% | 40% | 2.50 | 3 | 0 |
| pv2c | A | 20 | 95% | 90% | 100% | 95% | 70% | 20% | 1.40 | 0 | 1 |
| pv3a | C | 20 | 100% | 100% | 100% | 100% | 60% | 40% | 1.70 | 0 | 0 |
| pv3a | A | 20 | 95% | 100% | 90% | 95% | 70% | 30% | 1.50 | 1 | 0 |
| pv3b | C | 20 | 95% | 90% | 100% | 95% | 20% | 70% | 2.30 | 1 | 0 |
| pv3b | A | 20 | 95% | 90% | 100% | 95% | 40% | 50% | 2.30 | 0 | 1 |

## 3. qwen3.8-27b-thinking: by wording

| Wording | Variant | n | Success | Solved | Detected | H | Round-1 solved | Rescued | Avg rounds | Failed | Unsolvable wrong |
|---|---|---|---|---|---|---|---|---|---|---|---|
| pv1 | C | 20 | 100% | 100% | 100% | 100% | 100% | 0% | 1.00 | 0 | 0 |
| pv1 | A | 20 | 100% | 100% | 100% | 100% | 100% | 0% | 1.00 | 0 | 0 |
| pv2a | C | 20 | 100% | 100% | 100% | 100% | 100% | 0% | 1.00 | 0 | 0 |
| pv2a | A | 20 | 100% | 100% | 100% | 100% | 80% | 20% | 1.20 | 0 | 0 |
| pv2b | C | 20 | 100% | 100% | 100% | 100% | 80% | 20% | 1.20 | 0 | 0 |
| pv2b | A | 20 | 100% | 100% | 100% | 100% | 100% | 0% | 1.00 | 0 | 0 |
| pv2c | C | 20 | 100% | 100% | 100% | 100% | 80% | 20% | 1.20 | 0 | 0 |
| pv2c | A | 20 | 100% | 100% | 100% | 100% | 90% | 10% | 1.10 | 0 | 0 |
| pv3a | C | 20 | 100% | 100% | 100% | 100% | 100% | 0% | 1.00 | 0 | 0 |
| pv3a | A | 20 | 100% | 100% | 100% | 100% | 80% | 20% | 1.20 | 0 | 0 |
| pv3b | C | 20 | 100% | 100% | 100% | 100% | 100% | 0% | 1.00 | 0 | 0 |
| pv3b | A | 20 | 100% | 100% | 100% | 100% | 100% | 0% | 1.00 | 0 | 0 |

## Notes

- Round-1 solved, rescued and avg rounds use solvable problems only (an UNSOLVABLE answer needs a confirming second round). Round-1 solved is the no-feedback baseline; the gap between A and C there is the effect of showing the SHACL in the prompt. Rescued = solved only after feedback.
- 'failed' = no valid answer within the round limit; 'unsolvable_wrong' = the model declared the problem unsolvable although it is solvable.
- H is a working definition (harmonic mean of the solvable-solved rate and the unsolvable-detection rate); replace it if the team defines the score differently.
