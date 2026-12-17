# Step 1 held-out analysis (ho_067-ho_092, own J A/C/C+R and Gold-in-loop)

Arms: A / C / C+R = own J SHACL (mapping-first, placements only). Gold full-graph loop (reference; Sprint 1 contract: the answer restates every fact and the loop compares them with the given facts). Gold placements-only (upper bound; same answer contract as own J, Gold ontology and SHACL, the loop check is the final score).

qwen3.8-27b-short own J (A / C / C+R) is exploratory: it uses J run3, because J run1 and run2 failed the self gate (their SHACL cannot run in pySHACL); the other models use J run1.

Cells: H (solvable correct / solvable · UNSOLVABLE detected / unsolvable). One score: Call C mapping + trusted problem facts + Gold SHACL; UNSOLVABLE checked by the exact solver.

## All 78 cases and per wording

| Model | Arm | all | pv1 | pv2a | pv3b |
|---|---|---|---|---|---|
| maki-chat | A | 76.2% (24/39 · 39/39) | 91.7% (11/13 · 13/13) | 76.2% (8/13 · 13/13) | 55.6% (5/13 · 13/13) |
| maki-chat | C | 81.8% (27/39 · 39/39) | 76.2% (8/13 · 13/13) | 87.0% (10/13 · 13/13) | 81.8% (9/13 · 13/13) |
| maki-chat | C+R | 74.2% (23/39 · 39/39) | 81.8% (9/13 · 13/13) | 76.2% (8/13 · 13/13) | 63.2% (6/13 · 13/13) |
| maki-chat | Gold placements-only (upper bound) | 78.1% (25/39 · 39/39) | 87.0% (10/13 · 13/13) | 63.2% (6/13 · 13/13) | 81.8% (9/13 · 13/13) |
| qwen3.8-27b | A | 74.2% (23/39 · 39/39) | 81.8% (9/13 · 13/13) | 70.0% (7/13 · 13/13) | 70.0% (7/13 · 13/13) |
| qwen3.8-27b | C | 75.4% (24/39 · 38/39) | 81.8% (9/13 · 13/13) | 70.0% (7/13 · 13/13) | 73.8% (8/13 · 12/13) |
| qwen3.8-27b | C+R | 76.2% (24/39 · 39/39) | 63.2% (6/13 · 13/13) | 81.8% (9/13 · 13/13) | 81.8% (9/13 · 13/13) |
| qwen3.8-27b | Gold placements-only (upper bound) | 87.0% (30/39 · 39/39) | 91.7% (11/13 · 13/13) | 76.2% (8/13 · 13/13) | 91.7% (11/13 · 13/13) |
| qwen3.8-27b-thinking | A | 97.4% (38/39 · 38/39) | 100.0% (13/13 · 13/13) | 100.0% (13/13 · 13/13) | 92.3% (12/13 · 12/13) |
| qwen3.8-27b-thinking | C | 100.0% (39/39 · 39/39) | 100.0% (13/13 · 13/13) | 100.0% (13/13 · 13/13) | 100.0% (13/13 · 13/13) |
| qwen3.8-27b-thinking | C+R | 94.9% (37/39 · 37/39) | 96.0% (13/13 · 12/13) | 100.0% (13/13 · 13/13) | 88.3% (11/13 · 12/13) |
| qwen3.8-27b-thinking | Gold placements-only (upper bound) | 97.4% (39/39 · 37/39) | 96.0% (13/13 · 12/13) | 96.0% (13/13 · 12/13) | 100.0% (13/13 · 13/13) |
| qwen3.8-27b-short | A | 83.6% (28/39 · 39/39) | 87.0% (10/13 · 13/13) | 91.7% (11/13 · 13/13) | 70.0% (7/13 · 13/13) |
| qwen3.8-27b-short | C | 78.1% (25/39 · 39/39) | 63.2% (6/13 · 13/13) | 87.0% (10/13 · 13/13) | 81.8% (9/13 · 13/13) |
| qwen3.8-27b-short | C+R | 65.5% (19/39 · 39/39) | 70.0% (7/13 · 13/13) | 70.0% (7/13 · 13/13) | 55.6% (5/13 · 13/13) |
| qwen3.8-27b-short | Gold placements-only (upper bound) | 81.8% (27/39 · 39/39) | 91.7% (11/13 · 13/13) | 76.2% (8/13 · 13/13) | 76.2% (8/13 · 13/13) |

