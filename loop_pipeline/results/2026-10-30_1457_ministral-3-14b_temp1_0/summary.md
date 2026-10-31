# Experiment 2026-10-30_1457_ministral-3-14b_temp1_0

- **note**: Temperature sensitivity: ministral-3-14b temp 1.0
- **wall-clock seconds**: 170.9
- **started**: 2026-10-30T14:57:01+01:00
- **finished**: 2026-10-30T14:59:52+01:00
- **max_rounds**: 5
- **temperature**: 1.0
- **feedback_mode**: detailed
- **precheck**: False
- **case_ids**: ['easy_001', 'easy_002', 'easy_003', 'medium_001', 'medium_002', 'medium_004', 'hard_001', 'hard_002', 'hard_003', 'hard_004']

## 1. Outcome per case (rN = rounds used)

| model | easy_001 (solv) | easy_002 (unsolv) | easy_003 (solv) | medium_001 (solv) | medium_002 (solv) | medium_004 (unsolv) | hard_001 (solv) | hard_002 (unsolv) | hard_003 (solv) | hard_004 (solv) |
|---|---|---|---|---|---|---|---|---|---|---|
| ministral-3-14b | failed (r5) | failed (r5) | UNSOLVABLE wrong (r4) | failed (r5) | failed (r5) | UNSOLVABLE ok (r1) | UNSOLVABLE wrong (r2) | UNSOLVABLE ok (r1) | failed (r5) | failed (r5) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ministral-3-14b | 0/7 | 7 | 0 | - | 2/3 | 2 | 28/38 | 21160 | 4282 | 171 | 151 | 15.1 | 4.0 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| ministral-3-14b | easy_001 | 2 -> 1 (-2/+1) -> 4 (-1/+4) -> 2 (-2/+0) -> 4 (-2/+3) | Rule 2 x6, Given facts x4, Rule 3 x2 |
| ministral-3-14b | easy_002 | 5 -> 1 (-1/+1) -> 1 (-0/+0) -> 9 (-1/+8) -> 1 (-8/+1) | Rule 3 x7, Given facts x4, Turtle syntax x3 |
| ministral-3-14b | easy_003 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> UNSOLVABLE (-1/+0) | Turtle syntax x3 |
| ministral-3-14b | medium_001 | 1 -> 18 (-1/+13) -> 5 (-12/+3) -> 1 (-4/+1) -> 4 (-1/+3) | Given facts x14, Rule 4 x9, Rule 3 x5 |
| ministral-3-14b | medium_002 | 14 -> 7 (-10/+4) -> 1 (-5/+1) -> 3 (-1/+3) -> 5 (-3/+4) | Given facts x13, Rule 3 x8, Rule 7 x4 |
| ministral-3-14b | medium_004 | UNSOLVABLE | - |
| ministral-3-14b | hard_001 | 1 -> UNSOLVABLE (-1/+0) | Turtle syntax x1 |
| ministral-3-14b | hard_002 | UNSOLVABLE | - |
| ministral-3-14b | hard_003 | 2 -> 7 (-2/+5) -> 8 (-5/+6) -> 7 (-4/+4) -> 3 (-6/+3) | Given facts x10, Rule 4 x9, Rule 3 x3 |
| ministral-3-14b | hard_004 | 32 -> 7 (-15/+2) -> 3 (-5/+3) -> 12 (-3/+4) -> 9 (-4/+6) | Given facts x30, Rule 3 x22, Rule 9 x7 |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| ministral-3-14b | easy_001 | 1 | 1 | 2 | - | - | 2002 | 275 | 2.8 |
| ministral-3-14b | easy_001 | 2 | 0 | 1 | Rule 2 @ B5, Rule 2 @ B6 | Turtle syntax @ - | 2343 | 1827 | 13.2 |
| ministral-3-14b | easy_001 | 3 | 1 | 4 | Turtle syntax @ - | Given facts @ S2, Given facts @ S3, Rule 2 @ B5, Rule 2 @ B6 | 4286 | 346 | 2.5 |
| ministral-3-14b | easy_001 | 4 | 1 | 2 | Given facts @ S2, Given facts @ S3 | none | 4758 | 343 | 3.0 |
| ministral-3-14b | easy_001 | 5 | 1 | 4 | Rule 2 @ B5, Rule 2 @ B6 | Given facts @ S2, Given facts @ S3, Rule 3 @ S2 | 5167 | 412 | 3.1 |
| ministral-3-14b | easy_002 | 1 | 1 | 5 | - | - | 2008 | 267 | 2.1 |
| ministral-3-14b | easy_002 | 2 | 0 | 1 | Rule 3 @ S1 | Turtle syntax @ - | 2539 | 578 | 4.5 |
| ministral-3-14b | easy_002 | 3 | 0 | 1 | none | none | 3235 | 884 | 6.4 |
| ministral-3-14b | easy_002 | 4 | 1 | 9 | Turtle syntax @ - | Given facts @ -, Given facts @ S1, Given facts @ S2, Given facts @ S3 (+4 more) | 4240 | 519 | 3.5 |
| ministral-3-14b | easy_002 | 5 | 0 | 1 | Given facts @ -, Given facts @ S1, Given facts @ S2, Given facts @ S3 (+4 more) | Turtle syntax @ - | 5043 | 732 | 4.7 |
| ministral-3-14b | easy_003 | 1 | 0 | 1 | - | - | 1994 | 263 | 1.7 |
| ministral-3-14b | easy_003 | 2 | 0 | 1 | none | none | 2376 | 462 | 2.8 |
| ministral-3-14b | easy_003 | 3 | 0 | 1 | none | none | 2967 | 212 | 1.3 |
| ministral-3-14b | easy_003 | 4 | 1 | UNSOLVABLE | Turtle syntax @ - | none | 3292 | 97 | 0.7 |
| ministral-3-14b | medium_001 | 1 | 0 | 1 | - | - | 2360 | 381 | 2.7 |
| ministral-3-14b | medium_001 | 2 | 1 | 18 | Turtle syntax @ - | Given facts @ B1, Given facts @ B2, Given facts @ B3, Given facts @ B4 (+9 more) | 2867 | 446 | 2.9 |
| ministral-3-14b | medium_001 | 3 | 1 | 5 | Given facts @ B1, Given facts @ B2, Given facts @ B3, Given facts @ B4 (+8 more) | Given facts @ S2, Rule 3 @ S1, Rule 3 @ S2 | 3924 | 525 | 3.7 |
| ministral-3-14b | medium_001 | 4 | 1 | 1 | Given facts @ S2, Rule 3 @ S1, Rule 3 @ S2, Rule 4 @ S1 | Rule 4 @ S4 | 4680 | 525 | 4.0 |
| ministral-3-14b | medium_001 | 5 | 1 | 4 | Rule 4 @ S4 | Given facts @ S4, Rule 3 @ S2, Rule 4 @ S5 | 5265 | 527 | 3.6 |
| ministral-3-14b | medium_002 | 1 | 1 | 14 | - | - | 2360 | 401 | 3.4 |
| ministral-3-14b | medium_002 | 2 | 1 | 7 | Given facts @ B2, Given facts @ B3, Given facts @ B5, Given facts @ B6 (+6 more) | Given facts @ -, Rule 1 @ S4, Rule 4 @ B8, Rule 4 @ S4 | 3269 | 859 | 6.5 |
| ministral-3-14b | medium_002 | 3 | 0 | 1 | Given facts @ -, Rule 1 @ S4, Rule 3 @ S4, Rule 4 @ B8 (+1 more) | Turtle syntax @ - | 4375 | 652 | 5.0 |
| ministral-3-14b | medium_002 | 4 | 1 | 3 | Turtle syntax @ - | Given facts @ -, Given facts @ S4, Rule 3 @ S4 | 5140 | 584 | 4.4 |
| ministral-3-14b | medium_002 | 5 | 1 | 5 | Given facts @ -, Given facts @ S4, Rule 3 @ S4 | Rule 3 @ S1, Rule 3 @ S3, Rule 4 @ S1, Rule 7 @ S3 | 5852 | 527 | 3.4 |
| ministral-3-14b | medium_004 | 1 | 1 | UNSOLVABLE | - | - | 2363 | 88 | 0.6 |
| ministral-3-14b | hard_001 | 1 | 0 | 1 | - | - | 2537 | 904 | 6.0 |
| ministral-3-14b | hard_001 | 2 | 1 | UNSOLVABLE | Turtle syntax @ - | none | 3555 | 85 | 0.7 |
| ministral-3-14b | hard_002 | 1 | 1 | UNSOLVABLE | - | - | 2512 | 219 | 1.4 |
| ministral-3-14b | hard_003 | 1 | 1 | 2 | - | - | 2513 | 692 | 4.9 |
| ministral-3-14b | hard_003 | 2 | 1 | 7 | Rule 4 @ S4, Rule 4 @ S6 | Given facts @ S3, Given facts @ S4, Given facts @ S5, Rule 1 @ S4 (+1 more) | 3297 | 699 | 4.6 |
| ministral-3-14b | hard_003 | 3 | 1 | 8 | Given facts @ S3, Given facts @ S4, Given facts @ S5, Rule 1 @ S4 (+1 more) | Given facts @ B1, Given facts @ B3, Rule 3 @ S5, Rule 4 @ S2 (+2 more) | 4212 | 669 | 4.8 |
| ministral-3-14b | hard_003 | 4 | 1 | 7 | Given facts @ B1, Given facts @ B3, Rule 3 @ S5, Rule 4 @ S5 | Given facts @ S5, Rule 9 @ Chemistry, Rule 9 @ Genetics, Rule 9 @ MolecularBiology | 5209 | 866 | 6.4 |
| ministral-3-14b | hard_003 | 5 | 1 | 3 | Given facts @ S5, Rule 4 @ S2, Rule 4 @ S4, Rule 9 @ Chemistry (+2 more) | Given facts @ B11, Rule 4 @ S1, Rule 4 @ S3 | 6337 | 690 | 5.3 |
| ministral-3-14b | hard_004 | 1 | 1 | 32 | - | - | 2497 | 409 | 2.6 |
| ministral-3-14b | hard_004 | 2 | 1 | 7 | Given facts @ B1, Given facts @ B10, Given facts @ B11, Given facts @ B2 (+11 more) | Rule 3 @ S5, Rule 4 @ S5 | 3543 | 624 | 4.9 |
| ministral-3-14b | hard_004 | 3 | 1 | 3 | Rule 3 @ S1, Rule 3 @ S5, Rule 4 @ S5, Rule 9 @ InorganicChemistry (+1 more) | Given facts @ -, Given facts @ S4, Given facts @ S5 | 4493 | 647 | 3.9 |
| ministral-3-14b | hard_004 | 4 | 1 | 12 | Given facts @ -, Given facts @ S4, Given facts @ S5 | Given facts @ B10, Given facts @ B11, Rule 3 @ S1, Rule 4 @ S1 | 5270 | 1035 | 6.6 |
| ministral-3-14b | hard_004 | 5 | 1 | 9 | Given facts @ B10, Given facts @ B11, Rule 3 @ S1, Rule 4 @ S1 | Given facts @ -, Given facts @ S3, Given facts @ S4, Given facts @ S5 (+2 more) | 6866 | 889 | 6.5 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| ministral-3-14b | easy_001 | 5 | 24.7 | 28.1 |
| ministral-3-14b | easy_002 | 5 | 21.2 | 22.5 |
| ministral-3-14b | easy_003 | 4 | 6.6 | 6.7 |
| ministral-3-14b | medium_001 | 5 | 16.9 | 19.9 |
| ministral-3-14b | medium_002 | 5 | 22.5 | 25.7 |
| ministral-3-14b | medium_004 | 1 | 0.6 | 0.6 |
| ministral-3-14b | hard_001 | 2 | 6.6 | 6.7 |
| ministral-3-14b | hard_002 | 1 | 1.4 | 1.4 |
| ministral-3-14b | hard_003 | 5 | 26.0 | 30.2 |
| ministral-3-14b | hard_004 | 5 | 24.5 | 28.5 |
