# Step 1 held-out analysis (ho_001-ho_050, own J A/C/C+R and Gold-in-loop)

Cells: H (solvable correct / solvable · UNSOLVABLE detected / unsolvable). One score: Call C mapping + trusted problem facts + Gold SHACL; UNSOLVABLE checked by the exact solver.

## All 150 cases and per wording

| Model | Arm | all | pv1 | pv2a | pv3b |
|---|---|---|---|---|---|
| maki-chat | A | 97.3% (71/75 · 75/75) | 98.0% (24/25 · 25/25) | 93.6% (22/25 · 25/25) | 100.0% (25/25 · 25/25) |
| maki-chat | C | 96.6% (70/75 · 75/75) | 95.8% (23/25 · 25/25) | 95.8% (23/25 · 25/25) | 98.0% (24/25 · 25/25) |
| maki-chat | C+R | 95.1% (68/75 · 75/75) | 98.0% (24/25 · 25/25) | 88.9% (20/25 · 25/25) | 98.0% (24/25 · 25/25) |
| maki-chat | Gold | 92.4% (66/75 · 73/75) | 93.6% (22/25 · 25/25) | 93.6% (22/25 · 25/25) | 90.0% (22/25 · 23/25) |
| qwen3.8-27b | A | 95.8% (69/75 · 75/75) | 98.0% (24/25 · 25/25) | 98.0% (24/25 · 25/25) | 91.3% (21/25 · 25/25) |
| qwen3.8-27b | C | 96.6% (70/75 · 75/75) | 95.8% (23/25 · 25/25) | 98.0% (24/25 · 25/25) | 95.8% (23/25 · 25/25) |
| qwen3.8-27b | C+R | 97.3% (71/75 · 75/75) | 98.0% (24/25 · 25/25) | 98.0% (24/25 · 25/25) | 95.8% (23/25 · 25/25) |
| qwen3.8-27b | Gold | 91.2% (66/75 · 71/75) | 94.0% (23/25 · 24/25) | 94.0% (23/25 · 24/25) | 85.6% (20/25 · 23/25) |
| qwen3.8-27b-thinking | A | 99.3% (74/75 · 75/75) | 98.0% (24/25 · 25/25) | 100.0% (25/25 · 25/25) | 100.0% (25/25 · 25/25) |
| qwen3.8-27b-thinking | C | 100.0% (75/75 · 75/75) | 100.0% (25/25 · 25/25) | 100.0% (25/25 · 25/25) | 100.0% (25/25 · 25/25) |
| qwen3.8-27b-thinking | C+R | 99.3% (74/75 · 75/75) | 98.0% (24/25 · 25/25) | 100.0% (25/25 · 25/25) | 100.0% (25/25 · 25/25) |
| qwen3.8-27b-thinking | Gold | 100.0% (75/75 · 75/75) | 100.0% (25/25 · 25/25) | 100.0% (25/25 · 25/25) | 100.0% (25/25 · 25/25) |
| qwen3.8-27b-short | Gold | 95.3% (71/75 · 72/75) | 100.0% (25/25 · 25/25) | 100.0% (25/25 · 25/25) | 86.0% (21/25 · 22/25) |

## Per tier (Hard: 26 problems = 78 cases; Harder: 24 problems = 72 cases)

| Model | Arm | Hard | Harder |
|---|---|---|---|
| maki-chat | A | 100.0% (39/39 · 39/39) | 94.1% (32/36 · 36/36) |
| maki-chat | C | 100.0% (39/39 · 39/39) | 92.5% (31/36 · 36/36) |
| maki-chat | C+R | 98.7% (38/39 · 39/39) | 90.9% (30/36 · 36/36) |
| maki-chat | Gold | 93.4% (35/39 · 38/39) | 91.3% (31/36 · 35/36) |
| qwen3.8-27b | A | 100.0% (39/39 · 39/39) | 90.9% (30/36 · 36/36) |
| qwen3.8-27b | C | 100.0% (39/39 · 39/39) | 92.5% (31/36 · 36/36) |
| qwen3.8-27b | C+R | 100.0% (39/39 · 39/39) | 94.1% (32/36 · 36/36) |
| qwen3.8-27b | Gold | 96.1% (38/39 · 37/39) | 85.3% (28/36 · 34/36) |
| qwen3.8-27b-thinking | A | 98.7% (38/39 · 39/39) | 100.0% (36/36 · 36/36) |
| qwen3.8-27b-thinking | C | 100.0% (39/39 · 39/39) | 100.0% (36/36 · 36/36) |
| qwen3.8-27b-thinking | C+R | 98.7% (38/39 · 39/39) | 100.0% (36/36 · 36/36) |
| qwen3.8-27b-thinking | Gold | 100.0% (39/39 · 39/39) | 100.0% (36/36 · 36/36) |
| qwen3.8-27b-short | Gold | 97.4% (39/39 · 37/39) | 92.9% (32/36 · 35/36) |

## Errors, rounds and tokens (final answers, 150 cases each)

