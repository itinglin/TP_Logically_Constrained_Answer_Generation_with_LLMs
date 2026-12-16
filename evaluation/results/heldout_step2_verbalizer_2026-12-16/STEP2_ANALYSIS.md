# Step 2 held-out analysis (ho_001-ho_050): verbalizer on own J, A and C

Arms: A / C = own J SHACL, mapping-first, detailed SHACL feedback (step 1). A+V / C+V = the same with the verbalizer: after every failed round qwen3.8-27b-thinking rewrites the raw SHACL report as plain repair instructions (step 2). C+R and the Gold arms are not part of step 2.

Cells: H (solvable correct / solvable · UNSOLVABLE detected / unsolvable). One score: Call C mapping + trusted problem facts + Gold SHACL; UNSOLVABLE checked by the exact solver.

## All cases and per wording

| Model | Arm | all | pv1 | pv2a | pv3b |
|---|---|---|---|---|---|
| maki-chat | A | 97.3% (71/75 · 75/75) | 98.0% (24/25 · 25/25) | 93.6% (22/25 · 25/25) | 100.0% (25/25 · 25/25) |
| maki-chat | C | 96.6% (70/75 · 75/75) | 95.8% (23/25 · 25/25) | 95.8% (23/25 · 25/25) | 98.0% (24/25 · 25/25) |
| maki-chat | A+V | 98.6% (73/75 · 75/75) | 100.0% (25/25 · 25/25) | 98.0% (24/25 · 25/25) | 98.0% (24/25 · 25/25) |
| maki-chat | C+V | 99.3% (74/75 · 75/75) | 100.0% (25/25 · 25/25) | 98.0% (24/25 · 25/25) | 100.0% (25/25 · 25/25) |
| qwen3.8-27b | A | 95.8% (69/75 · 75/75) | 98.0% (24/25 · 25/25) | 98.0% (24/25 · 25/25) | 91.3% (21/25 · 25/25) |
| qwen3.8-27b | C | 96.6% (70/75 · 75/75) | 95.8% (23/25 · 25/25) | 98.0% (24/25 · 25/25) | 95.8% (23/25 · 25/25) |
| qwen3.8-27b | A+V | 96.6% (70/75 · 75/75) | 98.0% (24/25 · 25/25) | 95.8% (23/25 · 25/25) | 95.8% (23/25 · 25/25) |
| qwen3.8-27b | C+V | 97.3% (71/75 · 75/75) | 95.8% (23/25 · 25/25) | 95.8% (23/25 · 25/25) | 100.0% (25/25 · 25/25) |
| qwen3.8-27b-thinking | A | 99.3% (74/75 · 75/75) | 98.0% (24/25 · 25/25) | 100.0% (25/25 · 25/25) | 100.0% (25/25 · 25/25) |
| qwen3.8-27b-thinking | C | 100.0% (75/75 · 75/75) | 100.0% (25/25 · 25/25) | 100.0% (25/25 · 25/25) | 100.0% (25/25 · 25/25) |
| qwen3.8-27b-thinking | A+V | 99.3% (74/75 · 75/75) | 98.0% (24/25 · 25/25) | 100.0% (25/25 · 25/25) | 100.0% (25/25 · 25/25) |
| qwen3.8-27b-thinking | C+V | 99.3% (74/75 · 75/75) | 98.0% (24/25 · 25/25) | 100.0% (25/25 · 25/25) | 100.0% (25/25 · 25/25) |

## Per tier

| Model | Arm | Hard | Harder |
|---|---|---|---|
| maki-chat | A | 100.0% (39/39 · 39/39) | 94.1% (32/36 · 36/36) |
| maki-chat | C | 100.0% (39/39 · 39/39) | 92.5% (31/36 · 36/36) |
| maki-chat | A+V | 100.0% (39/39 · 39/39) | 97.1% (34/36 · 36/36) |
| maki-chat | C+V | 100.0% (39/39 · 39/39) | 98.6% (35/36 · 36/36) |
| qwen3.8-27b | A | 100.0% (39/39 · 39/39) | 90.9% (30/36 · 36/36) |
| qwen3.8-27b | C | 100.0% (39/39 · 39/39) | 92.5% (31/36 · 36/36) |
| qwen3.8-27b | A+V | 100.0% (39/39 · 39/39) | 92.5% (31/36 · 36/36) |
| qwen3.8-27b | C+V | 100.0% (39/39 · 39/39) | 94.1% (32/36 · 36/36) |
| qwen3.8-27b-thinking | A | 98.7% (38/39 · 39/39) | 100.0% (36/36 · 36/36) |
| qwen3.8-27b-thinking | C | 100.0% (39/39 · 39/39) | 100.0% (36/36 · 36/36) |
| qwen3.8-27b-thinking | A+V | 98.7% (38/39 · 39/39) | 100.0% (36/36 · 36/36) |
| qwen3.8-27b-thinking | C+V | 98.7% (38/39 · 39/39) | 100.0% (36/36 · 36/36) |

