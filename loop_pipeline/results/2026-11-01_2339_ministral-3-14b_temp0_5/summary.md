# Experiment 2026-11-01_2339_ministral-3-14b_temp0_5

- **note**: Testing temperature 0.5
- **wall-clock seconds**: 88.7
- **started**: 2026-11-01T23:39:43+01:00
- **finished**: 2026-11-01T23:41:12+01:00
- **max_rounds**: 5
- **temperature**: 0.5
- **feedback_mode**: detailed
- **precheck**: False
- **case_ids**: ['easy_001', 'easy_002', 'easy_003', 'medium_001', 'medium_002', 'medium_004', 'hard_001', 'hard_002', 'hard_003', 'hard_004']

## 1. Outcome per case (rN = rounds used)

| model | easy_001 (solv) | easy_002 (unsolv) | easy_003 (solv) | medium_001 (solv) | medium_002 (solv) | medium_004 (unsolv) | hard_001 (solv) | hard_002 (unsolv) | hard_003 (solv) | hard_004 (solv) |
|---|---|---|---|---|---|---|---|---|---|---|
| ministral-3-14b | UNSOLVABLE wrong (r3) | UNSOLVABLE ok (r5) | UNSOLVABLE wrong (r5) | failed (r5) | solved (r2) | UNSOLVABLE ok (r2) | failed (r5) | failed (r5) | UNSOLVABLE wrong (r1) | UNSOLVABLE wrong (r2) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ministral-3-14b | 1/7 | 6 | 0 | 2.0 | 2/3 | 4 | 33/35 | 14721 | 3966 | 89 | 85 | 8.5 | 2.4 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| ministral-3-14b | easy_001 | 2 -> 4 (-1/+3) -> UNSOLVABLE (-3/+0) | Rule 3 x2, Given facts x2, Rule 1 x1 |
| ministral-3-14b | easy_002 | 5 -> 3 (-0/+1) -> 3 (-1/+2) -> 20 (-2/+14) -> UNSOLVABLE (-15/+0) | Rule 3 x13, Rule 4 x9, Given facts x3 |
| ministral-3-14b | easy_003 | 3 -> 1 (-2/+1) -> 3 (-1/+3) -> 3 (-2/+1) -> UNSOLVABLE (-2/+0) | Rule 3 x8, Given facts x1, Rule 4 x1 |
| ministral-3-14b | medium_001 | 1 -> 2 (-1/+1) -> 1 (-1/+1) -> 2 (-1/+1) -> 1 (-1/+1) | Rule 3 x4, Rule 4 x3 |
| ministral-3-14b | medium_002 | 14 -> 0 (-7/+0) | Rule 3 x6, Given facts x4, Rule 7 x3 |
| ministral-3-14b | medium_004 | 8 -> UNSOLVABLE (-5/+0) | Rule 3 x5, Rule 7 x2, Rule 4 x1 |
| ministral-3-14b | hard_001 | 28 -> 9 (-4/+2) -> 9 (-3/+3) -> 1 (-6/+1) -> 1 (-0/+0) | Rule 3 x23, Rule 7 x15, Given facts x4 |
| ministral-3-14b | hard_002 | 24 -> 6 (-8/+2) -> 6 (-4/+5) -> 8 (-5/+2) -> 7 (-1/+3) | Rule 3 x20, Given facts x15, Rule 4 x7 |
| ministral-3-14b | hard_003 | UNSOLVABLE | - |
| ministral-3-14b | hard_004 | 31 -> UNSOLVABLE (-12/+0) | Given facts x16, Rule 3 x14, Rule 4 x1 |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| ministral-3-14b | easy_001 | 1 | 1 | 2 | - | - | 2002 | 306 | 1.8 |
| ministral-3-14b | easy_001 | 2 | 1 | 4 | Rule 3 @ S3 | Given facts @ -, Rule 1 @ S3, Rule 4 @ B3 | 2432 | 336 | 1.9 |
| ministral-3-14b | easy_001 | 3 | 1 | UNSOLVABLE | Given facts @ -, Rule 1 @ S3, Rule 4 @ B3 | none | 2891 | 136 | 0.8 |
| ministral-3-14b | easy_002 | 1 | 1 | 5 | - | - | 2008 | 211 | 1.2 |
| ministral-3-14b | easy_002 | 2 | 1 | 3 | none | Given facts @ - | 2483 | 220 | 1.2 |
| ministral-3-14b | easy_002 | 3 | 1 | 3 | Given facts @ - | Rule 4 @ S2, Rule 4 @ S3 | 2854 | 211 | 1.2 |
| ministral-3-14b | easy_002 | 4 | 1 | 20 | Rule 4 @ S2, Rule 4 @ S3 | Given facts @ -, Rule 1 @ S1, Rule 1 @ S2, Rule 1 @ S3 (+10 more) | 3204 | 491 | 2.7 |
| ministral-3-14b | easy_002 | 5 | 1 | UNSOLVABLE | Given facts @ -, Rule 1 @ S1, Rule 1 @ S2, Rule 1 @ S3 (+11 more) | none | 4302 | 202 | 1.2 |
| ministral-3-14b | easy_003 | 1 | 1 | 3 | - | - | 1994 | 227 | 1.3 |
| ministral-3-14b | easy_003 | 2 | 1 | 1 | Rule 3 @ S2, Rule 3 @ S3 | Given facts @ - | 2391 | 257 | 1.5 |
| ministral-3-14b | easy_003 | 3 | 1 | 3 | Given facts @ - | Rule 3 @ S1, Rule 3 @ S2, Rule 4 @ S1 | 2708 | 227 | 1.3 |
| ministral-3-14b | easy_003 | 4 | 1 | 3 | Rule 3 @ S1, Rule 4 @ S1 | Rule 3 @ S3 | 3090 | 227 | 1.3 |
| ministral-3-14b | easy_003 | 5 | 1 | UNSOLVABLE | Rule 3 @ S2, Rule 3 @ S3 | none | 3487 | 165 | 1.0 |
| ministral-3-14b | medium_001 | 1 | 1 | 1 | - | - | 2360 | 460 | 2.7 |
| ministral-3-14b | medium_001 | 2 | 1 | 2 | Rule 4 @ S4 | Rule 3 @ S2 | 2880 | 460 | 2.6 |
| ministral-3-14b | medium_001 | 3 | 1 | 1 | Rule 3 @ S2 | Rule 4 @ S5 | 3462 | 460 | 2.6 |
| ministral-3-14b | medium_001 | 4 | 1 | 2 | Rule 4 @ S5 | Rule 3 @ S2 | 3982 | 460 | 2.6 |
| ministral-3-14b | medium_001 | 5 | 1 | 1 | Rule 3 @ S2 | Rule 4 @ S4 | 4564 | 460 | 2.6 |
| ministral-3-14b | medium_002 | 1 | 1 | 14 | - | - | 2360 | 353 | 2.0 |
| ministral-3-14b | medium_002 | 2 | 1 | 0 | Given facts @ B2, Given facts @ B3, Given facts @ B7, Given facts @ B8 (+3 more) | none | 3314 | 409 | 2.3 |
| ministral-3-14b | medium_004 | 1 | 1 | 8 | - | - | 2363 | 512 | 2.8 |
| ministral-3-14b | medium_004 | 2 | 1 | UNSOLVABLE | Rule 3 @ S2, Rule 3 @ S4, Rule 4 @ S4, Rule 7 @ S4 (+1 more) | none | 3253 | 42 | 0.3 |
| ministral-3-14b | hard_001 | 1 | 1 | 28 | - | - | 2537 | 694 | 3.9 |
| ministral-3-14b | hard_001 | 2 | 1 | 9 | Given facts @ B1, Rule 3 @ S5, Rule 4 @ S5, Rule 9 @ InorganicChemistry | Given facts @ -, Given facts @ S5 | 4223 | 745 | 4.3 |
| ministral-3-14b | hard_001 | 3 | 1 | 9 | Given facts @ -, Given facts @ S5, Rule 3 @ S1 | Rule 3 @ S4, Rule 4 @ S4, Rule 4 @ S5 | 5371 | 878 | 5.0 |
| ministral-3-14b | hard_001 | 4 | 0 | 1 | Rule 3 @ S4, Rule 4 @ S4, Rule 4 @ S5, Rule 7 @ S1 (+2 more) | Turtle syntax @ - | 6675 | 392 | 2.3 |
| ministral-3-14b | hard_001 | 5 | 0 | 1 | none | none | 7182 | 329 | 1.9 |
| ministral-3-14b | hard_002 | 1 | 1 | 24 | - | - | 2512 | 597 | 3.4 |
| ministral-3-14b | hard_002 | 2 | 1 | 6 | Given facts @ B1, Given facts @ B10, Given facts @ B3, Given facts @ B4 (+4 more) | Rule 4 @ S2, Rule 5 @ B9 | 3883 | 915 | 5.2 |
| ministral-3-14b | hard_002 | 3 | 1 | 6 | Rule 3 @ S5, Rule 4 @ S4, Rule 5 @ B9, Rule 7 @ S5 | Given facts @ -, Given facts @ S5, Rule 4 @ S3, Rule 9 @ InorganicChemistry (+1 more) | 5068 | 893 | 5.1 |
| ministral-3-14b | hard_002 | 4 | 1 | 8 | Given facts @ -, Given facts @ S5, Rule 4 @ S3, Rule 9 @ InorganicChemistry (+1 more) | Rule 3 @ S5, Rule 7 @ S5 | 6197 | 819 | 4.7 |
| ministral-3-14b | hard_002 | 5 | 1 | 7 | Rule 4 @ S2 | Given facts @ S3, Rule 3 @ S4, Rule 4 @ S4 | 7415 | 839 | 4.9 |
| ministral-3-14b | hard_003 | 1 | 1 | UNSOLVABLE | - | - | 2513 | 185 | 1.2 |
| ministral-3-14b | hard_004 | 1 | 1 | 31 | - | - | 2497 | 439 | 2.5 |
| ministral-3-14b | hard_004 | 2 | 1 | UNSOLVABLE | Given facts @ B1, Given facts @ B10, Given facts @ B11, Given facts @ B2 (+8 more) | none | 3629 | 164 | 1.1 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| ministral-3-14b | easy_001 | 3 | 4.4 | 4.8 |
| ministral-3-14b | easy_002 | 5 | 7.7 | 8.2 |
| ministral-3-14b | easy_003 | 5 | 6.4 | 6.9 |
| ministral-3-14b | medium_001 | 5 | 13.1 | 13.9 |
| ministral-3-14b | medium_002 | 2 | 4.3 | 4.6 |
| ministral-3-14b | medium_004 | 2 | 3.2 | 3.3 |
| ministral-3-14b | hard_001 | 5 | 17.4 | 17.9 |
| ministral-3-14b | hard_002 | 5 | 23.3 | 24.1 |
| ministral-3-14b | hard_003 | 1 | 1.2 | 1.2 |
| ministral-3-14b | hard_004 | 2 | 3.5 | 3.7 |
