# Step 1 held-out analysis (ho_031-ho_050, own J A/C/C+R and Gold-in-loop)

Cells: H (solvable correct / solvable · UNSOLVABLE detected / unsolvable). One score: Call C mapping + trusted problem facts + Gold SHACL; UNSOLVABLE checked by the exact solver.

## All 60 cases and per wording

| Model | Arm | all | pv1 | pv2a | pv3b |
|---|---|---|---|---|---|
| maki-chat | A | 96.6% (28/30 · 30/30) | 100.0% (10/10 · 10/10) | 88.9% (8/10 · 10/10) | 100.0% (10/10 · 10/10) |
| maki-chat | C | 96.6% (28/30 · 30/30) | 94.7% (9/10 · 10/10) | 94.7% (9/10 · 10/10) | 100.0% (10/10 · 10/10) |
| maki-chat | C+R | 94.7% (27/30 · 30/30) | 94.7% (9/10 · 10/10) | 94.7% (9/10 · 10/10) | 94.7% (9/10 · 10/10) |
| maki-chat | Gold | 92.9% (26/30 · 30/30) | 94.7% (9/10 · 10/10) | 88.9% (8/10 · 10/10) | 94.7% (9/10 · 10/10) |
| qwen3.8-27b | A | 94.7% (27/30 · 30/30) | 100.0% (10/10 · 10/10) | 94.7% (9/10 · 10/10) | 88.9% (8/10 · 10/10) |
| qwen3.8-27b | C | 98.3% (29/30 · 30/30) | 100.0% (10/10 · 10/10) | 100.0% (10/10 · 10/10) | 94.7% (9/10 · 10/10) |
| qwen3.8-27b | C+R | 100.0% (30/30 · 30/30) | 100.0% (10/10 · 10/10) | 100.0% (10/10 · 10/10) | 100.0% (10/10 · 10/10) |
| qwen3.8-27b | Gold | 89.9% (26/30 · 28/30) | 90.0% (9/10 · 9/10) | 94.7% (10/10 · 9/10) | 82.4% (7/10 · 10/10) |
| qwen3.8-27b-thinking | A | 100.0% (30/30 · 30/30) | 100.0% (10/10 · 10/10) | 100.0% (10/10 · 10/10) | 100.0% (10/10 · 10/10) |
| qwen3.8-27b-thinking | C | 100.0% (30/30 · 30/30) | 100.0% (10/10 · 10/10) | 100.0% (10/10 · 10/10) | 100.0% (10/10 · 10/10) |
| qwen3.8-27b-thinking | C+R | 100.0% (30/30 · 30/30) | 100.0% (10/10 · 10/10) | 100.0% (10/10 · 10/10) | 100.0% (10/10 · 10/10) |
| qwen3.8-27b-thinking | Gold | 100.0% (30/30 · 30/30) | 100.0% (10/10 · 10/10) | 100.0% (10/10 · 10/10) | 100.0% (10/10 · 10/10) |
| qwen3.8-27b-short | Gold | 94.7% (27/30 · 30/30) | 100.0% (10/10 · 10/10) | 100.0% (10/10 · 10/10) | 82.4% (7/10 · 10/10) |

## Per tier (Hard: 6 problems = 18 cases; Harder: 14 problems = 42 cases)

| Model | Arm | Hard | Harder |
|---|---|---|---|
| maki-chat | A | 100.0% (9/9 · 9/9) | 95.0% (19/21 · 21/21) |
| maki-chat | C | 100.0% (9/9 · 9/9) | 95.0% (19/21 · 21/21) |
| maki-chat | C+R | 94.1% (8/9 · 9/9) | 95.0% (19/21 · 21/21) |
| maki-chat | Gold | 94.1% (8/9 · 9/9) | 92.3% (18/21 · 21/21) |
| qwen3.8-27b | A | 100.0% (9/9 · 9/9) | 92.3% (18/21 · 21/21) |
| qwen3.8-27b | C | 100.0% (9/9 · 9/9) | 97.6% (20/21 · 21/21) |
| qwen3.8-27b | C+R | 100.0% (9/9 · 9/9) | 100.0% (21/21 · 21/21) |
| qwen3.8-27b | Gold | 94.1% (8/9 · 9/9) | 88.0% (18/21 · 19/21) |
| qwen3.8-27b-thinking | A | 100.0% (9/9 · 9/9) | 100.0% (21/21 · 21/21) |
| qwen3.8-27b-thinking | C | 100.0% (9/9 · 9/9) | 100.0% (21/21 · 21/21) |
| qwen3.8-27b-thinking | C+R | 100.0% (9/9 · 9/9) | 100.0% (21/21 · 21/21) |
| qwen3.8-27b-thinking | Gold | 100.0% (9/9 · 9/9) | 100.0% (21/21 · 21/21) |
| qwen3.8-27b-short | Gold | 100.0% (9/9 · 9/9) | 92.3% (18/21 · 21/21) |

## Errors, rounds and tokens (final answers, 60 cases each)

