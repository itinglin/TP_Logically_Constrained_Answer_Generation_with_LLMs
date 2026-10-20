# Experiment 2026-10-20_2344_e2_raw

- **started**: 2026-10-20T23:44:09
- **finished**: 2026-10-20T23:46:11
- **max_rounds**: 5
- **temperature**: 0.7
- **feedback_mode**: raw
- **precheck**: False
- **case_ids**: ['easy_001', 'easy_003', 'easy_002', 'easy_004', 'medium_001', 'medium_002', 'medium_004', 'medium_005', 'hard_001', 'hard_003', 'hard_002', 'hard_007']

## 1. Outcome per case (rN = rounds used)

| model | easy_001 (solv) | easy_002 (unsolv) | easy_003 (solv) | easy_004 (unsolv) | medium_001 (solv) | medium_002 (solv) | medium_004 (unsolv) | medium_005 (unsolv) | hard_001 (solv) | hard_002 (unsolv) | hard_003 (solv) | hard_007 (unsolv) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| gemma4-26b | solved (r1) | UNSOLVABLE ok (r2) | solved (r4) | UNSOLVABLE ok (r2) | solved (r2) | solved (r2) | UNSOLVABLE ok (r1) | UNSOLVABLE ok (r2) | solved (r2) | UNSOLVABLE ok (r3) | UNSOLVABLE wrong (r2) | UNSOLVABLE ok (r1) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | seconds | avg response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|
| gemma4-26b | 5/6 | 1 | 1 | 2.2 | 6/6 | 1 | 21/24 | 22625 | 5722 | 109 | 4.5 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| gemma4-26b | easy_001 | 0 | - |
| gemma4-26b | easy_002 | 1 -> UNSOLVABLE (-1/+0) | Turtle syntax x1 |
| gemma4-26b | easy_003 | 1 -> 7 (-0/+5) -> 7 (-0/+0) -> 0 (-6/+0) | Rule 3 x7, Rule 2 x4, Rule 4 x4 |
| gemma4-26b | easy_004 | 3 -> UNSOLVABLE (-2/+0) | Rule 3 x2, Rule 4 x1 |
| gemma4-26b | medium_001 | 9 -> 0 (-2/+0) | Rule 3 x8, Rule 4 x1 |
| gemma4-26b | medium_002 | 2 -> 0 (-1/+0) | Rule 7 x2 |
| gemma4-26b | medium_004 | UNSOLVABLE | - |
| gemma4-26b | medium_005 | 1 -> UNSOLVABLE (-1/+0) | Turtle syntax x1 |
| gemma4-26b | hard_001 | 53 -> 0 (-21/+0) | Rule 3 x30, Rule 2 x11, Rule 7 x8 |
| gemma4-26b | hard_002 | 13 -> 14 (-2/+2) -> UNSOLVABLE (-5/+0) | Rule 3 x16, Rule 7 x6, Rule 4 x5 |
| gemma4-26b | hard_003 | 1 -> UNSOLVABLE (-1/+0) | Turtle syntax x1 |
| gemma4-26b | hard_007 | UNSOLVABLE | - |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | response s |
|---|---|---|---|---|---|---|---|---|---|
| gemma4-26b | easy_001 | 1 | 1 | 0 | - | - | 2033 | 301 | 1.0 |
| gemma4-26b | easy_002 | 1 | 0 | 1 | - | - | 2039 | 393 | 1.5 |
| gemma4-26b | easy_002 | 2 | 1 | UNSOLVABLE | Turtle syntax @ - | none | 2541 | 118 | 0.6 |
| gemma4-26b | easy_003 | 1 | 1 | 1 | - | - | 2025 | 216 | 0.9 |
| gemma4-26b | easy_003 | 2 | 1 | 7 | none | Rule 2 @ B1, Rule 2 @ B5, Rule 3 @ S1, Rule 4 @ S1 (+1 more) | 2628 | 712 | 2.6 |
| gemma4-26b | easy_003 | 3 | 1 | 7 | none | none | 5109 | 652 | 3.0 |
| gemma4-26b | easy_003 | 4 | 1 | 0 | Rule 2 @ B1, Rule 2 @ B5, Rule 3 @ S1, Rule 3 @ S2 (+2 more) | none | 7530 | 216 | 1.2 |
| gemma4-26b | easy_004 | 1 | 1 | 3 | - | - | 2046 | 1127 | 4.3 |
| gemma4-26b | easy_004 | 2 | 1 | UNSOLVABLE | Rule 3 @ S1, Rule 4 @ S2 | none | 4146 | 132 | 0.8 |
| gemma4-26b | medium_001 | 1 | 1 | 9 | - | - | 2397 | 2067 | 7.7 |
| gemma4-26b | medium_001 | 2 | 1 | 0 | Rule 3 @ S2, Rule 4 @ S2 | none | 7513 | 570 | 3.0 |
| gemma4-26b | medium_002 | 1 | 1 | 2 | - | - | 2395 | 618 | 2.0 |
| gemma4-26b | medium_002 | 2 | 1 | 0 | Rule 7 @ S3 | none | 3656 | 618 | 2.3 |
| gemma4-26b | medium_004 | 1 | 1 | UNSOLVABLE | - | - | 2399 | 183 | 0.7 |
| gemma4-26b | medium_005 | 1 | 0 | 1 | - | - | 2419 | 1802 | 7.5 |
| gemma4-26b | medium_005 | 2 | 1 | UNSOLVABLE | Turtle syntax @ - | none | 4320 | 226 | 1.2 |
| gemma4-26b | hard_001 | 1 | 1 | 53 | - | - | 2564 | 5516 | 25.6 |
| gemma4-26b | hard_001 | 2 | 1 | 0 | Rule 2 @ B1, Rule 2 @ B10, Rule 2 @ B11, Rule 2 @ B12 (+17 more) | none | 23068 | 677 | 8.6 |
| gemma4-26b | hard_002 | 1 | 1 | 13 | - | - | 2542 | 787 | 4.2 |
| gemma4-26b | hard_002 | 2 | 1 | 14 | Rule 3 @ S4, Rule 7 @ S4 | Rule 4 @ S5, Rule 7 @ S5 | 7529 | 787 | 4.1 |
| gemma4-26b | hard_002 | 3 | 1 | UNSOLVABLE | Rule 3 @ S5, Rule 4 @ S2, Rule 4 @ S4, Rule 4 @ S5 (+1 more) | none | 12758 | 912 | 8.1 |
| gemma4-26b | hard_003 | 1 | 0 | 1 | - | - | 2537 | 3265 | 14.3 |
| gemma4-26b | hard_003 | 2 | 1 | UNSOLVABLE | Turtle syntax @ - | none | 5912 | 128 | 0.7 |
| gemma4-26b | hard_007 | 1 | 1 | UNSOLVABLE | - | - | 2589 | 602 | 2.6 |

