# Experiment 2026-11-01_2338_ministral-3-14b_temp0_3

- **note**: Testing temperature 0.3
- **wall-clock seconds**: 83.8
- **started**: 2026-11-01T23:38:19+01:00
- **finished**: 2026-11-01T23:39:43+01:00
- **max_rounds**: 5
- **temperature**: 0.3
- **feedback_mode**: detailed
- **precheck**: False
- **case_ids**: ['easy_001', 'easy_002', 'easy_003', 'medium_001', 'medium_002', 'medium_004', 'hard_001', 'hard_002', 'hard_003', 'hard_004']

## 1. Outcome per case (rN = rounds used)

| model | easy_001 (solv) | easy_002 (unsolv) | easy_003 (solv) | medium_001 (solv) | medium_002 (solv) | medium_004 (unsolv) | hard_001 (solv) | hard_002 (unsolv) | hard_003 (solv) | hard_004 (solv) |
|---|---|---|---|---|---|---|---|---|---|---|
| ministral-3-14b | UNSOLVABLE wrong (r4) | UNSOLVABLE ok (r4) | UNSOLVABLE wrong (r4) | failed (r5) | solved (r2) | UNSOLVABLE ok (r2) | failed (r5) | UNSOLVABLE ok (r2) | UNSOLVABLE wrong (r2) | solved (r2) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ministral-3-14b | 2/7 | 5 | 0 | 2.0 | 3/3 | 3 | 32/32 | 13778 | 3697 | 84 | 80 | 8.0 | 2.5 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| ministral-3-14b | easy_001 | 2 -> 2 (-1/+2) -> 2 (-2/+1) -> UNSOLVABLE (-1/+0) | Rule 3 x4, Rule 4 x2 |
| ministral-3-14b | easy_002 | 4 -> 5 (-1/+0) -> 5 (-0/+2) -> UNSOLVABLE (-3/+0) | Rule 3 x12, Rule 4 x2 |
| ministral-3-14b | easy_003 | 3 -> 3 (-1/+2) -> 3 (-2/+1) -> UNSOLVABLE (-2/+0) | Rule 3 x8, Rule 4 x1 |
| ministral-3-14b | medium_001 | 16 -> 1 (-9/+1) -> 1 (-1/+1) -> 2 (-1/+1) -> 1 (-1/+1) | Given facts x12, Rule 3 x6, Rule 4 x3 |
| ministral-3-14b | medium_002 | 14 -> 0 (-9/+0) | Given facts x9, Rule 3 x2, Rule 7 x2 |
| ministral-3-14b | medium_004 | 9 -> UNSOLVABLE (-7/+0) | Rule 3 x4, Rule 7 x3, Rule 4 x2 |
| ministral-3-14b | hard_001 | 11 -> 5 (-5/+2) -> 6 (-2/+3) -> 9 (-0/+2) -> 6 (-2/+0) | Rule 7 x20, Rule 3 x8, Rule 4 x5 |
| ministral-3-14b | hard_002 | 30 -> UNSOLVABLE (-11/+0) | Rule 3 x13, Given facts x12, Rule 7 x4 |
| ministral-3-14b | hard_003 | 2 -> UNSOLVABLE (-2/+0) | Given facts x1, Rule 4 x1 |
| ministral-3-14b | hard_004 | 21 -> 0 (-15/+0) | Given facts x16, Rule 9 x4, Rule 4 x1 |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| ministral-3-14b | easy_001 | 1 | 1 | 2 | - | - | 2002 | 172 | 1.1 |
| ministral-3-14b | easy_001 | 2 | 1 | 2 | Rule 3 @ S3 | Rule 4 @ S1, Rule 4 @ S2 | 2296 | 172 | 1.1 |
| ministral-3-14b | easy_001 | 3 | 1 | 2 | Rule 4 @ S1, Rule 4 @ S2 | Rule 3 @ S3 | 2560 | 172 | 1.1 |
| ministral-3-14b | easy_001 | 4 | 1 | UNSOLVABLE | Rule 3 @ S3 | none | 2854 | 85 | 0.6 |
| ministral-3-14b | easy_002 | 1 | 1 | 4 | - | - | 2008 | 321 | 1.8 |
| ministral-3-14b | easy_002 | 2 | 1 | 5 | Rule 4 @ S3 | none | 2530 | 321 | 1.8 |
| ministral-3-14b | easy_002 | 3 | 1 | 5 | none | Rule 3 @ S2, Rule 4 @ S2 | 3115 | 321 | 1.9 |
| ministral-3-14b | easy_002 | 4 | 1 | UNSOLVABLE | Rule 3 @ S1, Rule 3 @ S2, Rule 4 @ S2 | none | 3684 | 154 | 0.9 |
| ministral-3-14b | easy_003 | 1 | 1 | 3 | - | - | 1994 | 254 | 1.5 |
| ministral-3-14b | easy_003 | 2 | 1 | 3 | Rule 3 @ S3 | Rule 3 @ S1, Rule 4 @ S1 | 2418 | 254 | 1.4 |
| ministral-3-14b | easy_003 | 3 | 1 | 3 | Rule 3 @ S1, Rule 4 @ S1 | Rule 3 @ S3 | 2827 | 254 | 1.4 |
| ministral-3-14b | easy_003 | 4 | 1 | UNSOLVABLE | Rule 3 @ S2, Rule 3 @ S3 | none | 3251 | 120 | 0.8 |
| ministral-3-14b | medium_001 | 1 | 1 | 16 | - | - | 2360 | 303 | 1.7 |
| ministral-3-14b | medium_001 | 2 | 1 | 1 | Given facts @ B1, Given facts @ B2, Given facts @ B3, Given facts @ B4 (+5 more) | Rule 4 @ S3 | 3223 | 422 | 2.4 |
| ministral-3-14b | medium_001 | 3 | 1 | 1 | Rule 4 @ S3 | Rule 4 @ S5 | 3705 | 422 | 2.4 |
| ministral-3-14b | medium_001 | 4 | 1 | 2 | Rule 4 @ S5 | Rule 3 @ S2 | 4187 | 422 | 2.4 |
| ministral-3-14b | medium_001 | 5 | 1 | 1 | Rule 3 @ S2 | Rule 4 @ S5 | 4731 | 422 | 2.5 |
| ministral-3-14b | medium_002 | 1 | 1 | 14 | - | - | 2360 | 421 | 2.4 |
| ministral-3-14b | medium_002 | 2 | 1 | 0 | Given facts @ B2, Given facts @ B3, Given facts @ B5, Given facts @ B6 (+5 more) | none | 3287 | 484 | 2.8 |
| ministral-3-14b | medium_004 | 1 | 1 | 9 | - | - | 2363 | 512 | 2.9 |
| ministral-3-14b | medium_004 | 2 | 1 | UNSOLVABLE | Rule 3 @ S2, Rule 3 @ S4, Rule 4 @ S1, Rule 4 @ S4 (+3 more) | none | 3285 | 54 | 0.4 |
| ministral-3-14b | hard_001 | 1 | 1 | 11 | - | - | 2537 | 833 | 4.7 |
| ministral-3-14b | hard_001 | 2 | 1 | 5 | Given facts @ B1, Rule 3 @ S1, Rule 4 @ S5, Rule 7 @ S5 (+1 more) | Given facts @ -, Rule 4 @ S4 | 3873 | 895 | 5.2 |
| ministral-3-14b | hard_001 | 3 | 1 | 6 | Given facts @ -, Rule 4 @ S4 | Rule 3 @ S3, Rule 4 @ S5, Rule 7 @ S5 | 4993 | 961 | 5.5 |
| ministral-3-14b | hard_001 | 4 | 1 | 9 | none | Rule 3 @ S5, Rule 6 @ B4 | 6243 | 1100 | 6.3 |
| ministral-3-14b | hard_001 | 5 | 1 | 6 | Rule 3 @ S5, Rule 6 @ B4 | none | 7764 | 1120 | 6.6 |
| ministral-3-14b | hard_002 | 1 | 1 | 30 | - | - | 2512 | 523 | 3.0 |
| ministral-3-14b | hard_002 | 2 | 1 | UNSOLVABLE | Given facts @ B1, Given facts @ B10, Given facts @ B3, Given facts @ B4 (+7 more) | none | 3820 | 571 | 3.2 |
| ministral-3-14b | hard_003 | 1 | 1 | 2 | - | - | 2513 | 601 | 3.4 |
| ministral-3-14b | hard_003 | 2 | 1 | UNSOLVABLE | Given facts @ B1, Rule 4 @ S6 | none | 3202 | 161 | 0.9 |
| ministral-3-14b | hard_004 | 1 | 1 | 21 | - | - | 2497 | 381 | 2.2 |
| ministral-3-14b | hard_004 | 2 | 1 | 0 | Given facts @ B1, Given facts @ B10, Given facts @ B11, Given facts @ B2 (+11 more) | none | 3532 | 570 | 3.3 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| ministral-3-14b | easy_001 | 4 | 3.9 | 4.3 |
| ministral-3-14b | easy_002 | 4 | 6.5 | 6.9 |
| ministral-3-14b | easy_003 | 4 | 5.2 | 5.5 |
| ministral-3-14b | medium_001 | 5 | 11.5 | 12.2 |
| ministral-3-14b | medium_002 | 2 | 5.2 | 5.5 |
| ministral-3-14b | medium_004 | 2 | 3.3 | 3.5 |
| ministral-3-14b | hard_001 | 5 | 28.3 | 29.1 |
| ministral-3-14b | hard_002 | 2 | 6.2 | 6.4 |
| ministral-3-14b | hard_003 | 2 | 4.3 | 4.5 |
| ministral-3-14b | hard_004 | 2 | 5.5 | 5.8 |