| Model | Arm | False UNSOLVABLE (solvable) | Rule violations left (solvable) | Assignment for unsolvable | Avg rounds | Avg tokens / case |
|---|---|---|---|---|---|---|
| maki-chat | A | 2 | 0 | 0 | 1.75 | 13,330 |
| maki-chat | C | 2 | 0 | 0 | 1.93 | 22,421 |
| maki-chat | C+R | 3 | 0 | 0 | 1.72 | 20,749 |
| maki-chat | Gold | 2 | 2 | 0 | 1.88 | 27,838 |
| qwen3.8-27b | A | 2 | 1 | 0 | 1.75 | 12,383 |
| qwen3.8-27b | C | 1 | 0 | 0 | 1.75 | 18,553 |
| qwen3.8-27b | C+R | 0 | 0 | 0 | 1.55 | 17,227 |
| qwen3.8-27b | Gold | 1 | 3 | 2 | 2.08 | 29,416 |
| qwen3.8-27b-thinking | A | 0 | 0 | 0 | 1.52 | 10,627 |
| qwen3.8-27b-thinking | C | 0 | 0 | 0 | 1.53 | 16,686 |
| qwen3.8-27b-thinking | C+R | 0 | 0 | 0 | 1.55 | 17,331 |
| qwen3.8-27b-thinking | Gold | 0 | 0 | 0 | 1.52 | 21,731 |
| qwen3.8-27b-short | Gold | 1 | 2 | 0 | 1.93 | 27,941 |

## No-loop baseline: first reply vs final answer (H)

| Model | Arm | Round 1 all | Final all | Round 1 Harder | Final Harder |
|---|---|---|---|---|---|
| maki-chat | A | 80.8% | 96.6% | 75.0% | 95.0% |
| maki-chat | C | 59.2% | 96.6% | 54.4% | 95.0% |
| maki-chat | C+R | 76.5% | 94.7% | 68.8% | 95.0% |
| maki-chat | Gold | 76.5% | 92.9% | 75.0% | 92.3% |
| qwen3.8-27b | A | 78.9% | 94.7% | 80.0% | 92.3% |
| qwen3.8-27b | C | 77.4% | 98.3% | 76.8% | 97.6% |
| qwen3.8-27b | C+R | 94.7% | 100.0% | 97.6% | 100.0% |
| qwen3.8-27b | Gold | 70.7% | 89.9% | 68.3% | 88.0% |
| qwen3.8-27b-thinking | A | 98.3% | 100.0% | 97.6% | 100.0% |
| qwen3.8-27b-thinking | C | 96.6% | 100.0% | 95.0% | 100.0% |
| qwen3.8-27b-thinking | C+R | 95.0% | 100.0% | 92.8% | 100.0% |
| qwen3.8-27b-thinking | Gold | 98.3% | 100.0% | 97.6% | 100.0% |
| qwen3.8-27b-short | Gold | 81.4% | 94.7% | 77.9% | 92.3% |

## Matched comparisons (exact McNemar on the 60 matched cases)

| Model | Left | Right | Left H | Right H | Only left correct | Only right correct | p |
|---|---|---|---|---|---|---|---|
| maki-chat | A | C | 96.6% | 96.6% | 2 | 2 | 1.00 |
| maki-chat | C | C+R | 96.6% | 94.7% | 3 | 2 | 1.00 |
| maki-chat | A | Gold | 96.6% | 92.9% | 4 | 2 | 0.69 |
| maki-chat | C | Gold | 96.6% | 92.9% | 3 | 1 | 0.62 |
| qwen3.8-27b | A | C | 94.7% | 98.3% | 0 | 2 | 0.50 |
| qwen3.8-27b | C | C+R | 98.3% | 100.0% | 0 | 1 | 1.00 |
| qwen3.8-27b | A | Gold | 94.7% | 89.9% | 6 | 3 | 0.51 |
| qwen3.8-27b | C | Gold | 98.3% | 89.9% | 6 | 1 | 0.12 |
| qwen3.8-27b-thinking | A | C | 100.0% | 100.0% | 0 | 0 | 1.00 |
| qwen3.8-27b-thinking | C | C+R | 100.0% | 100.0% | 0 | 0 | 1.00 |
| qwen3.8-27b-thinking | A | Gold | 100.0% | 100.0% | 0 | 0 | 1.00 |
| qwen3.8-27b-thinking | C | Gold | 100.0% | 100.0% | 0 | 0 | 1.00 |

## Problems that fail most often (all arms, final answers)

| Problem | Tier | Failed finals (of 39) | Error types |
|---|---|---|---|
| ho_043 | Harder | 6 | false UNSOLVABLE ×6 |
| ho_045 | Harder | 4 | false UNSOLVABLE ×2, rule violation left (3,4) ×1, rule violation left (3) ×1 |
| ho_044 | Harder | 4 | false UNSOLVABLE ×2, rule violation left (3,4,7) ×1, rule violation left (3,4) ×1 |
| ho_040 | Harder | 3 | false UNSOLVABLE ×2, rule violation left (4,7) ×1 |
| ho_033 | Harder | 2 | assignment for unsolvable ×2 |
| ho_048 | Hard | 2 | rule violation left (4) ×1, false UNSOLVABLE ×1 |
| ho_039 | Hard | 1 | rule violation left (5,7) ×1 |
| ho_049 | Harder | 1 | false UNSOLVABLE ×1 |
