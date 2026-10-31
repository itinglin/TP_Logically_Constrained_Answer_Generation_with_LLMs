# Experiment 2026-10-30_1454_ministral-3-14b_temp0_5

- **note**: Temperature sensitivity: ministral-3-14b temp 0.5
- **wall-clock seconds**: 146.8
- **started**: 2026-10-30T14:54:30+01:00
- **finished**: 2026-10-30T14:56:56+01:00
- **max_rounds**: 5
- **temperature**: 0.5
- **feedback_mode**: detailed
- **precheck**: False
- **case_ids**: ['easy_001', 'easy_002', 'easy_003', 'medium_001', 'medium_002', 'medium_004', 'hard_001', 'hard_002', 'hard_003', 'hard_004']

## 1. Outcome per case (rN = rounds used)

| model | easy_001 (solv) | easy_002 (unsolv) | easy_003 (solv) | medium_001 (solv) | medium_002 (solv) | medium_004 (unsolv) | hard_001 (solv) | hard_002 (unsolv) | hard_003 (solv) | hard_004 (solv) |
|---|---|---|---|---|---|---|---|---|---|---|
| ministral-3-14b | UNSOLVABLE wrong (r3) | UNSOLVABLE ok (r5) | UNSOLVABLE wrong (r2) | UNSOLVABLE wrong (r4) | solved (r3) | UNSOLVABLE ok (r5) | failed (r5) | failed (r5) | UNSOLVABLE wrong (r2) | UNSOLVABLE wrong (r3) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ministral-3-14b | 1/7 | 6 | 0 | 3.0 | 2/3 | 5 | 35/37 | 18088 | 4352 | 146 | 124 | 12.4 | 3.3 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| ministral-3-14b | easy_001 | 2 -> 2 (-0/+1) -> UNSOLVABLE (-2/+0) | Rule 3 x3, Rule 4 x1 |
| ministral-3-14b | easy_002 | 11 -> 4 (-3/+1) -> 3 (-1/+1) -> 4 (-1/+1) -> UNSOLVABLE (-2/+0) | Rule 3 x17, Rule 4 x5 |
| ministral-3-14b | easy_003 | 3 -> UNSOLVABLE (-3/+0) | Given facts x1, Rule 3 x1, Rule 4 x1 |
| ministral-3-14b | medium_001 | 2 -> 2 (-2/+1) -> 1 (-1/+1) -> UNSOLVABLE (-1/+0) | Given facts x2, Rule 3 x2, Rule 4 x1 |
| ministral-3-14b | medium_002 | 19 -> 1 (-8/+0) -> 0 (-1/+0) | Given facts x9, Rule 3 x6, Rule 7 x4 |
| ministral-3-14b | medium_004 | 7 -> 10 (-2/+6) -> 9 (-5/+3) -> 4 (-5/+1) -> UNSOLVABLE (-4/+0) | Rule 7 x14, Rule 3 x6, Given facts x5 |
| ministral-3-14b | hard_001 | 21 -> 23 (-5/+8) -> 22 (-6/+4) -> 1 (-16/+1) -> 1 (-0/+0) | Rule 3 x25, Rule 9 x18, Rule 7 x12 |
| ministral-3-14b | hard_002 | 21 -> 11 (-11/+5) -> 3 (-6/+3) -> 5 (-2/+3) -> 9 (-2/+5) | Rule 3 x17, Given facts x14, Rule 4 x8 |
| ministral-3-14b | hard_003 | 2 -> UNSOLVABLE (-2/+0) | Given facts x1, Rule 4 x1 |
| ministral-3-14b | hard_004 | 18 -> 13 (-12/+6) -> UNSOLVABLE (-6/+0) | Given facts x16, Rule 3 x8, Rule 9 x4 |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| ministral-3-14b | easy_001 | 1 | 1 | 2 | - | - | 2002 | 237 | 1.8 |
| ministral-3-14b | easy_001 | 2 | 1 | 2 | none | Rule 4 @ S1 | 2363 | 237 | 1.4 |
| ministral-3-14b | easy_001 | 3 | 1 | UNSOLVABLE | Rule 3 @ S3, Rule 4 @ S1 | none | 2708 | 113 | 0.7 |
| ministral-3-14b | easy_002 | 1 | 1 | 11 | - | - | 2008 | 327 | 1.9 |
| ministral-3-14b | easy_002 | 2 | 1 | 4 | Rule 4 @ S1, Rule 4 @ S2, Rule 4 @ S3 | Rule 3 @ S2 | 2851 | 303 | 1.8 |
| ministral-3-14b | easy_002 | 3 | 1 | 3 | Rule 3 @ S2 | Rule 4 @ S3 | 3370 | 303 | 1.7 |
| ministral-3-14b | easy_002 | 4 | 1 | 4 | Rule 4 @ S3 | Rule 3 @ S2 | 3827 | 724 | 4.1 |
| ministral-3-14b | easy_002 | 5 | 1 | UNSOLVABLE | Rule 3 @ S1, Rule 3 @ S2 | none | 4767 | 174 | 1.1 |
| ministral-3-14b | easy_003 | 1 | 1 | 3 | - | - | 1994 | 220 | 1.3 |
| ministral-3-14b | easy_003 | 2 | 1 | UNSOLVABLE | Given facts @ -, Rule 3 @ S1, Rule 4 @ S1 | none | 2345 | 47 | 0.3 |
| ministral-3-14b | medium_001 | 1 | 1 | 2 | - | - | 2360 | 414 | 2.3 |
| ministral-3-14b | medium_001 | 2 | 1 | 2 | Given facts @ -, Given facts @ B6 | Rule 3 @ S2 | 2854 | 458 | 2.6 |
| ministral-3-14b | medium_001 | 3 | 1 | 1 | Rule 3 @ S2 | Rule 4 @ S5 | 3434 | 458 | 2.6 |
| ministral-3-14b | medium_001 | 4 | 1 | UNSOLVABLE | Rule 4 @ S5 | none | 3952 | 83 | 0.5 |
| ministral-3-14b | medium_002 | 1 | 1 | 19 | - | - | 2360 | 421 | 2.4 |
| ministral-3-14b | medium_002 | 2 | 1 | 1 | Given facts @ B2, Given facts @ B3, Given facts @ B5, Given facts @ B6 (+4 more) | none | 3527 | 512 | 3.0 |
| ministral-3-14b | medium_002 | 3 | 1 | 0 | Rule 7 @ S3 | none | 4114 | 512 | 3.2 |
| ministral-3-14b | medium_004 | 1 | 1 | 7 | - | - | 2363 | 661 | 4.5 |
| ministral-3-14b | medium_004 | 2 | 1 | 10 | Given facts @ -, Rule 4 @ S1 | Given facts @ S1, Given facts @ S2, Given facts @ S3, Given facts @ S4 (+2 more) | 3320 | 539 | 3.8 |
| ministral-3-14b | medium_004 | 3 | 1 | 9 | Given facts @ S1, Given facts @ S2, Given facts @ S3, Given facts @ S4 (+1 more) | Rule 3 @ S1, Rule 4 @ S1, Rule 4 @ S3 | 4251 | 727 | 4.9 |
| ministral-3-14b | medium_004 | 4 | 1 | 4 | Rule 3 @ S1, Rule 3 @ S2, Rule 4 @ S1, Rule 4 @ S3 (+1 more) | Rule 4 @ S4 | 5377 | 733 | 5.3 |
| ministral-3-14b | medium_004 | 5 | 1 | UNSOLVABLE | Rule 4 @ S4, Rule 7 @ S2, Rule 7 @ Series1, Rule 7 @ Series2 | none | 6288 | 271 | 1.8 |
| ministral-3-14b | hard_001 | 1 | 1 | 21 | - | - | 2537 | 823 | 5.7 |
| ministral-3-14b | hard_001 | 2 | 1 | 23 | Given facts @ B1, Rule 3 @ S3, Rule 3 @ S5, Rule 4 @ S3 (+1 more) | Given facts @ -, Given facts @ S2, Given facts @ S3, Given facts @ S5 (+4 more) | 4286 | 875 | 5.9 |
| ministral-3-14b | hard_001 | 3 | 1 | 22 | Given facts @ -, Given facts @ S3, Given facts @ S5, Rule 3 @ S4 (+2 more) | Rule 3 @ S3, Rule 3 @ S5, Rule 4 @ S5, Rule 6 @ B4 | 6023 | 1106 | 8.3 |
| ministral-3-14b | hard_001 | 4 | 0 | 1 | Given facts @ S2, Rule 3 @ S1, Rule 3 @ S2, Rule 3 @ S3 (+12 more) | Turtle syntax @ - | 8052 | 663 | 4.9 |
| ministral-3-14b | hard_001 | 5 | 0 | 1 | none | none | 8823 | 504 | 3.7 |
| ministral-3-14b | hard_002 | 1 | 1 | 21 | - | - | 2512 | 611 | 4.3 |
| ministral-3-14b | hard_002 | 2 | 1 | 11 | Given facts @ B1, Given facts @ B10, Given facts @ B3, Given facts @ B4 (+7 more) | Rule 4 @ S1, Rule 7 @ S5, Rule 9 @ InorganicChemistry, Rule 9 @ Optics (+1 more) | 3864 | 696 | 4.9 |
| ministral-3-14b | hard_002 | 3 | 1 | 3 | Rule 3 @ S5, Rule 4 @ S1, Rule 7 @ S5, Rule 9 @ InorganicChemistry (+2 more) | Given facts @ -, Rule 3 @ S6, Rule 4 @ S2 | 5075 | 775 | 5.9 |
| ministral-3-14b | hard_002 | 4 | 1 | 5 | Given facts @ -, Rule 3 @ S6 | Rule 3 @ S5, Rule 5 @ B9, Rule 7 @ S5 | 5992 | 820 | 6.0 |
| ministral-3-14b | hard_002 | 5 | 1 | 9 | Rule 4 @ S2, Rule 5 @ B9 | Given facts @ S5, Rule 3 @ S4, Rule 4 @ S3, Rule 4 @ S4 (+1 more) | 7051 | 861 | 6.7 |
| ministral-3-14b | hard_003 | 1 | 1 | 2 | - | - | 2513 | 611 | 4.7 |
| ministral-3-14b | hard_003 | 2 | 1 | UNSOLVABLE | Given facts @ B1, Rule 4 @ S6 | none | 3212 | 152 | 1.3 |
| ministral-3-14b | hard_004 | 1 | 1 | 18 | - | - | 2497 | 439 | 3.0 |
| ministral-3-14b | hard_004 | 2 | 1 | 13 | Given facts @ B1, Given facts @ B10, Given facts @ B11, Given facts @ B2 (+8 more) | Rule 3 @ S1, Rule 4 @ S1, Rule 9 @ Genetics, Rule 9 @ InorganicChemistry (+2 more) | 3488 | 487 | 3.8 |
| ministral-3-14b | hard_004 | 3 | 1 | UNSOLVABLE | Rule 3 @ S1, Rule 4 @ S1, Rule 9 @ Genetics, Rule 9 @ InorganicChemistry (+2 more) | none | 4580 | 191 | 1.5 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| ministral-3-14b | easy_001 | 3 | 3.9 | 6.1 |
| ministral-3-14b | easy_002 | 5 | 10.6 | 12.8 |
| ministral-3-14b | easy_003 | 2 | 1.6 | 2.1 |
| ministral-3-14b | medium_001 | 4 | 8.1 | 10.2 |
| ministral-3-14b | medium_002 | 3 | 8.5 | 10.8 |
| ministral-3-14b | medium_004 | 5 | 20.3 | 23.4 |
| ministral-3-14b | hard_001 | 5 | 28.5 | 31.6 |
| ministral-3-14b | hard_002 | 5 | 27.8 | 32.6 |
| ministral-3-14b | hard_003 | 2 | 6.0 | 6.9 |
| ministral-3-14b | hard_004 | 3 | 8.2 | 9.8 |