## Errors, rounds and tokens (final answers)

| Model | Arm | Cases | False UNSOLVABLE | Rule violations left | Assignment for unsolvable | Avg rounds | Avg answer tokens / case | Avg verbalizer tokens / case | Verbalizer calls |
|---|---|---|---|---|---|---|---|---|---|
| maki-chat | A | 150 | 4 | 0 | 0 | 1.70 | 14,010 | 0 | 0 |
| maki-chat | C | 150 | 5 | 0 | 0 | 1.89 | 22,292 | 0 | 0 |
| maki-chat | A+V | 150 | 1 | 1 | 0 | 1.75 | 13,703 | 290 | 30 |
| maki-chat | C+V | 150 | 1 | 0 | 0 | 1.72 | 20,719 | 199 | 28 |
| qwen3.8-27b | A | 150 | 5 | 1 | 0 | 1.79 | 13,413 | 0 | 0 |
| qwen3.8-27b | C | 150 | 5 | 0 | 0 | 1.81 | 19,886 | 0 | 0 |
| qwen3.8-27b | A+V | 150 | 5 | 0 | 0 | 1.70 | 12,636 | 212 | 24 |
| qwen3.8-27b | C+V | 150 | 4 | 0 | 0 | 1.81 | 19,929 | 368 | 35 |
| qwen3.8-27b-thinking | A | 150 | 1 | 0 | 0 | 1.53 | 11,264 | 0 | 0 |
| qwen3.8-27b-thinking | C | 150 | 0 | 0 | 0 | 1.52 | 16,848 | 0 | 0 |
| qwen3.8-27b-thinking | A+V | 150 | 1 | 0 | 0 | 1.53 | 11,141 | 5 | 2 |
| qwen3.8-27b-thinking | C+V | 150 | 1 | 0 | 0 | 1.53 | 17,244 | 14 | 4 |

## First reply (no loop) vs final answer (H)

| Model | Arm | Round 1 all | Final all | Round 1 Harder | Final Harder |
|---|---|---|---|---|---|
| maki-chat | A | 83.0% | 97.3% | 71.5% | 94.1% |
| maki-chat | C | 68.0% | 96.6% | 57.3% | 92.5% |
| maki-chat | A+V | 81.6% | 98.6% | 76.2% | 97.1% |
| maki-chat | C+V | 82.1% | 99.3% | 77.2% | 98.6% |
| qwen3.8-27b | A | 76.2% | 95.8% | 73.3% | 90.9% |
| qwen3.8-27b | C | 75.9% | 96.6% | 71.3% | 92.5% |
| qwen3.8-27b | A+V | 85.3% | 96.6% | 83.0% | 92.5% |
| qwen3.8-27b | C+V | 75.9% | 97.3% | 71.3% | 94.1% |
| qwen3.8-27b-thinking | A | 98.0% | 99.3% | 97.1% | 100.0% |
| qwen3.8-27b-thinking | C | 98.0% | 100.0% | 95.8% | 100.0% |
| qwen3.8-27b-thinking | A+V | 97.3% | 99.3% | 95.7% | 100.0% |
| qwen3.8-27b-thinking | C+V | 96.7% | 99.3% | 97.2% | 100.0% |

## Matched comparisons (exact McNemar on matched cases)

| Model | Left | Right | Matched | Left H | Right H | Only left correct | Only right correct | p |
|---|---|---|---|---|---|---|---|---|
| maki-chat | A | A+V | 150 | 97.3% | 98.6% | 2 | 4 | 0.69 |
| maki-chat | C | C+V | 150 | 96.6% | 99.3% | 1 | 5 | 0.22 |
| maki-chat | A+V | C+V | 150 | 98.6% | 99.3% | 1 | 2 | 1.00 |
| maki-chat | A | C | 150 | 97.3% | 96.6% | 5 | 4 | 1.00 |
| qwen3.8-27b | A | A+V | 150 | 95.8% | 96.6% | 4 | 5 | 1.00 |
| qwen3.8-27b | C | C+V | 150 | 96.6% | 97.3% | 3 | 4 | 1.00 |
| qwen3.8-27b | A+V | C+V | 150 | 96.6% | 97.3% | 4 | 5 | 1.00 |
| qwen3.8-27b | A | C | 150 | 95.8% | 96.6% | 2 | 3 | 1.00 |
| qwen3.8-27b-thinking | A | A+V | 150 | 99.3% | 99.3% | 0 | 0 | 1.00 |
| qwen3.8-27b-thinking | C | C+V | 150 | 100.0% | 99.3% | 1 | 0 | 1.00 |
| qwen3.8-27b-thinking | A+V | C+V | 150 | 99.3% | 99.3% | 0 | 0 | 1.00 |
| qwen3.8-27b-thinking | A | C | 150 | 99.3% | 100.0% | 0 | 1 | 1.00 |