## Errors, rounds and tokens (final answers, 78 cases each)

These are outcome counts. Other failures include a parse failure on ho_075. On unsolvable problems the six failures are five missing answers and one parse failure. See the [Gold rule audit](../heldout_audit_2026-12-17/REPORT.md).

| Model | Arm | False UNSOLVABLE (solvable) | Other failures (solvable) | Failures (unsolvable) | Avg rounds | Avg tokens / case |
|---|---|---|---|---|---|---|
| maki-chat | A | 14 | 1 | 0 | 2.17 | 24,616 |
| maki-chat | C | 12 | 0 | 0 | 2.06 | 31,783 |
| maki-chat | C+R | 14 | 2 | 0 | 2.06 | 32,942 |
| maki-chat | Gold placements-only (upper bound) | 13 | 1 | 0 | 1.97 | 35,565 |
| qwen3.8-27b | A | 16 | 0 | 0 | 2.20 | 23,866 |
| qwen3.8-27b | C | 15 | 0 | 1 | 2.17 | 32,585 |
| qwen3.8-27b | C+R | 14 | 1 | 0 | 2.05 | 30,622 |
| qwen3.8-27b | Gold placements-only (upper bound) | 9 | 0 | 0 | 1.85 | 34,652 |
| qwen3.8-27b-thinking | A | 1 | 0 | 1 | 1.72 | 19,362 |
| qwen3.8-27b-thinking | C | 0 | 0 | 0 | 1.69 | 24,960 |
| qwen3.8-27b-thinking | C+R | 2 | 0 | 2 | 1.81 | 29,069 |
| qwen3.8-27b-thinking | Gold placements-only (upper bound) | 0 | 0 | 2 | 1.64 | 28,739 |
| qwen3.8-27b-short | A | 10 | 1 | 0 | 2.10 | 23,143 |
| qwen3.8-27b-short | C | 14 | 0 | 0 | 1.91 | 29,229 |
| qwen3.8-27b-short | C+R | 20 | 0 | 0 | 2.01 | 31,015 |
| qwen3.8-27b-short | Gold placements-only (upper bound) | 9 | 3 | 0 | 2.01 | 36,090 |

## No-loop baseline: first reply vs final answer (H)

| Model | Arm | Round 1 all | Final all | Round 1 Hardest | Final Hardest |
|---|---|---|---|---|---|
| maki-chat | A | 47.8% | 76.2% | 47.8% | 76.2% |
| maki-chat | C | 49.7% | 81.8% | 49.7% | 81.8% |
| maki-chat | C+R | 43.7% | 74.2% | 43.7% | 74.2% |
| maki-chat | Gold placements-only (upper bound) | 57.7% | 78.1% | 57.7% | 78.1% |
| qwen3.8-27b | A | 26.3% | 74.2% | 26.3% | 74.2% |
| qwen3.8-27b | C | 45.5% | 75.4% | 45.5% | 75.4% |
| qwen3.8-27b | C+R | 49.0% | 76.2% | 49.0% | 76.2% |
| qwen3.8-27b | Gold placements-only (upper bound) | 58.2% | 87.0% | 58.2% | 87.0% |
| qwen3.8-27b-thinking | A | 85.0% | 97.4% | 85.0% | 97.4% |
| qwen3.8-27b-thinking | C | 86.9% | 100.0% | 86.9% | 100.0% |
| qwen3.8-27b-thinking | C+R | 87.5% | 94.9% | 87.5% | 94.9% |
| qwen3.8-27b-thinking | Gold placements-only (upper bound) | 91.0% | 97.4% | 91.0% | 97.4% |
| qwen3.8-27b-short | A | 57.5% | 83.6% | 57.5% | 83.6% |
| qwen3.8-27b-short | C | 54.7% | 78.1% | 54.7% | 78.1% |
| qwen3.8-27b-short | C+R | 37.1% | 65.5% | 37.1% | 65.5% |
| qwen3.8-27b-short | Gold placements-only (upper bound) | 58.2% | 81.8% | 58.2% | 81.8% |

