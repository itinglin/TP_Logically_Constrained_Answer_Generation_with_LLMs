# Held-out steps 2 and 3 (ho_067-ho_092): verbalizer on own J and on thinking's J, A and C

Arms: A / C = own J SHACL, mapping-first, detailed SHACL feedback (step 1). A+V / C+V = the same with the verbalizer: after every failed round qwen3.8-27b-thinking rewrites the raw SHACL report as plain repair instructions (step 2). thinking J A+V / C+V = the same pipeline, but the SHACL comes from qwen3.8-27b-thinking's Loop 1 J run (step 3; qwen3.8-27b-short has no own J: its Loop 1 failed its own gate). C+R and the Gold arms are not part of steps 2 and 3.

Cells: H (solvable correct / solvable · UNSOLVABLE detected / unsolvable). One score: Call C mapping + trusted problem facts + Gold SHACL; UNSOLVABLE checked by the exact solver.

## All cases and per wording

| Model | Arm | all | pv1 | pv2a | pv3b |
|---|---|---|---|---|---|
| maki-chat | A | 76.2% (24/39 · 39/39) | 91.7% (11/13 · 13/13) | 76.2% (8/13 · 13/13) | 55.6% (5/13 · 13/13) |
| maki-chat | C | 81.8% (27/39 · 39/39) | 76.2% (8/13 · 13/13) | 87.0% (10/13 · 13/13) | 81.8% (9/13 · 13/13) |
| maki-chat | A+V | 74.2% (23/39 · 39/39) | 87.0% (10/13 · 13/13) | 70.0% (7/13 · 13/13) | 63.2% (6/13 · 13/13) |
| maki-chat | C+V | 78.1% (25/39 · 39/39) | 87.0% (10/13 · 13/13) | 76.2% (8/13 · 13/13) | 70.0% (7/13 · 13/13) |
| qwen3.8-27b | A | 74.2% (23/39 · 39/39) | 81.8% (9/13 · 13/13) | 70.0% (7/13 · 13/13) | 70.0% (7/13 · 13/13) |
| qwen3.8-27b | C | 75.4% (24/39 · 38/39) | 81.8% (9/13 · 13/13) | 70.0% (7/13 · 13/13) | 73.8% (8/13 · 12/13) |
| qwen3.8-27b | A+V | 70.0% (21/39 · 39/39) | 70.0% (7/13 · 13/13) | 70.0% (7/13 · 13/13) | 70.0% (7/13 · 13/13) |
| qwen3.8-27b | C+V | 83.6% (28/39 · 39/39) | 91.7% (11/13 · 13/13) | 87.0% (10/13 · 13/13) | 70.0% (7/13 · 13/13) |
| qwen3.8-27b-thinking | A | 97.4% (38/39 · 38/39) | 100.0% (13/13 · 13/13) | 100.0% (13/13 · 13/13) | 92.3% (12/13 · 12/13) |
| qwen3.8-27b-thinking | C | 100.0% (39/39 · 39/39) | 100.0% (13/13 · 13/13) | 100.0% (13/13 · 13/13) | 100.0% (13/13 · 13/13) |
| qwen3.8-27b-thinking | A+V | 97.4% (38/39 · 38/39) | 96.0% (12/13 · 13/13) | 96.0% (13/13 · 12/13) | 100.0% (13/13 · 13/13) |
| qwen3.8-27b-thinking | C+V | 94.9% (37/39 · 37/39) | 96.0% (13/13 · 12/13) | 96.0% (12/13 · 13/13) | 92.3% (12/13 · 12/13) |

## Errors, rounds and tokens (final answers)

Failures on unsolvable problems here are missing or malformed answers. The A/C rows repeat step 1 for comparison. See the [Gold rule audit](../heldout_audit_2026-12-17/REPORT.md).

