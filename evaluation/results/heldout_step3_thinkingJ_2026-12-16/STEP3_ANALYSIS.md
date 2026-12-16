# Held-out steps 2 and 3 (ho_001-ho_050): verbalizer on own J and on thinking's J, A and C

Arms: A / C = own J SHACL, mapping-first, detailed SHACL feedback (step 1). A+V / C+V = the same with the verbalizer: after every failed round qwen3.8-27b-thinking rewrites the raw SHACL report as plain repair instructions (step 2). thinking J A+V / C+V = the same pipeline, but the SHACL comes from qwen3.8-27b-thinking's Loop 1 J run (step 3; qwen3.8-27b-short has no own J: its Loop 1 failed its own gate). C+R and the Gold arms are not part of steps 2 and 3.

Cells: H (solvable correct / solvable · UNSOLVABLE detected / unsolvable). One score: Call C mapping + trusted problem facts + Gold SHACL; UNSOLVABLE checked by the exact solver.

## All cases and per wording

| Model | Arm | all | pv1 | pv2a | pv3b |
|---|---|---|---|---|---|
| maki-chat | A | 97.3% (71/75 · 75/75) | 98.0% (24/25 · 25/25) | 93.6% (22/25 · 25/25) | 100.0% (25/25 · 25/25) |
| maki-chat | C | 96.6% (70/75 · 75/75) | 95.8% (23/25 · 25/25) | 95.8% (23/25 · 25/25) | 98.0% (24/25 · 25/25) |
| maki-chat | A+V | 98.6% (73/75 · 75/75) | 100.0% (25/25 · 25/25) | 98.0% (24/25 · 25/25) | 98.0% (24/25 · 25/25) |
| maki-chat | C+V | 99.3% (74/75 · 75/75) | 100.0% (25/25 · 25/25) | 98.0% (24/25 · 25/25) | 100.0% (25/25 · 25/25) |
| maki-chat | thinking J A+V | 95.1% (68/75 · 75/75) | 91.3% (21/25 · 25/25) | 95.8% (23/25 · 25/25) | 98.0% (24/25 · 25/25) |
| maki-chat | thinking J C+V | 96.6% (70/75 · 75/75) | 95.8% (23/25 · 25/25) | 95.8% (23/25 · 25/25) | 98.0% (24/25 · 25/25) |
| qwen3.8-27b | A | 95.8% (69/75 · 75/75) | 98.0% (24/25 · 25/25) | 98.0% (24/25 · 25/25) | 91.3% (21/25 · 25/25) |
| qwen3.8-27b | C | 96.6% (70/75 · 75/75) | 95.8% (23/25 · 25/25) | 98.0% (24/25 · 25/25) | 95.8% (23/25 · 25/25) |
| qwen3.8-27b | A+V | 96.6% (70/75 · 75/75) | 98.0% (24/25 · 25/25) | 95.8% (23/25 · 25/25) | 95.8% (23/25 · 25/25) |
| qwen3.8-27b | C+V | 97.3% (71/75 · 75/75) | 95.8% (23/25 · 25/25) | 95.8% (23/25 · 25/25) | 100.0% (25/25 · 25/25) |
| qwen3.8-27b | thinking J A+V | 95.8% (69/75 · 75/75) | 95.8% (23/25 · 25/25) | 91.3% (21/25 · 25/25) | 100.0% (25/25 · 25/25) |
| qwen3.8-27b | thinking J C+V | 95.1% (68/75 · 75/75) | 95.8% (23/25 · 25/25) | 93.6% (22/25 · 25/25) | 95.8% (23/25 · 25/25) |
| qwen3.8-27b-thinking | A | 99.3% (74/75 · 75/75) | 98.0% (24/25 · 25/25) | 100.0% (25/25 · 25/25) | 100.0% (25/25 · 25/25) |
| qwen3.8-27b-thinking | C | 100.0% (75/75 · 75/75) | 100.0% (25/25 · 25/25) | 100.0% (25/25 · 25/25) | 100.0% (25/25 · 25/25) |
| qwen3.8-27b-thinking | A+V | 99.3% (74/75 · 75/75) | 98.0% (24/25 · 25/25) | 100.0% (25/25 · 25/25) | 100.0% (25/25 · 25/25) |
| qwen3.8-27b-thinking | C+V | 99.3% (74/75 · 75/75) | 98.0% (24/25 · 25/25) | 100.0% (25/25 · 25/25) | 100.0% (25/25 · 25/25) |
| qwen3.8-27b-short | thinking J A+V | 93.6% (66/75 · 75/75) | 98.0% (24/25 · 25/25) | 88.9% (20/25 · 25/25) | 93.6% (22/25 · 25/25) |
| qwen3.8-27b-short | thinking J C+V | 97.3% (71/75 · 75/75) | 95.8% (23/25 · 25/25) | 98.0% (24/25 · 25/25) | 98.0% (24/25 · 25/25) |

