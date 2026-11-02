# Experiment 2026-10-28_1926_e4_b1_minimal

- **started**: 2026-10-28T19:26:07+01:00
- **wall-clock seconds**: 3261.3
- **finished**: 2026-10-28T20:20:29+01:00
- **max_rounds**: 10
- **temperature**: 0.7
- **feedback_mode**: minimal
- **precheck**: False
- **case_ids**: ['easy_009', 'easy_010', 'easy_005', 'easy_020', 'medium_009', 'medium_010', 'medium_016', 'medium_020', 'hard_016', 'hard_018', 'hard_019', 'hard_020']

## 1. Outcome per case (rN = rounds used)

| model | easy_005 (unsolv) | easy_009 (solv) | easy_010 (solv) | easy_020 (unsolv) | medium_009 (solv) | medium_010 (solv) | medium_016 (unsolv) | medium_020 (unsolv) | hard_016 (solv) | hard_018 (solv) | hard_019 (unsolv) | hard_020 (unsolv) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-flash-next | UNSOLVABLE ok (r1) | solved (r1) | solved (r1) | UNSOLVABLE ok (r1) | solved (r1) | solved (r1) | UNSOLVABLE ok (r1) | UNSOLVABLE ok (r1) | solved (r6) | solved (r4) | UNSOLVABLE ok (r1) | UNSOLVABLE ok (r1) |
| ministral-3-14b | UNSOLVABLE ok (r3) | UNSOLVABLE wrong (r5) | failed (r3) | UNSOLVABLE ok (r2) | UNSOLVABLE wrong (r6) | UNSOLVABLE wrong (r2) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r4) | UNSOLVABLE wrong (r2) | UNSOLVABLE wrong (r3) | failed (r10) | UNSOLVABLE ok (r2) |
| qwen3.6-36b | failed (r10) | solved (r2) | failed (r5) | failed (r10) | solved (r2) | UNSOLVABLE wrong (r4) | failed (r10) | failed (r10) | solved (r2) | solved (r1) | UNSOLVABLE ok (r2) | failed (r10) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-flash-next | 6/6 | 0 | 4 | 2.3 | 6/6 | 0 | 18/20 | 56498 | 5564 | 253 | 249 | 20.8 | 12.5 |
| ministral-3-14b | 0/6 | 6 | 0 | - | 5/6 | 5 | 31/44 | 22053 | 4171 | 134 | 125 | 10.4 | 2.8 |
| qwen3.6-36b | 4/6 | 2 | 1 | 1.8 | 1/6 | 1 | 28/68 | 58072 | 5788 | 320 | 310 | 25.8 | 4.6 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| qwen3.8-flash-next | easy_005 | UNSOLVABLE | - |
| qwen3.8-flash-next | easy_009 | 0 | - |
| qwen3.8-flash-next | easy_010 | 0 | - |
| qwen3.8-flash-next | easy_020 | UNSOLVABLE | - |
| qwen3.8-flash-next | medium_009 | 0 | - |
| qwen3.8-flash-next | medium_010 | 0 | - |
| qwen3.8-flash-next | medium_016 | UNSOLVABLE | - |
| qwen3.8-flash-next | medium_020 | UNSOLVABLE | - |
| qwen3.8-flash-next | hard_016 | 1 -> 1 (-1/+1) -> 1 (-0/+0) -> 1 (-1/+1) -> 1 (-1/+1) -> 0 (-1/+0) | Given facts x3, Turtle syntax x2 |
| qwen3.8-flash-next | hard_018 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 0 (-1/+0) | Given facts x3 |
| qwen3.8-flash-next | hard_019 | UNSOLVABLE | - |
| qwen3.8-flash-next | hard_020 | UNSOLVABLE | - |
| ministral-3-14b | easy_005 | 7 -> 2 (-3/+0) -> UNSOLVABLE (-1/+0) | Rule 3 x6, Rule 2 x2, Rule 4 x1 |
| ministral-3-14b | easy_009 | 1 -> 2 (-1/+2) -> 1 (-1/+0) -> 1 (-0/+0) -> UNSOLVABLE (-1/+0) | Given facts x4, Rule 3 x1 |
| ministral-3-14b | easy_010 | 1 -> 1 (-0/+0) -> 3 (-1/+2) | Turtle syntax x2, Rule 3 x2, Given facts x1 |
| ministral-3-14b | easy_020 | 5 -> UNSOLVABLE (-2/+0) | Rule 3 x4, Rule 2 x1 |
| ministral-3-14b | medium_009 | 15 -> 14 (-1/+3) -> 14 (-1/+1) -> 15 (-1/+3) -> 15 (-0/+0) -> UNSOLVABLE (-11/+0) | Given facts x37, Rule 3 x31, Rule 4 x5 |
| ministral-3-14b | medium_010 | 12 -> UNSOLVABLE (-12/+0) | Given facts x10, Rule 4 x2 |
| ministral-3-14b | medium_016 | 16 -> UNSOLVABLE (-8/+0) | Rule 3 x8, Given facts x4, Rule 7 x3 |
| ministral-3-14b | medium_020 | 10 -> 19 (-2/+3) -> 16 (-6/+5) -> UNSOLVABLE (-8/+0) | Rule 3 x21, Rule 7 x11, Given facts x6 |
| ministral-3-14b | hard_016 | 12 -> UNSOLVABLE (-12/+0) | Rule 9 x6, Given facts x5, Rule 4 x1 |
| ministral-3-14b | hard_018 | 35 -> 21 (-6/+2) -> UNSOLVABLE (-15/+0) | Given facts x31, Rule 7 x12, Rule 3 x10 |
| ministral-3-14b | hard_019 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x10 |
| ministral-3-14b | hard_020 | 1 -> UNSOLVABLE (-1/+0) | Turtle syntax x1 |
| qwen3.6-36b | easy_005 | 2 -> 1 (-1/+1) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x9, Rule 3 x2 |
| qwen3.6-36b | easy_009 | 1 -> 0 (-1/+0) | Rule 3 x1 |
| qwen3.6-36b | easy_010 | 2 -> 2 (-0/+0) -> 2 (-1/+2) -> 2 (-2/+1) -> 1 (-1/+1) | Rule 3 x7, Rule 4 x1, Given facts x1 |
| qwen3.6-36b | easy_020 | 15 -> 15 (-0/+0) -> 15 (-0/+0) -> 8 (-1/+0) -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) | Rule 3 x98, Rule 4 x3 |
| qwen3.6-36b | medium_009 | 2 -> 0 (-1/+0) | Rule 3 x2 |
| qwen3.6-36b | medium_010 | 9 -> 9 (-0/+0) -> 1 (-7/+1) -> UNSOLVABLE (-1/+0) | Given facts x14, Rule 4 x4, Turtle syntax x1 |
| qwen3.6-36b | medium_016 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x10 |
| qwen3.6-36b | medium_020 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x10 |
| qwen3.6-36b | hard_016 | 14 -> 0 (-9/+0) | Rule 3 x7, Rule 9 x5, Given facts x1 |
| qwen3.6-36b | hard_018 | 0 | - |
| qwen3.6-36b | hard_019 | 1 -> UNSOLVABLE (-1/+0) | Turtle syntax x1 |
| qwen3.6-36b | hard_020 | 16 -> 1 (-13/+1) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Given facts x9, Turtle syntax x9, Rule 3 x3 |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-flash-next | easy_005 | 1 | 1 | UNSOLVABLE | - | - | 2084 | 1504 | 7.7 |
| qwen3.8-flash-next | easy_009 | 1 | 1 | 0 | - | - | 2092 | 1316 | 5.9 |
| qwen3.8-flash-next | easy_010 | 1 | 1 | 0 | - | - | 2099 | 908 | 4.1 |
| qwen3.8-flash-next | easy_020 | 1 | 1 | UNSOLVABLE | - | - | 2105 | 850 | 4.1 |
| qwen3.8-flash-next | medium_009 | 1 | 1 | 0 | - | - | 2483 | 3624 | 16.5 |
| qwen3.8-flash-next | medium_010 | 1 | 1 | 0 | - | - | 2458 | 2924 | 13.0 |
| qwen3.8-flash-next | medium_016 | 1 | 1 | UNSOLVABLE | - | - | 2502 | 842 | 4.0 |
| qwen3.8-flash-next | medium_020 | 1 | 1 | UNSOLVABLE | - | - | 2485 | 965 | 4.8 |
| qwen3.8-flash-next | hard_016 | 1 | 0 | 1 | - | - | 2618 | 4096 | 17.3 |
| qwen3.8-flash-next | hard_016 | 2 | 1 | 1 | Turtle syntax @ - | Given facts @ - | 3204 | 4096 | 18.4 |
| qwen3.8-flash-next | hard_016 | 3 | 1 | 1 | none | none | 3248 | 4096 | 18.8 |
| qwen3.8-flash-next | hard_016 | 4 | 0 | 1 | Given facts @ - | Turtle syntax @ - | 3292 | 4096 | 18.0 |
| qwen3.8-flash-next | hard_016 | 5 | 1 | 1 | Turtle syntax @ - | Given facts @ - | 3886 | 4096 | 19.1 |
| qwen3.8-flash-next | hard_016 | 6 | 1 | 0 | Given facts @ - | none | 3930 | 2167 | 7.4 |
| qwen3.8-flash-next | hard_018 | 1 | 1 | 1 | - | - | 2681 | 4096 | 17.6 |
| qwen3.8-flash-next | hard_018 | 2 | 1 | 1 | none | none | 2725 | 4096 | 17.9 |
| qwen3.8-flash-next | hard_018 | 3 | 1 | 1 | none | none | 2769 | 4096 | 18.6 |
| qwen3.8-flash-next | hard_018 | 4 | 1 | 0 | Given facts @ - | none | 2813 | 3513 | 12.2 |
| qwen3.8-flash-next | hard_019 | 1 | 1 | UNSOLVABLE | - | - | 2630 | 2021 | 9.8 |
| qwen3.8-flash-next | hard_020 | 1 | 1 | UNSOLVABLE | - | - | 2671 | 3096 | 14.0 |
| ministral-3-14b | easy_005 | 1 | 1 | 7 | - | - | 1994 | 398 | 2.2 |
| ministral-3-14b | easy_005 | 2 | 1 | 2 | Rule 2 @ B2, Rule 2 @ B5, Rule 4 @ S2 | none | 2413 | 253 | 1.4 |
| ministral-3-14b | easy_005 | 3 | 1 | UNSOLVABLE | Rule 3 @ S3 | none | 2687 | 67 | 0.4 |
| ministral-3-14b | easy_009 | 1 | 1 | 1 | - | - | 2002 | 267 | 1.5 |
| ministral-3-14b | easy_009 | 2 | 1 | 2 | Rule 3 @ S2 | Given facts @ S1, Given facts @ S3 | 2290 | 250 | 1.4 |
| ministral-3-14b | easy_009 | 3 | 1 | 1 | Given facts @ S1 | none | 2561 | 250 | 1.4 |
| ministral-3-14b | easy_009 | 4 | 1 | 1 | none | none | 2832 | 238 | 1.3 |
| ministral-3-14b | easy_009 | 5 | 1 | UNSOLVABLE | Given facts @ S3 | none | 3091 | 70 | 0.4 |
| ministral-3-14b | easy_010 | 1 | 0 | 1 | - | - | 2009 | 309 | 1.7 |
| ministral-3-14b | easy_010 | 2 | 0 | 1 | none | none | 2339 | 1016 | 5.6 |
| ministral-3-14b | easy_010 | 3 | 1 | 3 | Turtle syntax @ - | Given facts @ S1, Rule 3 @ S1 | 3376 | 947 | 5.3 |
| ministral-3-14b | easy_020 | 1 | 1 | 5 | - | - | 2015 | 285 | 1.6 |
| ministral-3-14b | easy_020 | 2 | 1 | UNSOLVABLE | Rule 2 @ B9, Rule 3 @ S3 | none | 2321 | 141 | 0.8 |
| ministral-3-14b | medium_009 | 1 | 1 | 15 | - | - | 2368 | 483 | 2.8 |
| ministral-3-14b | medium_009 | 2 | 1 | 14 | Rule 3 @ S2 | Given facts @ S1, Given facts @ S4, Rule 3 @ S3 | 2872 | 481 | 2.7 |
| ministral-3-14b | medium_009 | 3 | 1 | 14 | Rule 3 @ S3 | Rule 3 @ S2 | 3374 | 478 | 2.7 |
| ministral-3-14b | medium_009 | 4 | 1 | 15 | Rule 3 @ S2 | Given facts @ -, Given facts @ S2, Given facts @ S3 | 3873 | 603 | 3.4 |
| ministral-3-14b | medium_009 | 5 | 1 | 15 | none | none | 4497 | 632 | 3.6 |
| ministral-3-14b | medium_009 | 6 | 1 | UNSOLVABLE | Given facts @ -, Given facts @ B4, Given facts @ B6, Given facts @ B7 (+7 more) | none | 5150 | 177 | 1.0 |
| ministral-3-14b | medium_010 | 1 | 1 | 12 | - | - | 2342 | 422 | 2.4 |
| ministral-3-14b | medium_010 | 2 | 1 | UNSOLVABLE | Given facts @ B1, Given facts @ B2, Given facts @ B3, Given facts @ B4 (+8 more) | none | 2785 | 143 | 0.8 |
| ministral-3-14b | medium_016 | 1 | 1 | 16 | - | - | 2387 | 537 | 3.0 |
| ministral-3-14b | medium_016 | 2 | 1 | UNSOLVABLE | Given facts @ B1, Given facts @ B2, Given facts @ B3, Given facts @ B6 (+4 more) | none | 2945 | 116 | 0.7 |
| ministral-3-14b | medium_020 | 1 | 1 | 10 | - | - | 2369 | 537 | 3.0 |
| ministral-3-14b | medium_020 | 2 | 1 | 19 | Rule 3 @ S4, Rule 6 @ B9 | Given facts @ S3, Given facts @ S4, Rule 4 @ S3 | 2927 | 512 | 2.9 |
| ministral-3-14b | medium_020 | 3 | 1 | 16 | Given facts @ S3, Rule 3 @ S1, Rule 4 @ S1, Rule 4 @ S3 (+2 more) | Given facts @ S2, Rule 3 @ S2, Rule 4 @ S2, Rule 6 @ B3 (+1 more) | 3460 | 543 | 3.0 |
| ministral-3-14b | medium_020 | 4 | 1 | UNSOLVABLE | Given facts @ S2, Given facts @ S4, Rule 3 @ S2, Rule 3 @ S3 (+4 more) | none | 4024 | 165 | 0.9 |
| ministral-3-14b | hard_016 | 1 | 1 | 12 | - | - | 2502 | 598 | 3.3 |
| ministral-3-14b | hard_016 | 2 | 1 | UNSOLVABLE | Given facts @ B1, Given facts @ B10, Given facts @ B11, Given facts @ B5 (+8 more) | none | 3121 | 110 | 0.6 |
| ministral-3-14b | hard_018 | 1 | 1 | 35 | - | - | 2566 | 725 | 4.1 |
| ministral-3-14b | hard_018 | 2 | 1 | 21 | Rule 3 @ S1, Rule 3 @ S2, Rule 3 @ S4, Rule 4 @ S1 (+2 more) | Given facts @ S6, Rule 4 @ S6 | 3312 | 684 | 3.8 |
| ministral-3-14b | hard_018 | 3 | 1 | UNSOLVABLE | Given facts @ B1, Given facts @ B11, Given facts @ B12, Given facts @ B13 (+11 more) | none | 4017 | 103 | 0.6 |
| ministral-3-14b | hard_019 | 1 | 0 | 1 | - | - | 2516 | 799 | 4.4 |
| ministral-3-14b | hard_019 | 2 | 0 | 1 | none | none | 3336 | 698 | 3.9 |
| ministral-3-14b | hard_019 | 3 | 0 | 1 | none | none | 4055 | 614 | 3.5 |
| ministral-3-14b | hard_019 | 4 | 0 | 1 | none | none | 4690 | 684 | 3.9 |
| ministral-3-14b | hard_019 | 5 | 0 | 1 | none | none | 5395 | 789 | 4.7 |
| ministral-3-14b | hard_019 | 6 | 0 | 1 | none | none | 6205 | 1506 | 8.6 |
| ministral-3-14b | hard_019 | 7 | 0 | 1 | none | none | 7732 | 972 | 5.5 |
| ministral-3-14b | hard_019 | 8 | 0 | 1 | none | none | 8725 | 866 | 5.0 |
| ministral-3-14b | hard_019 | 9 | 0 | 1 | none | none | 9612 | 853 | 4.9 |
| ministral-3-14b | hard_019 | 10 | 0 | 1 | none | none | 10486 | 911 | 5.3 |
| ministral-3-14b | hard_020 | 1 | 0 | 1 | - | - | 2556 | 765 | 4.3 |
| ministral-3-14b | hard_020 | 2 | 1 | UNSOLVABLE | Turtle syntax @ - | none | 3342 | 56 | 0.3 |
| qwen3.6-36b | easy_005 | 1 | 1 | 2 | - | - | 2048 | 201 | 1.1 |
| qwen3.6-36b | easy_005 | 2 | 0 | 1 | Rule 3 @ S3 | Turtle syntax @ - | 2276 | 4639 | 24.1 |
| qwen3.6-36b | easy_005 | 3 | 0 | 1 | none | none | 6943 | 5 | 0.2 |
| qwen3.6-36b | easy_005 | 4 | 0 | 1 | none | none | 6976 | 644 | 3.5 |
| qwen3.6-36b | easy_005 | 5 | 0 | 1 | none | none | 7648 | 513 | 2.8 |
| qwen3.6-36b | easy_005 | 6 | 0 | 1 | none | none | 8189 | 313 | 1.8 |
| qwen3.6-36b | easy_005 | 7 | 0 | 1 | none | none | 8530 | 509 | 2.8 |
| qwen3.6-36b | easy_005 | 8 | 0 | 1 | none | none | 9067 | 599 | 3.3 |
| qwen3.6-36b | easy_005 | 9 | 0 | 1 | none | none | 9694 | 314 | 1.8 |
| qwen3.6-36b | easy_005 | 10 | 0 | 1 | none | none | 10036 | 552 | 3.0 |
| qwen3.6-36b | easy_009 | 1 | 1 | 1 | - | - | 2056 | 236 | 1.3 |
| qwen3.6-36b | easy_009 | 2 | 1 | 0 | Rule 3 @ S2 | none | 2320 | 1262 | 6.6 |
| qwen3.6-36b | easy_010 | 1 | 1 | 2 | - | - | 2063 | 275 | 1.5 |
| qwen3.6-36b | easy_010 | 2 | 1 | 2 | none | none | 2366 | 275 | 1.5 |
| qwen3.6-36b | easy_010 | 3 | 1 | 2 | Rule 3 @ S1 | Rule 3 @ S3, Rule 4 @ S2 | 2669 | 275 | 1.5 |
| qwen3.6-36b | easy_010 | 4 | 1 | 2 | Rule 3 @ S3, Rule 4 @ S2 | Rule 3 @ S1 | 2972 | 275 | 1.5 |
| qwen3.6-36b | easy_010 | 5 | 1 | 1 | Rule 3 @ S1 | Given facts @ S1 | 3275 | 275 | 1.5 |
| qwen3.6-36b | easy_020 | 1 | 1 | 15 | - | - | 2069 | 304 | 1.7 |
| qwen3.6-36b | easy_020 | 2 | 1 | 15 | none | none | 2401 | 304 | 1.7 |
| qwen3.6-36b | easy_020 | 3 | 1 | 15 | none | none | 2733 | 304 | 1.7 |
| qwen3.6-36b | easy_020 | 4 | 1 | 8 | Rule 4 @ S3 | none | 3065 | 304 | 1.7 |
| qwen3.6-36b | easy_020 | 5 | 1 | 8 | none | none | 3397 | 304 | 1.7 |
| qwen3.6-36b | easy_020 | 6 | 1 | 8 | none | none | 3729 | 304 | 1.7 |
| qwen3.6-36b | easy_020 | 7 | 1 | 8 | none | none | 4061 | 304 | 1.7 |
| qwen3.6-36b | easy_020 | 8 | 1 | 8 | none | none | 4393 | 304 | 1.7 |
| qwen3.6-36b | easy_020 | 9 | 1 | 8 | none | none | 4725 | 304 | 1.7 |
| qwen3.6-36b | easy_020 | 10 | 1 | 8 | none | none | 5057 | 304 | 1.7 |
| qwen3.6-36b | medium_009 | 1 | 1 | 2 | - | - | 2447 | 570 | 3.0 |
| qwen3.6-36b | medium_009 | 2 | 1 | 0 | Rule 3 @ S1 | none | 3045 | 7180 | 37.6 |
| qwen3.6-36b | medium_010 | 1 | 1 | 9 | - | - | 2422 | 457 | 2.4 |
| qwen3.6-36b | medium_010 | 2 | 1 | 9 | none | none | 2907 | 457 | 2.5 |
| qwen3.6-36b | medium_010 | 3 | 0 | 1 | Given facts @ -, Given facts @ S1, Given facts @ S2, Given facts @ S3 (+3 more) | Turtle syntax @ - | 3392 | 3641 | 19.0 |
| qwen3.6-36b | medium_010 | 4 | 1 | UNSOLVABLE | Turtle syntax @ - | none | 7061 | 3451 | 18.3 |
| qwen3.6-36b | medium_016 | 1 | 0 | 1 | - | - | 2466 | 1336 | 6.9 |
| qwen3.6-36b | medium_016 | 2 | 0 | 1 | none | none | 3830 | 1336 | 7.0 |
| qwen3.6-36b | medium_016 | 3 | 0 | 1 | none | none | 5194 | 535 | 3.0 |
| qwen3.6-36b | medium_016 | 4 | 0 | 1 | none | none | 5757 | 769 | 4.2 |
| qwen3.6-36b | medium_016 | 5 | 0 | 1 | none | none | 6554 | 242 | 1.4 |
| qwen3.6-36b | medium_016 | 6 | 0 | 1 | none | none | 6824 | 472 | 2.6 |
| qwen3.6-36b | medium_016 | 7 | 0 | 1 | none | none | 7324 | 375 | 2.1 |
| qwen3.6-36b | medium_016 | 8 | 0 | 1 | none | none | 7727 | 237 | 1.4 |
| qwen3.6-36b | medium_016 | 9 | 0 | 1 | none | none | 7992 | 462 | 2.5 |
| qwen3.6-36b | medium_016 | 10 | 0 | 1 | none | none | 8482 | 441 | 2.5 |
| qwen3.6-36b | medium_020 | 1 | 0 | 1 | - | - | 2449 | 6 | 0.2 |
| qwen3.6-36b | medium_020 | 2 | 0 | 1 | none | none | 2483 | 5 | 0.1 |
| qwen3.6-36b | medium_020 | 3 | 0 | 1 | none | none | 2516 | 6 | 0.1 |
| qwen3.6-36b | medium_020 | 4 | 0 | 1 | none | none | 2550 | 6 | 0.1 |
| qwen3.6-36b | medium_020 | 5 | 0 | 1 | none | none | 2584 | 344 | 1.8 |
| qwen3.6-36b | medium_020 | 6 | 0 | 1 | none | none | 2956 | 6 | 0.1 |
| qwen3.6-36b | medium_020 | 7 | 0 | 1 | none | none | 2990 | 6 | 0.1 |
| qwen3.6-36b | medium_020 | 8 | 0 | 1 | none | none | 3024 | 6 | 0.1 |
| qwen3.6-36b | medium_020 | 9 | 0 | 1 | none | none | 3058 | 6 | 0.1 |
| qwen3.6-36b | medium_020 | 10 | 0 | 1 | none | none | 3092 | 6 | 0.1 |
| qwen3.6-36b | hard_016 | 1 | 1 | 14 | - | - | 2582 | 610 | 3.2 |
| qwen3.6-36b | hard_016 | 2 | 1 | 0 | Given facts @ B1, Rule 3 @ S1, Rule 3 @ S3, Rule 4 @ S1 (+5 more) | none | 3220 | 4262 | 22.3 |
| qwen3.6-36b | hard_018 | 1 | 1 | 0 | - | - | 2645 | 6259 | 32.6 |
| qwen3.6-36b | hard_019 | 1 | 0 | 1 | - | - | 2594 | 2113 | 11.0 |
| qwen3.6-36b | hard_019 | 2 | 1 | UNSOLVABLE | Turtle syntax @ - | none | 4735 | 5 | 0.2 |
| qwen3.6-36b | hard_020 | 1 | 1 | 16 | - | - | 2635 | 891 | 4.7 |
| qwen3.6-36b | hard_020 | 2 | 0 | 1 | Given facts @ -, Given facts @ S1, Given facts @ S2, Given facts @ S3 (+9 more) | Turtle syntax @ - | 3554 | 4862 | 25.4 |
| qwen3.6-36b | hard_020 | 3 | 0 | 1 | none | none | 8444 | 247 | 1.5 |
| qwen3.6-36b | hard_020 | 4 | 0 | 1 | none | none | 8719 | 247 | 1.4 |
| qwen3.6-36b | hard_020 | 5 | 0 | 1 | none | none | 8994 | 820 | 4.5 |
| qwen3.6-36b | hard_020 | 6 | 0 | 1 | none | none | 9842 | 94 | 0.6 |
| qwen3.6-36b | hard_020 | 7 | 0 | 1 | none | none | 9964 | 175 | 1.1 |
| qwen3.6-36b | hard_020 | 8 | 0 | 1 | none | none | 10167 | 440 | 2.5 |
| qwen3.6-36b | hard_020 | 9 | 0 | 1 | none | none | 10635 | 235 | 1.4 |
| qwen3.6-36b | hard_020 | 10 | 0 | 1 | none | none | 10898 | 252 | 1.4 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| qwen3.8-flash-next | easy_005 | 1 | 7.7 | 7.7 |
| qwen3.8-flash-next | easy_009 | 1 | 5.9 | 6.1 |
| qwen3.8-flash-next | easy_010 | 1 | 4.1 | 4.4 |
| qwen3.8-flash-next | easy_020 | 1 | 4.1 | 4.1 |
| qwen3.8-flash-next | medium_009 | 1 | 16.5 | 17.2 |
| qwen3.8-flash-next | medium_010 | 1 | 13.0 | 13.5 |
| qwen3.8-flash-next | medium_016 | 1 | 4.0 | 4.0 |
| qwen3.8-flash-next | medium_020 | 1 | 4.8 | 4.8 |
| qwen3.8-flash-next | hard_016 | 6 | 99.0 | 100.1 |
| qwen3.8-flash-next | hard_018 | 4 | 66.4 | 67.3 |
| qwen3.8-flash-next | hard_019 | 1 | 9.8 | 9.8 |
| qwen3.8-flash-next | hard_020 | 1 | 14.0 | 14.0 |
| ministral-3-14b | easy_005 | 3 | 4.0 | 4.6 |
| ministral-3-14b | easy_009 | 5 | 6.0 | 7.0 |
| ministral-3-14b | easy_010 | 3 | 12.6 | 12.9 |
| ministral-3-14b | easy_020 | 2 | 2.4 | 2.7 |
| ministral-3-14b | medium_009 | 6 | 16.1 | 18.1 |
| ministral-3-14b | medium_010 | 2 | 3.2 | 3.6 |
| ministral-3-14b | medium_016 | 2 | 3.7 | 4.7 |
| ministral-3-14b | medium_020 | 4 | 9.8 | 11.0 |
| ministral-3-14b | hard_016 | 2 | 4.0 | 4.4 |
| ministral-3-14b | hard_018 | 3 | 8.5 | 9.9 |
| ministral-3-14b | hard_019 | 10 | 49.6 | 50.4 |
| ministral-3-14b | hard_020 | 2 | 4.6 | 4.7 |
| qwen3.6-36b | easy_005 | 10 | 44.4 | 44.9 |
| qwen3.6-36b | easy_009 | 2 | 7.9 | 8.4 |
| qwen3.6-36b | easy_010 | 5 | 7.6 | 8.8 |
| qwen3.6-36b | easy_020 | 10 | 16.8 | 20.4 |
| qwen3.6-36b | medium_009 | 2 | 40.6 | 41.6 |
| qwen3.6-36b | medium_010 | 4 | 42.2 | 42.9 |
| qwen3.6-36b | medium_016 | 10 | 33.5 | 33.8 |
| qwen3.6-36b | medium_020 | 10 | 2.9 | 3.1 |
| qwen3.6-36b | hard_016 | 2 | 25.5 | 26.9 |
| qwen3.6-36b | hard_018 | 1 | 32.6 | 33.2 |
| qwen3.6-36b | hard_019 | 2 | 11.2 | 11.2 |
| qwen3.6-36b | hard_020 | 10 | 44.4 | 45.4 |