| Model | Arm | Cases | False UNSOLVABLE | Other failures (solvable) | Failures (unsolvable) | Avg rounds | Avg answer tokens / case | Avg verbalizer tokens / case | Verbalizer calls |
|---|---|---|---|---|---|---|---|---|---|
| maki-chat | A | 78 | 14 | 1 | 0 | 2.14 | 23,279 | 0 | 0 |
| maki-chat | C | 78 | 12 | 0 | 0 | 2.01 | 31,463 | 0 | 0 |
| maki-chat | A+V | 78 | 16 | 0 | 0 | 2.21 | 25,954 | 381 | 26 |
| maki-chat | C+V | 78 | 14 | 0 | 0 | 2.12 | 32,103 | 636 | 26 |
| qwen3.8-27b | A | 78 | 16 | 0 | 0 | 2.27 | 26,330 | 0 | 0 |
| qwen3.8-27b | C | 78 | 15 | 0 | 1 | 2.21 | 33,901 | 0 | 0 |
| qwen3.8-27b | A+V | 78 | 17 | 1 | 0 | 2.13 | 21,401 | 821 | 30 |
| qwen3.8-27b | C+V | 78 | 11 | 0 | 0 | 2.14 | 31,268 | 572 | 29 |
| qwen3.8-27b-thinking | A | 78 | 1 | 0 | 1 | 1.73 | 19,535 | 0 | 0 |
| qwen3.8-27b-thinking | C | 78 | 0 | 0 | 0 | 1.71 | 25,142 | 0 | 0 |
| qwen3.8-27b-thinking | A+V | 78 | 1 | 0 | 1 | 1.72 | 19,188 | 87 | 17 |
| qwen3.8-27b-thinking | C+V | 78 | 2 | 0 | 2 | 1.67 | 24,778 | 65 | 13 |

## First reply (no loop) vs final answer (H)

| Model | Arm | Round 1 all | Final all | Round 1 Hardest | Final Hardest |
|---|---|---|---|---|---|
| maki-chat | A | 47.8% | 76.2% | 47.8% | 76.2% |
| maki-chat | C | 49.7% | 81.8% | 49.7% | 81.8% |
| maki-chat | A+V | 36.7% | 74.2% | 36.7% | 74.2% |
| maki-chat | C+V | 38.8% | 78.1% | 38.8% | 78.1% |
| qwen3.8-27b | A | 26.3% | 74.2% | 26.3% | 74.2% |
| qwen3.8-27b | C | 45.5% | 75.4% | 45.5% | 75.4% |
| qwen3.8-27b | A+V | 36.5% | 70.0% | 36.5% | 70.0% |
| qwen3.8-27b | C+V | 46.5% | 83.6% | 46.5% | 83.6% |
| qwen3.8-27b-thinking | A | 85.0% | 97.4% | 85.0% | 97.4% |
| qwen3.8-27b-thinking | C | 86.9% | 100.0% | 86.9% | 100.0% |
| qwen3.8-27b-thinking | A+V | 88.0% | 97.4% | 88.0% | 97.4% |
| qwen3.8-27b-thinking | C+V | 89.5% | 94.9% | 89.5% | 94.9% |

## Matched comparisons (exact McNemar on matched cases)

| Model | Left | Right | Matched | Left H | Right H | Only left correct | Only right correct | p |
|---|---|---|---|---|---|---|---|---|
| maki-chat | A | A+V | 78 | 76.2% | 74.2% | 6 | 5 | 1.00 |
| maki-chat | C | C+V | 78 | 81.8% | 78.1% | 10 | 8 | 0.81 |
| maki-chat | A+V | C+V | 78 | 74.2% | 78.1% | 5 | 7 | 0.77 |
| maki-chat | A | C | 78 | 76.2% | 81.8% | 5 | 8 | 0.58 |
| qwen3.8-27b | A | A+V | 78 | 74.2% | 70.0% | 8 | 6 | 0.79 |
| qwen3.8-27b | C | C+V | 78 | 75.4% | 83.6% | 3 | 8 | 0.23 |
| qwen3.8-27b | A+V | C+V | 78 | 70.0% | 83.6% | 5 | 12 | 0.14 |
| qwen3.8-27b | A | C | 78 | 74.2% | 75.4% | 7 | 7 | 1.00 |
| qwen3.8-27b-thinking | A | A+V | 78 | 97.4% | 97.4% | 2 | 2 | 1.00 |
| qwen3.8-27b-thinking | C | C+V | 78 | 100.0% | 94.9% | 4 | 0 | 0.12 |
| qwen3.8-27b-thinking | A+V | C+V | 78 | 97.4% | 94.9% | 4 | 2 | 0.69 |
| qwen3.8-27b-thinking | A | C | 78 | 97.4% | 100.0% | 0 | 2 | 0.50 |
