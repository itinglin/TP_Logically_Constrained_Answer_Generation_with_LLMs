# Experiment 2026-11-01_2341_ministral-3-14b_temp1_0

- **note**: Testing temperature 1.0
- **wall-clock seconds**: 89.4
- **started**: 2026-11-01T23:41:13+01:00
- **finished**: 2026-11-01T23:42:42+01:00
- **max_rounds**: 5
- **temperature**: 1.0
- **feedback_mode**: detailed
- **precheck**: False
- **case_ids**: ['easy_001', 'easy_002', 'easy_003', 'medium_001', 'medium_002', 'medium_004', 'hard_001', 'hard_002', 'hard_003', 'hard_004']

## 1. Outcome per case (rN = rounds used)

| model | easy_001 (solv) | easy_002 (unsolv) | easy_003 (solv) | medium_001 (solv) | medium_002 (solv) | medium_004 (unsolv) | hard_001 (solv) | hard_002 (unsolv) | hard_003 (solv) | hard_004 (solv) |
|---|---|---|---|---|---|---|---|---|---|---|
| ministral-3-14b | UNSOLVABLE wrong (r3) | UNSOLVABLE ok (r2) | failed (r5) | UNSOLVABLE wrong (r4) | failed (r5) | UNSOLVABLE ok (r4) | UNSOLVABLE wrong (r2) | UNSOLVABLE ok (r3) | failed (r5) | UNSOLVABLE wrong (r2) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ministral-3-14b | 0/7 | 7 | 0 | - | 3/3 | 4 | 29/35 | 15008 | 3771 | 89 | 86 | 8.6 | 2.5 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| ministral-3-14b | easy_001 | 1 -> 1 (-0/+0) -> UNSOLVABLE (-1/+0) | Turtle syntax x2 |
| ministral-3-14b | easy_002 | 2 -> UNSOLVABLE (-2/+0) | Given facts x1, Rule 2 x1 |
| ministral-3-14b | easy_003 | 2 -> 1 (-2/+1) -> 2 (-1/+2) -> 3 (-1/+2) -> 3 (-3/+3) | Rule 3 x5, Rule 2 x2, Rule 4 x2 |
| ministral-3-14b | medium_001 | 18 -> 1 (-12/+0) -> 2 (-1/+1) -> UNSOLVABLE (-1/+0) | Given facts x17, Rule 4 x2, Rule 3 x2 |
| ministral-3-14b | medium_002 | 16 -> 2 (-10/+0) -> 3 (-0/+2) -> 3 (-2/+2) -> 4 (-2/+2) | Rule 3 x14, Given facts x11, Rule 4 x2 |
| ministral-3-14b | medium_004 | 8 -> 8 (-4/+6) -> 10 (-6/+6) -> UNSOLVABLE (-7/+0) | Rule 3 x11, Rule 7 x8, Given facts x4 |
| ministral-3-14b | hard_001 | 1 -> UNSOLVABLE (-1/+0) | Turtle syntax x1 |
| ministral-3-14b | hard_002 | 1 -> 28 (-1/+17) -> UNSOLVABLE (-17/+0) | Given facts x12, Rule 3 x7, Rule 9 x6 |
| ministral-3-14b | hard_003 | 1 -> 4 (-1/+4) -> 1 (-4/+1) -> 8 (-1/+5) -> 3 (-5/+3) | Given facts x10, Rule 4 x4, Turtle syntax x2 |
| ministral-3-14b | hard_004 | 36 -> UNSOLVABLE (-20/+0) | Given facts x16, Rule 3 x11, Rule 9 x8 |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| ministral-3-14b | easy_001 | 1 | 0 | 1 | - | - | 2002 | 224 | 1.4 |
| ministral-3-14b | easy_001 | 2 | 0 | 1 | none | none | 2347 | 326 | 1.8 |
| ministral-3-14b | easy_001 | 3 | 1 | UNSOLVABLE | Turtle syntax @ - | none | 2794 | 124 | 0.7 |
| ministral-3-14b | easy_002 | 1 | 1 | 2 | - | - | 2008 | 262 | 1.5 |
| ministral-3-14b | easy_002 | 2 | 1 | UNSOLVABLE | Given facts @ -, Rule 2 @ B8 | none | 2346 | 107 | 0.7 |
| ministral-3-14b | easy_003 | 1 | 1 | 2 | - | - | 1994 | 213 | 1.2 |
| ministral-3-14b | easy_003 | 2 | 1 | 1 | Rule 2 @ B1, Rule 3 @ S3 | Rule 3 @ S2 | 2301 | 224 | 1.3 |
| ministral-3-14b | easy_003 | 3 | 1 | 2 | Rule 3 @ S2 | Rule 3 @ S3, Rule 4 @ S1 | 2600 | 224 | 1.4 |
| ministral-3-14b | easy_003 | 4 | 1 | 3 | Rule 4 @ S1 | Rule 2 @ B6, Rule 3 @ S2 | 2931 | 245 | 1.4 |
| ministral-3-14b | easy_003 | 5 | 1 | 3 | Rule 2 @ B6, Rule 3 @ S2, Rule 3 @ S3 | Given facts @ -, Given facts @ S3, Rule 4 @ S1 | 3318 | 170 | 1.1 |
| ministral-3-14b | medium_001 | 1 | 1 | 18 | - | - | 2360 | 377 | 2.2 |
| ministral-3-14b | medium_001 | 2 | 1 | 1 | Given facts @ B1, Given facts @ B2, Given facts @ B3, Given facts @ B4 (+8 more) | none | 3288 | 532 | 3.0 |
| ministral-3-14b | medium_001 | 3 | 1 | 2 | Rule 4 @ S4 | Rule 3 @ S2 | 3880 | 532 | 3.1 |
| ministral-3-14b | medium_001 | 4 | 1 | UNSOLVABLE | Rule 3 @ S2 | none | 4534 | 208 | 1.2 |
| ministral-3-14b | medium_002 | 1 | 1 | 16 | - | - | 2360 | 429 | 2.4 |
| ministral-3-14b | medium_002 | 2 | 1 | 2 | Given facts @ B2, Given facts @ B3, Given facts @ B5, Given facts @ B6 (+6 more) | none | 3394 | 713 | 4.0 |
| ministral-3-14b | medium_002 | 3 | 1 | 3 | none | Given facts @ S2, Rule 3 @ S4 | 4229 | 688 | 3.9 |
| ministral-3-14b | medium_002 | 4 | 1 | 3 | Given facts @ S2, Rule 3 @ S4 | Rule 3 @ S1, Rule 4 @ S1 | 5068 | 667 | 3.8 |
| ministral-3-14b | medium_002 | 5 | 1 | 4 | Rule 3 @ S1, Rule 4 @ S1 | Given facts @ S5, Rule 3 @ S4 | 5889 | 673 | 3.9 |
| ministral-3-14b | medium_004 | 1 | 1 | 8 | - | - | 2363 | 539 | 3.0 |
| ministral-3-14b | medium_004 | 2 | 1 | 8 | Rule 3 @ S2, Rule 4 @ S1, Rule 7 @ S2, Rule 7 @ Series1 | Given facts @ -, Given facts @ B1, Given facts @ S1, Given facts @ S2 (+2 more) | 3268 | 641 | 3.6 |
| ministral-3-14b | medium_004 | 3 | 1 | 10 | Given facts @ -, Given facts @ B1, Given facts @ S1, Given facts @ S2 (+2 more) | Rule 3 @ S3, Rule 3 @ S4, Rule 4 @ S3, Rule 4 @ S4 (+2 more) | 4239 | 609 | 3.5 |
| ministral-3-14b | medium_004 | 4 | 1 | UNSOLVABLE | Rule 3 @ S3, Rule 3 @ S4, Rule 4 @ S3, Rule 4 @ S4 (+3 more) | none | 5296 | 116 | 0.8 |
| ministral-3-14b | hard_001 | 1 | 0 | 1 | - | - | 2537 | 700 | 4.0 |
| ministral-3-14b | hard_001 | 2 | 1 | UNSOLVABLE | Turtle syntax @ - | none | 3349 | 61 | 0.4 |
| ministral-3-14b | hard_002 | 1 | 0 | 1 | - | - | 2512 | 703 | 4.0 |
| ministral-3-14b | hard_002 | 2 | 1 | 28 | Turtle syntax @ - | Given facts @ B1, Given facts @ B10, Given facts @ B3, Given facts @ B4 (+13 more) | 3321 | 679 | 3.9 |
| ministral-3-14b | hard_002 | 3 | 1 | UNSOLVABLE | Given facts @ B1, Given facts @ B10, Given facts @ B3, Given facts @ B4 (+13 more) | none | 4719 | 400 | 2.3 |
| ministral-3-14b | hard_003 | 1 | 0 | 1 | - | - | 2513 | 534 | 3.1 |
| ministral-3-14b | hard_003 | 2 | 1 | 4 | Turtle syntax @ - | Given facts @ B1, Rule 4 @ S4, Rule 4 @ S6, Rule 9 @ Biology | 3166 | 627 | 3.6 |
| ministral-3-14b | hard_003 | 3 | 0 | 1 | Given facts @ B1, Rule 4 @ S4, Rule 4 @ S6, Rule 9 @ Biology | Turtle syntax @ - | 3944 | 572 | 3.2 |
| ministral-3-14b | hard_003 | 4 | 1 | 8 | Turtle syntax @ - | Given facts @ S1, Given facts @ S2, Given facts @ S3, Given facts @ S6 (+1 more) | 4629 | 552 | 3.1 |
| ministral-3-14b | hard_003 | 5 | 1 | 3 | Given facts @ S1, Given facts @ S2, Given facts @ S3, Given facts @ S6 (+1 more) | Given facts @ -, Given facts @ S4, Rule 4 @ S6 | 5452 | 550 | 3.2 |
| ministral-3-14b | hard_004 | 1 | 1 | 36 | - | - | 2497 | 391 | 2.3 |
| ministral-3-14b | hard_004 | 2 | 1 | UNSOLVABLE | Given facts @ B1, Given facts @ B10, Given facts @ B11, Given facts @ B2 (+16 more) | none | 3543 | 396 | 2.3 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| ministral-3-14b | easy_001 | 3 | 4.0 | 4.1 |
| ministral-3-14b | easy_002 | 2 | 2.2 | 2.4 |
| ministral-3-14b | easy_003 | 5 | 6.3 | 6.8 |
| ministral-3-14b | medium_001 | 4 | 9.4 | 9.8 |
| ministral-3-14b | medium_002 | 5 | 17.9 | 18.7 |
| ministral-3-14b | medium_004 | 4 | 11.0 | 11.4 |
| ministral-3-14b | hard_001 | 2 | 4.4 | 4.4 |
| ministral-3-14b | hard_002 | 3 | 10.2 | 10.3 |
| ministral-3-14b | hard_003 | 5 | 16.1 | 16.6 |
| ministral-3-14b | hard_004 | 2 | 4.6 | 4.8 |
