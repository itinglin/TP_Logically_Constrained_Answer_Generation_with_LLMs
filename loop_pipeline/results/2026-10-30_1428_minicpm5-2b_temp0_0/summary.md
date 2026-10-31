# Experiment 2026-10-30_1428_minicpm5-2b_temp0_0

- **note**: Temperature sensitivity: minicpm5-2b temp 0.0
- **wall-clock seconds**: 706.1
- **started**: 2026-10-30T14:28:54+01:00
- **finished**: 2026-10-30T14:40:40+01:00
- **max_rounds**: 5
- **temperature**: 0.0
- **feedback_mode**: detailed
- **precheck**: False
- **case_ids**: ['easy_001', 'easy_002', 'easy_003', 'medium_001', 'medium_002', 'medium_004', 'hard_001', 'hard_002', 'hard_003', 'hard_004']

## 1. Outcome per case (rN = rounds used)

| model | easy_001 (solv) | easy_002 (unsolv) | easy_003 (solv) | medium_001 (solv) | medium_002 (solv) | medium_004 (unsolv) | hard_001 (solv) | hard_002 (unsolv) | hard_003 (solv) | hard_004 (solv) |
|---|---|---|---|---|---|---|---|---|---|---|
| minicpm5-2b | failed (r5) | UNSOLVABLE ok (r1) | solved (r1) | UNSOLVABLE wrong (r1) | failed (r5) | UNSOLVABLE ok (r1) | UNSOLVABLE wrong (r1) | UNSOLVABLE ok (r1) | UNSOLVABLE wrong (r1) | solved (r5) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| minicpm5-2b | 2/7 | 5 | 1 | 3.0 | 3/3 | 3 | 12/22 | 188311 | 11601 | 706 | 700 | 70.0 | 31.8 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| minicpm5-2b | easy_001 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x5 |
| minicpm5-2b | easy_002 | UNSOLVABLE | - |
| minicpm5-2b | easy_003 | 0 | - |
| minicpm5-2b | medium_001 | UNSOLVABLE | - |
| minicpm5-2b | medium_002 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x5 |
| minicpm5-2b | medium_004 | UNSOLVABLE | - |
| minicpm5-2b | hard_001 | UNSOLVABLE | - |
| minicpm5-2b | hard_002 | UNSOLVABLE | - |
| minicpm5-2b | hard_003 | UNSOLVABLE | - |
| minicpm5-2b | hard_004 | 1 -> 13 (-1/+12) -> 6 (-12/+4) -> 9 (-0/+2) -> 0 (-6/+0) | Given facts x13, Rule 9 x8, Rule 3 x8 |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| minicpm5-2b | easy_001 | 1 | 0 | 1 | - | - | 2001 | 1590 | 5.5 |
| minicpm5-2b | easy_001 | 2 | 0 | 1 | none | none | 2406 | 1725 | 5.5 |
| minicpm5-2b | easy_001 | 3 | 0 | 1 | none | none | 2811 | 271 | 1.0 |
| minicpm5-2b | easy_001 | 4 | 0 | 1 | none | none | 3216 | 271 | 1.0 |
| minicpm5-2b | easy_001 | 5 | 0 | 1 | none | none | 3621 | 271 | 0.9 |
| minicpm5-2b | easy_002 | 1 | 1 | UNSOLVABLE | - | - | 2007 | 1417 | 4.5 |
| minicpm5-2b | easy_003 | 1 | 1 | 0 | - | - | 1993 | 1122 | 3.5 |
| minicpm5-2b | medium_001 | 1 | 1 | UNSOLVABLE | - | - | 2380 | 3742 | 11.8 |
| minicpm5-2b | medium_002 | 1 | 0 | 1 | - | - | 2378 | 2762 | 8.6 |
| minicpm5-2b | medium_002 | 2 | 0 | 1 | none | none | 2993 | 3779 | 11.8 |
| minicpm5-2b | medium_002 | 3 | 0 | 1 | none | none | 3620 | 4003 | 12.8 |
| minicpm5-2b | medium_002 | 4 | 0 | 1 | none | none | 4247 | 498 | 1.6 |
| minicpm5-2b | medium_002 | 5 | 0 | 1 | none | none | 4874 | 491 | 1.6 |
| minicpm5-2b | medium_004 | 1 | 1 | UNSOLVABLE | - | - | 2382 | 965 | 3.0 |
| minicpm5-2b | hard_001 | 1 | 1 | UNSOLVABLE | - | - | 2544 | 3000 | 9.4 |
| minicpm5-2b | hard_002 | 1 | 1 | UNSOLVABLE | - | - | 2525 | 5939 | 18.7 |
| minicpm5-2b | hard_003 | 1 | 1 | UNSOLVABLE | - | - | 2520 | 7845 | 24.7 |
| minicpm5-2b | hard_004 | 1 | 1 | 1 | - | - | 2509 | 128563 | 510.4 |
| minicpm5-2b | hard_004 | 2 | 1 | 13 | Given facts @ - | Given facts @ B1, Given facts @ B2, Given facts @ B3, Given facts @ B4 (+8 more) | 2573 | 9263 | 29.2 |
| minicpm5-2b | hard_004 | 3 | 1 | 6 | Given facts @ B1, Given facts @ B2, Given facts @ B3, Given facts @ B4 (+8 more) | Rule 3 @ S1, Rule 3 @ S3, Rule 9 @ MolecularBiology, Rule 9 @ Optics | 3512 | 3067 | 9.7 |
| minicpm5-2b | hard_004 | 4 | 1 | 9 | none | Given facts @ B4, Given facts @ B6 | 4415 | 7104 | 22.5 |
| minicpm5-2b | hard_004 | 5 | 1 | 0 | Given facts @ B4, Given facts @ B6, Rule 3 @ S1, Rule 3 @ S3 (+2 more) | none | 5381 | 623 | 2.0 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| minicpm5-2b | easy_001 | 5 | 13.9 | 15.1 |
| minicpm5-2b | easy_002 | 1 | 4.5 | 4.5 |
| minicpm5-2b | easy_003 | 1 | 3.5 | 4.2 |
| minicpm5-2b | medium_001 | 1 | 11.8 | 11.8 |
| minicpm5-2b | medium_002 | 5 | 36.5 | 36.6 |
| minicpm5-2b | medium_004 | 1 | 3.0 | 3.1 |
| minicpm5-2b | hard_001 | 1 | 9.4 | 9.4 |
| minicpm5-2b | hard_002 | 1 | 18.7 | 18.8 |
| minicpm5-2b | hard_003 | 1 | 24.7 | 24.7 |
| minicpm5-2b | hard_004 | 5 | 573.9 | 577.2 |
