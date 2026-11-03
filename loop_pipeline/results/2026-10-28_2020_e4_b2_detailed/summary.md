# Experiment 2026-10-28_2020_e4_b2_detailed

- **started**: 2026-10-28T20:20:29+01:00
- **wall-clock seconds**: 3784.8
- **finished**: 2026-10-28T21:23:33+01:00
- **max_rounds**: 10
- **temperature**: 0.7
- **feedback_mode**: detailed
- **precheck**: False
- **case_ids**: ['easy_009', 'easy_010', 'easy_005', 'easy_020', 'medium_009', 'medium_010', 'medium_016', 'medium_020', 'hard_016', 'hard_018', 'hard_019', 'hard_020']

## 1. Outcome per case (rN = rounds used)

| model | easy_005 (unsolv) | easy_009 (solv) | easy_010 (solv) | easy_020 (unsolv) | medium_009 (solv) | medium_010 (solv) | medium_016 (unsolv) | medium_020 (unsolv) | hard_016 (solv) | hard_018 (solv) | hard_019 (unsolv) | hard_020 (unsolv) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ministral-3-14b | UNSOLVABLE ok (r2) | UNSOLVABLE wrong (r5) | solved (r2) | UNSOLVABLE ok (r3) | solved (r2) | UNSOLVABLE wrong (r7) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r10) | UNSOLVABLE wrong (r2) | UNSOLVABLE wrong (r2) | UNSOLVABLE ok (r5) | failed (r10) |
| qwen3.6-36b | failed (r10) | solved (r5) | solved (r1) | failed (r6) | failed (r10) | solved (r5) | UNSOLVABLE ok (r1) | UNSOLVABLE ok (r1) | failed (r10) | solved (r2) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r3) |
| qwen3.8-flash-next | UNSOLVABLE ok (r1) | solved (r1) | solved (r1) | UNSOLVABLE ok (r1) | solved (r2) | solved (r1) | UNSOLVABLE ok (r1) | UNSOLVABLE ok (r1) | solved (r7) | solved (r8) | UNSOLVABLE ok (r1) | UNSOLVABLE ok (r1) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ministral-3-14b | 2/6 | 4 | 0 | 2.0 | 5/6 | 4 | 47/52 | 25466 | 5347 | 165 | 145 | 12.1 | 2.8 |
| qwen3.6-36b | 4/6 | 2 | 1 | 3.2 | 4/6 | 0 | 49/56 | 36549 | 5186 | 215 | 199 | 16.6 | 3.5 |
| qwen3.8-flash-next | 6/6 | 0 | 3 | 3.3 | 6/6 | 0 | 25/26 | 78108 | 5795 | 361 | 357 | 29.7 | 13.7 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| ministral-3-14b | easy_005 | 4 -> UNSOLVABLE (-2/+0) | Given facts x2, Rule 3 x2 |
| ministral-3-14b | easy_009 | 1 -> 1 (-1/+1) -> 2 (-1/+2) -> 1 (-2/+1) -> UNSOLVABLE (-1/+0) | Rule 3 x3, Rule 4 x2 |
| ministral-3-14b | easy_010 | 1 -> 0 (-1/+0) | Rule 4 x1 |
| ministral-3-14b | easy_020 | 8 -> 3 (-0/+1) -> UNSOLVABLE (-2/+0) | Rule 3 x10, Given facts x1 |
| ministral-3-14b | medium_009 | 10 -> 0 (-7/+0) | Given facts x7, Rule 3 x3 |
| ministral-3-14b | medium_010 | 17 -> 2 (-13/+1) -> 2 (-1/+1) -> 3 (-0/+1) -> 7 (-2/+6) -> 1 (-6/+0) -> UNSOLVABLE (-1/+0) | Given facts x15, Rule 3 x6, Rule 4 x5 |
| ministral-3-14b | medium_016 | 17 -> UNSOLVABLE (-12/+0) | Given facts x10, Rule 7 x4, Rule 3 x3 |
| ministral-3-14b | medium_020 | 14 -> 6 (-3/+2) -> 9 (-4/+4) -> 13 (-2/+5) -> 1 (-8/+1) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> UNSOLVABLE (-1/+0) | Rule 3 x20, Rule 7 x17, Turtle syntax x5 |
| ministral-3-14b | hard_016 | 10 -> UNSOLVABLE (-9/+0) | Given facts x5, Rule 9 x3, Rule 3 x2 |
| ministral-3-14b | hard_018 | 22 -> UNSOLVABLE (-16/+0) | Given facts x17, Rule 3 x2, Rule 7 x2 |
| ministral-3-14b | hard_019 | 9 -> 7 (-6/+4) -> 4 (-4/+3) -> 3 (-4/+2) -> UNSOLVABLE (-2/+0) | Rule 3 x12, Given facts x4, Rule 4 x3 |
| ministral-3-14b | hard_020 | 17 -> 5 (-8/+1) -> 2 (-4/+1) -> 9 (-2/+7) -> 3 (-7/+3) -> 5 (-2/+3) -> 2 (-3/+1) -> 4 (-2/+4) -> 9 (-4/+9) -> 5 (-5/+1) | Rule 3 x21, Rule 7 x12, Rule 2 x11 |
| qwen3.6-36b | easy_005 | 6 -> 2 (-5/+1) -> 2 (-0/+0) -> 2 (-0/+0) -> 2 (-0/+0) -> 2 (-0/+0) -> 3 (-1/+2) -> 2 (-2/+1) -> 2 (-0/+0) -> 2 (-0/+0) | Rule 3 x20, Given facts x4, Rule 4 x1 |
| qwen3.6-36b | easy_009 | 1 -> 2 (-0/+1) -> 2 (-0/+0) -> 4 (-2/+4) -> 0 (-4/+0) | Rule 3 x7, Rule 4 x2 |
| qwen3.6-36b | easy_010 | 0 | - |
| qwen3.6-36b | easy_020 | 8 -> 8 (-0/+0) -> 8 (-0/+0) -> 1 (-1/+1) -> 1 (-0/+0) -> 1 (-0/+0) | Rule 3 x24, Turtle syntax x3 |
| qwen3.6-36b | medium_009 | 5 -> 6 (-1/+2) -> 1 (-4/+1) -> 2 (-1/+2) -> 1 (-2/+1) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Given facts x7, Rule 3 x6, Rule 6 x6 |
| qwen3.6-36b | medium_010 | 4 -> 6 (-0/+1) -> 2 (-2/+0) -> 2 (-0/+0) -> 0 (-1/+0) | Rule 3 x13, Rule 4 x1 |
| qwen3.6-36b | medium_016 | UNSOLVABLE | - |
| qwen3.6-36b | medium_020 | UNSOLVABLE | - |
| qwen3.6-36b | hard_016 | 9 -> 1 (-2/+1) -> 1 (-1/+1) -> 1 (-1/+1) -> 4 (-1/+1) -> 1 (-1/+1) -> 4 (-1/+1) -> 1 (-1/+1) -> 4 (-1/+1) -> 1 (-1/+1) | Rule 3 x20, Rule 4 x7 |
| qwen3.6-36b | hard_018 | 1 -> 0 (-1/+0) | Turtle syntax x1 |
| qwen3.6-36b | hard_019 | 1 -> UNSOLVABLE (-1/+0) | Turtle syntax x1 |
| qwen3.6-36b | hard_020 | 1 -> 1 (-0/+0) -> UNSOLVABLE (-1/+0) | Turtle syntax x2 |
| qwen3.8-flash-next | easy_005 | UNSOLVABLE | - |
| qwen3.8-flash-next | easy_009 | 0 | - |
| qwen3.8-flash-next | easy_010 | 0 | - |
| qwen3.8-flash-next | easy_020 | UNSOLVABLE | - |
| qwen3.8-flash-next | medium_009 | 1 -> 0 (-1/+0) | Turtle syntax x1 |
| qwen3.8-flash-next | medium_010 | 0 | - |
| qwen3.8-flash-next | medium_016 | UNSOLVABLE | - |
| qwen3.8-flash-next | medium_020 | UNSOLVABLE | - |
| qwen3.8-flash-next | hard_016 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 0 (-1/+0) | Given facts x6 |
| qwen3.8-flash-next | hard_018 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 9 (-1/+2) -> 1 (-2/+1) -> 0 (-1/+0) | Rule 3 x8, Given facts x6, Rule 4 x1 |
| qwen3.8-flash-next | hard_019 | UNSOLVABLE | - |
| qwen3.8-flash-next | hard_020 | UNSOLVABLE | - |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| ministral-3-14b | easy_005 | 1 | 1 | 4 | - | - | 1994 | 173 | 1.0 |
| ministral-3-14b | easy_005 | 2 | 1 | UNSOLVABLE | Given facts @ -, Rule 3 @ S3 | none | 2367 | 184 | 1.0 |
| ministral-3-14b | easy_009 | 1 | 1 | 1 | - | - | 2002 | 244 | 1.4 |
| ministral-3-14b | easy_009 | 2 | 1 | 1 | Rule 4 @ S3 | Rule 3 @ S2 | 2306 | 238 | 1.3 |
| ministral-3-14b | easy_009 | 3 | 1 | 2 | Rule 3 @ S2 | Rule 3 @ S1, Rule 4 @ S1 | 2619 | 244 | 1.4 |
| ministral-3-14b | easy_009 | 4 | 1 | 1 | Rule 3 @ S1, Rule 4 @ S1 | Rule 3 @ S2 | 2970 | 238 | 1.3 |
| ministral-3-14b | easy_009 | 5 | 1 | UNSOLVABLE | Rule 3 @ S2 | none | 3283 | 96 | 0.6 |
| ministral-3-14b | easy_010 | 1 | 1 | 1 | - | - | 2009 | 214 | 1.3 |
| ministral-3-14b | easy_010 | 2 | 1 | 0 | Rule 4 @ S4 | none | 2283 | 214 | 1.2 |
| ministral-3-14b | easy_020 | 1 | 1 | 8 | - | - | 2015 | 229 | 1.3 |
| ministral-3-14b | easy_020 | 2 | 1 | 3 | none | Given facts @ - | 2652 | 240 | 1.4 |
| ministral-3-14b | easy_020 | 3 | 1 | UNSOLVABLE | Given facts @ -, Rule 3 @ S3 | none | 3043 | 43 | 0.3 |
| ministral-3-14b | medium_009 | 1 | 1 | 10 | - | - | 2368 | 511 | 2.8 |
| ministral-3-14b | medium_009 | 2 | 1 | 0 | Given facts @ B2, Given facts @ B3, Given facts @ B4, Given facts @ B6 (+3 more) | none | 3246 | 588 | 3.3 |
| ministral-3-14b | medium_010 | 1 | 1 | 17 | - | - | 2342 | 453 | 2.5 |
| ministral-3-14b | medium_010 | 2 | 1 | 2 | Given facts @ B1, Given facts @ B2, Given facts @ B3, Given facts @ B4 (+9 more) | Rule 3 @ S3 | 3333 | 551 | 3.1 |
| ministral-3-14b | medium_010 | 3 | 1 | 2 | Rule 4 @ S4 | Rule 4 @ S1 | 3991 | 551 | 3.1 |
| ministral-3-14b | medium_010 | 4 | 1 | 3 | none | Rule 3 @ S1 | 4650 | 614 | 3.5 |
| ministral-3-14b | medium_010 | 5 | 1 | 7 | Rule 3 @ S1, Rule 4 @ S1 | Given facts @ S3, Rule 2 @ B4, Rule 2 @ B5, Rule 2 @ B6 (+2 more) | 5418 | 598 | 3.4 |
| ministral-3-14b | medium_010 | 6 | 1 | 1 | Given facts @ S3, Rule 2 @ B4, Rule 2 @ B5, Rule 2 @ B6 (+2 more) | none | 6215 | 777 | 4.4 |
| ministral-3-14b | medium_010 | 7 | 1 | UNSOLVABLE | Rule 3 @ S3 | none | 7067 | 276 | 1.6 |
| ministral-3-14b | medium_016 | 1 | 1 | 17 | - | - | 2387 | 484 | 2.7 |
| ministral-3-14b | medium_016 | 2 | 1 | UNSOLVABLE | Given facts @ B1, Given facts @ B2, Given facts @ B3, Given facts @ B4 (+8 more) | none | 3498 | 92 | 0.6 |
| ministral-3-14b | medium_020 | 1 | 1 | 14 | - | - | 2369 | 519 | 2.9 |
| ministral-3-14b | medium_020 | 2 | 1 | 6 | Rule 3 @ S2, Rule 3 @ S3, Rule 7 @ S4 | Given facts @ -, Rule 7 @ S6 | 3570 | 575 | 3.2 |
| ministral-3-14b | medium_020 | 3 | 1 | 9 | Given facts @ -, Rule 7 @ S3, Rule 7 @ S6, Rule 7 @ Series1 | Given facts @ S3, Rule 3 @ S2, Rule 3 @ S3, Rule 7 @ S4 | 4431 | 525 | 3.0 |
| ministral-3-14b | medium_020 | 4 | 1 | 13 | Given facts @ S3, Rule 3 @ S2 | Rule 4 @ S3, Rule 6 @ B3, Rule 6 @ B4, Rule 7 @ S3 (+1 more) | 5391 | 684 | 3.9 |
| ministral-3-14b | medium_020 | 5 | 0 | 1 | Rule 3 @ S3, Rule 3 @ S4, Rule 4 @ S3, Rule 6 @ B3 (+4 more) | Turtle syntax @ - | 6671 | 202 | 1.2 |
| ministral-3-14b | medium_020 | 6 | 0 | 1 | none | none | 6987 | 181 | 1.1 |
| ministral-3-14b | medium_020 | 7 | 0 | 1 | none | none | 7280 | 59 | 0.4 |
| ministral-3-14b | medium_020 | 8 | 0 | 1 | none | none | 7440 | 114 | 0.7 |
| ministral-3-14b | medium_020 | 9 | 0 | 1 | none | none | 7675 | 45 | 0.3 |
| ministral-3-14b | medium_020 | 10 | 1 | UNSOLVABLE | Turtle syntax @ - | none | 7821 | 9 | 0.1 |
| ministral-3-14b | hard_016 | 1 | 1 | 10 | - | - | 2502 | 507 | 2.8 |
| ministral-3-14b | hard_016 | 2 | 1 | UNSOLVABLE | Given facts @ B1, Given facts @ B10, Given facts @ B11, Given facts @ B5 (+5 more) | none | 3371 | 83 | 0.5 |
| ministral-3-14b | hard_018 | 1 | 1 | 22 | - | - | 2566 | 596 | 3.4 |
| ministral-3-14b | hard_018 | 2 | 1 | UNSOLVABLE | Given facts @ B1, Given facts @ B11, Given facts @ B12, Given facts @ B13 (+12 more) | none | 3834 | 243 | 1.4 |
| ministral-3-14b | hard_019 | 1 | 1 | 9 | - | - | 2516 | 640 | 3.6 |
| ministral-3-14b | hard_019 | 2 | 1 | 7 | Given facts @ B1, Rule 3 @ S2, Rule 3 @ S6, Rule 4 @ S2 (+2 more) | Given facts @ -, Given facts @ S5, Rule 3 @ S4, Rule 4 @ S4 | 3543 | 718 | 4.0 |
| ministral-3-14b | hard_019 | 3 | 1 | 4 | Given facts @ -, Given facts @ S5, Rule 3 @ S4, Rule 4 @ S4 | Rule 3 @ S5, Rule 6 @ B6, Rule 6 @ B9 | 4592 | 683 | 3.9 |
| ministral-3-14b | hard_019 | 4 | 1 | 3 | Rule 3 @ S1, Rule 3 @ S5, Rule 6 @ B6, Rule 6 @ B9 | Rule 3 @ S6, Rule 4 @ S2 | 5472 | 683 | 3.9 |
| ministral-3-14b | hard_019 | 5 | 1 | UNSOLVABLE | Rule 3 @ S6, Rule 4 @ S2 | none | 6315 | 68 | 0.4 |
| ministral-3-14b | hard_020 | 1 | 1 | 17 | - | - | 2556 | 895 | 5.0 |
| ministral-3-14b | hard_020 | 2 | 1 | 5 | Given facts @ -, Rule 3 @ S4, Rule 4 @ S1, Rule 7 @ S1 (+4 more) | Rule 9 @ InorganicChemistry | 4185 | 935 | 5.3 |
| ministral-3-14b | hard_020 | 3 | 1 | 2 | Rule 4 @ S4, Rule 7 @ S4, Rule 9 @ Chemistry, Rule 9 @ InorganicChemistry | Rule 3 @ S6 | 5346 | 944 | 5.3 |
| ministral-3-14b | hard_020 | 4 | 1 | 9 | Rule 3 @ S1, Rule 3 @ S6 | Rule 3 @ S4, Rule 4 @ S4, Rule 6 @ B2, Rule 7 @ S4 (+3 more) | 6413 | 944 | 5.4 |
| ministral-3-14b | hard_020 | 5 | 1 | 3 | Rule 3 @ S4, Rule 4 @ S4, Rule 6 @ B2, Rule 7 @ S4 (+3 more) | Given facts @ S5, Rule 3 @ S1, Rule 3 @ S3 | 7777 | 944 | 5.4 |
| ministral-3-14b | hard_020 | 6 | 1 | 5 | Given facts @ S5, Rule 3 @ S3 | Rule 3 @ S2, Rule 4 @ S2, Rule 7 @ S2 | 8873 | 1219 | 7.0 |
| ministral-3-14b | hard_020 | 7 | 1 | 2 | Rule 3 @ S2, Rule 4 @ S2, Rule 7 @ S2 | Rule 3 @ S6 | 10344 | 1125 | 6.5 |
| ministral-3-14b | hard_020 | 8 | 1 | 4 | Rule 3 @ S1, Rule 3 @ S6 | Given facts @ S2, Rule 4 @ S3, Rule 4 @ S5, Rule 7 @ S5 | 11592 | 1137 | 6.7 |
| ministral-3-14b | hard_020 | 9 | 1 | 9 | Given facts @ S2, Rule 4 @ S3, Rule 4 @ S5, Rule 7 @ S5 | Rule 2 @ B10, Rule 2 @ B11, Rule 2 @ B12, Rule 2 @ B13 (+5 more) | 12900 | 1064 | 6.3 |
| ministral-3-14b | hard_020 | 10 | 1 | 5 | Rule 2 @ B10, Rule 2 @ B6, Rule 2 @ B7, Rule 2 @ B8 (+1 more) | Rule 3 @ S3 | 14196 | 1273 | 7.5 |
| qwen3.6-36b | easy_005 | 1 | 1 | 6 | - | - | 2048 | 227 | 1.5 |
| qwen3.6-36b | easy_005 | 2 | 1 | 2 | Given facts @ -, Given facts @ S1, Given facts @ S2, Given facts @ S3 (+1 more) | Rule 3 @ S3 | 2526 | 215 | 1.4 |
| qwen3.6-36b | easy_005 | 3 | 1 | 2 | none | none | 2872 | 215 | 1.4 |
| qwen3.6-36b | easy_005 | 4 | 1 | 2 | none | none | 3218 | 215 | 1.4 |
| qwen3.6-36b | easy_005 | 5 | 1 | 2 | none | none | 3564 | 215 | 1.4 |
| qwen3.6-36b | easy_005 | 6 | 1 | 2 | none | none | 3910 | 215 | 1.4 |
| qwen3.6-36b | easy_005 | 7 | 1 | 3 | Rule 3 @ S3 | Rule 3 @ S2, Rule 4 @ S2 | 4256 | 215 | 1.4 |
| qwen3.6-36b | easy_005 | 8 | 1 | 2 | Rule 3 @ S2, Rule 4 @ S2 | Rule 3 @ S3 | 4635 | 215 | 1.4 |
| qwen3.6-36b | easy_005 | 9 | 1 | 2 | none | none | 4981 | 215 | 1.4 |
| qwen3.6-36b | easy_005 | 10 | 1 | 2 | none | none | 5327 | 215 | 1.4 |
| qwen3.6-36b | easy_009 | 1 | 1 | 1 | - | - | 2056 | 256 | 1.4 |
| qwen3.6-36b | easy_009 | 2 | 1 | 2 | none | Rule 3 @ S4 | 2395 | 256 | 1.4 |
| qwen3.6-36b | easy_009 | 3 | 1 | 2 | none | none | 2783 | 256 | 1.4 |
| qwen3.6-36b | easy_009 | 4 | 1 | 4 | Rule 3 @ S2, Rule 3 @ S4 | Rule 3 @ S1, Rule 3 @ S3, Rule 4 @ S1, Rule 4 @ S3 | 3171 | 256 | 1.4 |
| qwen3.6-36b | easy_009 | 5 | 1 | 0 | Rule 3 @ S1, Rule 3 @ S3, Rule 4 @ S1, Rule 4 @ S3 | none | 3624 | 256 | 1.4 |
| qwen3.6-36b | easy_010 | 1 | 1 | 0 | - | - | 2063 | 282 | 1.6 |
| qwen3.6-36b | easy_020 | 1 | 1 | 8 | - | - | 2069 | 304 | 1.7 |
| qwen3.6-36b | easy_020 | 2 | 1 | 8 | none | none | 2796 | 304 | 1.8 |
| qwen3.6-36b | easy_020 | 3 | 1 | 8 | none | none | 3523 | 304 | 1.7 |
| qwen3.6-36b | easy_020 | 4 | 0 | 1 | Rule 3 @ S3 | Turtle syntax @ - | 4250 | 407 | 2.3 |
| qwen3.6-36b | easy_020 | 5 | 0 | 1 | none | none | 4781 | 407 | 2.2 |
| qwen3.6-36b | easy_020 | 6 | 0 | 1 | none | none | 5312 | 1702 | 9.0 |
| qwen3.6-36b | medium_009 | 1 | 1 | 5 | - | - | 2447 | 499 | 2.6 |
| qwen3.6-36b | medium_009 | 2 | 1 | 6 | Rule 3 @ S3 | Rule 3 @ S4, Rule 4 @ S4 | 3202 | 499 | 2.7 |
| qwen3.6-36b | medium_009 | 3 | 1 | 1 | Rule 3 @ S4, Rule 4 @ S4, Rule 6 @ B10, Rule 6 @ B9 | Given facts @ S3 | 3990 | 506 | 3.0 |
| qwen3.6-36b | medium_009 | 4 | 1 | 2 | Given facts @ S3 | Rule 6 @ B10, Rule 6 @ B9 | 4562 | 499 | 2.7 |
| qwen3.6-36b | medium_009 | 5 | 1 | 1 | Rule 6 @ B10, Rule 6 @ B9 | Given facts @ S3 | 5169 | 506 | 2.8 |
| qwen3.6-36b | medium_009 | 6 | 1 | 1 | none | none | 5741 | 506 | 2.8 |
| qwen3.6-36b | medium_009 | 7 | 1 | 1 | none | none | 6313 | 506 | 2.8 |
| qwen3.6-36b | medium_009 | 8 | 1 | 1 | none | none | 6885 | 506 | 2.8 |
| qwen3.6-36b | medium_009 | 9 | 1 | 1 | none | none | 7457 | 506 | 2.8 |
| qwen3.6-36b | medium_009 | 10 | 1 | 1 | none | none | 8029 | 506 | 2.8 |
| qwen3.6-36b | medium_010 | 1 | 1 | 4 | - | - | 2422 | 429 | 2.3 |
| qwen3.6-36b | medium_010 | 2 | 1 | 6 | none | Rule 4 @ S3 | 3080 | 429 | 2.3 |
| qwen3.6-36b | medium_010 | 3 | 1 | 2 | Rule 3 @ S3, Rule 4 @ S3 | none | 3820 | 429 | 2.4 |
| qwen3.6-36b | medium_010 | 4 | 1 | 2 | none | none | 4380 | 429 | 2.5 |
| qwen3.6-36b | medium_010 | 5 | 1 | 0 | Rule 3 @ S4 | none | 4940 | 429 | 2.3 |
| qwen3.6-36b | medium_016 | 1 | 1 | UNSOLVABLE | - | - | 2466 | 856 | 4.5 |
| qwen3.6-36b | medium_020 | 1 | 1 | UNSOLVABLE | - | - | 2449 | 631 | 3.3 |
| qwen3.6-36b | hard_016 | 1 | 1 | 9 | - | - | 2582 | 738 | 3.9 |
| qwen3.6-36b | hard_016 | 2 | 1 | 1 | Rule 3 @ S1, Rule 4 @ S1 | Rule 4 @ S2 | 3799 | 737 | 3.9 |
| qwen3.6-36b | hard_016 | 3 | 1 | 1 | Rule 4 @ S2 | Rule 4 @ S5 | 4604 | 737 | 4.0 |
| qwen3.6-36b | hard_016 | 4 | 1 | 1 | Rule 4 @ S5 | Rule 4 @ S2 | 5409 | 737 | 4.0 |
| qwen3.6-36b | hard_016 | 5 | 1 | 4 | Rule 4 @ S2 | Rule 3 @ S1 | 6214 | 737 | 4.0 |
| qwen3.6-36b | hard_016 | 6 | 1 | 1 | Rule 3 @ S1 | Rule 4 @ S2 | 7192 | 737 | 4.0 |
| qwen3.6-36b | hard_016 | 7 | 1 | 4 | Rule 4 @ S2 | Rule 3 @ S1 | 7997 | 737 | 4.0 |
| qwen3.6-36b | hard_016 | 8 | 1 | 1 | Rule 3 @ S1 | Rule 4 @ S2 | 8975 | 737 | 4.1 |
| qwen3.6-36b | hard_016 | 9 | 1 | 4 | Rule 4 @ S2 | Rule 3 @ S1 | 9780 | 737 | 4.0 |
| qwen3.6-36b | hard_016 | 10 | 1 | 1 | Rule 3 @ S1 | Rule 4 @ S2 | 10758 | 737 | 4.0 |
| qwen3.6-36b | hard_018 | 1 | 0 | 1 | - | - | 2645 | 6029 | 31.5 |
| qwen3.6-36b | hard_018 | 2 | 1 | 0 | Turtle syntax @ - | none | 8795 | 1008 | 5.5 |
| qwen3.6-36b | hard_019 | 1 | 0 | 1 | - | - | 2594 | 2778 | 14.5 |
| qwen3.6-36b | hard_019 | 2 | 1 | UNSOLVABLE | Turtle syntax @ - | none | 5492 | 5 | 0.2 |
| qwen3.6-36b | hard_020 | 1 | 0 | 1 | - | - | 2635 | 1765 | 9.2 |
| qwen3.6-36b | hard_020 | 2 | 0 | 1 | none | none | 4502 | 1765 | 9.3 |
| qwen3.6-36b | hard_020 | 3 | 1 | UNSOLVABLE | Turtle syntax @ - | none | 6369 | 5 | 0.2 |
| qwen3.8-flash-next | easy_005 | 1 | 1 | UNSOLVABLE | - | - | 2084 | 2153 | 10.8 |
| qwen3.8-flash-next | easy_009 | 1 | 1 | 0 | - | - | 2092 | 1222 | 5.5 |
| qwen3.8-flash-next | easy_010 | 1 | 1 | 0 | - | - | 2099 | 898 | 3.8 |
| qwen3.8-flash-next | easy_020 | 1 | 1 | UNSOLVABLE | - | - | 2105 | 1618 | 8.0 |
| qwen3.8-flash-next | medium_009 | 1 | 0 | 1 | - | - | 2483 | 4096 | 17.4 |
| qwen3.8-flash-next | medium_009 | 2 | 1 | 0 | Turtle syntax @ - | none | 2968 | 2019 | 9.0 |
| qwen3.8-flash-next | medium_010 | 1 | 1 | 0 | - | - | 2458 | 2990 | 12.8 |
| qwen3.8-flash-next | medium_016 | 1 | 1 | UNSOLVABLE | - | - | 2502 | 998 | 4.6 |
| qwen3.8-flash-next | medium_020 | 1 | 1 | UNSOLVABLE | - | - | 2485 | 910 | 4.1 |
| qwen3.8-flash-next | hard_016 | 1 | 1 | 1 | - | - | 2618 | 4096 | 19.2 |
| qwen3.8-flash-next | hard_016 | 2 | 1 | 1 | none | none | 2693 | 4096 | 18.2 |
| qwen3.8-flash-next | hard_016 | 3 | 1 | 1 | none | none | 2768 | 4096 | 18.7 |
| qwen3.8-flash-next | hard_016 | 4 | 1 | 1 | none | none | 2843 | 4096 | 18.8 |
| qwen3.8-flash-next | hard_016 | 5 | 1 | 1 | none | none | 2918 | 4096 | 19.0 |
| qwen3.8-flash-next | hard_016 | 6 | 1 | 1 | none | none | 2993 | 4096 | 19.3 |
| qwen3.8-flash-next | hard_016 | 7 | 1 | 0 | Given facts @ - | none | 3068 | 1608 | 5.5 |
| qwen3.8-flash-next | hard_018 | 1 | 1 | 1 | - | - | 2681 | 4096 | 19.2 |
| qwen3.8-flash-next | hard_018 | 2 | 1 | 1 | none | none | 2756 | 4096 | 18.2 |
| qwen3.8-flash-next | hard_018 | 3 | 1 | 1 | none | none | 2831 | 4096 | 19.3 |
| qwen3.8-flash-next | hard_018 | 4 | 1 | 1 | none | none | 2906 | 4096 | 18.6 |
| qwen3.8-flash-next | hard_018 | 5 | 1 | 1 | none | none | 2981 | 4096 | 18.8 |
| qwen3.8-flash-next | hard_018 | 6 | 1 | 9 | Given facts @ - | Rule 3 @ S3, Rule 4 @ S3 | 3056 | 2218 | 8.8 |
| qwen3.8-flash-next | hard_018 | 7 | 1 | 1 | Rule 3 @ S3, Rule 4 @ S3 | Given facts @ - | 4404 | 4096 | 17.9 |
| qwen3.8-flash-next | hard_018 | 8 | 1 | 0 | Given facts @ - | none | 4479 | 3827 | 16.9 |
| qwen3.8-flash-next | hard_019 | 1 | 1 | UNSOLVABLE | - | - | 2630 | 2631 | 14.0 |
| qwen3.8-flash-next | hard_020 | 1 | 1 | UNSOLVABLE | - | - | 2671 | 1768 | 10.3 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| ministral-3-14b | easy_005 | 2 | 2.0 | 2.3 |
| ministral-3-14b | easy_009 | 5 | 6.0 | 7.3 |
| ministral-3-14b | easy_010 | 2 | 2.5 | 3.6 |
| ministral-3-14b | easy_020 | 3 | 2.9 | 3.6 |
| ministral-3-14b | medium_009 | 2 | 6.1 | 7.0 |
| ministral-3-14b | medium_010 | 7 | 21.6 | 23.6 |
| ministral-3-14b | medium_016 | 2 | 3.2 | 3.6 |
| ministral-3-14b | medium_020 | 10 | 16.7 | 18.6 |
| ministral-3-14b | hard_016 | 2 | 3.3 | 3.6 |
| ministral-3-14b | hard_018 | 2 | 4.8 | 5.4 |
| ministral-3-14b | hard_019 | 5 | 15.8 | 18.8 |
| ministral-3-14b | hard_020 | 10 | 60.4 | 67.4 |
| qwen3.6-36b | easy_005 | 10 | 14.1 | 16.7 |
| qwen3.6-36b | easy_009 | 5 | 7.1 | 9.6 |
| qwen3.6-36b | easy_010 | 1 | 1.6 | 1.9 |
| qwen3.6-36b | easy_020 | 6 | 18.6 | 19.5 |
| qwen3.6-36b | medium_009 | 10 | 27.6 | 31.5 |
| qwen3.6-36b | medium_010 | 5 | 11.8 | 14.1 |
| qwen3.6-36b | medium_016 | 1 | 4.5 | 4.5 |
| qwen3.6-36b | medium_020 | 1 | 3.3 | 3.3 |
| qwen3.6-36b | hard_016 | 10 | 39.8 | 42.8 |
| qwen3.6-36b | hard_018 | 2 | 36.9 | 37.3 |
| qwen3.6-36b | hard_019 | 2 | 14.7 | 14.8 |
| qwen3.6-36b | hard_020 | 3 | 18.7 | 18.8 |
| qwen3.8-flash-next | easy_005 | 1 | 10.8 | 10.8 |
| qwen3.8-flash-next | easy_009 | 1 | 5.5 | 5.9 |
| qwen3.8-flash-next | easy_010 | 1 | 3.8 | 4.1 |
| qwen3.8-flash-next | easy_020 | 1 | 8.0 | 8.0 |
| qwen3.8-flash-next | medium_009 | 2 | 26.4 | 26.8 |
| qwen3.8-flash-next | medium_010 | 1 | 12.8 | 13.1 |
| qwen3.8-flash-next | medium_016 | 1 | 4.6 | 4.6 |
| qwen3.8-flash-next | medium_020 | 1 | 4.1 | 4.1 |
| qwen3.8-flash-next | hard_016 | 7 | 118.8 | 119.8 |
| qwen3.8-flash-next | hard_018 | 8 | 137.8 | 139.3 |
| qwen3.8-flash-next | hard_019 | 1 | 14.0 | 14.0 |
| qwen3.8-flash-next | hard_020 | 1 | 10.3 | 10.3 |
