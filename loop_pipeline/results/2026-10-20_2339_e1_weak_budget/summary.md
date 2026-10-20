# Experiment 2026-10-20_2339_e1_weak_budget

- **started**: 2026-10-20T23:39:42
- **finished**: 2026-10-20T23:42:21
- **max_rounds**: 10
- **temperature**: 0.7
- **feedback_mode**: detailed
- **precheck**: False
- **case_ids**: ['easy_001', 'easy_003', 'easy_002', 'easy_004', 'medium_001', 'medium_002', 'medium_004', 'medium_005', 'hard_001', 'hard_003', 'hard_002', 'hard_007']

## 1. Outcome per case (rN = rounds used)

| model | easy_001 (solv) | easy_002 (unsolv) | easy_003 (solv) | easy_004 (unsolv) | medium_001 (solv) | medium_002 (solv) | medium_004 (unsolv) | medium_005 (unsolv) | hard_001 (solv) | hard_002 (unsolv) |
|---|---|---|---|---|---|---|---|---|---|---|
| gemma4-26b | solved (r1) | UNSOLVABLE ok (r2) | solved (r4) | UNSOLVABLE ok (r2) | solved (r3) | solved (r2) | UNSOLVABLE ok (r1) | UNSOLVABLE ok (r3) | UNSOLVABLE wrong (r2) | UNSOLVABLE ok (r6) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | seconds | avg response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|
| gemma4-26b | 4/5 | 1 | 1 | 2.5 | 5/5 | 1 | 20/26 | 29325 | 5561 | 152 | 5.8 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| gemma4-26b | easy_001 | 0 | - |
| gemma4-26b | easy_002 | 1 -> UNSOLVABLE (-1/+0) | Turtle syntax x1 |
| gemma4-26b | easy_003 | 1 -> 7 (-0/+5) -> 7 (-0/+0) -> 0 (-6/+0) | Rule 3 x7, Rule 2 x4, Rule 4 x4 |
| gemma4-26b | easy_004 | 1 -> UNSOLVABLE (-1/+0) | Turtle syntax x1 |
| gemma4-26b | medium_001 | 9 -> 1 (-2/+1) -> 0 (-1/+0) | Rule 3 x8, Rule 4 x1, Turtle syntax x1 |
| gemma4-26b | medium_002 | 2 -> 0 (-1/+0) | Rule 7 x2 |
| gemma4-26b | medium_004 | UNSOLVABLE | - |
| gemma4-26b | medium_005 | 7 -> 1 (-2/+1) -> UNSOLVABLE (-1/+0) | Rule 3 x6, Rule 4 x1, Turtle syntax x1 |
| gemma4-26b | hard_001 | 1 -> UNSOLVABLE (-1/+0) | Turtle syntax x1 |
| gemma4-26b | hard_002 | 6 -> 25 (-3/+14) -> 1 (-14/+0) -> 1 (-0/+0) -> 1 (-1/+1) -> UNSOLVABLE (-1/+0) | Rule 3 x18, Rule 4 x7, Rule 2 x7 |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | response s |
|---|---|---|---|---|---|---|---|---|---|
| gemma4-26b | easy_001 | 1 | 1 | 0 | - | - | 2033 | 175 | 0.7 |
| gemma4-26b | easy_002 | 1 | 0 | 1 | - | - | 2039 | 1320 | 5.0 |
| gemma4-26b | easy_002 | 2 | 1 | UNSOLVABLE | Turtle syntax @ - | none | 3480 | 114 | 0.6 |
| gemma4-26b | easy_003 | 1 | 1 | 1 | - | - | 2025 | 216 | 0.7 |
| gemma4-26b | easy_003 | 2 | 1 | 7 | none | Rule 2 @ B1, Rule 2 @ B5, Rule 3 @ S1, Rule 4 @ S1 (+1 more) | 2325 | 658 | 2.4 |
| gemma4-26b | easy_003 | 3 | 1 | 7 | none | none | 3285 | 518 | 2.0 |
| gemma4-26b | easy_003 | 4 | 1 | 0 | Rule 2 @ B1, Rule 2 @ B5, Rule 3 @ S1, Rule 3 @ S2 (+2 more) | none | 4105 | 216 | 0.9 |
| gemma4-26b | easy_004 | 1 | 0 | 1 | - | - | 2046 | 984 | 3.7 |
| gemma4-26b | easy_004 | 2 | 1 | UNSOLVABLE | Turtle syntax @ - | none | 3151 | 149 | 0.7 |
| gemma4-26b | medium_001 | 1 | 1 | 9 | - | - | 2397 | 399 | 1.3 |
| gemma4-26b | medium_001 | 2 | 0 | 1 | Rule 3 @ S2, Rule 4 @ S2 | Turtle syntax @ - | 3249 | 1755 | 7.5 |
| gemma4-26b | medium_001 | 3 | 1 | 0 | Turtle syntax @ - | none | 5123 | 399 | 1.7 |
| gemma4-26b | medium_002 | 1 | 1 | 2 | - | - | 2395 | 618 | 2.0 |
| gemma4-26b | medium_002 | 2 | 1 | 0 | Rule 7 @ S3 | none | 3145 | 618 | 2.2 |
| gemma4-26b | medium_004 | 1 | 1 | UNSOLVABLE | - | - | 2399 | 162 | 0.7 |
| gemma4-26b | medium_005 | 1 | 1 | 7 | - | - | 2419 | 632 | 2.1 |
| gemma4-26b | medium_005 | 2 | 0 | 1 | Rule 3 @ S4, Rule 4 @ S4 | Turtle syntax @ - | 3408 | 2520 | 11.6 |
| gemma4-26b | medium_005 | 3 | 1 | UNSOLVABLE | Turtle syntax @ - | none | 6053 | 187 | 1.2 |
| gemma4-26b | hard_001 | 1 | 0 | 1 | - | - | 2564 | 4203 | 19.4 |
| gemma4-26b | hard_001 | 2 | 1 | UNSOLVABLE | Turtle syntax @ - | none | 6898 | 430 | 2.9 |
| gemma4-26b | hard_002 | 1 | 1 | 6 | - | - | 2542 | 675 | 2.2 |
| gemma4-26b | hard_002 | 2 | 1 | 25 | Rule 3 @ S4, Rule 4 @ S4, Rule 7 @ S4 | Rule 2 @ B1, Rule 2 @ B10, Rule 2 @ B2, Rule 2 @ B3 (+10 more) | 3534 | 4174 | 19.8 |
| gemma4-26b | hard_002 | 3 | 1 | 1 | Rule 2 @ B1, Rule 2 @ B10, Rule 2 @ B2, Rule 2 @ B3 (+10 more) | none | 8603 | 611 | 3.4 |
| gemma4-26b | hard_002 | 4 | 1 | 1 | none | none | 9283 | 611 | 3.3 |
| gemma4-26b | hard_002 | 5 | 0 | 1 | Rule 4 @ S5 | Turtle syntax @ - | 9963 | 6687 | 50.8 |
| gemma4-26b | hard_002 | 6 | 1 | UNSOLVABLE | Turtle syntax @ - | none | 16785 | 294 | 3.3 |

