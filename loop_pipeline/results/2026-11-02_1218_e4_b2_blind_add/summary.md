# Experiment 2026-11-02_1218_e4_b2_blind_add

- **started**: 2026-11-02T12:18:55+01:00
- **wall-clock seconds**: 1518.4
- **finished**: 2026-11-02T12:44:14+01:00
- **max_rounds**: 10
- **temperature**: 0.7
- **feedback_mode**: blind
- **precheck**: False
- **case_ids**: ['easy_009', 'easy_010', 'easy_005', 'easy_020', 'medium_009', 'medium_010', 'medium_016', 'medium_020', 'hard_016', 'hard_018', 'hard_019', 'hard_020']

## 1. Outcome per case (rN = rounds used)

| model | easy_005 (unsolv) | easy_009 (solv) | easy_010 (solv) | easy_020 (unsolv) | medium_009 (solv) | medium_010 (solv) | medium_016 (unsolv) | medium_020 (unsolv) | hard_016 (solv) | hard_018 (solv) | hard_019 (unsolv) | hard_020 (unsolv) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| gemma4-12b | UNSOLVABLE ok (r3) | UNSOLVABLE wrong (r2) | solved (r9) | UNSOLVABLE ok (r2) | UNSOLVABLE wrong (r3) | UNSOLVABLE wrong (r2) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r2) | UNSOLVABLE wrong (r3) | UNSOLVABLE wrong (r2) | UNSOLVABLE ok (r3) | UNSOLVABLE ok (r2) |
| ministral-3-14b | failed (r10) | UNSOLVABLE wrong (r2) | UNSOLVABLE wrong (r2) | failed (r6) | UNSOLVABLE wrong (r2) | UNSOLVABLE wrong (r2) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r2) | UNSOLVABLE wrong (r2) | UNSOLVABLE wrong (r2) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r3) |
| qwen3.6-36b | failed (r10) | failed (r8) | solved (r10) | failed (r10) | failed (r10) | failed (r10) | failed (r10) | failed (r10) | solved (r10) | solved (r10) | failed (r8) | failed (r10) |
| qwen3.8-flash-next | UNSOLVABLE ok (r1) | solved (r3) | failed (r3) | UNSOLVABLE ok (r1) | solved (r10) | solved (r10) | UNSOLVABLE ok (r1) | UNSOLVABLE ok (r1) | failed (r9) | failed (r9) | UNSOLVABLE ok (r1) | UNSOLVABLE ok (r1) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| gemma4-12b | 1/6 | 5 | 0 | 9.0 | 6/6 | 5 | 29/35 | 21818 | 3746 | 230 | 225 | 18.7 | 6.4 |
| ministral-3-14b | 0/6 | 6 | 0 | - | 4/6 | 6 | 32/37 | 14040 | 3350 | 85 | 79 | 6.6 | 2.1 |
| qwen3.6-36b | 3/6 | 3 | 0 | 10.0 | 0/6 | 0 | 71/116 | 99937 | 7526 | 563 | 540 | 45.0 | 4.7 |
| qwen3.8-flash-next | 3/6 | 3 | 0 | 7.7 | 6/6 | 0 | 43/50 | 143542 | 6294 | 637 | 630 | 52.5 | 12.6 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| gemma4-12b | easy_005 | 2 -> 1 (-1/+1) -> UNSOLVABLE (-1/+0) | Rule 3 x2, Turtle syntax x1 |
| gemma4-12b | easy_009 | 2 -> UNSOLVABLE (-2/+0) | Rule 3 x2 |
| gemma4-12b | easy_010 | 2 -> 0 (-1/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) | Rule 3 x2 |
| gemma4-12b | easy_020 | 10 -> UNSOLVABLE (-3/+0) | Rule 3 x10 |
| gemma4-12b | medium_009 | 6 -> 1 (-4/+1) -> UNSOLVABLE (-1/+0) | Rule 3 x4, Given facts x2, Turtle syntax x1 |
| gemma4-12b | medium_010 | 1 -> UNSOLVABLE (-1/+0) | Turtle syntax x1 |
| gemma4-12b | medium_016 | 1 -> UNSOLVABLE (-1/+0) | Turtle syntax x1 |
| gemma4-12b | medium_020 | 12 -> UNSOLVABLE (-6/+0) | Rule 3 x7, Rule 7 x5 |
| gemma4-12b | hard_016 | 5 -> 1 (-1/+1) -> UNSOLVABLE (-1/+0) | Rule 3 x5, Turtle syntax x1 |
| gemma4-12b | hard_018 | 3 -> UNSOLVABLE (-2/+0) | Rule 3 x2, Rule 7 x1 |
| gemma4-12b | hard_019 | 3 -> 1 (-1/+1) -> UNSOLVABLE (-1/+0) | Rule 3 x3, Turtle syntax x1 |
| gemma4-12b | hard_020 | 13 -> UNSOLVABLE (-12/+0) | Given facts x7, Rule 3 x4, Rule 7 x2 |
| ministral-3-14b | easy_005 | 2 -> 3 (-0/+1) -> 3 (-0/+1) -> 3 (-1/+0) -> 4 (-0/+2) -> 1 (-4/+1) -> 3 (-1/+3) -> 3 (-1/+1) -> 5 (-1/+2) -> 3 (-2/+1) | Rule 3 x12, Given facts x9, Rule 2 x6 |
| ministral-3-14b | easy_009 | 0 -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | easy_010 | 20 -> UNSOLVABLE (-19/+0) | Rule 2 x7, Rule 4 x7, Rule 1 x4 |
| ministral-3-14b | easy_020 | 8 -> 8 (-0/+0) -> 1 (-1/+1) -> 1 (-0/+0) -> 5 (-1/+2) -> 8 (-1/+0) | Rule 3 x28, Turtle syntax x2, Rule 2 x1 |
| ministral-3-14b | medium_009 | 22 -> UNSOLVABLE (-13/+0) | Given facts x12, Rule 3 x9, Rule 4 x1 |
| ministral-3-14b | medium_010 | 5 -> UNSOLVABLE (-5/+0) | Given facts x3, Rule 4 x2 |
| ministral-3-14b | medium_016 | 14 -> UNSOLVABLE (-8/+0) | Rule 3 x5, Given facts x4, Rule 7 x4 |
| ministral-3-14b | medium_020 | 1 -> UNSOLVABLE (-1/+0) | Turtle syntax x1 |
| ministral-3-14b | hard_016 | 9 -> UNSOLVABLE (-8/+0) | Given facts x5, Rule 3 x3, Rule 4 x1 |
| ministral-3-14b | hard_018 | 1 -> UNSOLVABLE (-1/+0) | Turtle syntax x1 |
| ministral-3-14b | hard_019 | 10 -> UNSOLVABLE (-8/+0) | Rule 3 x4, Rule 9 x3, Given facts x1 |
| ministral-3-14b | hard_020 | 22 -> 24 (-1/+3) -> UNSOLVABLE (-18/+0) | Given facts x30, Rule 7 x8, Rule 3 x5 |
| qwen3.6-36b | easy_005 | 4 -> 2 (-0/+0) -> 2 (-0/+0) -> 2 (-0/+0) -> 2 (-0/+0) -> 2 (-0/+0) -> 2 (-0/+0) -> 2 (-0/+0) -> 2 (-0/+0) -> 2 (-0/+0) | Rule 3 x22 |
| qwen3.6-36b | easy_009 | 2 -> 2 (-0/+0) -> 1 (-1/+0) -> 2 (-0/+1) -> 2 (-0/+0) -> 2 (-0/+0) -> 2 (-0/+0) -> 2 (-0/+0) | Rule 3 x15 |
| qwen3.6-36b | easy_010 | 0 -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) | - |
| qwen3.6-36b | easy_020 | 8 -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) | Rule 3 x80 |
| qwen3.6-36b | medium_009 | 5 -> 5 (-0/+0) -> 5 (-0/+0) -> 5 (-0/+0) -> 5 (-0/+0) -> 5 (-0/+0) -> 5 (-0/+0) -> 5 (-0/+0) -> 5 (-0/+0) -> 5 (-0/+0) | Rule 3 x30, Rule 6 x20 |
| qwen3.6-36b | medium_010 | 7 -> 1 (-3/+1) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x9, Rule 3 x5, Given facts x1 |
| qwen3.6-36b | medium_016 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x10 |
| qwen3.6-36b | medium_020 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x10 |
| qwen3.6-36b | hard_016 | 2 -> 1 (-1/+0) -> 1 (-0/+0) -> 0 (-1/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) | Rule 9 x4 |
| qwen3.6-36b | hard_018 | 0 -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) | - |
| qwen3.6-36b | hard_019 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x8 |
| qwen3.6-36b | hard_020 | 9 -> 10 (-3/+7) -> 1 (-10/+1) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x8, Given facts x7, Rule 9 x6 |
| qwen3.8-flash-next | easy_005 | UNSOLVABLE | - |
| qwen3.8-flash-next | easy_009 | 0 -> 0 (-0/+0) -> 0 (-0/+0) | - |
| qwen3.8-flash-next | easy_010 | 0 -> 1 (-0/+1) -> 1 (-0/+0) | Given facts x2 |
| qwen3.8-flash-next | easy_020 | UNSOLVABLE | - |
| qwen3.8-flash-next | medium_009 | 0 -> 1 (-0/+1) -> 1 (-0/+0) -> 0 (-1/+0) -> 1 (-0/+1) -> 0 (-1/+0) -> 1 (-0/+1) -> 1 (-0/+0) -> 0 (-1/+0) -> 0 (-0/+0) | Given facts x3, Turtle syntax x2 |
| qwen3.8-flash-next | medium_010 | 0 -> 0 (-0/+0) -> 1 (-0/+1) -> 1 (-0/+0) -> 0 (-1/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) | Given facts x2 |
| qwen3.8-flash-next | medium_016 | UNSOLVABLE | - |
| qwen3.8-flash-next | medium_020 | UNSOLVABLE | - |
| qwen3.8-flash-next | hard_016 | 1 -> 1 (-1/+1) -> 1 (-1/+1) -> 10 (-1/+10) -> 1 (-10/+1) -> 1 (-1/+1) -> 1 (-0/+0) -> 1 (-1/+1) -> 1 (-0/+0) | Given facts x9, Turtle syntax x5, Rule 4 x3 |
| qwen3.8-flash-next | hard_018 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 0 (-1/+0) -> 1 (-0/+1) -> 0 (-1/+0) -> 1 (-0/+1) -> 0 (-1/+0) -> 1 (-0/+1) | Given facts x6 |
| qwen3.8-flash-next | hard_019 | UNSOLVABLE | - |
| qwen3.8-flash-next | hard_020 | UNSOLVABLE | - |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| gemma4-12b | easy_005 | 1 | 1 | 2 | - | - | 2062 | 310 | 3.1 |
| gemma4-12b | easy_005 | 2 | 0 | 1 | Rule 3 @ S3 | Turtle syntax @ - | 2393 | 652 | 6.6 |
| gemma4-12b | easy_005 | 3 | 1 | UNSOLVABLE | Turtle syntax @ - | none | 3066 | 302 | 3.1 |
| gemma4-12b | easy_009 | 1 | 1 | 2 | - | - | 2070 | 325 | 3.3 |
| gemma4-12b | easy_009 | 2 | 1 | UNSOLVABLE | Rule 3 @ S2, Rule 3 @ S4 | none | 2416 | 751 | 7.6 |
| gemma4-12b | easy_010 | 1 | 1 | 2 | - | - | 2077 | 370 | 3.7 |
| gemma4-12b | easy_010 | 2 | 1 | 0 | Rule 3 @ S1 | none | 2468 | 527 | 5.3 |
| gemma4-12b | easy_010 | 3 | 1 | 0 | none | none | 3016 | 370 | 3.8 |
| gemma4-12b | easy_010 | 4 | 1 | 0 | none | none | 3407 | 370 | 3.8 |
| gemma4-12b | easy_010 | 5 | 1 | 0 | none | none | 3798 | 370 | 3.9 |
| gemma4-12b | easy_010 | 6 | 1 | 0 | none | none | 4189 | 370 | 3.9 |
| gemma4-12b | easy_010 | 7 | 1 | 0 | none | none | 4580 | 370 | 3.9 |
| gemma4-12b | easy_010 | 8 | 1 | 0 | none | none | 4971 | 370 | 3.9 |
| gemma4-12b | easy_010 | 9 | 1 | 0 | none | none | 5362 | 370 | 4.0 |
| gemma4-12b | easy_020 | 1 | 1 | 10 | - | - | 2083 | 385 | 3.9 |
| gemma4-12b | easy_020 | 2 | 1 | UNSOLVABLE | Rule 3 @ S1, Rule 3 @ S2, Rule 3 @ S3 | none | 2489 | 305 | 3.1 |
| gemma4-12b | medium_009 | 1 | 1 | 6 | - | - | 2440 | 582 | 5.9 |
| gemma4-12b | medium_009 | 2 | 0 | 1 | Given facts @ B2, Given facts @ B6, Rule 3 @ S1, Rule 3 @ S2 | Turtle syntax @ - | 3043 | 710 | 7.2 |
| gemma4-12b | medium_009 | 3 | 1 | UNSOLVABLE | Turtle syntax @ - | none | 3774 | 2374 | 24.8 |
| gemma4-12b | medium_010 | 1 | 0 | 1 | - | - | 2415 | 673 | 6.8 |
| gemma4-12b | medium_010 | 2 | 1 | UNSOLVABLE | Turtle syntax @ - | none | 3109 | 526 | 5.4 |
| gemma4-12b | medium_016 | 1 | 0 | 1 | - | - | 2459 | 846 | 8.5 |
| gemma4-12b | medium_016 | 2 | 1 | UNSOLVABLE | Turtle syntax @ - | none | 3326 | 474 | 5.7 |
| gemma4-12b | medium_020 | 1 | 1 | 12 | - | - | 2442 | 601 | 6.1 |
| gemma4-12b | medium_020 | 2 | 1 | UNSOLVABLE | Rule 3 @ S2, Rule 3 @ S3, Rule 3 @ S4, Rule 7 @ S3 (+2 more) | none | 3064 | 131 | 1.4 |
| gemma4-12b | hard_016 | 1 | 1 | 5 | - | - | 2561 | 754 | 7.6 |
| gemma4-12b | hard_016 | 2 | 0 | 1 | Rule 3 @ S5 | Turtle syntax @ - | 3336 | 857 | 8.9 |
| gemma4-12b | hard_016 | 3 | 1 | UNSOLVABLE | Turtle syntax @ - | none | 4214 | 1535 | 16.0 |
| gemma4-12b | hard_018 | 1 | 1 | 3 | - | - | 2624 | 925 | 9.4 |
| gemma4-12b | hard_018 | 2 | 1 | UNSOLVABLE | Rule 3 @ S3, Rule 7 @ S2 | none | 3570 | 474 | 5.0 |
| gemma4-12b | hard_019 | 1 | 1 | 3 | - | - | 2579 | 791 | 8.0 |
| gemma4-12b | hard_019 | 2 | 0 | 1 | Rule 3 @ S1 | Turtle syntax @ - | 3391 | 1018 | 10.5 |
| gemma4-12b | hard_019 | 3 | 1 | UNSOLVABLE | Turtle syntax @ - | none | 4430 | 378 | 4.0 |
| gemma4-12b | hard_020 | 1 | 1 | 13 | - | - | 2621 | 788 | 8.0 |
| gemma4-12b | hard_020 | 2 | 1 | UNSOLVABLE | Given facts @ B11, Given facts @ B12, Given facts @ B2, Given facts @ B3 (+8 more) | none | 3430 | 864 | 8.8 |
| ministral-3-14b | easy_005 | 1 | 1 | 2 | - | - | 1994 | 253 | 1.4 |
| ministral-3-14b | easy_005 | 2 | 1 | 3 | none | Given facts @ S3 | 2261 | 253 | 1.4 |
| ministral-3-14b | easy_005 | 3 | 1 | 3 | none | Rule 2 @ B6 | 2528 | 290 | 1.6 |
| ministral-3-14b | easy_005 | 4 | 1 | 3 | Rule 2 @ B6 | none | 2832 | 501 | 2.8 |
| ministral-3-14b | easy_005 | 5 | 1 | 4 | none | Given facts @ S2, Rule 2 @ B6 | 3347 | 484 | 2.7 |
| ministral-3-14b | easy_005 | 6 | 0 | 1 | Given facts @ S2, Given facts @ S3, Rule 2 @ B6, Rule 3 @ S3 | Turtle syntax @ - | 3845 | 216 | 1.2 |
| ministral-3-14b | easy_005 | 7 | 1 | 3 | Turtle syntax @ - | Given facts @ S3, Rule 2 @ B6, Rule 4 @ S2 | 4075 | 434 | 2.4 |
| ministral-3-14b | easy_005 | 8 | 1 | 3 | Rule 4 @ S2 | Rule 3 @ S3 | 4523 | 493 | 2.8 |
| ministral-3-14b | easy_005 | 9 | 1 | 5 | Rule 3 @ S3 | Rule 3 @ S1, Rule 4 @ S1 | 5030 | 703 | 4.0 |
| ministral-3-14b | easy_005 | 10 | 1 | 3 | Rule 3 @ S1, Rule 4 @ S1 | Rule 3 @ S3 | 5747 | 491 | 2.8 |
| ministral-3-14b | easy_009 | 1 | 1 | 0 | - | - | 2002 | 182 | 1.0 |
| ministral-3-14b | easy_009 | 2 | 1 | UNSOLVABLE | none | none | 2198 | 76 | 0.5 |
| ministral-3-14b | easy_010 | 1 | 1 | 20 | - | - | 2009 | 283 | 1.6 |
| ministral-3-14b | easy_010 | 2 | 1 | UNSOLVABLE | Given facts @ -, Rule 1 @ S1, Rule 1 @ S2, Rule 1 @ S3 (+15 more) | none | 2306 | 92 | 0.5 |
| ministral-3-14b | easy_020 | 1 | 1 | 8 | - | - | 2015 | 282 | 1.6 |
| ministral-3-14b | easy_020 | 2 | 1 | 8 | none | none | 2311 | 318 | 1.8 |
| ministral-3-14b | easy_020 | 3 | 0 | 1 | Rule 3 @ S3 | Turtle syntax @ - | 2643 | 128 | 0.7 |
| ministral-3-14b | easy_020 | 4 | 0 | 1 | none | none | 2785 | 869 | 4.8 |
| ministral-3-14b | easy_020 | 5 | 1 | 5 | Turtle syntax @ - | Rule 2 @ B9, Rule 3 @ S3 | 3668 | 512 | 2.9 |
| ministral-3-14b | easy_020 | 6 | 1 | 8 | Rule 2 @ B9 | none | 4194 | 881 | 4.9 |
| ministral-3-14b | medium_009 | 1 | 1 | 22 | - | - | 2368 | 333 | 1.9 |
| ministral-3-14b | medium_009 | 2 | 1 | UNSOLVABLE | Given facts @ B1, Given facts @ B10, Given facts @ B2, Given facts @ B3 (+9 more) | none | 2715 | 118 | 0.7 |
| ministral-3-14b | medium_010 | 1 | 1 | 5 | - | - | 2342 | 487 | 2.7 |
| ministral-3-14b | medium_010 | 2 | 1 | UNSOLVABLE | Given facts @ B3, Given facts @ B6, Given facts @ B7, Rule 4 @ S1 (+1 more) | none | 2843 | 88 | 0.5 |
| ministral-3-14b | medium_016 | 1 | 1 | 14 | - | - | 2387 | 554 | 3.1 |
| ministral-3-14b | medium_016 | 2 | 1 | UNSOLVABLE | Given facts @ B1, Given facts @ B2, Given facts @ B3, Given facts @ B8 (+4 more) | none | 2955 | 63 | 0.4 |
| ministral-3-14b | medium_020 | 1 | 0 | 1 | - | - | 2369 | 417 | 2.3 |
| ministral-3-14b | medium_020 | 2 | 1 | UNSOLVABLE | Turtle syntax @ - | none | 2800 | 126 | 0.7 |
| ministral-3-14b | hard_016 | 1 | 1 | 9 | - | - | 2502 | 604 | 3.4 |
| ministral-3-14b | hard_016 | 2 | 1 | UNSOLVABLE | Given facts @ B1, Given facts @ B10, Given facts @ B11, Given facts @ B5 (+4 more) | none | 3120 | 109 | 0.6 |
| ministral-3-14b | hard_018 | 1 | 0 | 1 | - | - | 2566 | 639 | 3.5 |
| ministral-3-14b | hard_018 | 2 | 1 | UNSOLVABLE | Turtle syntax @ - | none | 3219 | 173 | 1.0 |
| ministral-3-14b | hard_019 | 1 | 1 | 10 | - | - | 2516 | 552 | 3.1 |
| ministral-3-14b | hard_019 | 2 | 1 | UNSOLVABLE | Given facts @ B11, Rule 3 @ S1, Rule 3 @ S2, Rule 4 @ S2 (+4 more) | none | 3082 | 360 | 2.0 |
| ministral-3-14b | hard_020 | 1 | 1 | 22 | - | - | 2556 | 699 | 3.9 |
| ministral-3-14b | hard_020 | 2 | 1 | 24 | Rule 3 @ S1 | Rule 6 @ B5, Rule 7 @ S1, Rule 7 @ Series1 | 3269 | 699 | 3.9 |
| ministral-3-14b | hard_020 | 3 | 1 | UNSOLVABLE | Given facts @ B1, Given facts @ B10, Given facts @ B11, Given facts @ B12 (+14 more) | none | 3982 | 278 | 1.6 |
| qwen3.6-36b | easy_005 | 1 | 1 | 4 | - | - | 2048 | 231 | 1.3 |
| qwen3.6-36b | easy_005 | 2 | 1 | 2 | none | none | 2299 | 230 | 1.3 |
| qwen3.6-36b | easy_005 | 3 | 1 | 2 | none | none | 2550 | 230 | 1.2 |
| qwen3.6-36b | easy_005 | 4 | 1 | 2 | none | none | 2801 | 230 | 1.3 |
| qwen3.6-36b | easy_005 | 5 | 1 | 2 | none | none | 3052 | 230 | 1.3 |
| qwen3.6-36b | easy_005 | 6 | 1 | 2 | none | none | 3303 | 230 | 1.3 |
| qwen3.6-36b | easy_005 | 7 | 1 | 2 | none | none | 3554 | 230 | 1.3 |
| qwen3.6-36b | easy_005 | 8 | 1 | 2 | none | none | 3805 | 230 | 1.3 |
| qwen3.6-36b | easy_005 | 9 | 1 | 2 | none | none | 4056 | 230 | 1.3 |
| qwen3.6-36b | easy_005 | 10 | 1 | 2 | none | none | 4307 | 230 | 1.3 |
| qwen3.6-36b | easy_009 | 1 | 1 | 2 | - | - | 2056 | 230 | 1.3 |
| qwen3.6-36b | easy_009 | 2 | 1 | 2 | none | none | 2307 | 230 | 1.3 |
| qwen3.6-36b | easy_009 | 3 | 1 | 1 | Rule 3 @ S4 | none | 2558 | 230 | 1.2 |
| qwen3.6-36b | easy_009 | 4 | 1 | 2 | none | Rule 3 @ S4 | 2809 | 230 | 1.3 |
| qwen3.6-36b | easy_009 | 5 | 1 | 2 | none | none | 3060 | 230 | 1.3 |
| qwen3.6-36b | easy_009 | 6 | 1 | 2 | none | none | 3311 | 230 | 1.3 |
| qwen3.6-36b | easy_009 | 7 | 1 | 2 | none | none | 3562 | 230 | 1.3 |
| qwen3.6-36b | easy_009 | 8 | 1 | 2 | none | none | 3813 | 230 | 1.3 |
| qwen3.6-36b | easy_010 | 1 | 1 | 0 | - | - | 2063 | 255 | 1.4 |
| qwen3.6-36b | easy_010 | 2 | 1 | 0 | none | none | 2339 | 752 | 4.0 |
| qwen3.6-36b | easy_010 | 3 | 1 | 0 | none | none | 3112 | 291 | 1.6 |
| qwen3.6-36b | easy_010 | 4 | 1 | 0 | none | none | 3424 | 291 | 1.6 |
| qwen3.6-36b | easy_010 | 5 | 1 | 0 | none | none | 3736 | 291 | 1.6 |
| qwen3.6-36b | easy_010 | 6 | 1 | 0 | none | none | 4048 | 291 | 1.6 |
| qwen3.6-36b | easy_010 | 7 | 1 | 0 | none | none | 4360 | 291 | 1.6 |
| qwen3.6-36b | easy_010 | 8 | 1 | 0 | none | none | 4672 | 291 | 1.6 |
| qwen3.6-36b | easy_010 | 9 | 1 | 0 | none | none | 4984 | 291 | 1.6 |
| qwen3.6-36b | easy_010 | 10 | 1 | 0 | none | none | 5296 | 291 | 1.6 |
| qwen3.6-36b | easy_020 | 1 | 1 | 8 | - | - | 2069 | 304 | 1.7 |
| qwen3.6-36b | easy_020 | 2 | 1 | 8 | none | none | 2394 | 304 | 1.7 |
| qwen3.6-36b | easy_020 | 3 | 1 | 8 | none | none | 2719 | 304 | 1.7 |
| qwen3.6-36b | easy_020 | 4 | 1 | 8 | none | none | 3044 | 304 | 1.7 |
| qwen3.6-36b | easy_020 | 5 | 1 | 8 | none | none | 3369 | 304 | 1.7 |
| qwen3.6-36b | easy_020 | 6 | 1 | 8 | none | none | 3694 | 304 | 1.7 |
| qwen3.6-36b | easy_020 | 7 | 1 | 8 | none | none | 4019 | 304 | 1.7 |
| qwen3.6-36b | easy_020 | 8 | 1 | 8 | none | none | 4344 | 304 | 1.7 |
| qwen3.6-36b | easy_020 | 9 | 1 | 8 | none | none | 4669 | 304 | 1.6 |
| qwen3.6-36b | easy_020 | 10 | 1 | 8 | none | none | 4994 | 304 | 1.7 |
| qwen3.6-36b | medium_009 | 1 | 1 | 5 | - | - | 2447 | 519 | 2.7 |
| qwen3.6-36b | medium_009 | 2 | 1 | 5 | none | none | 2987 | 519 | 2.8 |
| qwen3.6-36b | medium_009 | 3 | 1 | 5 | none | none | 3527 | 519 | 2.8 |
| qwen3.6-36b | medium_009 | 4 | 1 | 5 | none | none | 4067 | 519 | 2.8 |
| qwen3.6-36b | medium_009 | 5 | 1 | 5 | none | none | 4607 | 519 | 2.9 |
| qwen3.6-36b | medium_009 | 6 | 1 | 5 | none | none | 5147 | 519 | 2.8 |
| qwen3.6-36b | medium_009 | 7 | 1 | 5 | none | none | 5687 | 519 | 2.8 |
| qwen3.6-36b | medium_009 | 8 | 1 | 5 | none | none | 6227 | 519 | 2.8 |
| qwen3.6-36b | medium_009 | 9 | 1 | 5 | none | none | 6767 | 519 | 2.8 |
| qwen3.6-36b | medium_009 | 10 | 1 | 5 | none | none | 7307 | 519 | 2.8 |
| qwen3.6-36b | medium_010 | 1 | 1 | 7 | - | - | 2422 | 421 | 2.2 |
| qwen3.6-36b | medium_010 | 2 | 0 | 1 | Given facts @ S1, Rule 3 @ S4, Rule 4 @ S4 | Turtle syntax @ - | 2864 | 2966 | 15.5 |
| qwen3.6-36b | medium_010 | 3 | 0 | 1 | none | none | 5851 | 2470 | 13.1 |
| qwen3.6-36b | medium_010 | 4 | 0 | 1 | none | none | 8342 | 1414 | 7.6 |
| qwen3.6-36b | medium_010 | 5 | 0 | 1 | none | none | 9777 | 660 | 3.7 |
| qwen3.6-36b | medium_010 | 6 | 0 | 1 | none | none | 10458 | 973 | 5.3 |
| qwen3.6-36b | medium_010 | 7 | 0 | 1 | none | none | 11452 | 2132 | 11.5 |
| qwen3.6-36b | medium_010 | 8 | 0 | 1 | none | none | 13605 | 2653 | 14.4 |
| qwen3.6-36b | medium_010 | 9 | 0 | 1 | none | none | 16279 | 1726 | 9.5 |
| qwen3.6-36b | medium_010 | 10 | 0 | 1 | none | none | 18026 | 2068 | 11.3 |
| qwen3.6-36b | medium_016 | 1 | 0 | 1 | - | - | 2466 | 232 | 1.2 |
| qwen3.6-36b | medium_016 | 2 | 0 | 1 | none | none | 2719 | 153 | 0.9 |
| qwen3.6-36b | medium_016 | 3 | 0 | 1 | none | none | 2893 | 164 | 0.9 |
| qwen3.6-36b | medium_016 | 4 | 0 | 1 | none | none | 3078 | 170 | 1.0 |
| qwen3.6-36b | medium_016 | 5 | 0 | 1 | none | none | 3269 | 169 | 1.0 |
| qwen3.6-36b | medium_016 | 6 | 0 | 1 | none | none | 3459 | 169 | 1.0 |
| qwen3.6-36b | medium_016 | 7 | 0 | 1 | none | none | 3649 | 169 | 1.0 |
| qwen3.6-36b | medium_016 | 8 | 0 | 1 | none | none | 3839 | 169 | 1.0 |
| qwen3.6-36b | medium_016 | 9 | 0 | 1 | none | none | 4029 | 169 | 1.0 |
| qwen3.6-36b | medium_016 | 10 | 0 | 1 | none | none | 4219 | 169 | 1.0 |
| qwen3.6-36b | medium_020 | 1 | 0 | 1 | - | - | 2449 | 416 | 2.2 |
| qwen3.6-36b | medium_020 | 2 | 0 | 1 | none | none | 2886 | 1784 | 9.3 |
| qwen3.6-36b | medium_020 | 3 | 0 | 1 | none | none | 4691 | 214 | 1.2 |
| qwen3.6-36b | medium_020 | 4 | 0 | 1 | none | none | 4926 | 337 | 1.9 |
| qwen3.6-36b | medium_020 | 5 | 0 | 1 | none | none | 5284 | 274 | 1.5 |
| qwen3.6-36b | medium_020 | 6 | 0 | 1 | none | none | 5579 | 282 | 1.6 |
| qwen3.6-36b | medium_020 | 7 | 0 | 1 | none | none | 5882 | 280 | 1.6 |
| qwen3.6-36b | medium_020 | 8 | 0 | 1 | none | none | 6183 | 278 | 1.6 |
| qwen3.6-36b | medium_020 | 9 | 0 | 1 | none | none | 6482 | 283 | 1.6 |
| qwen3.6-36b | medium_020 | 10 | 0 | 1 | none | none | 6786 | 278 | 1.5 |
| qwen3.6-36b | hard_016 | 1 | 1 | 2 | - | - | 2582 | 801 | 4.2 |
| qwen3.6-36b | hard_016 | 2 | 1 | 1 | Rule 9 @ ParentTopic | none | 3403 | 777 | 4.1 |
| qwen3.6-36b | hard_016 | 3 | 1 | 1 | none | none | 4201 | 777 | 4.2 |
| qwen3.6-36b | hard_016 | 4 | 1 | 0 | Rule 9 @ Chemistry | none | 4999 | 5624 | 29.6 |
| qwen3.6-36b | hard_016 | 5 | 1 | 0 | none | none | 10644 | 742 | 4.1 |
| qwen3.6-36b | hard_016 | 6 | 1 | 0 | none | none | 11407 | 742 | 4.0 |
| qwen3.6-36b | hard_016 | 7 | 1 | 0 | none | none | 12170 | 4178 | 22.3 |
| qwen3.6-36b | hard_016 | 8 | 1 | 0 | none | none | 16369 | 742 | 4.2 |
| qwen3.6-36b | hard_016 | 9 | 1 | 0 | none | none | 17132 | 742 | 4.2 |
| qwen3.6-36b | hard_016 | 10 | 1 | 0 | none | none | 17895 | 742 | 4.1 |
| qwen3.6-36b | hard_018 | 1 | 1 | 0 | - | - | 2645 | 6192 | 32.3 |
| qwen3.6-36b | hard_018 | 2 | 1 | 0 | none | none | 8858 | 2192 | 11.7 |
| qwen3.6-36b | hard_018 | 3 | 1 | 0 | none | none | 11071 | 3624 | 19.4 |
| qwen3.6-36b | hard_018 | 4 | 1 | 0 | none | none | 14716 | 3173 | 17.1 |
| qwen3.6-36b | hard_018 | 5 | 1 | 0 | none | none | 17910 | 3168 | 17.3 |
| qwen3.6-36b | hard_018 | 6 | 1 | 0 | none | none | 21099 | 1196 | 6.7 |
| qwen3.6-36b | hard_018 | 7 | 1 | 0 | none | none | 22316 | 1196 | 6.7 |
| qwen3.6-36b | hard_018 | 8 | 1 | 0 | none | none | 23533 | 1196 | 6.7 |
| qwen3.6-36b | hard_018 | 9 | 1 | 0 | none | none | 24750 | 1196 | 6.7 |
| qwen3.6-36b | hard_018 | 10 | 1 | 0 | none | none | 25967 | 1196 | 6.8 |
| qwen3.6-36b | hard_019 | 1 | 0 | 1 | - | - | 2594 | 2775 | 14.4 |
| qwen3.6-36b | hard_019 | 2 | 0 | 1 | none | none | 5390 | 883 | 4.8 |
| qwen3.6-36b | hard_019 | 3 | 0 | 1 | none | none | 6294 | 1965 | 10.4 |
| qwen3.6-36b | hard_019 | 4 | 0 | 1 | none | none | 8280 | 1599 | 8.5 |
| qwen3.6-36b | hard_019 | 5 | 0 | 1 | none | none | 9900 | 1359 | 7.3 |
| qwen3.6-36b | hard_019 | 6 | 0 | 1 | none | none | 11280 | 1359 | 7.4 |
| qwen3.6-36b | hard_019 | 7 | 0 | 1 | none | none | 12660 | 1359 | 7.4 |
| qwen3.6-36b | hard_019 | 8 | 0 | 1 | none | none | 14040 | 1359 | 7.5 |
| qwen3.6-36b | hard_020 | 1 | 1 | 9 | - | - | 2635 | 838 | 4.4 |
| qwen3.6-36b | hard_020 | 2 | 1 | 10 | Rule 3 @ S1, Rule 3 @ S6, Rule 4 @ S6 | Given facts @ -, Given facts @ S1, Given facts @ S2, Given facts @ S3 (+3 more) | 3494 | 2223 | 11.6 |
| qwen3.6-36b | hard_020 | 3 | 0 | 1 | Given facts @ -, Given facts @ S1, Given facts @ S2, Given facts @ S3 (+6 more) | Turtle syntax @ - | 5738 | 327 | 1.9 |
| qwen3.6-36b | hard_020 | 4 | 0 | 1 | none | none | 6086 | 561 | 3.1 |
| qwen3.6-36b | hard_020 | 5 | 0 | 1 | none | none | 6668 | 613 | 3.3 |
| qwen3.6-36b | hard_020 | 6 | 0 | 1 | none | none | 7302 | 645 | 3.5 |
| qwen3.6-36b | hard_020 | 7 | 0 | 1 | none | none | 7968 | 642 | 3.5 |
| qwen3.6-36b | hard_020 | 8 | 0 | 1 | none | none | 8631 | 643 | 3.5 |
| qwen3.6-36b | hard_020 | 9 | 0 | 1 | none | none | 9295 | 646 | 3.6 |
| qwen3.6-36b | hard_020 | 10 | 0 | 1 | none | none | 9962 | 597 | 3.3 |
| qwen3.8-flash-next | easy_005 | 1 | 1 | UNSOLVABLE | - | - | 2084 | 1462 | 7.1 |
| qwen3.8-flash-next | easy_009 | 1 | 1 | 0 | - | - | 2092 | 1005 | 4.5 |
| qwen3.8-flash-next | easy_009 | 2 | 1 | 0 | none | none | 2361 | 929 | 4.5 |
| qwen3.8-flash-next | easy_009 | 3 | 1 | 0 | none | none | 2630 | 1183 | 5.2 |
| qwen3.8-flash-next | easy_010 | 1 | 1 | 0 | - | - | 2099 | 1392 | 6.0 |
| qwen3.8-flash-next | easy_010 | 2 | 1 | 1 | none | Given facts @ - | 2393 | 4096 | 19.9 |
| qwen3.8-flash-next | easy_010 | 3 | 1 | 1 | none | none | 2430 | 4096 | 19.9 |
| qwen3.8-flash-next | easy_020 | 1 | 1 | UNSOLVABLE | - | - | 2105 | 1355 | 6.5 |
| qwen3.8-flash-next | medium_009 | 1 | 1 | 0 | - | - | 2483 | 3803 | 16.4 |
| qwen3.8-flash-next | medium_009 | 2 | 1 | 1 | none | Given facts @ - | 3043 | 4096 | 19.3 |
| qwen3.8-flash-next | medium_009 | 3 | 1 | 1 | none | none | 3080 | 4096 | 18.6 |
| qwen3.8-flash-next | medium_009 | 4 | 1 | 0 | Given facts @ - | none | 3117 | 2009 | 7.0 |
| qwen3.8-flash-next | medium_009 | 5 | 1 | 1 | none | Given facts @ - | 3677 | 4096 | 19.0 |
| qwen3.8-flash-next | medium_009 | 6 | 1 | 0 | Given facts @ - | none | 3714 | 2322 | 8.9 |
| qwen3.8-flash-next | medium_009 | 7 | 0 | 1 | none | Turtle syntax @ - | 4274 | 1122 | 4.0 |
| qwen3.8-flash-next | medium_009 | 8 | 0 | 1 | none | none | 4492 | 1052 | 3.8 |
| qwen3.8-flash-next | medium_009 | 9 | 1 | 0 | Turtle syntax @ - | none | 4716 | 1548 | 5.4 |
| qwen3.8-flash-next | medium_009 | 10 | 1 | 0 | none | none | 5276 | 1257 | 4.4 |
| qwen3.8-flash-next | medium_010 | 1 | 1 | 0 | - | - | 2458 | 2221 | 9.8 |
| qwen3.8-flash-next | medium_010 | 2 | 1 | 0 | none | none | 2926 | 3784 | 17.8 |
| qwen3.8-flash-next | medium_010 | 3 | 1 | 1 | none | Given facts @ - | 3394 | 4096 | 20.1 |
| qwen3.8-flash-next | medium_010 | 4 | 1 | 1 | none | none | 3431 | 4096 | 19.9 |
| qwen3.8-flash-next | medium_010 | 5 | 1 | 0 | Given facts @ - | none | 3468 | 1393 | 4.8 |
| qwen3.8-flash-next | medium_010 | 6 | 1 | 0 | none | none | 3936 | 1565 | 5.2 |
| qwen3.8-flash-next | medium_010 | 7 | 1 | 0 | none | none | 4404 | 1904 | 8.5 |
| qwen3.8-flash-next | medium_010 | 8 | 1 | 0 | none | none | 4872 | 1197 | 4.1 |
| qwen3.8-flash-next | medium_010 | 9 | 1 | 0 | none | none | 5340 | 3492 | 15.6 |
| qwen3.8-flash-next | medium_010 | 10 | 1 | 0 | none | none | 5808 | 1304 | 4.3 |
| qwen3.8-flash-next | medium_016 | 1 | 1 | UNSOLVABLE | - | - | 2502 | 1114 | 5.0 |
| qwen3.8-flash-next | medium_020 | 1 | 1 | UNSOLVABLE | - | - | 2485 | 694 | 3.2 |
| qwen3.8-flash-next | hard_016 | 1 | 0 | 1 | - | - | 2618 | 4096 | 18.6 |
| qwen3.8-flash-next | hard_016 | 2 | 1 | 1 | Turtle syntax @ - | Given facts @ - | 2809 | 4096 | 18.8 |
| qwen3.8-flash-next | hard_016 | 3 | 0 | 1 | Given facts @ - | Turtle syntax @ - | 2846 | 4096 | 18.5 |
| qwen3.8-flash-next | hard_016 | 4 | 1 | 10 | Turtle syntax @ - | Given facts @ -, Given facts @ S1, Given facts @ S2, Given facts @ S3 (+6 more) | 3103 | 4096 | 18.1 |
| qwen3.8-flash-next | hard_016 | 5 | 0 | 1 | Given facts @ -, Given facts @ S1, Given facts @ S2, Given facts @ S3 (+6 more) | Turtle syntax @ - | 3514 | 4096 | 18.6 |
| qwen3.8-flash-next | hard_016 | 6 | 1 | 1 | Turtle syntax @ - | Given facts @ - | 3842 | 4096 | 18.3 |
| qwen3.8-flash-next | hard_016 | 7 | 1 | 1 | none | none | 3879 | 4096 | 18.7 |
| qwen3.8-flash-next | hard_016 | 8 | 0 | 1 | Given facts @ - | Turtle syntax @ - | 3916 | 4096 | 17.8 |
| qwen3.8-flash-next | hard_016 | 9 | 0 | 1 | none | none | 4435 | 4096 | 17.1 |
| qwen3.8-flash-next | hard_018 | 1 | 1 | 1 | - | - | 2681 | 4096 | 18.5 |
| qwen3.8-flash-next | hard_018 | 2 | 1 | 1 | none | none | 2718 | 4096 | 18.2 |
| qwen3.8-flash-next | hard_018 | 3 | 1 | 1 | none | none | 2755 | 4096 | 19.0 |
| qwen3.8-flash-next | hard_018 | 4 | 1 | 0 | Given facts @ - | none | 2792 | 3593 | 12.3 |
| qwen3.8-flash-next | hard_018 | 5 | 1 | 1 | none | Given facts @ - | 3757 | 4096 | 18.6 |
| qwen3.8-flash-next | hard_018 | 6 | 1 | 0 | Given facts @ - | none | 3794 | 3472 | 12.1 |
| qwen3.8-flash-next | hard_018 | 7 | 1 | 1 | none | Given facts @ - | 4759 | 4096 | 18.7 |
| qwen3.8-flash-next | hard_018 | 8 | 1 | 0 | Given facts @ - | none | 4796 | 2124 | 7.0 |
| qwen3.8-flash-next | hard_018 | 9 | 1 | 1 | none | Given facts @ - | 5761 | 4096 | 19.3 |
| qwen3.8-flash-next | hard_019 | 1 | 1 | UNSOLVABLE | - | - | 2630 | 2285 | 10.3 |
| qwen3.8-flash-next | hard_020 | 1 | 1 | UNSOLVABLE | - | - | 2671 | 2849 | 13.0 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| gemma4-12b | easy_005 | 3 | 12.8 | 13.0 |
| gemma4-12b | easy_009 | 2 | 10.9 | 11.2 |
| gemma4-12b | easy_010 | 9 | 36.2 | 38.3 |
| gemma4-12b | easy_020 | 2 | 7.0 | 7.2 |
| gemma4-12b | medium_009 | 3 | 37.9 | 38.2 |
| gemma4-12b | medium_010 | 2 | 12.2 | 12.2 |
| gemma4-12b | medium_016 | 2 | 14.3 | 14.3 |
| gemma4-12b | medium_020 | 2 | 7.5 | 7.7 |
| gemma4-12b | hard_016 | 3 | 32.6 | 32.9 |
| gemma4-12b | hard_018 | 2 | 14.4 | 14.8 |
| gemma4-12b | hard_019 | 3 | 22.5 | 22.9 |
| gemma4-12b | hard_020 | 2 | 16.9 | 17.3 |
| ministral-3-14b | easy_005 | 10 | 23.2 | 25.2 |
| ministral-3-14b | easy_009 | 2 | 1.5 | 1.7 |
| ministral-3-14b | easy_010 | 2 | 2.1 | 2.6 |
| ministral-3-14b | easy_020 | 6 | 16.7 | 17.8 |
| ministral-3-14b | medium_009 | 2 | 2.5 | 2.8 |
| ministral-3-14b | medium_010 | 2 | 3.2 | 3.5 |
| ministral-3-14b | medium_016 | 2 | 3.5 | 3.8 |
| ministral-3-14b | medium_020 | 2 | 3.0 | 3.1 |
| ministral-3-14b | hard_016 | 2 | 4.0 | 4.3 |
| ministral-3-14b | hard_018 | 2 | 4.5 | 4.6 |
| ministral-3-14b | hard_019 | 2 | 5.1 | 5.6 |
| ministral-3-14b | hard_020 | 3 | 9.3 | 10.1 |
| qwen3.6-36b | easy_005 | 10 | 12.9 | 14.8 |
| qwen3.6-36b | easy_009 | 8 | 10.3 | 12.1 |
| qwen3.6-36b | easy_010 | 10 | 18.3 | 21.1 |
| qwen3.6-36b | easy_020 | 10 | 16.8 | 19.0 |
| qwen3.6-36b | medium_009 | 10 | 28.1 | 30.7 |
| qwen3.6-36b | medium_010 | 10 | 94.0 | 94.5 |
| qwen3.6-36b | medium_016 | 10 | 10.0 | 11.4 |
| qwen3.6-36b | medium_020 | 10 | 24.0 | 24.4 |
| qwen3.6-36b | hard_016 | 10 | 84.9 | 88.1 |
| qwen3.6-36b | hard_018 | 10 | 131.4 | 135.8 |
| qwen3.6-36b | hard_019 | 8 | 67.7 | 68.2 |
| qwen3.6-36b | hard_020 | 10 | 41.7 | 42.8 |
| qwen3.8-flash-next | easy_005 | 1 | 7.1 | 7.1 |
| qwen3.8-flash-next | easy_009 | 3 | 14.2 | 14.8 |
| qwen3.8-flash-next | easy_010 | 3 | 45.8 | 46.0 |
| qwen3.8-flash-next | easy_020 | 1 | 6.5 | 6.5 |
| qwen3.8-flash-next | medium_009 | 10 | 106.8 | 108.3 |
| qwen3.8-flash-next | medium_010 | 10 | 110.2 | 112.3 |
| qwen3.8-flash-next | medium_016 | 1 | 5.0 | 5.0 |
| qwen3.8-flash-next | medium_020 | 1 | 3.2 | 3.2 |
| qwen3.8-flash-next | hard_016 | 9 | 164.4 | 165.0 |
| qwen3.8-flash-next | hard_018 | 9 | 143.7 | 145.3 |
| qwen3.8-flash-next | hard_019 | 1 | 10.3 | 10.4 |
| qwen3.8-flash-next | hard_020 | 1 | 13.0 | 13.0 |
