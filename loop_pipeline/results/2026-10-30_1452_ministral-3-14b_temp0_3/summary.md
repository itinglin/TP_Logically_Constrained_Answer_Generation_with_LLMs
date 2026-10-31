# Experiment 2026-10-30_1452_ministral-3-14b_temp0_3

- **note**: Temperature sensitivity: ministral-3-14b temp 0.3
- **wall-clock seconds**: 109.2
- **started**: 2026-10-30T14:52:36+01:00
- **finished**: 2026-10-30T14:54:25+01:00
- **max_rounds**: 5
- **temperature**: 0.3
- **feedback_mode**: detailed
- **precheck**: False
- **case_ids**: ['easy_001', 'easy_002', 'easy_003', 'medium_001', 'medium_002', 'medium_004', 'hard_001', 'hard_002', 'hard_003', 'hard_004']

## 1. Outcome per case (rN = rounds used)

| model | easy_001 (solv) | easy_002 (unsolv) | easy_003 (solv) | medium_001 (solv) | medium_002 (solv) | medium_004 (unsolv) | hard_001 (solv) | hard_002 (unsolv) | hard_003 (solv) | hard_004 (solv) |
|---|---|---|---|---|---|---|---|---|---|---|
| ministral-3-14b | UNSOLVABLE wrong (r3) | failed (r5) | UNSOLVABLE wrong (r4) | failed (r5) | solved (r3) | UNSOLVABLE ok (r2) | UNSOLVABLE wrong (r2) | failed (r5) | UNSOLVABLE wrong (r4) | UNSOLVABLE wrong (r2) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ministral-3-14b | 1/7 | 6 | 0 | 3.0 | 1/3 | 5 | 34/35 | 14803 | 3776 | 109 | 87 | 8.7 | 2.5 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| ministral-3-14b | easy_001 | 2 -> 2 (-1/+2) -> UNSOLVABLE (-2/+0) | Rule 3 x2, Given facts x2 |
| ministral-3-14b | easy_002 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Rule 3 x5 |
| ministral-3-14b | easy_003 | 3 -> 3 (-1/+2) -> 1 (-3/+1) -> UNSOLVABLE (-1/+0) | Rule 3 x5, Rule 4 x1, Turtle syntax x1 |
| ministral-3-14b | medium_001 | 13 -> 2 (-9/+1) -> 1 (-1/+1) -> 1 (-1/+1) -> 1 (-1/+1) | Given facts x13, Rule 4 x3, Rule 3 x2 |
| ministral-3-14b | medium_002 | 22 -> 4 (-8/+0) -> 0 (-1/+0) | Rule 3 x12, Given facts x9, Rule 7 x4 |
| ministral-3-14b | medium_004 | 16 -> UNSOLVABLE (-6/+0) | Rule 3 x11, Rule 7 x3, Rule 4 x2 |
| ministral-3-14b | hard_001 | 15 -> UNSOLVABLE (-9/+0) | Rule 3 x7, Rule 7 x5, Given facts x1 |
| ministral-3-14b | hard_002 | 33 -> 3 (-13/+2) -> 7 (-2/+4) -> 10 (-3/+3) -> 7 (-3/+3) | Rule 3 x27, Given facts x13, Rule 7 x8 |
| ministral-3-14b | hard_003 | 2 -> 3 (-2/+3) -> 3 (-3/+2) -> UNSOLVABLE (-2/+0) | Rule 4 x3, Rule 9 x2, Rule 3 x2 |
| ministral-3-14b | hard_004 | 20 -> UNSOLVABLE (-14/+0) | Given facts x16, Rule 4 x3, Rule 9 x1 |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| ministral-3-14b | easy_001 | 1 | 1 | 2 | - | - | 2002 | 183 | 1.6 |
| ministral-3-14b | easy_001 | 2 | 1 | 2 | Rule 3 @ S3 | Given facts @ -, Given facts @ S3 | 2309 | 201 | 1.3 |
| ministral-3-14b | easy_001 | 3 | 1 | UNSOLVABLE | Given facts @ -, Given facts @ S3 | none | 2603 | 52 | 0.4 |
| ministral-3-14b | easy_002 | 1 | 1 | 1 | - | - | 2008 | 272 | 1.6 |
| ministral-3-14b | easy_002 | 2 | 1 | 1 | none | none | 2356 | 366 | 2.1 |
| ministral-3-14b | easy_002 | 3 | 1 | 1 | none | none | 2798 | 272 | 1.7 |
| ministral-3-14b | easy_002 | 4 | 1 | 1 | none | none | 3146 | 537 | 3.1 |
| ministral-3-14b | easy_002 | 5 | 1 | 1 | none | none | 3759 | 549 | 3.2 |
| ministral-3-14b | easy_003 | 1 | 1 | 3 | - | - | 1994 | 254 | 1.5 |
| ministral-3-14b | easy_003 | 2 | 1 | 3 | Rule 3 @ S3 | Rule 3 @ S1, Rule 4 @ S1 | 2418 | 254 | 1.5 |
| ministral-3-14b | easy_003 | 3 | 0 | 1 | Rule 3 @ S1, Rule 3 @ S2, Rule 4 @ S1 | Turtle syntax @ - | 2827 | 325 | 1.9 |
| ministral-3-14b | easy_003 | 4 | 1 | UNSOLVABLE | Turtle syntax @ - | none | 3278 | 75 | 0.5 |
| ministral-3-14b | medium_001 | 1 | 1 | 13 | - | - | 2360 | 386 | 2.3 |
| ministral-3-14b | medium_001 | 2 | 1 | 2 | Given facts @ B1, Given facts @ B2, Given facts @ B3, Given facts @ B4 (+5 more) | Rule 3 @ S2 | 3147 | 505 | 2.9 |
| ministral-3-14b | medium_001 | 3 | 1 | 1 | Rule 3 @ S2 | Given facts @ - | 3774 | 461 | 2.6 |
| ministral-3-14b | medium_001 | 4 | 1 | 1 | Given facts @ - | Rule 4 @ S5 | 4287 | 505 | 2.9 |
| ministral-3-14b | medium_001 | 5 | 1 | 1 | Rule 4 @ S5 | Rule 4 @ S4 | 4852 | 505 | 2.9 |
| ministral-3-14b | medium_002 | 1 | 1 | 22 | - | - | 2360 | 318 | 1.9 |
| ministral-3-14b | medium_002 | 2 | 1 | 4 | Given facts @ B2, Given facts @ B3, Given facts @ B5, Given facts @ B6 (+4 more) | none | 3483 | 381 | 2.3 |
| ministral-3-14b | medium_002 | 3 | 1 | 0 | Rule 3 @ S3 | none | 4080 | 381 | 2.3 |
| ministral-3-14b | medium_004 | 1 | 1 | 16 | - | - | 2363 | 451 | 2.6 |
| ministral-3-14b | medium_004 | 2 | 1 | UNSOLVABLE | Rule 3 @ S2, Rule 4 @ S1, Rule 4 @ S2, Rule 7 @ S1 (+2 more) | none | 3562 | 97 | 0.7 |
| ministral-3-14b | hard_001 | 1 | 1 | 15 | - | - | 2537 | 691 | 4.0 |
| ministral-3-14b | hard_001 | 2 | 1 | UNSOLVABLE | Given facts @ B1, Rule 3 @ S1, Rule 3 @ S2, Rule 3 @ S5 (+5 more) | none | 3929 | 51 | 0.4 |
| ministral-3-14b | hard_002 | 1 | 1 | 33 | - | - | 2512 | 573 | 3.2 |
| ministral-3-14b | hard_002 | 2 | 1 | 3 | Given facts @ B1, Given facts @ B10, Given facts @ B3, Given facts @ B4 (+9 more) | Given facts @ -, Rule 4 @ S2 | 3829 | 746 | 4.3 |
| ministral-3-14b | hard_002 | 3 | 1 | 7 | Given facts @ -, Rule 4 @ S2 | Rule 3 @ S4, Rule 4 @ S4, Rule 5 @ B9, Rule 7 @ S5 | 4717 | 836 | 4.8 |
| ministral-3-14b | hard_002 | 4 | 1 | 10 | Rule 3 @ S4, Rule 4 @ S4, Rule 5 @ B9 | Rule 4 @ S2, Rule 9 @ InorganicChemistry, Rule 9 @ OrganicChemistry | 5886 | 843 | 4.9 |
| ministral-3-14b | hard_002 | 5 | 1 | 7 | Rule 4 @ S2, Rule 9 @ InorganicChemistry, Rule 9 @ OrganicChemistry | Rule 3 @ S4, Rule 4 @ S4, Rule 5 @ B9 | 7205 | 967 | 5.7 |
| ministral-3-14b | hard_003 | 1 | 1 | 2 | - | - | 2513 | 702 | 4.0 |
| ministral-3-14b | hard_003 | 2 | 1 | 3 | Given facts @ B1, Rule 4 @ S5 | Rule 4 @ S4, Rule 9 @ Genetics, Rule 9 @ MolecularBiology | 3303 | 677 | 3.9 |
| ministral-3-14b | hard_003 | 3 | 1 | 3 | Rule 4 @ S4, Rule 9 @ Genetics, Rule 9 @ MolecularBiology | Rule 3 @ S6, Rule 4 @ S5 | 4116 | 716 | 4.1 |
| ministral-3-14b | hard_003 | 4 | 1 | UNSOLVABLE | Rule 3 @ S6, Rule 4 @ S5 | none | 4989 | 156 | 1.1 |
| ministral-3-14b | hard_004 | 1 | 1 | 20 | - | - | 2497 | 424 | 2.4 |
| ministral-3-14b | hard_004 | 2 | 1 | UNSOLVABLE | Given facts @ B1, Given facts @ B10, Given facts @ B11, Given facts @ B2 (+10 more) | none | 3544 | 91 | 0.6 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| ministral-3-14b | easy_001 | 3 | 3.2 | 5.2 |
| ministral-3-14b | easy_002 | 5 | 11.6 | 14.1 |
| ministral-3-14b | easy_003 | 4 | 5.5 | 6.3 |
| ministral-3-14b | medium_001 | 5 | 13.6 | 17.5 |
| ministral-3-14b | medium_002 | 3 | 6.5 | 8.8 |
| ministral-3-14b | medium_004 | 2 | 3.3 | 4.2 |
| ministral-3-14b | hard_001 | 2 | 4.4 | 5.3 |
| ministral-3-14b | hard_002 | 5 | 23.0 | 27.7 |
| ministral-3-14b | hard_003 | 4 | 13.0 | 15.7 |
| ministral-3-14b | hard_004 | 2 | 3.1 | 3.9 |
