# Step 1 held-out analysis (ho_001-ho_030, own J A/C/C+R and Gold-in-loop)

Cells: H (solvable correct / solvable · UNSOLVABLE detected / unsolvable). One score: Call C mapping + trusted problem facts + Gold SHACL; UNSOLVABLE checked by the exact solver.

## All 90 cases and per wording

| Model | Arm | all | pv1 | pv2a | pv3b |
|---|---|---|---|---|---|
| maki-chat | A | 97.7% (43/45 · 45/45) | 96.6% (14/15 · 15/15) | 96.6% (14/15 · 15/15) | 100.0% (15/15 · 15/15) |
| maki-chat | C | 96.6% (42/45 · 45/45) | 96.6% (14/15 · 15/15) | 96.6% (14/15 · 15/15) | 96.6% (14/15 · 15/15) |
| maki-chat | C+R | 95.3% (41/45 · 45/45) | 100.0% (15/15 · 15/15) | 84.6% (11/15 · 15/15) | 100.0% (15/15 · 15/15) |
| maki-chat | Gold | 92.1% (40/45 · 43/45) | 92.9% (13/15 · 15/15) | 96.6% (14/15 · 15/15) | 86.7% (13/15 · 13/15) |
| qwen3.8-27b | A | 96.6% (42/45 · 45/45) | 96.6% (14/15 · 15/15) | 100.0% (15/15 · 15/15) | 92.9% (13/15 · 15/15) |
| qwen3.8-27b | C | 95.3% (41/45 · 45/45) | 92.9% (13/15 · 15/15) | 96.6% (14/15 · 15/15) | 96.6% (14/15 · 15/15) |
| qwen3.8-27b | C+R | 95.3% (41/45 · 45/45) | 96.6% (14/15 · 15/15) | 96.6% (14/15 · 15/15) | 92.9% (13/15 · 15/15) |
| qwen3.8-27b | Gold | 92.1% (40/45 · 43/45) | 96.6% (14/15 · 15/15) | 92.9% (13/15 · 15/15) | 86.7% (13/15 · 13/15) |
| qwen3.8-27b-thinking | A | 98.9% (44/45 · 45/45) | 96.6% (14/15 · 15/15) | 100.0% (15/15 · 15/15) | 100.0% (15/15 · 15/15) |
| qwen3.8-27b-thinking | C | 100.0% (45/45 · 45/45) | 100.0% (15/15 · 15/15) | 100.0% (15/15 · 15/15) | 100.0% (15/15 · 15/15) |
| qwen3.8-27b-thinking | C+R | 98.9% (44/45 · 45/45) | 96.6% (14/15 · 15/15) | 100.0% (15/15 · 15/15) | 100.0% (15/15 · 15/15) |
| qwen3.8-27b-thinking | Gold | 100.0% (45/45 · 45/45) | 100.0% (15/15 · 15/15) | 100.0% (15/15 · 15/15) | 100.0% (15/15 · 15/15) |
| qwen3.8-27b-short | Gold | 95.5% (44/45 · 42/45) | 100.0% (15/15 · 15/15) | 100.0% (15/15 · 15/15) | 86.2% (14/15 · 12/15) |

## Per tier (Hard: 20 problems = 60 cases; Harder: 10 problems = 30 cases)

| Model | Arm | Hard | Harder |
|---|---|---|---|
| maki-chat | A | 100.0% (30/30 · 30/30) | 92.9% (13/15 · 15/15) |
| maki-chat | C | 100.0% (30/30 · 30/30) | 88.9% (12/15 · 15/15) |
| maki-chat | C+R | 100.0% (30/30 · 30/30) | 84.6% (11/15 · 15/15) |
| maki-chat | Gold | 93.2% (27/30 · 29/30) | 89.9% (13/15 · 14/15) |
| qwen3.8-27b | A | 100.0% (30/30 · 30/30) | 88.9% (12/15 · 15/15) |
| qwen3.8-27b | C | 100.0% (30/30 · 30/30) | 84.6% (11/15 · 15/15) |
| qwen3.8-27b | C+R | 100.0% (30/30 · 30/30) | 84.6% (11/15 · 15/15) |
| qwen3.8-27b | Gold | 96.6% (30/30 · 28/30) | 80.0% (10/15 · 15/15) |
| qwen3.8-27b-thinking | A | 98.3% (29/30 · 30/30) | 100.0% (15/15 · 15/15) |
| qwen3.8-27b-thinking | C | 100.0% (30/30 · 30/30) | 100.0% (15/15 · 15/15) |
| qwen3.8-27b-thinking | C+R | 98.3% (29/30 · 30/30) | 100.0% (15/15 · 15/15) |
| qwen3.8-27b-thinking | Gold | 100.0% (30/30 · 30/30) | 100.0% (15/15 · 15/15) |
| qwen3.8-27b-short | Gold | 96.6% (30/30 · 28/30) | 93.3% (14/15 · 14/15) |

## Errors, rounds and tokens (final answers, 90 cases each)

