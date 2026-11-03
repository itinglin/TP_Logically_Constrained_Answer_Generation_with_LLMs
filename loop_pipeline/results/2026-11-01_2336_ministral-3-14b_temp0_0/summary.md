# Experiment 2026-11-01_2336_ministral-3-14b_temp0_0

- **note**: Testing temperature 0.0
- **wall-clock seconds**: 94.2
- **started**: 2026-11-01T23:36:45+01:00
- **finished**: 2026-11-01T23:38:19+01:00
- **max_rounds**: 5
- **temperature**: 0.0
- **feedback_mode**: detailed
- **precheck**: False
- **case_ids**: ['easy_001', 'easy_002', 'easy_003', 'medium_001', 'medium_002', 'medium_004', 'hard_001', 'hard_002', 'hard_003', 'hard_004']

## 1. Outcome per case (rN = rounds used)

| model | easy_001 (solv) | easy_002 (unsolv) | easy_003 (solv) | medium_001 (solv) | medium_002 (solv) | medium_004 (unsolv) | hard_001 (solv) | hard_002 (unsolv) | hard_003 (solv) | hard_004 (solv) |
|---|---|---|---|---|---|---|---|---|---|---|
| ministral-3-14b | UNSOLVABLE wrong (r3) | UNSOLVABLE ok (r3) | UNSOLVABLE wrong (r3) | failed (r5) | solved (r3) | UNSOLVABLE ok (r2) | failed (r5) | UNSOLVABLE ok (r2) | UNSOLVABLE wrong (r2) | UNSOLVABLE wrong (r2) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ministral-3-14b | 1/7 | 6 | 0 | 3.0 | 3/3 | 4 | 30/30 | 16019 | 3865 | 94 | 91 | 9.1 | 3.0 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| ministral-3-14b | easy_001 | 2 -> 2 (-1/+2) -> UNSOLVABLE (-2/+0) | Rule 3 x2, Rule 4 x2 |
| ministral-3-14b | easy_002 | 4 -> 4 (-1/+1) -> UNSOLVABLE (-2/+0) | Rule 3 x6, Rule 4 x1, Given facts x1 |
| ministral-3-14b | easy_003 | 3 -> 1 (-2/+1) -> UNSOLVABLE (-1/+0) | Rule 3 x3, Given facts x1 |
| ministral-3-14b | medium_001 | 13 -> 2 (-9/+1) -> 1 (-1/+1) -> 2 (-1/+1) -> 2 (-0/+0) | Given facts x13, Rule 3 x6, Rule 4 x1 |
| ministral-3-14b | medium_002 | 19 -> 2 (-8/+0) -> 0 (-1/+0) | Given facts x9, Rule 3 x8, Rule 7 x3 |
| ministral-3-14b | medium_004 | 5 -> UNSOLVABLE (-5/+0) | Rule 7 x4, Rule 4 x1 |
| ministral-3-14b | hard_001 | 13 -> 7 (-4/+1) -> 9 (-1/+2) -> 7 (-4/+3) -> 9 (-3/+4) | Rule 3 x18, Rule 7 x15, Rule 4 x8 |
| ministral-3-14b | hard_002 | 24 -> UNSOLVABLE (-15/+0) | Given facts x12, Rule 3 x5, Rule 9 x3 |
| ministral-3-14b | hard_003 | 2 -> UNSOLVABLE (-2/+0) | Given facts x1, Rule 4 x1 |
| ministral-3-14b | hard_004 | 37 -> UNSOLVABLE (-12/+0) | Rule 3 x20, Given facts x16, Rule 4 x1 |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| ministral-3-14b | easy_001 | 1 | 1 | 2 | - | - | 2002 | 183 | 1.2 |
| ministral-3-14b | easy_001 | 2 | 1 | 2 | Rule 3 @ S3 | Rule 4 @ S1, Rule 4 @ S2 | 2309 | 183 | 1.0 |
| ministral-3-14b | easy_001 | 3 | 1 | UNSOLVABLE | Rule 4 @ S1, Rule 4 @ S2 | none | 2584 | 101 | 0.7 |
| ministral-3-14b | easy_002 | 1 | 1 | 4 | - | - | 2008 | 283 | 1.6 |
| ministral-3-14b | easy_002 | 2 | 1 | 4 | Rule 4 @ S3 | Given facts @ - | 2492 | 298 | 1.7 |
| ministral-3-14b | easy_002 | 3 | 1 | UNSOLVABLE | Given facts @ -, Rule 3 @ S1 | none | 2988 | 136 | 0.8 |
| ministral-3-14b | easy_003 | 1 | 1 | 3 | - | - | 1994 | 222 | 1.3 |
| ministral-3-14b | easy_003 | 2 | 1 | 1 | Rule 3 @ S2, Rule 3 @ S3 | Given facts @ - | 2386 | 252 | 1.4 |
| ministral-3-14b | easy_003 | 3 | 1 | UNSOLVABLE | Given facts @ - | none | 2698 | 74 | 0.5 |
| ministral-3-14b | medium_001 | 1 | 1 | 13 | - | - | 2360 | 386 | 2.1 |
| ministral-3-14b | medium_001 | 2 | 1 | 2 | Given facts @ B1, Given facts @ B2, Given facts @ B3, Given facts @ B4 (+5 more) | Rule 3 @ S2 | 3147 | 505 | 2.8 |
| ministral-3-14b | medium_001 | 3 | 1 | 1 | Rule 3 @ S2 | Given facts @ - | 3774 | 534 | 3.0 |
| ministral-3-14b | medium_001 | 4 | 1 | 2 | Given facts @ - | Rule 3 @ S2 | 4371 | 644 | 3.6 |
| ministral-3-14b | medium_001 | 5 | 1 | 2 | none | none | 5137 | 2874 | 16.1 |
| ministral-3-14b | medium_002 | 1 | 1 | 19 | - | - | 2360 | 421 | 2.4 |
| ministral-3-14b | medium_002 | 2 | 1 | 2 | Given facts @ B2, Given facts @ B3, Given facts @ B5, Given facts @ B6 (+4 more) | none | 3527 | 512 | 2.9 |
| ministral-3-14b | medium_002 | 3 | 1 | 0 | Rule 3 @ S3 | none | 4161 | 512 | 2.9 |
| ministral-3-14b | medium_004 | 1 | 1 | 5 | - | - | 2363 | 512 | 2.9 |
| ministral-3-14b | medium_004 | 2 | 1 | UNSOLVABLE | Rule 4 @ S1, Rule 7 @ S1, Rule 7 @ S2, Rule 7 @ Series1 (+1 more) | none | 3103 | 136 | 0.9 |
| ministral-3-14b | hard_001 | 1 | 1 | 13 | - | - | 2537 | 694 | 4.0 |
| ministral-3-14b | hard_001 | 2 | 1 | 7 | Given facts @ B1, Rule 3 @ S1, Rule 4 @ S2, Rule 9 @ InorganicChemistry | Given facts @ - | 3817 | 750 | 4.2 |
| ministral-3-14b | hard_001 | 3 | 1 | 9 | Given facts @ - | Rule 3 @ S3, Rule 4 @ S2 | 4887 | 983 | 5.5 |
| ministral-3-14b | hard_001 | 4 | 1 | 7 | Rule 3 @ S3, Rule 4 @ S2, Rule 4 @ S5, Rule 7 @ S5 | Given facts @ -, Rule 3 @ S6, Rule 4 @ S6 | 6287 | 1840 | 10.3 |
| ministral-3-14b | hard_001 | 5 | 1 | 9 | Given facts @ -, Rule 3 @ S6, Rule 4 @ S6 | Rule 3 @ S3, Rule 4 @ S3, Rule 4 @ S5, Rule 7 @ S5 | 8436 | 942 | 5.4 |
| ministral-3-14b | hard_002 | 1 | 1 | 24 | - | - | 2512 | 475 | 2.7 |
| ministral-3-14b | hard_002 | 2 | 1 | UNSOLVABLE | Given facts @ B1, Given facts @ B10, Given facts @ B3, Given facts @ B4 (+11 more) | none | 3734 | 141 | 0.8 |
| ministral-3-14b | hard_003 | 1 | 1 | 2 | - | - | 2513 | 702 | 3.9 |
| ministral-3-14b | hard_003 | 2 | 1 | UNSOLVABLE | Given facts @ B1, Rule 4 @ S5 | none | 3303 | 196 | 1.1 |
| ministral-3-14b | hard_004 | 1 | 1 | 37 | - | - | 2497 | 439 | 2.5 |
| ministral-3-14b | hard_004 | 2 | 1 | UNSOLVABLE | Given facts @ B1, Given facts @ B10, Given facts @ B11, Given facts @ B2 (+8 more) | none | 3634 | 89 | 0.5 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| ministral-3-14b | easy_001 | 3 | 2.9 | 3.2 |
| ministral-3-14b | easy_002 | 3 | 4.0 | 4.3 |
| ministral-3-14b | easy_003 | 3 | 3.3 | 3.5 |
| ministral-3-14b | medium_001 | 5 | 27.6 | 28.3 |
| ministral-3-14b | medium_002 | 3 | 8.2 | 8.6 |
| ministral-3-14b | medium_004 | 2 | 3.8 | 3.9 |
| ministral-3-14b | hard_001 | 5 | 29.4 | 30.3 |
| ministral-3-14b | hard_002 | 2 | 3.5 | 3.7 |
| ministral-3-14b | hard_003 | 2 | 5.0 | 5.2 |
| ministral-3-14b | hard_004 | 2 | 3.0 | 3.2 |
