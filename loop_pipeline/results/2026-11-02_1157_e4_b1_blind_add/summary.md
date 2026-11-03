# Experiment 2026-11-02_1157_e4_b1_blind_add

- **started**: 2026-11-02T11:57:50+01:00
- **wall-clock seconds**: 1264.8
- **finished**: 2026-11-02T12:18:55+01:00
- **max_rounds**: 10
- **temperature**: 0.7
- **feedback_mode**: blind
- **precheck**: False
- **case_ids**: ['easy_009', 'easy_010', 'easy_005', 'easy_020', 'medium_009', 'medium_010', 'medium_016', 'medium_020', 'hard_016', 'hard_018', 'hard_019', 'hard_020']

## 1. Outcome per case (rN = rounds used)

| model | easy_005 (unsolv) | easy_009 (solv) | easy_010 (solv) | easy_020 (unsolv) | medium_009 (solv) | medium_010 (solv) | medium_016 (unsolv) | medium_020 (unsolv) | hard_016 (solv) | hard_018 (solv) | hard_019 (unsolv) | hard_020 (unsolv) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-flash-next | UNSOLVABLE ok (r1) | solved (r5) | solved (r2) | UNSOLVABLE ok (r1) | failed (r6) | solved (r8) | UNSOLVABLE ok (r1) | UNSOLVABLE ok (r1) | solved (r8) | failed (r6) | UNSOLVABLE ok (r1) | UNSOLVABLE ok (r1) |
| gemma4-12b | UNSOLVABLE ok (r3) | UNSOLVABLE wrong (r2) | UNSOLVABLE wrong (r2) | UNSOLVABLE ok (r2) | UNSOLVABLE wrong (r2) | UNSOLVABLE wrong (r2) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r2) | UNSOLVABLE wrong (r3) | UNSOLVABLE wrong (r3) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r2) |
| ministral-3-14b | UNSOLVABLE ok (r2) | UNSOLVABLE wrong (r3) | UNSOLVABLE wrong (r2) | UNSOLVABLE ok (r2) | UNSOLVABLE wrong (r2) | UNSOLVABLE wrong (r3) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r2) | UNSOLVABLE wrong (r2) | UNSOLVABLE wrong (r2) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r3) |
| qwen3.6-36b | failed (r10) | failed (r10) | solved (r6) | failed (r10) | failed (r10) | solved (r10) | failed (r10) | failed (r10) | failed (r10) | failed (r6) | failed (r10) | failed (r9) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-flash-next | 4/6 | 2 | 0 | 5.8 | 6/6 | 0 | 39/41 | 118272 | 5889 | 542 | 527 | 43.9 | 12.9 |
| gemma4-12b | 0/6 | 6 | 0 | - | 6/6 | 6 | 26/27 | 22261 | 3907 | 243 | 235 | 19.6 | 8.7 |
| ministral-3-14b | 0/6 | 6 | 0 | - | 6/6 | 6 | 25/27 | 8198 | 2924 | 55 | 47 | 3.9 | 1.7 |
| qwen3.6-36b | 2/6 | 4 | 0 | 8.0 | 0/6 | 0 | 71/111 | 68454 | 5619 | 422 | 379 | 31.6 | 3.4 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| qwen3.8-flash-next | easy_005 | UNSOLVABLE | - |
| qwen3.8-flash-next | easy_009 | 0 -> 1 (-0/+1) -> 0 (-1/+0) -> 0 (-0/+0) -> 0 (-0/+0) | Given facts x1 |
| qwen3.8-flash-next | easy_010 | 0 -> 0 (-0/+0) | - |
| qwen3.8-flash-next | easy_020 | UNSOLVABLE | - |
| qwen3.8-flash-next | medium_009 | 0 -> 1 (-0/+1) -> 1 (-0/+0) -> 0 (-1/+0) -> 0 (-0/+0) -> 1 (-0/+1) | Given facts x3 |
| qwen3.8-flash-next | medium_010 | 0 -> 1 (-0/+1) -> 1 (-0/+0) -> 1 (-0/+0) -> 0 (-1/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) | Given facts x3 |
| qwen3.8-flash-next | medium_016 | UNSOLVABLE | - |
| qwen3.8-flash-next | medium_020 | UNSOLVABLE | - |
| qwen3.8-flash-next | hard_016 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 0 (-1/+0) -> 1 (-0/+1) -> 0 (-1/+0) -> 1 (-0/+1) -> 0 (-1/+0) | Given facts x5 |
| qwen3.8-flash-next | hard_018 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-1/+1) -> 1 (-0/+0) -> 1 (-1/+1) | Given facts x4, Turtle syntax x2 |
| qwen3.8-flash-next | hard_019 | UNSOLVABLE | - |
| qwen3.8-flash-next | hard_020 | UNSOLVABLE | - |
| gemma4-12b | easy_005 | 2 -> 2 (-0/+0) -> UNSOLVABLE (-1/+0) | Rule 3 x4 |
| gemma4-12b | easy_009 | 2 -> UNSOLVABLE (-2/+0) | Rule 3 x2 |
| gemma4-12b | easy_010 | 3 -> UNSOLVABLE (-2/+0) | Rule 3 x3 |
| gemma4-12b | easy_020 | 10 -> UNSOLVABLE (-3/+0) | Rule 3 x10 |
| gemma4-12b | medium_009 | 8 -> UNSOLVABLE (-5/+0) | Rule 3 x5, Given facts x2, Rule 4 x1 |
| gemma4-12b | medium_010 | 1 -> UNSOLVABLE (-1/+0) | Turtle syntax x1 |
| gemma4-12b | medium_016 | 8 -> UNSOLVABLE (-5/+0) | Rule 3 x4, Given facts x1, Rule 4 x1 |
| gemma4-12b | medium_020 | 13 -> UNSOLVABLE (-5/+0) | Rule 3 x7, Rule 7 x6 |
| gemma4-12b | hard_016 | 3 -> 0 (-1/+0) -> UNSOLVABLE (-0/+0) | Rule 3 x3 |
| gemma4-12b | hard_018 | 44 -> 0 (-17/+0) -> UNSOLVABLE (-0/+0) | Rule 3 x30, Rule 2 x10, Rule 4 x2 |
| gemma4-12b | hard_019 | 8 -> UNSOLVABLE (-3/+0) | Rule 3 x7, Rule 4 x1 |
| gemma4-12b | hard_020 | 22 -> UNSOLVABLE (-14/+0) | Given facts x14, Rule 3 x6, Rule 4 x1 |
| ministral-3-14b | easy_005 | 1 -> UNSOLVABLE (-1/+0) | Turtle syntax x1 |
| ministral-3-14b | easy_009 | 1 -> 3 (-1/+3) -> UNSOLVABLE (-3/+0) | Rule 3 x2, Rule 4 x2 |
| ministral-3-14b | easy_010 | 1 -> UNSOLVABLE (-1/+0) | Turtle syntax x1 |
| ministral-3-14b | easy_020 | 9 -> UNSOLVABLE (-2/+0) | Rule 3 x8, Rule 4 x1 |
| ministral-3-14b | medium_009 | 17 -> UNSOLVABLE (-6/+0) | Rule 3 x12, Given facts x4, Rule 4 x1 |
| ministral-3-14b | medium_010 | 4 -> 4 (-1/+1) -> UNSOLVABLE (-4/+0) | Given facts x5, Rule 4 x3 |
| ministral-3-14b | medium_016 | 10 -> UNSOLVABLE (-9/+0) | Given facts x5, Rule 3 x2, Rule 7 x2 |
| ministral-3-14b | medium_020 | 20 -> UNSOLVABLE (-11/+0) | Rule 3 x9, Rule 7 x5, Given facts x4 |
| ministral-3-14b | hard_016 | 3 -> UNSOLVABLE (-2/+0) | Rule 3 x2, Rule 4 x1 |
| ministral-3-14b | hard_018 | 19 -> UNSOLVABLE (-15/+0) | Given facts x14, Rule 7 x3, Rule 9 x1 |
| ministral-3-14b | hard_019 | 17 -> UNSOLVABLE (-7/+0) | Rule 3 x10, Given facts x6, Rule 4 x1 |
| ministral-3-14b | hard_020 | 22 -> 26 (-3/+5) -> UNSOLVABLE (-19/+0) | Given facts x30, Rule 7 x9, Rule 3 x5 |
| qwen3.6-36b | easy_005 | 2 -> 5 (-0/+0) -> 2 (-0/+0) -> 2 (-0/+0) -> 2 (-0/+0) -> 2 (-0/+0) -> 2 (-0/+0) -> 2 (-0/+0) -> 2 (-0/+0) -> 2 (-0/+0) | Rule 3 x23 |
| qwen3.6-36b | easy_009 | 2 -> 2 (-0/+0) -> 2 (-0/+0) -> 2 (-0/+0) -> 2 (-0/+0) -> 2 (-0/+0) -> 2 (-0/+0) -> 2 (-0/+0) -> 2 (-0/+0) -> 2 (-0/+0) | Rule 3 x10, Rule 4 x10 |
| qwen3.6-36b | easy_010 | 0 -> 2 (-0/+2) -> 0 (-2/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) | Rule 3 x1, Rule 4 x1 |
| qwen3.6-36b | easy_020 | 8 -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) | Rule 3 x80 |
| qwen3.6-36b | medium_009 | 7 -> 9 (-0/+0) -> 7 (-0/+0) -> 9 (-0/+0) -> 7 (-0/+0) -> 9 (-0/+0) -> 9 (-0/+0) -> 9 (-0/+0) -> 9 (-0/+0) -> 9 (-0/+0) | Rule 3 x44, Rule 6 x20, Given facts x10 |
| qwen3.6-36b | medium_010 | 1 -> 0 (-1/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 1 (-0/+1) -> 0 (-1/+0) -> 0 (-0/+0) -> 0 (-0/+0) | Rule 4 x2 |
| qwen3.6-36b | medium_016 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x10 |
| qwen3.6-36b | medium_020 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x10 |
| qwen3.6-36b | hard_016 | 11 -> 10 (-6/+10) -> 11 (-10/+4) -> 11 (-0/+0) -> 11 (-0/+0) -> 11 (-0/+0) -> 10 (-0/+1) -> 11 (-1/+0) -> 11 (-0/+0) -> 11 (-0/+0) | Rule 3 x79, Rule 4 x18, Given facts x7 |
| qwen3.6-36b | hard_018 | 28 -> 1 (-8/+1) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-1/+1) -> 1 (-0/+0) | Rule 3 x22, Given facts x4, Rule 4 x2 |
| qwen3.6-36b | hard_019 | 12 -> 1 (-8/+1) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x9, Rule 9 x6, Rule 3 x6 |
| qwen3.6-36b | hard_020 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x9 |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-flash-next | easy_005 | 1 | 1 | UNSOLVABLE | - | - | 2084 | 2082 | 10.2 |
| qwen3.8-flash-next | easy_009 | 1 | 1 | 0 | - | - | 2092 | 1483 | 7.0 |
| qwen3.8-flash-next | easy_009 | 2 | 1 | 1 | none | Given facts @ - | 2361 | 4096 | 20.1 |
| qwen3.8-flash-next | easy_009 | 3 | 1 | 0 | Given facts @ - | none | 2398 | 1064 | 5.2 |
| qwen3.8-flash-next | easy_009 | 4 | 1 | 0 | none | none | 2709 | 1313 | 6.8 |
| qwen3.8-flash-next | easy_009 | 5 | 1 | 0 | none | none | 3020 | 1469 | 7.1 |
| qwen3.8-flash-next | easy_010 | 1 | 1 | 0 | - | - | 2099 | 1484 | 6.6 |
| qwen3.8-flash-next | easy_010 | 2 | 1 | 0 | none | none | 2393 | 1781 | 8.1 |
| qwen3.8-flash-next | easy_020 | 1 | 1 | UNSOLVABLE | - | - | 2105 | 2155 | 10.9 |
| qwen3.8-flash-next | medium_009 | 1 | 1 | 0 | - | - | 2483 | 3752 | 15.9 |
| qwen3.8-flash-next | medium_009 | 2 | 1 | 1 | none | Given facts @ - | 3083 | 4096 | 18.8 |
| qwen3.8-flash-next | medium_009 | 3 | 1 | 1 | none | none | 3120 | 4096 | 19.9 |
| qwen3.8-flash-next | medium_009 | 4 | 1 | 0 | Given facts @ - | none | 3157 | 2008 | 6.7 |
| qwen3.8-flash-next | medium_009 | 5 | 1 | 0 | none | none | 3757 | 2658 | 11.6 |
| qwen3.8-flash-next | medium_009 | 6 | 1 | 1 | none | Given facts @ - | 4357 | 4096 | 19.4 |
| qwen3.8-flash-next | medium_010 | 1 | 1 | 0 | - | - | 2458 | 2495 | 11.1 |
| qwen3.8-flash-next | medium_010 | 2 | 1 | 1 | none | Given facts @ - | 2926 | 4096 | 19.1 |
| qwen3.8-flash-next | medium_010 | 3 | 1 | 1 | none | none | 2963 | 4096 | 19.9 |
| qwen3.8-flash-next | medium_010 | 4 | 1 | 1 | none | none | 3000 | 4096 | 19.4 |
| qwen3.8-flash-next | medium_010 | 5 | 1 | 0 | Given facts @ - | none | 3037 | 1491 | 5.3 |
| qwen3.8-flash-next | medium_010 | 6 | 1 | 0 | none | none | 3505 | 1297 | 4.4 |
| qwen3.8-flash-next | medium_010 | 7 | 1 | 0 | none | none | 3973 | 1799 | 8.7 |
| qwen3.8-flash-next | medium_010 | 8 | 1 | 0 | none | none | 4441 | 1281 | 4.4 |
| qwen3.8-flash-next | medium_016 | 1 | 1 | UNSOLVABLE | - | - | 2502 | 687 | 3.5 |
| qwen3.8-flash-next | medium_020 | 1 | 1 | UNSOLVABLE | - | - | 2485 | 970 | 4.2 |
| qwen3.8-flash-next | hard_016 | 1 | 1 | 1 | - | - | 2618 | 4096 | 18.4 |
| qwen3.8-flash-next | hard_016 | 2 | 1 | 1 | none | none | 2655 | 4096 | 18.4 |
| qwen3.8-flash-next | hard_016 | 3 | 1 | 1 | none | none | 2692 | 4096 | 18.1 |
| qwen3.8-flash-next | hard_016 | 4 | 1 | 0 | Given facts @ - | none | 2729 | 2920 | 10.3 |
| qwen3.8-flash-next | hard_016 | 5 | 1 | 1 | none | Given facts @ - | 3515 | 4096 | 18.8 |
| qwen3.8-flash-next | hard_016 | 6 | 1 | 0 | Given facts @ - | none | 3552 | 1793 | 6.0 |
| qwen3.8-flash-next | hard_016 | 7 | 1 | 1 | none | Given facts @ - | 4338 | 4096 | 19.3 |
| qwen3.8-flash-next | hard_016 | 8 | 1 | 0 | Given facts @ - | none | 4375 | 2386 | 8.0 |
| qwen3.8-flash-next | hard_018 | 1 | 1 | 1 | - | - | 2681 | 4096 | 18.6 |
| qwen3.8-flash-next | hard_018 | 2 | 1 | 1 | none | none | 2718 | 4096 | 18.3 |
| qwen3.8-flash-next | hard_018 | 3 | 1 | 1 | none | none | 2755 | 4096 | 18.1 |
| qwen3.8-flash-next | hard_018 | 4 | 0 | 1 | Given facts @ - | Turtle syntax @ - | 2792 | 4096 | 14.3 |
| qwen3.8-flash-next | hard_018 | 5 | 0 | 1 | none | none | 3770 | 4096 | 18.5 |
| qwen3.8-flash-next | hard_018 | 6 | 1 | 1 | Turtle syntax @ - | Given facts @ - | 4178 | 4096 | 19.5 |
| qwen3.8-flash-next | hard_019 | 1 | 1 | UNSOLVABLE | - | - | 2630 | 2191 | 10.2 |
| qwen3.8-flash-next | hard_020 | 1 | 1 | UNSOLVABLE | - | - | 2671 | 3985 | 18.5 |
| gemma4-12b | easy_005 | 1 | 1 | 2 | - | - | 2062 | 310 | 3.8 |
| gemma4-12b | easy_005 | 2 | 1 | 2 | none | none | 2393 | 310 | 3.1 |
| gemma4-12b | easy_005 | 3 | 1 | UNSOLVABLE | Rule 3 @ S3 | none | 2724 | 187 | 1.9 |
| gemma4-12b | easy_009 | 1 | 1 | 2 | - | - | 2070 | 325 | 3.4 |
| gemma4-12b | easy_009 | 2 | 1 | UNSOLVABLE | Rule 3 @ S2, Rule 3 @ S4 | none | 2416 | 336 | 3.6 |
| gemma4-12b | easy_010 | 1 | 1 | 3 | - | - | 2077 | 350 | 3.7 |
| gemma4-12b | easy_010 | 2 | 1 | UNSOLVABLE | Rule 3 @ S1, Rule 3 @ S3 | none | 2448 | 317 | 3.2 |
| gemma4-12b | easy_020 | 1 | 1 | 10 | - | - | 2083 | 405 | 4.4 |
| gemma4-12b | easy_020 | 2 | 1 | UNSOLVABLE | Rule 3 @ S1, Rule 3 @ S2, Rule 3 @ S3 | none | 2509 | 228 | 2.5 |
| gemma4-12b | medium_009 | 1 | 1 | 8 | - | - | 2440 | 582 | 6.0 |
| gemma4-12b | medium_009 | 2 | 1 | UNSOLVABLE | Given facts @ B2, Given facts @ B6, Rule 3 @ S1, Rule 3 @ S2 (+1 more) | none | 3043 | 274 | 3.0 |
| gemma4-12b | medium_010 | 1 | 0 | 1 | - | - | 2415 | 646 | 6.7 |
| gemma4-12b | medium_010 | 2 | 1 | UNSOLVABLE | Turtle syntax @ - | none | 3082 | 207 | 2.2 |
| gemma4-12b | medium_016 | 1 | 1 | 8 | - | - | 2459 | 624 | 6.4 |
| gemma4-12b | medium_016 | 2 | 1 | UNSOLVABLE | Given facts @ B4, Rule 3 @ S2, Rule 4 @ S2, Rule 6 @ B7 (+1 more) | none | 3104 | 422 | 4.4 |
| gemma4-12b | medium_020 | 1 | 1 | 13 | - | - | 2442 | 601 | 6.0 |
| gemma4-12b | medium_020 | 2 | 1 | UNSOLVABLE | Rule 3 @ S3, Rule 3 @ S4, Rule 7 @ S3, Rule 7 @ S4 (+1 more) | none | 3064 | 97 | 1.1 |
| gemma4-12b | hard_016 | 1 | 1 | 3 | - | - | 2561 | 754 | 7.6 |
| gemma4-12b | hard_016 | 2 | 1 | 0 | Rule 3 @ S5 | none | 3336 | 2502 | 26.0 |
| gemma4-12b | hard_016 | 3 | 1 | UNSOLVABLE | none | none | 5859 | 1923 | 20.9 |
| gemma4-12b | hard_018 | 1 | 1 | 44 | - | - | 2624 | 3968 | 41.1 |
| gemma4-12b | hard_018 | 2 | 1 | 0 | Rule 2 @ B1, Rule 2 @ B10, Rule 2 @ B11, Rule 2 @ B12 (+13 more) | none | 6613 | 781 | 8.8 |
| gemma4-12b | hard_018 | 3 | 1 | UNSOLVABLE | none | none | 7415 | 2693 | 30.4 |
| gemma4-12b | hard_019 | 1 | 1 | 8 | - | - | 2579 | 791 | 8.0 |
| gemma4-12b | hard_019 | 2 | 1 | UNSOLVABLE | Rule 3 @ S1, Rule 3 @ S5, Rule 4 @ S1 | none | 3391 | 371 | 3.8 |
| gemma4-12b | hard_020 | 1 | 1 | 22 | - | - | 2621 | 753 | 7.6 |
| gemma4-12b | hard_020 | 2 | 1 | UNSOLVABLE | Given facts @ B10, Given facts @ B11, Given facts @ B12, Given facts @ B2 (+10 more) | none | 3395 | 1504 | 15.5 |
| ministral-3-14b | easy_005 | 1 | 0 | 1 | - | - | 1994 | 222 | 1.3 |
| ministral-3-14b | easy_005 | 2 | 1 | UNSOLVABLE | Turtle syntax @ - | none | 2230 | 48 | 0.4 |
| ministral-3-14b | easy_009 | 1 | 1 | 1 | - | - | 2002 | 184 | 1.1 |
| ministral-3-14b | easy_009 | 2 | 1 | 3 | Rule 3 @ S4 | Rule 3 @ S1, Rule 4 @ S1, Rule 4 @ S3 | 2200 | 270 | 1.7 |
| ministral-3-14b | easy_009 | 3 | 1 | UNSOLVABLE | Rule 3 @ S1, Rule 4 @ S1, Rule 4 @ S3 | none | 2484 | 67 | 0.4 |
| ministral-3-14b | easy_010 | 1 | 0 | 1 | - | - | 2009 | 194 | 1.1 |
| ministral-3-14b | easy_010 | 2 | 1 | UNSOLVABLE | Turtle syntax @ - | none | 2217 | 125 | 0.7 |
| ministral-3-14b | easy_020 | 1 | 1 | 9 | - | - | 2015 | 292 | 1.9 |
| ministral-3-14b | easy_020 | 2 | 1 | UNSOLVABLE | Rule 3 @ S3, Rule 4 @ S3 | none | 2321 | 51 | 0.4 |
| ministral-3-14b | medium_009 | 1 | 1 | 17 | - | - | 2368 | 430 | 2.4 |
| ministral-3-14b | medium_009 | 2 | 1 | UNSOLVABLE | Given facts @ B4, Given facts @ B6, Given facts @ B7, Given facts @ B8 (+2 more) | none | 2812 | 126 | 0.7 |
| ministral-3-14b | medium_010 | 1 | 1 | 4 | - | - | 2342 | 461 | 2.6 |
| ministral-3-14b | medium_010 | 2 | 1 | 4 | Rule 4 @ S4 | Given facts @ S4 | 2817 | 453 | 2.6 |
| ministral-3-14b | medium_010 | 3 | 1 | UNSOLVABLE | Given facts @ B3, Given facts @ S1, Given facts @ S4, Rule 4 @ S1 | none | 3284 | 78 | 0.5 |
| ministral-3-14b | medium_016 | 1 | 1 | 10 | - | - | 2387 | 466 | 2.6 |
| ministral-3-14b | medium_016 | 2 | 1 | UNSOLVABLE | Given facts @ B1, Given facts @ B2, Given facts @ B3, Given facts @ B4 (+5 more) | none | 2867 | 167 | 1.0 |
| ministral-3-14b | medium_020 | 1 | 1 | 20 | - | - | 2369 | 523 | 2.9 |
| ministral-3-14b | medium_020 | 2 | 1 | UNSOLVABLE | Given facts @ B1, Given facts @ B2, Given facts @ B5, Rule 3 @ S2 (+7 more) | none | 2906 | 86 | 0.6 |
| ministral-3-14b | hard_016 | 1 | 1 | 3 | - | - | 2502 | 702 | 3.9 |
| ministral-3-14b | hard_016 | 2 | 1 | UNSOLVABLE | Rule 3 @ S3, Rule 4 @ S4 | none | 3218 | 41 | 0.3 |
| ministral-3-14b | hard_018 | 1 | 1 | 19 | - | - | 2566 | 626 | 3.5 |
| ministral-3-14b | hard_018 | 2 | 1 | UNSOLVABLE | Given facts @ B1, Given facts @ B11, Given facts @ B12, Given facts @ B13 (+11 more) | none | 3206 | 145 | 0.8 |
| ministral-3-14b | hard_019 | 1 | 1 | 17 | - | - | 2516 | 587 | 3.3 |
| ministral-3-14b | hard_019 | 2 | 1 | UNSOLVABLE | Given facts @ B1, Given facts @ B11, Given facts @ B6, Given facts @ S6 (+3 more) | none | 3117 | 72 | 0.4 |
| ministral-3-14b | hard_020 | 1 | 1 | 22 | - | - | 2556 | 766 | 4.3 |
| ministral-3-14b | hard_020 | 2 | 1 | 26 | Rule 4 @ S2, Rule 4 @ S5, Rule 7 @ S5 | Rule 4 @ S1, Rule 4 @ S3, Rule 7 @ S1, Rule 7 @ S2 (+1 more) | 3336 | 766 | 4.3 |
| ministral-3-14b | hard_020 | 3 | 1 | UNSOLVABLE | Given facts @ B1, Given facts @ B10, Given facts @ B11, Given facts @ B12 (+15 more) | none | 4116 | 250 | 1.4 |
| qwen3.6-36b | easy_005 | 1 | 1 | 2 | - | - | 2048 | 231 | 1.3 |
| qwen3.6-36b | easy_005 | 2 | 1 | 5 | none | none | 2299 | 230 | 1.4 |
| qwen3.6-36b | easy_005 | 3 | 1 | 2 | none | none | 2550 | 230 | 1.4 |
| qwen3.6-36b | easy_005 | 4 | 1 | 2 | none | none | 2801 | 230 | 1.4 |
| qwen3.6-36b | easy_005 | 5 | 1 | 2 | none | none | 3052 | 230 | 1.4 |
| qwen3.6-36b | easy_005 | 6 | 1 | 2 | none | none | 3303 | 230 | 1.4 |
| qwen3.6-36b | easy_005 | 7 | 1 | 2 | none | none | 3554 | 230 | 1.4 |
| qwen3.6-36b | easy_005 | 8 | 1 | 2 | none | none | 3805 | 230 | 1.3 |
| qwen3.6-36b | easy_005 | 9 | 1 | 2 | none | none | 4056 | 230 | 1.3 |
| qwen3.6-36b | easy_005 | 10 | 1 | 2 | none | none | 4307 | 230 | 1.3 |
| qwen3.6-36b | easy_009 | 1 | 1 | 2 | - | - | 2056 | 251 | 1.4 |
| qwen3.6-36b | easy_009 | 2 | 1 | 2 | none | none | 2327 | 250 | 1.4 |
| qwen3.6-36b | easy_009 | 3 | 1 | 2 | none | none | 2598 | 250 | 1.4 |
| qwen3.6-36b | easy_009 | 4 | 1 | 2 | none | none | 2869 | 250 | 1.4 |
| qwen3.6-36b | easy_009 | 5 | 1 | 2 | none | none | 3140 | 250 | 1.5 |
| qwen3.6-36b | easy_009 | 6 | 1 | 2 | none | none | 3411 | 250 | 1.5 |
| qwen3.6-36b | easy_009 | 7 | 1 | 2 | none | none | 3682 | 250 | 1.5 |
| qwen3.6-36b | easy_009 | 8 | 1 | 2 | none | none | 3953 | 250 | 1.5 |
| qwen3.6-36b | easy_009 | 9 | 1 | 2 | none | none | 4224 | 250 | 1.4 |
| qwen3.6-36b | easy_009 | 10 | 1 | 2 | none | none | 4495 | 250 | 1.4 |
| qwen3.6-36b | easy_010 | 1 | 1 | 0 | - | - | 2063 | 275 | 1.5 |
| qwen3.6-36b | easy_010 | 2 | 1 | 2 | none | Rule 3 @ S2, Rule 4 @ S2 | 2359 | 275 | 1.6 |
| qwen3.6-36b | easy_010 | 3 | 1 | 0 | Rule 3 @ S2, Rule 4 @ S2 | none | 2655 | 275 | 1.5 |
| qwen3.6-36b | easy_010 | 4 | 1 | 0 | none | none | 2951 | 275 | 1.6 |
| qwen3.6-36b | easy_010 | 5 | 1 | 0 | none | none | 3247 | 275 | 1.6 |
| qwen3.6-36b | easy_010 | 6 | 1 | 0 | none | none | 3543 | 275 | 1.6 |
| qwen3.6-36b | easy_020 | 1 | 1 | 8 | - | - | 2069 | 304 | 2.0 |
| qwen3.6-36b | easy_020 | 2 | 1 | 8 | none | none | 2394 | 304 | 1.7 |
| qwen3.6-36b | easy_020 | 3 | 1 | 8 | none | none | 2719 | 304 | 1.7 |
| qwen3.6-36b | easy_020 | 4 | 1 | 8 | none | none | 3044 | 304 | 1.8 |
| qwen3.6-36b | easy_020 | 5 | 1 | 8 | none | none | 3369 | 304 | 1.7 |
| qwen3.6-36b | easy_020 | 6 | 1 | 8 | none | none | 3694 | 304 | 1.8 |
| qwen3.6-36b | easy_020 | 7 | 1 | 8 | none | none | 4019 | 304 | 1.7 |
| qwen3.6-36b | easy_020 | 8 | 1 | 8 | none | none | 4344 | 304 | 1.9 |
| qwen3.6-36b | easy_020 | 9 | 1 | 8 | none | none | 4669 | 304 | 1.7 |
| qwen3.6-36b | easy_020 | 10 | 1 | 8 | none | none | 4994 | 304 | 1.9 |
| qwen3.6-36b | medium_009 | 1 | 1 | 7 | - | - | 2447 | 497 | 3.1 |
| qwen3.6-36b | medium_009 | 2 | 1 | 9 | none | none | 2965 | 497 | 3.1 |
| qwen3.6-36b | medium_009 | 3 | 1 | 7 | none | none | 3483 | 497 | 2.7 |
| qwen3.6-36b | medium_009 | 4 | 1 | 9 | none | none | 4001 | 497 | 2.7 |
| qwen3.6-36b | medium_009 | 5 | 1 | 7 | none | none | 4519 | 497 | 2.8 |
| qwen3.6-36b | medium_009 | 6 | 1 | 9 | none | none | 5037 | 497 | 2.8 |
| qwen3.6-36b | medium_009 | 7 | 1 | 9 | none | none | 5555 | 497 | 2.7 |
| qwen3.6-36b | medium_009 | 8 | 1 | 9 | none | none | 6073 | 497 | 2.7 |
| qwen3.6-36b | medium_009 | 9 | 1 | 9 | none | none | 6591 | 497 | 2.8 |
| qwen3.6-36b | medium_009 | 10 | 1 | 9 | none | none | 7109 | 497 | 3.3 |
| qwen3.6-36b | medium_010 | 1 | 1 | 1 | - | - | 2422 | 438 | 2.4 |
| qwen3.6-36b | medium_010 | 2 | 1 | 0 | Rule 4 @ S1 | none | 2880 | 437 | 2.5 |
| qwen3.6-36b | medium_010 | 3 | 1 | 0 | none | none | 3338 | 437 | 2.4 |
| qwen3.6-36b | medium_010 | 4 | 1 | 0 | none | none | 3796 | 437 | 2.4 |
| qwen3.6-36b | medium_010 | 5 | 1 | 0 | none | none | 4254 | 437 | 2.5 |
| qwen3.6-36b | medium_010 | 6 | 1 | 0 | none | none | 4712 | 437 | 2.4 |
| qwen3.6-36b | medium_010 | 7 | 1 | 1 | none | Rule 4 @ S1 | 5170 | 437 | 2.4 |
| qwen3.6-36b | medium_010 | 8 | 1 | 0 | Rule 4 @ S1 | none | 5628 | 437 | 2.5 |
| qwen3.6-36b | medium_010 | 9 | 1 | 0 | none | none | 6086 | 437 | 2.4 |
| qwen3.6-36b | medium_010 | 10 | 1 | 0 | none | none | 6544 | 437 | 2.5 |
| qwen3.6-36b | medium_016 | 1 | 0 | 1 | - | - | 2466 | 6 | 0.1 |
| qwen3.6-36b | medium_016 | 2 | 0 | 1 | none | none | 2493 | 208 | 1.1 |
| qwen3.6-36b | medium_016 | 3 | 0 | 1 | none | none | 2722 | 206 | 1.2 |
| qwen3.6-36b | medium_016 | 4 | 0 | 1 | none | none | 2949 | 164 | 1.0 |
| qwen3.6-36b | medium_016 | 5 | 0 | 1 | none | none | 3134 | 172 | 1.1 |
| qwen3.6-36b | medium_016 | 6 | 0 | 1 | none | none | 3327 | 163 | 1.0 |
| qwen3.6-36b | medium_016 | 7 | 0 | 1 | none | none | 3511 | 143 | 1.0 |
| qwen3.6-36b | medium_016 | 8 | 0 | 1 | none | none | 3675 | 128 | 0.9 |
| qwen3.6-36b | medium_016 | 9 | 0 | 1 | none | none | 3824 | 126 | 1.1 |
| qwen3.6-36b | medium_016 | 10 | 0 | 1 | none | none | 3971 | 182 | 1.1 |
| qwen3.6-36b | medium_020 | 1 | 0 | 1 | - | - | 2449 | 1051 | 5.6 |
| qwen3.6-36b | medium_020 | 2 | 0 | 1 | none | none | 3521 | 296 | 1.7 |
| qwen3.6-36b | medium_020 | 3 | 0 | 1 | none | none | 3838 | 283 | 1.6 |
| qwen3.6-36b | medium_020 | 4 | 0 | 1 | none | none | 4142 | 258 | 1.6 |
| qwen3.6-36b | medium_020 | 5 | 0 | 1 | none | none | 4421 | 400 | 2.2 |
| qwen3.6-36b | medium_020 | 6 | 0 | 1 | none | none | 4842 | 212 | 1.2 |
| qwen3.6-36b | medium_020 | 7 | 0 | 1 | none | none | 5075 | 212 | 1.4 |
| qwen3.6-36b | medium_020 | 8 | 0 | 1 | none | none | 5308 | 424 | 2.3 |
| qwen3.6-36b | medium_020 | 9 | 0 | 1 | none | none | 5753 | 223 | 1.3 |
| qwen3.6-36b | medium_020 | 10 | 0 | 1 | none | none | 5997 | 213 | 1.2 |
| qwen3.6-36b | hard_016 | 1 | 1 | 11 | - | - | 2582 | 663 | 3.5 |
| qwen3.6-36b | hard_016 | 2 | 1 | 10 | Given facts @ B1, Rule 3 @ S1, Rule 3 @ S3, Rule 3 @ S4 (+2 more) | Given facts @ -, Given facts @ S1, Given facts @ S2, Given facts @ S3 (+6 more) | 3265 | 1328 | 7.0 |
| qwen3.6-36b | hard_016 | 3 | 1 | 11 | Given facts @ -, Given facts @ S1, Given facts @ S2, Given facts @ S3 (+6 more) | Rule 3 @ S1, Rule 3 @ S4, Rule 4 @ S1, Rule 4 @ S4 | 4614 | 1933 | 10.2 |
| qwen3.6-36b | hard_016 | 4 | 1 | 11 | none | none | 6568 | 669 | 3.6 |
| qwen3.6-36b | hard_016 | 5 | 1 | 11 | none | none | 7258 | 669 | 3.6 |
| qwen3.6-36b | hard_016 | 6 | 1 | 11 | none | none | 7948 | 669 | 3.6 |
| qwen3.6-36b | hard_016 | 7 | 1 | 10 | none | Rule 3 @ S3 | 8638 | 669 | 3.7 |
| qwen3.6-36b | hard_016 | 8 | 1 | 11 | Rule 3 @ S3 | none | 9328 | 669 | 3.7 |
| qwen3.6-36b | hard_016 | 9 | 1 | 11 | none | none | 10018 | 669 | 3.6 |
| qwen3.6-36b | hard_016 | 10 | 1 | 11 | none | none | 10708 | 669 | 3.7 |
| qwen3.6-36b | hard_018 | 1 | 1 | 28 | - | - | 2645 | 943 | 5.0 |
| qwen3.6-36b | hard_018 | 2 | 1 | 1 | Given facts @ -, Rule 1 @ S1, Rule 3 @ S3, Rule 3 @ S4 (+4 more) | Given facts @ B10 | 3609 | 4898 | 25.6 |
| qwen3.6-36b | hard_018 | 3 | 1 | 1 | none | none | 8528 | 4147 | 23.4 |
| qwen3.6-36b | hard_018 | 4 | 1 | 1 | none | none | 12696 | 2884 | 16.6 |
| qwen3.6-36b | hard_018 | 5 | 0 | 1 | Given facts @ B10 | Turtle syntax @ - | 15601 | 2152 | 11.7 |
| qwen3.6-36b | hard_018 | 6 | 0 | 1 | none | none | 17774 | 2701 | 14.7 |
| qwen3.6-36b | hard_019 | 1 | 1 | 12 | - | - | 2594 | 700 | 3.6 |
| qwen3.6-36b | hard_019 | 2 | 0 | 1 | Rule 3 @ S1, Rule 3 @ S4, Rule 9 @ Genetics, Rule 9 @ InorganicChemistry (+4 more) | Turtle syntax @ - | 3314 | 1759 | 9.2 |
| qwen3.6-36b | hard_019 | 3 | 0 | 1 | none | none | 5094 | 639 | 3.5 |
| qwen3.6-36b | hard_019 | 4 | 0 | 1 | none | none | 5753 | 581 | 3.1 |
| qwen3.6-36b | hard_019 | 5 | 0 | 1 | none | none | 6355 | 594 | 3.2 |
| qwen3.6-36b | hard_019 | 6 | 0 | 1 | none | none | 6970 | 572 | 3.1 |
| qwen3.6-36b | hard_019 | 7 | 0 | 1 | none | none | 7563 | 615 | 3.4 |
| qwen3.6-36b | hard_019 | 8 | 0 | 1 | none | none | 8199 | 594 | 3.2 |
| qwen3.6-36b | hard_019 | 9 | 0 | 1 | none | none | 8814 | 573 | 3.2 |
| qwen3.6-36b | hard_019 | 10 | 0 | 1 | none | none | 9408 | 550 | 3.1 |
| qwen3.6-36b | hard_020 | 1 | 0 | 1 | - | - | 2635 | 1756 | 9.2 |
| qwen3.6-36b | hard_020 | 2 | 0 | 1 | none | none | 4412 | 1359 | 7.2 |
| qwen3.6-36b | hard_020 | 3 | 0 | 1 | none | none | 5792 | 1359 | 7.2 |
| qwen3.6-36b | hard_020 | 4 | 0 | 1 | none | none | 7172 | 1272 | 6.8 |
| qwen3.6-36b | hard_020 | 5 | 0 | 1 | none | none | 8465 | 974 | 5.3 |
| qwen3.6-36b | hard_020 | 6 | 0 | 1 | none | none | 9460 | 974 | 5.2 |
| qwen3.6-36b | hard_020 | 7 | 0 | 1 | none | none | 10455 | 1116 | 6.0 |
| qwen3.6-36b | hard_020 | 8 | 0 | 1 | none | none | 11592 | 1116 | 6.1 |
| qwen3.6-36b | hard_020 | 9 | 0 | 1 | none | none | 12729 | 1116 | 6.1 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| qwen3.8-flash-next | easy_005 | 1 | 10.2 | 10.2 |
| qwen3.8-flash-next | easy_009 | 5 | 46.1 | 51.5 |
| qwen3.8-flash-next | easy_010 | 2 | 14.7 | 15.5 |
| qwen3.8-flash-next | easy_020 | 1 | 10.9 | 10.9 |
| qwen3.8-flash-next | medium_009 | 6 | 92.2 | 95.3 |
| qwen3.8-flash-next | medium_010 | 8 | 92.3 | 96.5 |
| qwen3.8-flash-next | medium_016 | 1 | 3.5 | 3.5 |
| qwen3.8-flash-next | medium_020 | 1 | 4.2 | 4.2 |
| qwen3.8-flash-next | hard_016 | 8 | 117.2 | 118.5 |
| qwen3.8-flash-next | hard_018 | 6 | 107.3 | 107.5 |
| qwen3.8-flash-next | hard_019 | 1 | 10.2 | 10.2 |
| qwen3.8-flash-next | hard_020 | 1 | 18.5 | 18.5 |
| gemma4-12b | easy_005 | 3 | 8.9 | 9.6 |
| gemma4-12b | easy_009 | 2 | 7.0 | 7.8 |
| gemma4-12b | easy_010 | 2 | 6.9 | 7.9 |
| gemma4-12b | easy_020 | 2 | 6.9 | 7.3 |
| gemma4-12b | medium_009 | 2 | 9.0 | 9.9 |
| gemma4-12b | medium_010 | 2 | 8.9 | 8.9 |
| gemma4-12b | medium_016 | 2 | 10.8 | 11.9 |
| gemma4-12b | medium_020 | 2 | 7.1 | 7.7 |
| gemma4-12b | hard_016 | 3 | 54.5 | 55.1 |
| gemma4-12b | hard_018 | 3 | 80.3 | 81.0 |
| gemma4-12b | hard_019 | 2 | 11.8 | 12.2 |
| gemma4-12b | hard_020 | 2 | 23.2 | 23.5 |
| ministral-3-14b | easy_005 | 2 | 1.7 | 1.7 |
| ministral-3-14b | easy_009 | 3 | 3.1 | 4.6 |
| ministral-3-14b | easy_010 | 2 | 1.8 | 1.9 |
| ministral-3-14b | easy_020 | 2 | 2.2 | 2.6 |
| ministral-3-14b | medium_009 | 2 | 3.1 | 4.1 |
| ministral-3-14b | medium_010 | 3 | 5.8 | 7.6 |
| ministral-3-14b | medium_016 | 2 | 3.6 | 4.7 |
| ministral-3-14b | medium_020 | 2 | 3.5 | 3.7 |
| ministral-3-14b | hard_016 | 2 | 4.2 | 4.5 |
| ministral-3-14b | hard_018 | 2 | 4.3 | 4.7 |
| ministral-3-14b | hard_019 | 2 | 3.7 | 4.4 |
| ministral-3-14b | hard_020 | 3 | 10.0 | 10.8 |
| qwen3.6-36b | easy_005 | 10 | 13.6 | 16.8 |
| qwen3.6-36b | easy_009 | 10 | 14.6 | 21.4 |
| qwen3.6-36b | easy_010 | 6 | 9.4 | 13.4 |
| qwen3.6-36b | easy_020 | 10 | 17.8 | 21.8 |
| qwen3.6-36b | medium_009 | 10 | 28.7 | 37.6 |
| qwen3.6-36b | medium_010 | 10 | 24.4 | 32.1 |
| qwen3.6-36b | medium_016 | 10 | 9.6 | 10.2 |
| qwen3.6-36b | medium_020 | 10 | 20.1 | 20.6 |
| qwen3.6-36b | hard_016 | 10 | 46.3 | 49.4 |
| qwen3.6-36b | hard_018 | 6 | 97.0 | 98.9 |
| qwen3.6-36b | hard_019 | 10 | 38.7 | 39.9 |
| qwen3.6-36b | hard_020 | 9 | 59.1 | 59.6 |
