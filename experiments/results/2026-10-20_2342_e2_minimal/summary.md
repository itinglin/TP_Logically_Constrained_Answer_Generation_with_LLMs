# Experiment 2026-10-20_2342_e2_minimal

- **started**: 2026-10-20T23:42:21
- **finished**: 2026-10-20T23:44:08
- **max_rounds**: 5
- **temperature**: 0.7
- **feedback_mode**: minimal
- **precheck**: False
- **case_ids**: ['easy_001', 'easy_003', 'easy_002', 'easy_004', 'medium_001', 'medium_002', 'medium_004', 'medium_005', 'hard_001', 'hard_003', 'hard_002', 'hard_007']

## 1. Outcome per case (rN = rounds used)

| model | easy_001 (solv) | easy_002 (unsolv) | easy_003 (solv) | easy_004 (unsolv) | medium_001 (solv) | medium_002 (solv) | medium_004 (unsolv) | medium_005 (unsolv) | hard_001 (solv) | hard_002 (unsolv) | hard_003 (solv) | hard_007 (unsolv) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| gemma4-26b | solved (r1) | UNSOLVABLE ok (r2) | solved (r2) | UNSOLVABLE ok (r2) | failed (r5) | UNSOLVABLE wrong (r2) | UNSOLVABLE ok (r1) | UNSOLVABLE ok (r2) | UNSOLVABLE wrong (r2) | UNSOLVABLE ok (r2) | UNSOLVABLE wrong (r2) | UNSOLVABLE ok (r1) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | seconds | avg response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|
| gemma4-26b | 2/6 | 4 | 1 | 1.5 | 6/6 | 3 | 16/24 | 22760 | 4289 | 100 | 4.2 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| gemma4-26b | easy_001 | 0 | - |
| gemma4-26b | easy_002 | 5 -> UNSOLVABLE (-1/+0) | Rule 3 x5 |
| gemma4-26b | easy_003 | 12 -> 0 (-9/+0) | Rule 3 x6, Rule 2 x3, Rule 4 x3 |
| gemma4-26b | easy_004 | 4 -> UNSOLVABLE (-1/+0) | Rule 3 x4 |
| gemma4-26b | medium_001 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x5 |
| gemma4-26b | medium_002 | 2 -> UNSOLVABLE (-1/+0) | Rule 7 x2 |
| gemma4-26b | medium_004 | UNSOLVABLE | - |
| gemma4-26b | medium_005 | 1 -> UNSOLVABLE (-1/+0) | Turtle syntax x1 |
| gemma4-26b | hard_001 | 1 -> UNSOLVABLE (-1/+0) | Turtle syntax x1 |
| gemma4-26b | hard_002 | 6 -> UNSOLVABLE (-4/+0) | Rule 3 x4, Rule 4 x1, Rule 7 x1 |
| gemma4-26b | hard_003 | 1 -> UNSOLVABLE (-1/+0) | Turtle syntax x1 |
| gemma4-26b | hard_007 | UNSOLVABLE | - |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | response s |
|---|---|---|---|---|---|---|---|---|---|
| gemma4-26b | easy_001 | 1 | 1 | 0 | - | - | 2033 | 223 | 0.8 |
| gemma4-26b | easy_002 | 1 | 1 | 5 | - | - | 2039 | 266 | 0.9 |
| gemma4-26b | easy_002 | 2 | 1 | UNSOLVABLE | Rule 3 @ S1 | none | 2333 | 753 | 3.3 |
| gemma4-26b | easy_003 | 1 | 1 | 12 | - | - | 2025 | 667 | 2.3 |
| gemma4-26b | easy_003 | 2 | 1 | 0 | Rule 2 @ B1, Rule 2 @ B3, Rule 2 @ B5, Rule 3 @ S1 (+5 more) | none | 2720 | 216 | 0.8 |
| gemma4-26b | easy_004 | 1 | 1 | 4 | - | - | 2046 | 249 | 0.8 |
| gemma4-26b | easy_004 | 2 | 1 | UNSOLVABLE | Rule 3 @ S1 | none | 2323 | 280 | 1.2 |
| gemma4-26b | medium_001 | 1 | 0 | 1 | - | - | 2397 | 1967 | 8.0 |
| gemma4-26b | medium_001 | 2 | 0 | 1 | none | none | 4392 | 367 | 1.5 |
| gemma4-26b | medium_001 | 3 | 0 | 1 | none | none | 4787 | 367 | 1.5 |
| gemma4-26b | medium_001 | 4 | 0 | 1 | none | none | 5182 | 367 | 1.5 |
| gemma4-26b | medium_001 | 5 | 0 | 1 | none | none | 5577 | 367 | 1.6 |
| gemma4-26b | medium_002 | 1 | 1 | 2 | - | - | 2395 | 605 | 2.0 |
| gemma4-26b | medium_002 | 2 | 1 | UNSOLVABLE | Rule 7 @ S3 | none | 3028 | 2474 | 11.0 |
| gemma4-26b | medium_004 | 1 | 1 | UNSOLVABLE | - | - | 2399 | 207 | 0.8 |
| gemma4-26b | medium_005 | 1 | 0 | 1 | - | - | 2419 | 1568 | 6.2 |
| gemma4-26b | medium_005 | 2 | 1 | UNSOLVABLE | Turtle syntax @ - | none | 4015 | 292 | 1.5 |
| gemma4-26b | hard_001 | 1 | 0 | 1 | - | - | 2564 | 6156 | 30.7 |
| gemma4-26b | hard_001 | 2 | 1 | UNSOLVABLE | Turtle syntax @ - | none | 8748 | 145 | 1.1 |
| gemma4-26b | hard_002 | 1 | 1 | 6 | - | - | 2542 | 581 | 2.0 |
| gemma4-26b | hard_002 | 2 | 1 | UNSOLVABLE | Rule 3 @ S1, Rule 3 @ S5, Rule 4 @ S2, Rule 7 @ S1 | none | 3151 | 366 | 1.8 |
| gemma4-26b | hard_003 | 1 | 0 | 1 | - | - | 2537 | 3363 | 14.8 |
| gemma4-26b | hard_003 | 2 | 1 | UNSOLVABLE | Turtle syntax @ - | none | 5928 | 259 | 1.4 |
| gemma4-26b | hard_007 | 1 | 1 | UNSOLVABLE | - | - | 2589 | 655 | 2.9 |

