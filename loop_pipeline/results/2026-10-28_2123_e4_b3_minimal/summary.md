# Experiment 2026-10-28_2123_e4_b3_minimal

- **started**: 2026-10-28T21:23:33+01:00
- **wall-clock seconds**: 2631.1
- **finished**: 2026-10-28T22:07:25+01:00
- **max_rounds**: 10
- **temperature**: 0.7
- **feedback_mode**: minimal
- **precheck**: False
- **case_ids**: ['easy_009', 'easy_010', 'easy_005', 'easy_020', 'medium_009', 'medium_010', 'medium_016', 'medium_020', 'hard_016', 'hard_018', 'hard_019', 'hard_020']

## 1. Outcome per case (rN = rounds used)

| model | easy_005 (unsolv) | easy_009 (solv) | easy_010 (solv) | easy_020 (unsolv) | medium_009 (solv) | medium_010 (solv) | medium_016 (unsolv) | medium_020 (unsolv) | hard_016 (solv) | hard_018 (solv) | hard_019 (unsolv) | hard_020 (unsolv) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-flash-next | UNSOLVABLE ok (r1) | solved (r1) | solved (r1) | UNSOLVABLE ok (r1) | solved (r1) | solved (r1) | UNSOLVABLE ok (r1) | UNSOLVABLE ok (r1) | solved (r1) | solved (r4) | UNSOLVABLE ok (r1) | UNSOLVABLE ok (r1) |
| ministral-3-14b | UNSOLVABLE ok (r3) | UNSOLVABLE wrong (r4) | UNSOLVABLE wrong (r5) | UNSOLVABLE ok (r2) | UNSOLVABLE wrong (r6) | UNSOLVABLE wrong (r8) | UNSOLVABLE ok (r3) | UNSOLVABLE ok (r2) | UNSOLVABLE wrong (r4) | UNSOLVABLE wrong (r2) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r3) |
| qwen3.6-36b | failed (r10) | failed (r10) | solved (r1) | failed (r10) | solved (r2) | solved (r2) | failed (r10) | UNSOLVABLE ok (r1) | failed (r10) | solved (r2) | UNSOLVABLE ok (r2) | failed (r9) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-flash-next | 6/6 | 0 | 5 | 1.5 | 6/6 | 0 | 15/15 | 40470 | 5179 | 193 | 190 | 15.9 | 12.7 |
| ministral-3-14b | 0/6 | 6 | 0 | - | 6/6 | 6 | 42/44 | 15522 | 3466 | 100 | 87 | 7.3 | 2.0 |
| qwen3.6-36b | 4/6 | 2 | 1 | 1.8 | 2/6 | 0 | 46/69 | 53749 | 5469 | 306 | 288 | 24.0 | 4.2 |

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
| qwen3.8-flash-next | hard_016 | 0 | - |
| qwen3.8-flash-next | hard_018 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 0 (-1/+0) | Given facts x3 |
| qwen3.8-flash-next | hard_019 | UNSOLVABLE | - |
| qwen3.8-flash-next | hard_020 | UNSOLVABLE | - |
| ministral-3-14b | easy_005 | 1 -> 1 (-0/+0) -> UNSOLVABLE (-1/+0) | Rule 4 x2 |
| ministral-3-14b | easy_009 | 13 -> 12 (-1/+1) -> 13 (-1/+1) -> UNSOLVABLE (-10/+0) | Given facts x21, Rule 4 x12, Rule 3 x5 |
| ministral-3-14b | easy_010 | 1 -> 2 (-1/+1) -> 6 (-1/+6) -> 4 (-4/+1) -> UNSOLVABLE (-3/+0) | Given facts x7, Rule 3 x4, Rule 4 x2 |
| ministral-3-14b | easy_020 | 8 -> UNSOLVABLE (-1/+0) | Rule 3 x8 |
| ministral-3-14b | medium_009 | 15 -> 14 (-3/+2) -> 14 (-0/+1) -> 1 (-10/+1) -> 16 (-1/+10) -> UNSOLVABLE (-10/+0) | Rule 3 x28, Given facts x26, Rule 4 x5 |
| ministral-3-14b | medium_010 | 3 -> 12 (-0/+10) -> 11 (-2/+0) -> 9 (-1/+0) -> 1 (-9/+1) -> 8 (-1/+8) -> 8 (-0/+0) -> UNSOLVABLE (-8/+0) | Given facts x44, Rule 3 x6, Rule 4 x1 |
| ministral-3-14b | medium_016 | 18 -> 16 (-2/+2) -> UNSOLVABLE (-11/+0) | Given facts x24, Rule 7 x5, Rule 3 x4 |
| ministral-3-14b | medium_020 | 10 -> UNSOLVABLE (-5/+0) | Rule 3 x7, Given facts x3 |
| ministral-3-14b | hard_016 | 16 -> 15 (-2/+4) -> 15 (-0/+0) -> UNSOLVABLE (-13/+0) | Given facts x33, Rule 9 x6, Rule 3 x4 |
| ministral-3-14b | hard_018 | 17 -> UNSOLVABLE (-12/+0) | Given facts x14, Rule 7 x2, Rule 3 x1 |
| ministral-3-14b | hard_019 | 10 -> UNSOLVABLE (-7/+0) | Given facts x5, Rule 3 x4, Rule 4 x1 |
| ministral-3-14b | hard_020 | 47 -> 43 (-10/+6) -> UNSOLVABLE (-22/+0) | Given facts x30, Rule 3 x27, Rule 7 x16 |
| qwen3.6-36b | easy_005 | 2 -> 2 (-0/+0) -> 4 (-0/+0) -> 4 (-0/+0) -> 4 (-0/+0) -> 4 (-0/+0) -> 4 (-0/+0) -> 4 (-0/+0) -> 4 (-0/+0) -> 4 (-0/+0) | Rule 3 x36 |
| qwen3.6-36b | easy_009 | 8 -> 6 (-2/+0) -> 7 (-0/+1) -> 7 (-0/+0) -> 7 (-0/+0) -> 7 (-0/+0) -> 7 (-0/+0) -> 7 (-0/+0) -> 8 (-0/+1) -> 7 (-1/+0) | Given facts x60, Rule 3 x11 |
| qwen3.6-36b | easy_010 | 0 | - |
| qwen3.6-36b | easy_020 | 8 -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) | Rule 3 x80 |
| qwen3.6-36b | medium_009 | 1 -> 0 (-1/+0) | Turtle syntax x1 |
| qwen3.6-36b | medium_010 | 8 -> 0 (-7/+0) | Given facts x5, Rule 3 x2, Rule 4 x1 |
| qwen3.6-36b | medium_016 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x10 |
| qwen3.6-36b | medium_020 | UNSOLVABLE | - |
| qwen3.6-36b | hard_016 | 5 -> 5 (-0/+0) -> 5 (-0/+0) -> 5 (-0/+0) -> 1 (-5/+1) -> 4 (-1/+4) -> 4 (-0/+0) -> 4 (-0/+0) -> 1 (-3/+0) -> 1 (-0/+0) | Rule 9 x30, Rule 4 x4, Turtle syntax x1 |
| qwen3.6-36b | hard_018 | 1 -> 0 (-1/+0) | Turtle syntax x1 |
| qwen3.6-36b | hard_019 | 1 -> UNSOLVABLE (-1/+0) | Turtle syntax x1 |
| qwen3.6-36b | hard_020 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x9 |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-flash-next | easy_005 | 1 | 1 | UNSOLVABLE | - | - | 2084 | 1435 | 8.5 |
| qwen3.8-flash-next | easy_009 | 1 | 1 | 0 | - | - | 2092 | 1283 | 6.6 |
| qwen3.8-flash-next | easy_010 | 1 | 1 | 0 | - | - | 2099 | 1107 | 5.7 |
| qwen3.8-flash-next | easy_020 | 1 | 1 | UNSOLVABLE | - | - | 2105 | 1982 | 11.4 |
| qwen3.8-flash-next | medium_009 | 1 | 1 | 0 | - | - | 2483 | 4020 | 20.5 |
| qwen3.8-flash-next | medium_010 | 1 | 1 | 0 | - | - | 2458 | 3569 | 18.1 |
| qwen3.8-flash-next | medium_016 | 1 | 1 | UNSOLVABLE | - | - | 2502 | 1393 | 7.7 |
| qwen3.8-flash-next | medium_020 | 1 | 1 | UNSOLVABLE | - | - | 2485 | 742 | 4.0 |
| qwen3.8-flash-next | hard_016 | 1 | 1 | 0 | - | - | 2618 | 4081 | 16.7 |
| qwen3.8-flash-next | hard_018 | 1 | 1 | 1 | - | - | 2681 | 4096 | 18.6 |
| qwen3.8-flash-next | hard_018 | 2 | 1 | 1 | none | none | 2725 | 4096 | 17.6 |
| qwen3.8-flash-next | hard_018 | 3 | 1 | 1 | none | none | 2769 | 4096 | 18.5 |
| qwen3.8-flash-next | hard_018 | 4 | 1 | 0 | Given facts @ - | none | 2813 | 3557 | 12.8 |
| qwen3.8-flash-next | hard_019 | 1 | 1 | UNSOLVABLE | - | - | 2630 | 2032 | 9.5 |
| qwen3.8-flash-next | hard_020 | 1 | 1 | UNSOLVABLE | - | - | 2671 | 2981 | 14.0 |
| ministral-3-14b | easy_005 | 1 | 1 | 1 | - | - | 1994 | 243 | 1.4 |
| ministral-3-14b | easy_005 | 2 | 1 | 1 | none | none | 2258 | 243 | 1.4 |
| ministral-3-14b | easy_005 | 3 | 1 | UNSOLVABLE | Rule 4 @ S2 | none | 2522 | 37 | 0.2 |
| ministral-3-14b | easy_009 | 1 | 1 | 13 | - | - | 2002 | 225 | 1.3 |
| ministral-3-14b | easy_009 | 2 | 1 | 12 | Rule 3 @ S4 | Rule 3 @ S2 | 2244 | 221 | 1.2 |
| ministral-3-14b | easy_009 | 3 | 1 | 13 | Rule 3 @ S2 | Rule 3 @ S4 | 2486 | 221 | 1.2 |
| ministral-3-14b | easy_009 | 4 | 1 | UNSOLVABLE | Given facts @ -, Given facts @ S1, Given facts @ S2, Given facts @ S3 (+6 more) | none | 2728 | 53 | 0.3 |
| ministral-3-14b | easy_010 | 1 | 1 | 1 | - | - | 2009 | 285 | 1.6 |
| ministral-3-14b | easy_010 | 2 | 1 | 2 | Rule 4 @ S4 | Rule 3 @ S1 | 2315 | 285 | 1.6 |
| ministral-3-14b | easy_010 | 3 | 1 | 6 | Rule 3 @ S1 | Given facts @ -, Given facts @ S1, Given facts @ S2, Given facts @ S3 (+2 more) | 2621 | 309 | 1.7 |
| ministral-3-14b | easy_010 | 4 | 1 | 4 | Given facts @ -, Given facts @ S1, Given facts @ S3, Rule 4 @ ShelfPhysics | Rule 3 @ S3 | 2951 | 270 | 1.5 |
| ministral-3-14b | easy_010 | 5 | 1 | UNSOLVABLE | Given facts @ S2, Given facts @ S4, Rule 3 @ S3 | none | 3242 | 60 | 0.4 |
| ministral-3-14b | easy_020 | 1 | 1 | 8 | - | - | 2015 | 292 | 1.6 |
| ministral-3-14b | easy_020 | 2 | 1 | UNSOLVABLE | Rule 3 @ S3 | none | 2328 | 78 | 0.5 |
| ministral-3-14b | medium_009 | 1 | 1 | 15 | - | - | 2368 | 513 | 3.0 |
| ministral-3-14b | medium_009 | 2 | 1 | 14 | Rule 3 @ S3, Rule 4 @ S2, Rule 4 @ S4 | Given facts @ S2, Rule 4 @ S1 | 2902 | 506 | 2.8 |
| ministral-3-14b | medium_009 | 3 | 1 | 14 | none | Given facts @ S1 | 3429 | 492 | 2.8 |
| ministral-3-14b | medium_009 | 4 | 0 | 1 | Given facts @ B4, Given facts @ B6, Given facts @ B7, Given facts @ B8 (+6 more) | Turtle syntax @ - | 3942 | 746 | 4.2 |
| ministral-3-14b | medium_009 | 5 | 1 | 16 | Turtle syntax @ - | Given facts @ B4, Given facts @ B6, Given facts @ B7, Given facts @ B8 (+6 more) | 4709 | 485 | 2.7 |
| ministral-3-14b | medium_009 | 6 | 1 | UNSOLVABLE | Given facts @ B4, Given facts @ B6, Given facts @ B7, Given facts @ B8 (+6 more) | none | 5215 | 193 | 1.1 |
| ministral-3-14b | medium_010 | 1 | 1 | 3 | - | - | 2342 | 464 | 2.6 |
| ministral-3-14b | medium_010 | 2 | 1 | 12 | none | Given facts @ B1, Given facts @ B2, Given facts @ B3, Given facts @ B4 (+6 more) | 2827 | 476 | 2.7 |
| ministral-3-14b | medium_010 | 3 | 1 | 11 | Rule 3 @ S1, Rule 4 @ S1 | none | 3324 | 683 | 3.8 |
| ministral-3-14b | medium_010 | 4 | 1 | 9 | Rule 3 @ S3 | none | 4028 | 418 | 2.4 |
| ministral-3-14b | medium_010 | 5 | 0 | 1 | Given facts @ B1, Given facts @ B2, Given facts @ B3, Given facts @ B4 (+5 more) | Turtle syntax @ - | 4467 | 258 | 1.5 |
| ministral-3-14b | medium_010 | 6 | 1 | 8 | Turtle syntax @ - | Given facts @ -, Given facts @ B1, Given facts @ B2, Given facts @ B3 (+4 more) | 4746 | 402 | 2.3 |
| ministral-3-14b | medium_010 | 7 | 1 | 8 | none | none | 5169 | 564 | 3.2 |
| ministral-3-14b | medium_010 | 8 | 1 | UNSOLVABLE | Given facts @ -, Given facts @ B1, Given facts @ B2, Given facts @ B3 (+4 more) | none | 5754 | 324 | 1.9 |
| ministral-3-14b | medium_016 | 1 | 1 | 18 | - | - | 2387 | 475 | 2.6 |
| ministral-3-14b | medium_016 | 2 | 1 | 16 | Given facts @ S5, Rule 4 @ S5 | Given facts @ S3, Rule 7 @ Series2 | 2883 | 498 | 2.8 |
| ministral-3-14b | medium_016 | 3 | 1 | UNSOLVABLE | Given facts @ B1, Given facts @ B2, Given facts @ B3, Given facts @ B4 (+7 more) | none | 3402 | 129 | 0.8 |
| ministral-3-14b | medium_020 | 1 | 1 | 10 | - | - | 2369 | 466 | 2.6 |
| ministral-3-14b | medium_020 | 2 | 1 | UNSOLVABLE | Given facts @ B1, Given facts @ B9, Rule 3 @ S2, Rule 3 @ S3 (+1 more) | none | 2856 | 63 | 0.4 |
| ministral-3-14b | hard_016 | 1 | 1 | 16 | - | - | 2502 | 474 | 2.6 |
| ministral-3-14b | hard_016 | 2 | 1 | 15 | Rule 3 @ S3, Rule 4 @ S3 | Rule 4 @ S4, Rule 9 @ Genetics, Rule 9 @ MolecularBiology, Rule 9 @ OrganicChemistry | 2997 | 425 | 2.4 |
| ministral-3-14b | hard_016 | 3 | 1 | 15 | none | none | 3443 | 425 | 2.4 |
| ministral-3-14b | hard_016 | 4 | 1 | UNSOLVABLE | Given facts @ B1, Given facts @ B10, Given facts @ B11, Given facts @ B2 (+9 more) | none | 3889 | 122 | 0.7 |
| ministral-3-14b | hard_018 | 1 | 1 | 17 | - | - | 2566 | 622 | 3.5 |
| ministral-3-14b | hard_018 | 2 | 1 | UNSOLVABLE | Given facts @ B1, Given facts @ B11, Given facts @ B12, Given facts @ B13 (+8 more) | none | 3209 | 300 | 1.7 |
| ministral-3-14b | hard_019 | 1 | 1 | 10 | - | - | 2516 | 678 | 3.8 |
| ministral-3-14b | hard_019 | 2 | 1 | UNSOLVABLE | Given facts @ B1, Given facts @ B10, Given facts @ B11, Given facts @ B5 (+3 more) | none | 3215 | 53 | 0.3 |
| ministral-3-14b | hard_020 | 1 | 1 | 47 | - | - | 2556 | 701 | 3.9 |
| ministral-3-14b | hard_020 | 2 | 1 | 43 | Rule 3 @ S4, Rule 4 @ S4, Rule 7 @ S4, Rule 7 @ Series2 (+6 more) | Rule 3 @ S6, Rule 4 @ S6, Rule 6 @ B4, Rule 7 @ S2 (+2 more) | 3278 | 659 | 3.7 |
| ministral-3-14b | hard_020 | 3 | 1 | UNSOLVABLE | Given facts @ B1, Given facts @ B10, Given facts @ B11, Given facts @ B12 (+18 more) | none | 3958 | 86 | 0.5 |
| qwen3.6-36b | easy_005 | 1 | 1 | 2 | - | - | 2048 | 231 | 1.3 |
| qwen3.6-36b | easy_005 | 2 | 1 | 2 | none | none | 2306 | 230 | 1.2 |
| qwen3.6-36b | easy_005 | 3 | 1 | 4 | none | none | 2564 | 230 | 1.2 |
| qwen3.6-36b | easy_005 | 4 | 1 | 4 | none | none | 2822 | 230 | 1.3 |
| qwen3.6-36b | easy_005 | 5 | 1 | 4 | none | none | 3080 | 230 | 1.4 |
| qwen3.6-36b | easy_005 | 6 | 1 | 4 | none | none | 3338 | 230 | 1.3 |
| qwen3.6-36b | easy_005 | 7 | 1 | 4 | none | none | 3596 | 230 | 1.3 |
| qwen3.6-36b | easy_005 | 8 | 1 | 4 | none | none | 3854 | 230 | 1.3 |
| qwen3.6-36b | easy_005 | 9 | 1 | 4 | none | none | 4112 | 230 | 1.3 |
| qwen3.6-36b | easy_005 | 10 | 1 | 4 | none | none | 4370 | 230 | 1.3 |
| qwen3.6-36b | easy_009 | 1 | 1 | 8 | - | - | 2056 | 267 | 1.5 |
| qwen3.6-36b | easy_009 | 2 | 1 | 6 | Rule 3 @ S2, Rule 3 @ S4 | none | 2350 | 266 | 1.5 |
| qwen3.6-36b | easy_009 | 3 | 1 | 7 | none | Rule 3 @ S2 | 2644 | 266 | 1.5 |
| qwen3.6-36b | easy_009 | 4 | 1 | 7 | none | none | 2938 | 266 | 1.5 |
| qwen3.6-36b | easy_009 | 5 | 1 | 7 | none | none | 3232 | 266 | 1.5 |
| qwen3.6-36b | easy_009 | 6 | 1 | 7 | none | none | 3526 | 266 | 1.5 |
| qwen3.6-36b | easy_009 | 7 | 1 | 7 | none | none | 3820 | 266 | 1.5 |
| qwen3.6-36b | easy_009 | 8 | 1 | 7 | none | none | 4114 | 266 | 1.6 |
| qwen3.6-36b | easy_009 | 9 | 1 | 8 | none | Rule 3 @ S4 | 4408 | 266 | 1.5 |
| qwen3.6-36b | easy_009 | 10 | 1 | 7 | Rule 3 @ S4 | none | 4702 | 266 | 1.4 |
| qwen3.6-36b | easy_010 | 1 | 1 | 0 | - | - | 2063 | 282 | 1.6 |
| qwen3.6-36b | easy_020 | 1 | 1 | 8 | - | - | 2069 | 304 | 1.7 |
| qwen3.6-36b | easy_020 | 2 | 1 | 8 | none | none | 2401 | 304 | 1.6 |
| qwen3.6-36b | easy_020 | 3 | 1 | 8 | none | none | 2733 | 304 | 1.7 |
| qwen3.6-36b | easy_020 | 4 | 1 | 8 | none | none | 3065 | 304 | 1.7 |
| qwen3.6-36b | easy_020 | 5 | 1 | 8 | none | none | 3397 | 304 | 1.7 |
| qwen3.6-36b | easy_020 | 6 | 1 | 8 | none | none | 3729 | 304 | 1.7 |
| qwen3.6-36b | easy_020 | 7 | 1 | 8 | none | none | 4061 | 304 | 1.7 |
| qwen3.6-36b | easy_020 | 8 | 1 | 8 | none | none | 4393 | 304 | 1.6 |
| qwen3.6-36b | easy_020 | 9 | 1 | 8 | none | none | 4725 | 304 | 1.7 |
| qwen3.6-36b | easy_020 | 10 | 1 | 8 | none | none | 5057 | 304 | 1.7 |
| qwen3.6-36b | medium_009 | 1 | 0 | 1 | - | - | 2447 | 560 | 3.0 |
| qwen3.6-36b | medium_009 | 2 | 1 | 0 | Turtle syntax @ - | none | 3035 | 3188 | 16.7 |
| qwen3.6-36b | medium_010 | 1 | 1 | 8 | - | - | 2422 | 445 | 2.4 |
| qwen3.6-36b | medium_010 | 2 | 1 | 0 | Given facts @ -, Given facts @ S1, Given facts @ S2, Given facts @ S3 (+3 more) | none | 2895 | 5563 | 29.0 |
| qwen3.6-36b | medium_016 | 1 | 0 | 1 | - | - | 2466 | 6 | 0.1 |
| qwen3.6-36b | medium_016 | 2 | 0 | 1 | none | none | 2500 | 6 | 0.1 |
| qwen3.6-36b | medium_016 | 3 | 0 | 1 | none | none | 2534 | 6 | 0.1 |
| qwen3.6-36b | medium_016 | 4 | 0 | 1 | none | none | 2568 | 6 | 0.1 |
| qwen3.6-36b | medium_016 | 5 | 0 | 1 | none | none | 2602 | 1339 | 6.9 |
| qwen3.6-36b | medium_016 | 6 | 0 | 1 | none | none | 3969 | 92 | 0.6 |
| qwen3.6-36b | medium_016 | 7 | 0 | 1 | none | none | 4089 | 111 | 0.7 |
| qwen3.6-36b | medium_016 | 8 | 0 | 1 | none | none | 4228 | 139 | 0.9 |
| qwen3.6-36b | medium_016 | 9 | 0 | 1 | none | none | 4395 | 190 | 1.1 |
| qwen3.6-36b | medium_016 | 10 | 0 | 1 | none | none | 4613 | 104 | 0.6 |
| qwen3.6-36b | medium_020 | 1 | 1 | UNSOLVABLE | - | - | 2449 | 5 | 0.1 |
| qwen3.6-36b | hard_016 | 1 | 1 | 5 | - | - | 2582 | 693 | 3.6 |
| qwen3.6-36b | hard_016 | 2 | 1 | 5 | none | none | 3302 | 692 | 3.7 |
| qwen3.6-36b | hard_016 | 3 | 1 | 5 | none | none | 4022 | 692 | 3.7 |
| qwen3.6-36b | hard_016 | 4 | 1 | 5 | none | none | 4742 | 692 | 3.8 |
| qwen3.6-36b | hard_016 | 5 | 0 | 1 | Rule 4 @ S1, Rule 9 @ Chemistry, Rule 9 @ Genetics, Rule 9 @ MolecularBiology (+1 more) | Turtle syntax @ - | 5462 | 5331 | 28.1 |
| qwen3.6-36b | hard_016 | 6 | 1 | 4 | Turtle syntax @ - | Rule 9 @ Chemistry, Rule 9 @ Genetics, Rule 9 @ MolecularBiology, Rule 9 @ OrganicChemistry | 10821 | 692 | 3.9 |
| qwen3.6-36b | hard_016 | 7 | 1 | 4 | none | none | 11541 | 692 | 3.8 |
| qwen3.6-36b | hard_016 | 8 | 1 | 4 | none | none | 12261 | 692 | 3.8 |
| qwen3.6-36b | hard_016 | 9 | 1 | 1 | Rule 9 @ Genetics, Rule 9 @ MolecularBiology, Rule 9 @ OrganicChemistry | none | 12981 | 765 | 4.2 |
| qwen3.6-36b | hard_016 | 10 | 1 | 1 | none | none | 13774 | 746 | 4.1 |
| qwen3.6-36b | hard_018 | 1 | 0 | 1 | - | - | 2645 | 6 | 0.1 |
| qwen3.6-36b | hard_018 | 2 | 1 | 0 | Turtle syntax @ - | none | 2679 | 5586 | 29.2 |
| qwen3.6-36b | hard_019 | 1 | 0 | 1 | - | - | 2594 | 3156 | 16.4 |
| qwen3.6-36b | hard_019 | 2 | 1 | UNSOLVABLE | Turtle syntax @ - | none | 5778 | 146 | 0.9 |
| qwen3.6-36b | hard_020 | 1 | 0 | 1 | - | - | 2635 | 1556 | 8.1 |
| qwen3.6-36b | hard_020 | 2 | 0 | 1 | none | none | 4219 | 1446 | 7.7 |
| qwen3.6-36b | hard_020 | 3 | 0 | 1 | none | none | 5693 | 1446 | 7.7 |
| qwen3.6-36b | hard_020 | 4 | 0 | 1 | none | none | 7167 | 1446 | 7.8 |
| qwen3.6-36b | hard_020 | 5 | 0 | 1 | none | none | 8641 | 1446 | 7.8 |
| qwen3.6-36b | hard_020 | 6 | 0 | 1 | none | none | 10115 | 1446 | 7.7 |
| qwen3.6-36b | hard_020 | 7 | 0 | 1 | none | none | 11589 | 1446 | 7.9 |
| qwen3.6-36b | hard_020 | 8 | 0 | 1 | none | none | 13063 | 1446 | 7.8 |
| qwen3.6-36b | hard_020 | 9 | 0 | 1 | none | none | 14537 | 1446 | 7.8 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| qwen3.8-flash-next | easy_005 | 1 | 8.5 | 8.5 |
| qwen3.8-flash-next | easy_009 | 1 | 6.6 | 6.9 |
| qwen3.8-flash-next | easy_010 | 1 | 5.7 | 6.3 |
| qwen3.8-flash-next | easy_020 | 1 | 11.4 | 11.4 |
| qwen3.8-flash-next | medium_009 | 1 | 20.5 | 20.8 |
| qwen3.8-flash-next | medium_010 | 1 | 18.1 | 18.4 |
| qwen3.8-flash-next | medium_016 | 1 | 7.7 | 7.7 |
| qwen3.8-flash-next | medium_020 | 1 | 4.0 | 4.0 |
| qwen3.8-flash-next | hard_016 | 1 | 16.7 | 17.1 |
| qwen3.8-flash-next | hard_018 | 4 | 67.6 | 68.7 |
| qwen3.8-flash-next | hard_019 | 1 | 9.5 | 9.5 |
| qwen3.8-flash-next | hard_020 | 1 | 14.0 | 14.0 |
| ministral-3-14b | easy_005 | 3 | 3.0 | 3.5 |
| ministral-3-14b | easy_009 | 4 | 4.1 | 5.6 |
| ministral-3-14b | easy_010 | 5 | 6.8 | 8.6 |
| ministral-3-14b | easy_020 | 2 | 2.1 | 2.3 |
| ministral-3-14b | medium_009 | 6 | 16.6 | 17.8 |
| ministral-3-14b | medium_010 | 8 | 20.2 | 23.1 |
| ministral-3-14b | medium_016 | 3 | 6.2 | 7.0 |
| ministral-3-14b | medium_020 | 2 | 3.0 | 3.4 |
| ministral-3-14b | hard_016 | 4 | 8.1 | 9.4 |
| ministral-3-14b | hard_018 | 2 | 5.2 | 5.6 |
| ministral-3-14b | hard_019 | 2 | 4.1 | 4.4 |
| ministral-3-14b | hard_020 | 3 | 8.1 | 9.2 |
| qwen3.6-36b | easy_005 | 10 | 12.9 | 16.3 |
| qwen3.6-36b | easy_009 | 10 | 14.9 | 18.6 |
| qwen3.6-36b | easy_010 | 1 | 1.6 | 1.9 |
| qwen3.6-36b | easy_020 | 10 | 16.8 | 19.6 |
| qwen3.6-36b | medium_009 | 2 | 19.6 | 19.9 |
| qwen3.6-36b | medium_010 | 2 | 31.4 | 32.3 |
| qwen3.6-36b | medium_016 | 10 | 11.1 | 11.4 |
| qwen3.6-36b | medium_020 | 1 | 0.1 | 0.1 |
| qwen3.6-36b | hard_016 | 10 | 62.7 | 67.7 |
| qwen3.6-36b | hard_018 | 2 | 29.3 | 30.2 |
| qwen3.6-36b | hard_019 | 2 | 17.3 | 17.4 |
| qwen3.6-36b | hard_020 | 9 | 70.2 | 70.6 |