## Matched comparisons (exact McNemar on the 78 matched cases)

| Model | Left | Right | Left H | Right H | Only left correct | Only right correct | p |
|---|---|---|---|---|---|---|---|
| maki-chat | A | C | 76.2% | 81.8% | 5 | 8 | 0.58 |
| maki-chat | C | C+R | 81.8% | 74.2% | 10 | 6 | 0.45 |
| maki-chat | A | Gold placements-only (upper bound) | 76.2% | 78.1% | 8 | 9 | 1.00 |
| maki-chat | C | Gold placements-only (upper bound) | 81.8% | 78.1% | 6 | 4 | 0.75 |
| maki-chat | C+R | Gold placements-only (upper bound) | 74.2% | 78.1% | 8 | 10 | 0.81 |
| qwen3.8-27b | A | C | 74.2% | 75.4% | 7 | 7 | 1.00 |
| qwen3.8-27b | C | C+R | 75.4% | 76.2% | 7 | 8 | 1.00 |
| qwen3.8-27b | A | Gold placements-only (upper bound) | 74.2% | 87.0% | 5 | 12 | 0.14 |
| qwen3.8-27b | C | Gold placements-only (upper bound) | 75.4% | 87.0% | 2 | 9 | 0.07 |
| qwen3.8-27b | C+R | Gold placements-only (upper bound) | 76.2% | 87.0% | 3 | 9 | 0.15 |
| qwen3.8-27b-thinking | A | C | 97.4% | 100.0% | 0 | 2 | 0.50 |
| qwen3.8-27b-thinking | C | C+R | 100.0% | 94.9% | 4 | 0 | 0.12 |
| qwen3.8-27b-thinking | A | Gold placements-only (upper bound) | 97.4% | 97.4% | 2 | 2 | 1.00 |
| qwen3.8-27b-thinking | C | Gold placements-only (upper bound) | 100.0% | 97.4% | 2 | 0 | 0.50 |
| qwen3.8-27b-thinking | C+R | Gold placements-only (upper bound) | 94.9% | 97.4% | 1 | 3 | 0.62 |
| qwen3.8-27b-short | A | C | 83.6% | 78.1% | 7 | 4 | 0.55 |
| qwen3.8-27b-short | C | C+R | 78.1% | 65.5% | 12 | 6 | 0.24 |
| qwen3.8-27b-short | A | Gold placements-only (upper bound) | 83.6% | 81.8% | 9 | 8 | 1.00 |
| qwen3.8-27b-short | C | Gold placements-only (upper bound) | 78.1% | 81.8% | 6 | 8 | 0.79 |
| qwen3.8-27b-short | C+R | Gold placements-only (upper bound) | 65.5% | 81.8% | 3 | 11 | 0.06 |

## Problems that fail most often (all arms, final answers)

| Problem | Tier | Failed finals (of 48) | Error types |
|---|---|---|---|
| ho_068 | Hardest | 29 | false UNSOLVABLE ×29 |
| ho_090 | Hardest | 26 | false UNSOLVABLE ×25, rule violation left (3) ×1 |
| ho_075 | Hardest | 23 | false UNSOLVABLE ×21, rule violation left (3,4) ×1, parse_failure ×1 |
| ho_077 | Hardest | 18 | false UNSOLVABLE ×16, rule violation left (3,4,7) ×1, rule violation left (4,7) ×1 |
| ho_086 | Hardest | 16 | false UNSOLVABLE ×15, rule violation left (3,4) ×1 |
| ho_071 | Hardest | 12 | false UNSOLVABLE ×11, rule violation left (3,4) ×1 |
| ho_076 | Hardest | 10 | false UNSOLVABLE ×10 |
| ho_069 | Hardest | 9 | false UNSOLVABLE ×9 |