## Per tier

| Model | Arm | Hard | Harder |
|---|---|---|---|
| maki-chat | A | 100.0% (39/39 · 39/39) | 94.1% (32/36 · 36/36) |
| maki-chat | C | 100.0% (39/39 · 39/39) | 92.5% (31/36 · 36/36) |
| maki-chat | A+V | 100.0% (39/39 · 39/39) | 97.1% (34/36 · 36/36) |
| maki-chat | C+V | 100.0% (39/39 · 39/39) | 98.6% (35/36 · 36/36) |
| maki-chat | thinking J A+V | 100.0% (39/39 · 39/39) | 89.2% (29/36 · 36/36) |
| maki-chat | thinking J C+V | 100.0% (39/39 · 39/39) | 92.5% (31/36 · 36/36) |
| qwen3.8-27b | A | 100.0% (39/39 · 39/39) | 90.9% (30/36 · 36/36) |
| qwen3.8-27b | C | 100.0% (39/39 · 39/39) | 92.5% (31/36 · 36/36) |
| qwen3.8-27b | A+V | 100.0% (39/39 · 39/39) | 92.5% (31/36 · 36/36) |
| qwen3.8-27b | C+V | 100.0% (39/39 · 39/39) | 94.1% (32/36 · 36/36) |
| qwen3.8-27b | thinking J A+V | 100.0% (39/39 · 39/39) | 90.9% (30/36 · 36/36) |
| qwen3.8-27b | thinking J C+V | 100.0% (39/39 · 39/39) | 89.2% (29/36 · 36/36) |
| qwen3.8-27b-thinking | A | 98.7% (38/39 · 39/39) | 100.0% (36/36 · 36/36) |
| qwen3.8-27b-thinking | C | 100.0% (39/39 · 39/39) | 100.0% (36/36 · 36/36) |
| qwen3.8-27b-thinking | A+V | 98.7% (38/39 · 39/39) | 100.0% (36/36 · 36/36) |
| qwen3.8-27b-thinking | C+V | 98.7% (38/39 · 39/39) | 100.0% (36/36 · 36/36) |
| qwen3.8-27b-short | thinking J A+V | 100.0% (39/39 · 39/39) | 85.7% (27/36 · 36/36) |
| qwen3.8-27b-short | thinking J C+V | 100.0% (39/39 · 39/39) | 94.1% (32/36 · 36/36) |

## Errors, rounds and tokens (final answers)

| Model | Arm | Cases | False UNSOLVABLE | Rule violations left | Assignment for unsolvable | Avg rounds | Avg answer tokens / case | Avg verbalizer tokens / case | Verbalizer calls |
|---|---|---|---|---|---|---|---|---|---|
| maki-chat | A | 150 | 4 | 0 | 0 | 1.70 | 14,010 | 0 | 0 |
| maki-chat | C | 150 | 5 | 0 | 0 | 1.89 | 22,292 | 0 | 0 |
| maki-chat | A+V | 150 | 1 | 1 | 0 | 1.75 | 13,703 | 290 | 30 |
| maki-chat | C+V | 150 | 1 | 0 | 0 | 1.72 | 20,719 | 199 | 28 |
| maki-chat | thinking J A+V | 150 | 7 | 0 | 0 | 1.65 | 13,438 | 76 | 12 |
| maki-chat | thinking J C+V | 150 | 5 | 0 | 0 | 1.74 | 20,705 | 244 | 28 |
| qwen3.8-27b | A | 150 | 5 | 1 | 0 | 1.79 | 13,413 | 0 | 0 |
| qwen3.8-27b | C | 150 | 5 | 0 | 0 | 1.81 | 19,886 | 0 | 0 |
| qwen3.8-27b | A+V | 150 | 5 | 0 | 0 | 1.70 | 12,636 | 212 | 24 |
| qwen3.8-27b | C+V | 150 | 4 | 0 | 0 | 1.81 | 19,929 | 368 | 35 |
| qwen3.8-27b | thinking J A+V | 150 | 6 | 0 | 0 | 1.64 | 13,489 | 81 | 11 |
| qwen3.8-27b | thinking J C+V | 150 | 7 | 0 | 0 | 1.81 | 21,294 | 355 | 38 |
| qwen3.8-27b-thinking | A | 150 | 1 | 0 | 0 | 1.53 | 11,264 | 0 | 0 |
| qwen3.8-27b-thinking | C | 150 | 0 | 0 | 0 | 1.52 | 16,848 | 0 | 0 |
| qwen3.8-27b-thinking | A+V | 150 | 1 | 0 | 0 | 1.53 | 11,141 | 5 | 2 |
| qwen3.8-27b-thinking | C+V | 150 | 1 | 0 | 0 | 1.53 | 17,244 | 14 | 4 |
| qwen3.8-27b-short | thinking J A+V | 150 | 9 | 0 | 0 | 1.63 | 13,758 | 45 | 6 |
| qwen3.8-27b-short | thinking J C+V | 150 | 4 | 0 | 0 | 1.76 | 20,305 | 377 | 32 |