| Model | Arm | False UNSOLVABLE (solvable) | Rule violations left (solvable) | Assignment for unsolvable | Avg rounds | Avg tokens / case |
|---|---|---|---|---|---|---|
| maki-chat | A | 4 | 0 | 0 | 1.70 | 14,010 |
| maki-chat | C | 5 | 0 | 0 | 1.89 | 22,292 |
| maki-chat | C+R | 7 | 0 | 0 | 1.75 | 22,083 |
| maki-chat | Gold | 4 | 5 | 2 | 1.89 | 28,355 |
| qwen3.8-27b | A | 5 | 1 | 0 | 1.79 | 13,413 |
| qwen3.8-27b | C | 5 | 0 | 0 | 1.81 | 19,886 |
| qwen3.8-27b | C+R | 4 | 0 | 0 | 1.65 | 19,716 |
| qwen3.8-27b | Gold | 4 | 5 | 4 | 2.01 | 29,900 |
| qwen3.8-27b-thinking | A | 1 | 0 | 0 | 1.53 | 11,264 |
| qwen3.8-27b-thinking | C | 0 | 0 | 0 | 1.52 | 16,848 |
| qwen3.8-27b-thinking | C+R | 1 | 0 | 0 | 1.53 | 17,913 |
| qwen3.8-27b-thinking | Gold | 0 | 0 | 0 | 1.51 | 22,024 |
| qwen3.8-27b-short | Gold | 2 | 2 | 3 | 1.85 | 27,455 |

## No-loop baseline: first reply vs final answer (H)

| Model | Arm | Round 1 all | Final all | Round 1 Harder | Final Harder |
|---|---|---|---|---|---|
| maki-chat | A | 83.0% | 97.3% | 71.5% | 94.1% |
| maki-chat | C | 68.0% | 96.6% | 57.3% | 92.5% |
| maki-chat | C+R | 76.7% | 95.1% | 58.8% | 90.9% |
| maki-chat | Gold | 80.5% | 92.4% | 75.3% | 91.3% |
| qwen3.8-27b | A | 76.2% | 95.8% | 73.3% | 90.9% |
| qwen3.8-27b | C | 75.9% | 96.6% | 71.3% | 92.5% |
| qwen3.8-27b | C+R | 87.5% | 97.3% | 85.7% | 94.1% |
| qwen3.8-27b | Gold | 73.5% | 91.2% | 65.8% | 85.3% |
| qwen3.8-27b-thinking | A | 98.0% | 99.3% | 97.1% | 100.0% |
| qwen3.8-27b-thinking | C | 98.0% | 100.0% | 95.8% | 100.0% |
| qwen3.8-27b-thinking | C+R | 96.7% | 99.3% | 94.4% | 100.0% |
| qwen3.8-27b-thinking | Gold | 98.6% | 100.0% | 98.6% | 100.0% |
| qwen3.8-27b-short | Gold | 82.5% | 95.3% | 78.0% | 92.9% |

## Matched comparisons (exact McNemar on the 150 matched cases)

| Model | Left | Right | Left H | Right H | Only left correct | Only right correct | p |
|---|---|---|---|---|---|---|---|
| maki-chat | A | C | 97.3% | 96.6% | 5 | 4 | 1.00 |
| maki-chat | C | C+R | 96.6% | 95.1% | 6 | 4 | 0.75 |
| maki-chat | A | Gold | 97.3% | 92.4% | 11 | 4 | 0.12 |
| maki-chat | C | Gold | 96.6% | 92.4% | 9 | 3 | 0.15 |
| qwen3.8-27b | A | C | 95.8% | 96.6% | 2 | 3 | 1.00 |
| qwen3.8-27b | C | C+R | 96.6% | 97.3% | 4 | 5 | 1.00 |
| qwen3.8-27b | A | Gold | 95.8% | 91.2% | 13 | 6 | 0.17 |
| qwen3.8-27b | C | Gold | 96.6% | 91.2% | 12 | 4 | 0.08 |
| qwen3.8-27b-thinking | A | C | 99.3% | 100.0% | 0 | 1 | 1.00 |
| qwen3.8-27b-thinking | C | C+R | 100.0% | 99.3% | 1 | 0 | 1.00 |
| qwen3.8-27b-thinking | A | Gold | 99.3% | 100.0% | 0 | 1 | 1.00 |
| qwen3.8-27b-thinking | C | Gold | 100.0% | 100.0% | 0 | 0 | 1.00 |

## Problems that fail most often (all arms, final answers)

| Problem | Tier | Failed finals (of 39) | Error types |
|---|---|---|---|
| ho_018 | Harder | 9 | false UNSOLVABLE ×7, rule violation left (4,7) ×1, rule violation left (3,4,7) ×1 |
| ho_019 | Harder | 7 | false UNSOLVABLE ×6, rule violation left (3,4,7) ×1 |
| ho_043 | Harder | 6 | false UNSOLVABLE ×6 |
| ho_016 | Harder | 6 | false UNSOLVABLE ×6 |
| ho_021 | Harder | 5 | false UNSOLVABLE ×5 |
| ho_045 | Harder | 4 | false UNSOLVABLE ×2, rule violation left (3,4) ×1, rule violation left (3) ×1 |
| ho_044 | Harder | 4 | false UNSOLVABLE ×2, rule violation left (3,4,7) ×1, rule violation left (3,4) ×1 |
| ho_040 | Harder | 3 | false UNSOLVABLE ×2, rule violation left (4,7) ×1 |
