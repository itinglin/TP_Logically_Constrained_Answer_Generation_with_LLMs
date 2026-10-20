# Experiment 2026-10-20_2346_e2_detailed

- **started**: 2026-10-20T23:46:11
- **finished**: 2026-10-20T23:47:43
- **max_rounds**: 5
- **temperature**: 0.7
- **feedback_mode**: detailed
- **precheck**: False
- **case_ids**: ['easy_001', 'easy_003', 'easy_002', 'easy_004', 'medium_001', 'medium_002', 'medium_004', 'medium_005', 'hard_001', 'hard_003', 'hard_002', 'hard_007']

## 1. Outcome per case (rN = rounds used)

| model | easy_001 (solv) | easy_002 (unsolv) | easy_003 (solv) | easy_004 (unsolv) | medium_001 (solv) | medium_002 (solv) | medium_004 (unsolv) | medium_005 (unsolv) | hard_001 (solv) | hard_002 (unsolv) | hard_003 (solv) | hard_007 (unsolv) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| gemma4-26b | solved (r1) | UNSOLVABLE ok (r3) | solved (r2) | UNSOLVABLE ok (r2) | UNSOLVABLE wrong (r3) | solved (r2) | UNSOLVABLE ok (r1) | UNSOLVABLE ok (r3) | UNSOLVABLE wrong (r2) | UNSOLVABLE ok (r1) | solved (r2) | UNSOLVABLE ok (r1) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | seconds | avg response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|
| gemma4-26b | 4/6 | 2 | 1 | 1.8 | 6/6 | 2 | 19/23 | 20068 | 4050 | 86 | 3.7 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| gemma4-26b | easy_001 | 0 | - |
| gemma4-26b | easy_002 | 1 -> 1 (-0/+0) -> UNSOLVABLE (-1/+0) | Turtle syntax x2 |
| gemma4-26b | easy_003 | 12 -> 0 (-9/+0) | Rule 3 x6, Rule 2 x3, Rule 4 x3 |
| gemma4-26b | easy_004 | 1 -> UNSOLVABLE (-1/+0) | Rule 4 x1 |
| gemma4-26b | medium_001 | 9 -> 2 (-2/+2) -> UNSOLVABLE (-2/+0) | Rule 3 x8, Rule 4 x2, Given facts x1 |
| gemma4-26b | medium_002 | 2 -> 0 (-1/+0) | Rule 7 x2 |
| gemma4-26b | medium_004 | UNSOLVABLE | - |
| gemma4-26b | medium_005 | 7 -> 1 (-2/+1) -> UNSOLVABLE (-1/+0) | Rule 3 x6, Rule 4 x1, Turtle syntax x1 |
| gemma4-26b | hard_001 | 1 -> UNSOLVABLE (-1/+0) | Turtle syntax x1 |
| gemma4-26b | hard_002 | UNSOLVABLE | - |
| gemma4-26b | hard_003 | 13 -> 0 (-8/+0) | Rule 3 x6, Rule 2 x4, Rule 4 x3 |
| gemma4-26b | hard_007 | UNSOLVABLE | - |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | response s |
|---|---|---|---|---|---|---|---|---|---|
| gemma4-26b | easy_001 | 1 | 1 | 0 | - | - | 2033 | 301 | 1.1 |
| gemma4-26b | easy_002 | 1 | 0 | 1 | - | - | 2039 | 181 | 0.7 |
| gemma4-26b | easy_002 | 2 | 0 | 1 | none | none | 2338 | 1596 | 6.5 |
| gemma4-26b | easy_002 | 3 | 1 | UNSOLVABLE | Turtle syntax @ - | none | 4060 | 250 | 1.2 |
| gemma4-26b | easy_003 | 1 | 1 | 12 | - | - | 2025 | 486 | 1.6 |
| gemma4-26b | easy_003 | 2 | 1 | 0 | Rule 2 @ B1, Rule 2 @ B3, Rule 2 @ B5, Rule 3 @ S1 (+5 more) | none | 3022 | 216 | 0.8 |
| gemma4-26b | easy_004 | 1 | 1 | 1 | - | - | 2046 | 932 | 3.5 |
| gemma4-26b | easy_004 | 2 | 1 | UNSOLVABLE | Rule 4 @ S2 | none | 3047 | 68 | 0.3 |
| gemma4-26b | medium_001 | 1 | 1 | 9 | - | - | 2397 | 399 | 1.3 |
| gemma4-26b | medium_001 | 2 | 1 | 2 | Rule 3 @ S2, Rule 4 @ S2 | Given facts @ B8, Rule 4 @ S4 | 3249 | 394 | 1.4 |
| gemma4-26b | medium_001 | 3 | 1 | UNSOLVABLE | Given facts @ B8, Rule 4 @ S4 | none | 3741 | 1126 | 5.2 |
| gemma4-26b | medium_002 | 1 | 1 | 2 | - | - | 2395 | 605 | 2.0 |
| gemma4-26b | medium_002 | 2 | 1 | 0 | Rule 7 @ S3 | none | 3132 | 605 | 2.1 |
| gemma4-26b | medium_004 | 1 | 1 | UNSOLVABLE | - | - | 2399 | 152 | 0.6 |
| gemma4-26b | medium_005 | 1 | 1 | 7 | - | - | 2419 | 647 | 2.1 |
| gemma4-26b | medium_005 | 2 | 0 | 1 | Rule 3 @ S4, Rule 4 @ S4 | Turtle syntax @ - | 3423 | 2446 | 11.2 |
| gemma4-26b | medium_005 | 3 | 1 | UNSOLVABLE | Turtle syntax @ - | none | 5996 | 219 | 1.2 |
| gemma4-26b | hard_001 | 1 | 0 | 1 | - | - | 2564 | 4837 | 23.1 |
| gemma4-26b | hard_001 | 2 | 1 | UNSOLVABLE | Turtle syntax @ - | none | 7524 | 144 | 1.2 |
| gemma4-26b | hard_002 | 1 | 1 | UNSOLVABLE | - | - | 2542 | 531 | 2.4 |
| gemma4-26b | hard_003 | 1 | 1 | 13 | - | - | 2537 | 2461 | 9.9 |
| gemma4-26b | hard_003 | 2 | 1 | 0 | Rule 2 @ B1, Rule 2 @ B7, Rule 2 @ B8, Rule 2 @ B9 (+4 more) | none | 5556 | 667 | 2.9 |
| gemma4-26b | hard_007 | 1 | 1 | UNSOLVABLE | - | - | 2589 | 805 | 3.5 |