| Model | Arm | False UNSOLVABLE (solvable) | Rule violations left (solvable) | Assignment for unsolvable | Avg rounds | Avg tokens / case |
|---|---|---|---|---|---|---|
| maki-chat | A | 2 | 0 | 0 | 1.67 | 14,463 |
| maki-chat | C | 3 | 0 | 0 | 1.87 | 22,206 |
| maki-chat | C+R | 4 | 0 | 0 | 1.78 | 22,972 |
| maki-chat | Gold | 2 | 3 | 2 | 1.90 | 28,699 |
| qwen3.8-27b | A | 3 | 0 | 0 | 1.81 | 14,100 |
| qwen3.8-27b | C | 4 | 0 | 0 | 1.86 | 20,774 |
| qwen3.8-27b | C+R | 4 | 0 | 0 | 1.72 | 21,376 |
| qwen3.8-27b | Gold | 3 | 2 | 2 | 1.97 | 30,222 |
| qwen3.8-27b-thinking | A | 1 | 0 | 0 | 1.53 | 11,688 |
| qwen3.8-27b-thinking | C | 0 | 0 | 0 | 1.51 | 16,957 |
| qwen3.8-27b-thinking | C+R | 1 | 0 | 0 | 1.52 | 18,301 |
| qwen3.8-27b-thinking | Gold | 0 | 0 | 0 | 1.51 | 22,219 |
| qwen3.8-27b-short | Gold | 1 | 0 | 3 | 1.79 | 27,130 |

## No-loop baseline: first reply vs final answer (H)

| Model | Arm | Round 1 all | Final all | Round 1 Harder | Final Harder |
|---|---|---|---|---|---|
| maki-chat | A | 84.4% | 97.7% | 66.0% | 92.9% |
| maki-chat | C | 72.3% | 96.6% | 60.7% | 88.9% |
| maki-chat | C+R | 76.7% | 95.3% | 42.1% | 84.6% |
| maki-chat | Gold | 82.2% | 92.1% | 75.4% | 89.9% |
| qwen3.8-27b | A | 74.0% | 96.6% | 64.0% | 88.9% |
| qwen3.8-27b | C | 74.7% | 95.3% | 62.2% | 84.6% |
| qwen3.8-27b | C+R | 82.3% | 95.3% | 63.6% | 84.6% |
| qwen3.8-27b | Gold | 75.4% | 92.1% | 60.7% | 80.0% |
| qwen3.8-27b-thinking | A | 97.7% | 98.9% | 96.6% | 100.0% |
| qwen3.8-27b-thinking | C | 98.9% | 100.0% | 96.6% | 100.0% |
| qwen3.8-27b-thinking | C+R | 97.7% | 98.9% | 96.6% | 100.0% |
| qwen3.8-27b-thinking | Gold | 98.9% | 100.0% | 100.0% | 100.0% |
| qwen3.8-27b-short | Gold | 83.2% | 95.5% | 77.8% | 93.3% |

## Matched comparisons (exact McNemar on the 90 matched cases)

| Model | Left | Right | Left H | Right H | Only left correct | Only right correct | p |
|---|---|---|---|---|---|---|---|
| maki-chat | A | C | 97.7% | 96.6% | 3 | 2 | 1.00 |
| maki-chat | C | C+R | 96.6% | 95.3% | 3 | 2 | 1.00 |
| maki-chat | A | Gold | 97.7% | 92.1% | 7 | 2 | 0.18 |
| maki-chat | C | Gold | 96.6% | 92.1% | 6 | 2 | 0.29 |
| qwen3.8-27b | A | C | 96.6% | 95.3% | 2 | 1 | 1.00 |
| qwen3.8-27b | C | C+R | 95.3% | 95.3% | 4 | 4 | 1.00 |
| qwen3.8-27b | A | Gold | 96.6% | 92.1% | 7 | 3 | 0.34 |
| qwen3.8-27b | C | Gold | 95.3% | 92.1% | 6 | 3 | 0.51 |
| qwen3.8-27b-thinking | A | C | 98.9% | 100.0% | 0 | 1 | 1.00 |
| qwen3.8-27b-thinking | C | C+R | 100.0% | 98.9% | 1 | 0 | 1.00 |
| qwen3.8-27b-thinking | A | Gold | 98.9% | 100.0% | 0 | 1 | 1.00 |
| qwen3.8-27b-thinking | C | Gold | 100.0% | 100.0% | 0 | 0 | 1.00 |

## Problems that fail most often (all arms, final answers)

| Problem | Tier | Failed finals (of 39) | Error types |
|---|---|---|---|
| ho_018 | Harder | 9 | false UNSOLVABLE ×7, rule violation left (4,7) ×1, rule violation left (3,4,7) ×1 |
| ho_019 | Harder | 7 | false UNSOLVABLE ×6, rule violation left (3,4,7) ×1 |
| ho_016 | Harder | 6 | false UNSOLVABLE ×6 |
| ho_021 | Harder | 5 | false UNSOLVABLE ×5 |
| ho_030 | Hard | 2 | false UNSOLVABLE ×2 |
| ho_027 | Hard | 2 | false UNSOLVABLE ×2 |
| ho_017 | Harder | 1 | assignment for unsolvable ×1 |
| ho_020 | Hard | 1 | assignment for unsolvable ×1 |