## First reply (no loop) vs final answer (H)

| Model | Arm | Round 1 all | Final all | Round 1 Harder | Final Harder |
|---|---|---|---|---|---|
| maki-chat | A | 83.0% | 97.3% | 71.5% | 94.1% |
| maki-chat | C | 68.0% | 96.6% | 57.3% | 92.5% |
| maki-chat | A+V | 81.6% | 98.6% | 76.2% | 97.1% |
| maki-chat | C+V | 82.1% | 99.3% | 77.2% | 98.6% |
| maki-chat | thinking J A+V | 86.5% | 95.1% | 79.1% | 89.2% |
| maki-chat | thinking J C+V | 80.2% | 96.6% | 79.0% | 92.5% |
| qwen3.8-27b | A | 76.2% | 95.8% | 73.3% | 90.9% |
| qwen3.8-27b | C | 75.9% | 96.6% | 71.3% | 92.5% |
| qwen3.8-27b | A+V | 85.3% | 96.6% | 83.0% | 92.5% |
| qwen3.8-27b | C+V | 75.9% | 97.3% | 71.3% | 94.1% |
| qwen3.8-27b | thinking J A+V | 87.8% | 95.8% | 80.0% | 90.9% |
| qwen3.8-27b | thinking J C+V | 74.0% | 95.1% | 67.5% | 89.2% |
| qwen3.8-27b-thinking | A | 98.0% | 99.3% | 97.1% | 100.0% |
| qwen3.8-27b-thinking | C | 98.0% | 100.0% | 95.8% | 100.0% |
| qwen3.8-27b-thinking | A+V | 97.3% | 99.3% | 95.7% | 100.0% |
| qwen3.8-27b-thinking | C+V | 96.7% | 99.3% | 97.2% | 100.0% |
| qwen3.8-27b-short | thinking J A+V | 87.0% | 93.6% | 78.0% | 85.7% |
| qwen3.8-27b-short | thinking J C+V | 77.3% | 97.3% | 75.0% | 94.1% |

## Matched comparisons (exact McNemar on matched cases)

| Model | Left | Right | Matched | Left H | Right H | Only left correct | Only right correct | p |
|---|---|---|---|---|---|---|---|---|
| maki-chat | A | A+V | 150 | 97.3% | 98.6% | 2 | 4 | 0.69 |
| maki-chat | C | C+V | 150 | 96.6% | 99.3% | 1 | 5 | 0.22 |
| maki-chat | A+V | C+V | 150 | 98.6% | 99.3% | 1 | 2 | 1.00 |
| maki-chat | A | C | 150 | 97.3% | 96.6% | 5 | 4 | 1.00 |
| maki-chat | A+V | thinking J A+V | 150 | 98.6% | 95.1% | 7 | 2 | 0.18 |
| maki-chat | C+V | thinking J C+V | 150 | 99.3% | 96.6% | 4 | 0 | 0.12 |
| maki-chat | thinking J A+V | thinking J C+V | 150 | 95.1% | 96.6% | 2 | 4 | 0.69 |
| qwen3.8-27b | A | A+V | 150 | 95.8% | 96.6% | 4 | 5 | 1.00 |
| qwen3.8-27b | C | C+V | 150 | 96.6% | 97.3% | 3 | 4 | 1.00 |
| qwen3.8-27b | A+V | C+V | 150 | 96.6% | 97.3% | 4 | 5 | 1.00 |
| qwen3.8-27b | A | C | 150 | 95.8% | 96.6% | 2 | 3 | 1.00 |
| qwen3.8-27b | A+V | thinking J A+V | 150 | 96.6% | 95.8% | 5 | 4 | 1.00 |
| qwen3.8-27b | C+V | thinking J C+V | 150 | 97.3% | 95.1% | 5 | 2 | 0.45 |
| qwen3.8-27b | thinking J A+V | thinking J C+V | 150 | 95.8% | 95.1% | 5 | 4 | 1.00 |
| qwen3.8-27b-thinking | A | A+V | 150 | 99.3% | 99.3% | 0 | 0 | 1.00 |
| qwen3.8-27b-thinking | C | C+V | 150 | 100.0% | 99.3% | 1 | 0 | 1.00 |
| qwen3.8-27b-thinking | A+V | C+V | 150 | 99.3% | 99.3% | 0 | 0 | 1.00 |
| qwen3.8-27b-thinking | A | C | 150 | 99.3% | 100.0% | 0 | 1 | 1.00 |
| qwen3.8-27b-short | thinking J A+V | thinking J C+V | 150 | 93.6% | 97.3% | 3 | 8 | 0.23 |
