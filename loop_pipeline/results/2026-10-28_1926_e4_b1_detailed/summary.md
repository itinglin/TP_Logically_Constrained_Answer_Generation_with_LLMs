# Experiment 2026-10-28_1926_e4_b1_detailed

- **started**: 2026-10-28T19:26:07+01:00
- **wall-clock seconds**: 3261.3
- **finished**: 2026-10-28T20:20:28+01:00
- **max_rounds**: 10
- **temperature**: 0.7
- **feedback_mode**: detailed
- **precheck**: False
- **case_ids**: ['easy_009', 'easy_010', 'easy_005', 'easy_020', 'medium_009', 'medium_010', 'medium_016', 'medium_020', 'hard_016', 'hard_018', 'hard_019', 'hard_020']

## 1. Outcome per case (rN = rounds used)

| model | easy_005 (unsolv) | easy_009 (solv) | easy_010 (solv) | easy_020 (unsolv) | medium_009 (solv) | medium_010 (solv) | medium_016 (unsolv) | medium_020 (unsolv) | hard_016 (solv) | hard_018 (solv) | hard_019 (unsolv) | hard_020 (unsolv) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-flash-next | UNSOLVABLE ok (r1) | solved (r1) | solved (r1) | UNSOLVABLE ok (r1) | solved (r3) | solved (r1) | UNSOLVABLE ok (r1) | UNSOLVABLE ok (r1) | solved (r7) | failed (r6) | UNSOLVABLE ok (r1) | UNSOLVABLE ok (r1) |
| ministral-3-14b | UNSOLVABLE ok (r9) | UNSOLVABLE wrong (r4) | UNSOLVABLE wrong (r2) | UNSOLVABLE ok (r10) | UNSOLVABLE wrong (r8) | failed (r10) | failed (r10) | UNSOLVABLE ok (r2) | UNSOLVABLE wrong (r3) | UNSOLVABLE wrong (r5) | UNSOLVABLE ok (r2) | failed (r10) |
| qwen3.6-36b | failed (r10) | solved (r2) | solved (r1) | failed (r10) | solved (r6) | failed (r10) | failed (r10) | failed (r10) | failed (r10) | solved (r5) | failed (r10) | UNSOLVABLE ok (r3) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-flash-next | 5/6 | 1 | 3 | 2.6 | 6/6 | 0 | 23/25 | 76103 | 5761 | 350 | 346 | 28.9 | 13.8 |
| ministral-3-14b | 0/6 | 6 | 0 | - | 4/6 | 5 | 54/75 | 36518 | 5479 | 233 | 209 | 17.4 | 2.8 |
| qwen3.6-36b | 4/6 | 2 | 1 | 3.5 | 1/6 | 0 | 59/87 | 41184 | 5491 | 254 | 225 | 18.8 | 2.6 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| qwen3.8-flash-next | easy_005 | UNSOLVABLE | - |
| qwen3.8-flash-next | easy_009 | 0 | - |
| qwen3.8-flash-next | easy_010 | 0 | - |
| qwen3.8-flash-next | easy_020 | UNSOLVABLE | - |
| qwen3.8-flash-next | medium_009 | 1 -> 1 (-0/+0) -> 0 (-1/+0) | Turtle syntax x2 |
| qwen3.8-flash-next | medium_010 | 0 | - |
| qwen3.8-flash-next | medium_016 | UNSOLVABLE | - |
| qwen3.8-flash-next | medium_020 | UNSOLVABLE | - |
| qwen3.8-flash-next | hard_016 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 11 (-0/+10) -> 1 (-10/+0) -> 1 (-0/+0) -> 0 (-1/+0) | Given facts x11, Rule 9 x5 |
| qwen3.8-flash-next | hard_018 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Given facts x6 |
| qwen3.8-flash-next | hard_019 | UNSOLVABLE | - |
| qwen3.8-flash-next | hard_020 | UNSOLVABLE | - |
| ministral-3-14b | easy_005 | 2 -> 3 (-1/+1) -> 3 (-1/+2) -> 1 (-3/+1) -> 1 (-0/+0) -> 3 (-1/+3) -> 1 (-3/+1) -> 6 (-1/+6) -> UNSOLVABLE (-6/+0) | Rule 2 x8, Rule 3 x6, Rule 4 x3 |
| ministral-3-14b | easy_009 | 1 -> 3 (-1/+3) -> 2 (-2/+1) -> UNSOLVABLE (-2/+0) | Rule 3 x5, Rule 4 x1 |
| ministral-3-14b | easy_010 | 2 -> UNSOLVABLE (-2/+0) | Rule 4 x2 |
| ministral-3-14b | easy_020 | 5 -> 4 (-5/+3) -> 8 (-2/+2) -> 8 (-2/+0) -> 8 (-0/+0) -> 1 (-1/+1) -> 1 (-0/+0) -> 1 (-0/+0) -> 4 (-1/+4) -> UNSOLVABLE (-4/+0) | Rule 3 x26, Given facts x5, Rule 2 x4 |
| ministral-3-14b | medium_009 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 14 (-1/+9) -> 1 (-9/+1) -> 10 (-0/+5) -> UNSOLVABLE (-6/+0) | Rule 3 x12, Given facts x9, Turtle syntax x4 |
| ministral-3-14b | medium_010 | 10 -> 3 (-9/+1) -> 2 (-1/+2) -> 2 (-2/+2) -> 2 (-1/+1) -> 2 (-1/+1) -> 1 (-2/+1) -> 10 (-1/+10) -> 1 (-10/+1) -> 1 (-1/+1) | Given facts x12, Rule 4 x10, Rule 3 x7 |
| ministral-3-14b | medium_016 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 5 (-1/+5) -> 14 (-2/+6) -> 1 (-9/+1) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Given facts x9, Turtle syntax x8, Rule 7 x7 |
| ministral-3-14b | medium_020 | 15 -> UNSOLVABLE (-7/+0) | Rule 3 x7, Rule 7 x3, Given facts x2 |
| ministral-3-14b | hard_016 | 1 -> 17 (-1/+14) -> UNSOLVABLE (-14/+0) | Given facts x11, Rule 9 x3, Rule 3 x2 |
| ministral-3-14b | hard_018 | 22 -> 6 (-13/+2) -> 7 (-3/+5) -> 5 (-2/+1) -> UNSOLVABLE (-4/+0) | Given facts x19, Rule 3 x14, Rule 7 x4 |
| ministral-3-14b | hard_019 | 3 -> UNSOLVABLE (-2/+0) | Rule 3 x2, Rule 4 x1 |
| ministral-3-14b | hard_020 | 11 -> 11 (-7/+5) -> 17 (-5/+10) -> 6 (-11/+4) -> 9 (-4/+6) -> 8 (-5/+6) -> 11 (-4/+3) -> 13 (-3/+6) -> 7 (-8/+4) -> 3 (-6/+3) | Rule 3 x39, Rule 7 x33, Rule 4 x11 |
| qwen3.6-36b | easy_005 | 2 -> 2 (-0/+0) -> 2 (-0/+0) -> 2 (-0/+0) -> 2 (-0/+0) -> 2 (-0/+0) -> 2 (-0/+0) -> 2 (-0/+0) -> 2 (-0/+0) -> 2 (-0/+0) | Rule 3 x20 |
| qwen3.6-36b | easy_009 | 1 -> 0 (-1/+0) | Rule 3 x1 |
| qwen3.6-36b | easy_010 | 0 | - |
| qwen3.6-36b | easy_020 | 8 -> 9 (-0/+1) -> 7 (-1/+3) -> 8 (-3/+0) -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) -> 9 (-0/+1) -> 8 (-1/+0) -> 8 (-0/+0) | Rule 3 x78, Rule 4 x3 |
| qwen3.6-36b | medium_009 | 5 -> 7 (-3/+2) -> 4 (-2/+4) -> 8 (-3/+2) -> 34 (-2/+27) -> 0 (-28/+0) | Given facts x20, Rule 3 x17, Rule 1 x10 |
| qwen3.6-36b | medium_010 | 16 -> 2 (-14/+2) -> 4 (-1/+1) -> 4 (-2/+2) -> 2 (-1/+1) -> 3 (-0/+0) -> 4 (-1/+1) -> 2 (-1/+1) -> 2 (-0/+0) -> 4 (-1/+1) | Rule 3 x29, Given facts x13, Rule 4 x1 |
| qwen3.6-36b | medium_016 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x10 |
| qwen3.6-36b | medium_020 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x10 |
| qwen3.6-36b | hard_016 | 4 -> 3 (-2/+2) -> 2 (-1/+0) -> 2 (-0/+0) -> 2 (-0/+0) -> 2 (-0/+0) -> 2 (-0/+0) -> 2 (-0/+0) -> 2 (-0/+0) -> 2 (-0/+0) | Rule 3 x22, Rule 4 x1 |
| qwen3.6-36b | hard_018 | 13 -> 2 (-4/+2) -> 5 (-2/+3) -> 1 (-3/+1) -> 0 (-1/+0) | Rule 3 x12, Rule 4 x5, Rule 7 x4 |
| qwen3.6-36b | hard_019 | 20 -> 5 (-9/+2) -> 5 (-0/+0) -> 5 (-0/+0) -> 1 (-4/+1) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Rule 3 x17, Rule 6 x7, Rule 9 x6 |
| qwen3.6-36b | hard_020 | 1 -> 1 (-0/+0) -> UNSOLVABLE (-1/+0) | Turtle syntax x2 |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-flash-next | easy_005 | 1 | 1 | UNSOLVABLE | - | - | 2084 | 1358 | 6.4 |
| qwen3.8-flash-next | easy_009 | 1 | 1 | 0 | - | - | 2092 | 1159 | 5.2 |
| qwen3.8-flash-next | easy_010 | 1 | 1 | 0 | - | - | 2099 | 1327 | 6.0 |
| qwen3.8-flash-next | easy_020 | 1 | 1 | UNSOLVABLE | - | - | 2105 | 1094 | 5.2 |
| qwen3.8-flash-next | medium_009 | 1 | 0 | 1 | - | - | 2483 | 4096 | 19.2 |
| qwen3.8-flash-next | medium_009 | 2 | 0 | 1 | none | none | 2804 | 4096 | 18.9 |
| qwen3.8-flash-next | medium_009 | 3 | 1 | 0 | Turtle syntax @ - | none | 3116 | 3326 | 14.8 |
| qwen3.8-flash-next | medium_010 | 1 | 1 | 0 | - | - | 2458 | 2609 | 11.8 |
| qwen3.8-flash-next | medium_016 | 1 | 1 | UNSOLVABLE | - | - | 2502 | 744 | 3.3 |
| qwen3.8-flash-next | medium_020 | 1 | 1 | UNSOLVABLE | - | - | 2485 | 783 | 3.7 |
| qwen3.8-flash-next | hard_016 | 1 | 1 | 1 | - | - | 2618 | 4096 | 18.8 |
| qwen3.8-flash-next | hard_016 | 2 | 1 | 1 | none | none | 2693 | 4096 | 17.9 |
| qwen3.8-flash-next | hard_016 | 3 | 1 | 1 | none | none | 2768 | 4096 | 19.1 |
| qwen3.8-flash-next | hard_016 | 4 | 1 | 11 | none | Given facts @ S1, Given facts @ S2, Given facts @ S3, Given facts @ S4 (+6 more) | 2843 | 4096 | 18.7 |
| qwen3.8-flash-next | hard_016 | 5 | 1 | 1 | Given facts @ S1, Given facts @ S2, Given facts @ S3, Given facts @ S4 (+6 more) | none | 3346 | 4096 | 18.6 |
| qwen3.8-flash-next | hard_016 | 6 | 1 | 1 | none | none | 3421 | 4096 | 18.6 |
| qwen3.8-flash-next | hard_016 | 7 | 1 | 0 | Given facts @ - | none | 3496 | 2302 | 8.0 |
| qwen3.8-flash-next | hard_018 | 1 | 1 | 1 | - | - | 2681 | 4096 | 19.0 |
| qwen3.8-flash-next | hard_018 | 2 | 1 | 1 | none | none | 2756 | 4096 | 18.8 |
| qwen3.8-flash-next | hard_018 | 3 | 1 | 1 | none | none | 2831 | 4096 | 18.1 |
| qwen3.8-flash-next | hard_018 | 4 | 1 | 1 | none | none | 2906 | 4096 | 18.5 |
| qwen3.8-flash-next | hard_018 | 5 | 1 | 1 | none | none | 2981 | 4096 | 18.7 |
| qwen3.8-flash-next | hard_018 | 6 | 1 | 1 | none | none | 3056 | 4096 | 19.1 |
| qwen3.8-flash-next | hard_019 | 1 | 1 | UNSOLVABLE | - | - | 2630 | 1911 | 9.1 |
| qwen3.8-flash-next | hard_020 | 1 | 1 | UNSOLVABLE | - | - | 2671 | 2146 | 10.6 |
| ministral-3-14b | easy_005 | 1 | 1 | 2 | - | - | 1994 | 225 | 1.3 |
| ministral-3-14b | easy_005 | 2 | 1 | 3 | Rule 2 @ B6 | Rule 3 @ S3 | 2298 | 274 | 1.5 |
| ministral-3-14b | easy_005 | 3 | 1 | 3 | Rule 4 @ S2 | Rule 2 @ B5, Rule 3 @ S1 | 2728 | 270 | 1.5 |
| ministral-3-14b | easy_005 | 4 | 0 | 1 | Rule 2 @ B5, Rule 3 @ S1, Rule 3 @ S3 | Turtle syntax @ - | 3141 | 142 | 0.9 |
| ministral-3-14b | easy_005 | 5 | 0 | 1 | none | none | 3398 | 103 | 0.6 |
| ministral-3-14b | easy_005 | 6 | 1 | 3 | Turtle syntax @ - | Rule 3 @ S1, Rule 3 @ S3, Rule 4 @ S2 | 3614 | 304 | 1.7 |
| ministral-3-14b | easy_005 | 7 | 0 | 1 | Rule 3 @ S1, Rule 3 @ S3, Rule 4 @ S2 | Turtle syntax @ - | 4074 | 278 | 1.6 |
| ministral-3-14b | easy_005 | 8 | 1 | 6 | Turtle syntax @ - | Rule 2 @ B1, Rule 2 @ B2, Rule 2 @ B3, Rule 2 @ B4 (+2 more) | 4458 | 243 | 1.4 |
| ministral-3-14b | easy_005 | 9 | 1 | UNSOLVABLE | Rule 2 @ B1, Rule 2 @ B2, Rule 2 @ B3, Rule 2 @ B4 (+2 more) | none | 4843 | 130 | 0.8 |
| ministral-3-14b | easy_009 | 1 | 1 | 1 | - | - | 2002 | 268 | 1.6 |
| ministral-3-14b | easy_009 | 2 | 1 | 3 | Rule 3 @ S2 | Rule 3 @ S1, Rule 3 @ S4, Rule 4 @ S1 | 2345 | 268 | 1.5 |
| ministral-3-14b | easy_009 | 3 | 1 | 2 | Rule 3 @ S1, Rule 4 @ S1 | Rule 3 @ S2 | 2768 | 268 | 1.5 |
| ministral-3-14b | easy_009 | 4 | 1 | UNSOLVABLE | Rule 3 @ S2, Rule 3 @ S4 | none | 3159 | 86 | 0.5 |
| ministral-3-14b | easy_010 | 1 | 1 | 2 | - | - | 2009 | 260 | 1.5 |
| ministral-3-14b | easy_010 | 2 | 1 | UNSOLVABLE | Rule 4 @ S2, Rule 4 @ S4 | none | 2361 | 156 | 0.9 |
| ministral-3-14b | easy_020 | 1 | 1 | 5 | - | - | 2015 | 351 | 1.9 |
| ministral-3-14b | easy_020 | 2 | 1 | 4 | Given facts @ -, Given facts @ S1, Given facts @ S2, Given facts @ S3 (+1 more) | Rule 2 @ B9, Rule 3 @ S1, Rule 4 @ S1 | 2549 | 288 | 1.6 |
| ministral-3-14b | easy_020 | 3 | 1 | 8 | Rule 2 @ B9, Rule 4 @ S1 | Rule 3 @ S2, Rule 3 @ S3 | 3012 | 297 | 1.7 |
| ministral-3-14b | easy_020 | 4 | 1 | 8 | Rule 3 @ S1, Rule 3 @ S2 | none | 3714 | 531 | 3.0 |
| ministral-3-14b | easy_020 | 5 | 1 | 8 | none | none | 4653 | 571 | 3.2 |
| ministral-3-14b | easy_020 | 6 | 0 | 1 | Rule 3 @ S3 | Turtle syntax @ - | 5632 | 455 | 2.6 |
| ministral-3-14b | easy_020 | 7 | 0 | 1 | none | none | 6187 | 527 | 3.0 |
| ministral-3-14b | easy_020 | 8 | 0 | 1 | none | none | 6827 | 420 | 2.4 |
| ministral-3-14b | easy_020 | 9 | 1 | 4 | Turtle syntax @ - | Given facts @ S3, Rule 2 @ B5, Rule 2 @ B6, Rule 2 @ B9 | 7359 | 436 | 2.5 |
| ministral-3-14b | easy_020 | 10 | 1 | UNSOLVABLE | Given facts @ S3, Rule 2 @ B5, Rule 2 @ B6, Rule 2 @ B9 | none | 7910 | 188 | 1.1 |
| ministral-3-14b | medium_009 | 1 | 0 | 1 | - | - | 2368 | 410 | 2.3 |
| ministral-3-14b | medium_009 | 2 | 0 | 1 | none | none | 2907 | 410 | 2.3 |
| ministral-3-14b | medium_009 | 3 | 0 | 1 | none | none | 3446 | 420 | 2.4 |
| ministral-3-14b | medium_009 | 4 | 0 | 1 | none | none | 3993 | 425 | 2.4 |
| ministral-3-14b | medium_009 | 5 | 1 | 14 | Turtle syntax @ - | Given facts @ B2, Given facts @ B3, Given facts @ B4, Given facts @ B6 (+5 more) | 4539 | 567 | 3.2 |
| ministral-3-14b | medium_009 | 6 | 1 | 1 | Given facts @ B2, Given facts @ B3, Given facts @ B4, Given facts @ B6 (+5 more) | Rule 4 @ S1 | 5652 | 536 | 3.1 |
| ministral-3-14b | medium_009 | 7 | 1 | 10 | none | Given facts @ S3, Given facts @ S4, Rule 3 @ S1, Rule 3 @ S2 (+1 more) | 6248 | 770 | 4.4 |
| ministral-3-14b | medium_009 | 8 | 1 | UNSOLVABLE | Given facts @ S3, Given facts @ S4, Rule 3 @ S1, Rule 3 @ S2 (+2 more) | none | 7459 | 310 | 1.8 |
| ministral-3-14b | medium_010 | 1 | 1 | 10 | - | - | 2342 | 449 | 2.5 |
| ministral-3-14b | medium_010 | 2 | 1 | 3 | Given facts @ B1, Given facts @ B2, Given facts @ B3, Given facts @ B4 (+5 more) | Rule 3 @ S3 | 3109 | 507 | 2.8 |
| ministral-3-14b | medium_010 | 3 | 1 | 2 | Rule 3 @ S3 | Given facts @ -, Rule 4 @ S1 | 3786 | 476 | 2.8 |
| ministral-3-14b | medium_010 | 4 | 1 | 2 | Given facts @ -, Rule 4 @ S1 | Given facts @ S3, Rule 3 @ S3 | 4346 | 507 | 2.9 |
| ministral-3-14b | medium_010 | 5 | 1 | 2 | Given facts @ S3 | Rule 4 @ S4 | 4956 | 546 | 3.1 |
| ministral-3-14b | medium_010 | 6 | 1 | 2 | Rule 4 @ S4 | Rule 4 @ S1 | 5609 | 564 | 3.2 |
| ministral-3-14b | medium_010 | 7 | 0 | 1 | Rule 3 @ S3, Rule 4 @ S1 | Turtle syntax @ - | 6281 | 542 | 3.1 |
| ministral-3-14b | medium_010 | 8 | 1 | 10 | Turtle syntax @ - | Given facts @ -, Given facts @ S3, Rule 3 @ S3, Rule 4 @ S1 (+6 more) | 6940 | 611 | 3.5 |
| ministral-3-14b | medium_010 | 9 | 0 | 1 | Given facts @ -, Given facts @ S3, Rule 3 @ S3, Rule 4 @ S1 (+6 more) | Turtle syntax @ - | 7946 | 484 | 2.8 |
| ministral-3-14b | medium_010 | 10 | 1 | 1 | Turtle syntax @ - | Rule 4 @ S1 | 8547 | 675 | 3.9 |
| ministral-3-14b | medium_016 | 1 | 0 | 1 | - | - | 2387 | 414 | 2.3 |
| ministral-3-14b | medium_016 | 2 | 0 | 1 | none | none | 2932 | 470 | 2.6 |
| ministral-3-14b | medium_016 | 3 | 0 | 1 | none | none | 3534 | 419 | 2.4 |
| ministral-3-14b | medium_016 | 4 | 0 | 1 | none | none | 4084 | 459 | 2.6 |
| ministral-3-14b | medium_016 | 5 | 1 | 5 | Turtle syntax @ - | Given facts @ B6, Rule 6 @ B7, Rule 7 @ S2, Rule 7 @ S3 (+1 more) | 4673 | 609 | 3.4 |
| ministral-3-14b | medium_016 | 6 | 1 | 14 | Given facts @ B6, Rule 6 @ B7 | Given facts @ S3, Given facts @ S4, Given facts @ S5, Rule 3 @ S2 (+2 more) | 5500 | 623 | 3.5 |
| ministral-3-14b | medium_016 | 7 | 0 | 1 | Given facts @ S3, Given facts @ S4, Given facts @ S5, Rule 3 @ S2 (+5 more) | Turtle syntax @ - | 6640 | 360 | 2.1 |
| ministral-3-14b | medium_016 | 8 | 0 | 1 | none | none | 7115 | 189 | 1.1 |
| ministral-3-14b | medium_016 | 9 | 0 | 1 | none | none | 7422 | 134 | 0.8 |
| ministral-3-14b | medium_016 | 10 | 0 | 1 | none | none | 7673 | 104 | 0.6 |
| ministral-3-14b | medium_020 | 1 | 1 | 15 | - | - | 2369 | 455 | 2.5 |
| ministral-3-14b | medium_020 | 2 | 1 | UNSOLVABLE | Given facts @ B1, Rule 3 @ S3, Rule 3 @ S4, Rule 4 @ S3 (+3 more) | none | 3492 | 156 | 0.9 |
| ministral-3-14b | hard_016 | 1 | 0 | 1 | - | - | 2502 | 532 | 3.0 |
| ministral-3-14b | hard_016 | 2 | 1 | 17 | Turtle syntax @ - | Given facts @ B1, Given facts @ B10, Given facts @ B11, Given facts @ B2 (+10 more) | 3165 | 479 | 2.7 |
| ministral-3-14b | hard_016 | 3 | 1 | UNSOLVABLE | Given facts @ B1, Given facts @ B10, Given facts @ B11, Given facts @ B2 (+10 more) | none | 4236 | 138 | 0.8 |
| ministral-3-14b | hard_018 | 1 | 1 | 22 | - | - | 2566 | 654 | 3.6 |
| ministral-3-14b | hard_018 | 2 | 1 | 6 | Given facts @ B1, Given facts @ B11, Given facts @ B12, Given facts @ B2 (+9 more) | Rule 3 @ S6, Rule 4 @ S6 | 3905 | 838 | 4.7 |
| ministral-3-14b | hard_018 | 3 | 1 | 7 | Rule 3 @ S6, Rule 4 @ S6, Rule 6 @ B8 | Given facts @ S6, Rule 3 @ S3, Rule 3 @ S4, Rule 7 @ S2 (+1 more) | 5030 | 838 | 4.7 |
| ministral-3-14b | hard_018 | 4 | 1 | 5 | Given facts @ S6, Rule 3 @ S3 | Given facts @ B13 | 6221 | 927 | 5.3 |
| ministral-3-14b | hard_018 | 5 | 1 | UNSOLVABLE | Given facts @ B13, Rule 3 @ S4, Rule 7 @ S2, Rule 7 @ S4 | none | 7406 | 252 | 1.5 |
| ministral-3-14b | hard_019 | 1 | 1 | 3 | - | - | 2516 | 690 | 3.9 |
| ministral-3-14b | hard_019 | 2 | 1 | UNSOLVABLE | Rule 3 @ S1, Rule 4 @ S2 | none | 3364 | 173 | 1.0 |
| ministral-3-14b | hard_020 | 1 | 1 | 11 | - | - | 2556 | 926 | 5.1 |
| ministral-3-14b | hard_020 | 2 | 1 | 11 | Rule 3 @ S4, Rule 4 @ S1, Rule 7 @ S1, Rule 7 @ S3 (+3 more) | Rule 3 @ S2, Rule 3 @ S6, Rule 4 @ S5, Rule 6 @ B4 (+1 more) | 3980 | 926 | 5.2 |
| ministral-3-14b | hard_020 | 3 | 1 | 17 | Rule 3 @ S2, Rule 4 @ S2, Rule 4 @ S5, Rule 6 @ B4 (+1 more) | Rule 3 @ S3, Rule 3 @ S4, Rule 4 @ S3, Rule 7 @ S3 (+6 more) | 5420 | 885 | 5.0 |
| ministral-3-14b | hard_020 | 4 | 1 | 6 | Rule 3 @ S3, Rule 3 @ S4, Rule 3 @ S6, Rule 4 @ S3 (+7 more) | Given facts @ S6, Rule 3 @ S2, Rule 4 @ S2, Rule 7 @ S2 | 7086 | 938 | 5.4 |
| ministral-3-14b | hard_020 | 5 | 1 | 9 | Given facts @ S6, Rule 3 @ S2, Rule 4 @ S2, Rule 7 @ S2 | Given facts @ B11, Given facts @ B13, Rule 3 @ S3, Rule 4 @ S3 (+2 more) | 8307 | 941 | 5.4 |
| ministral-3-14b | hard_020 | 6 | 1 | 8 | Given facts @ B11, Given facts @ B13, Rule 3 @ S3, Rule 4 @ S3 (+1 more) | Rule 3 @ S2, Rule 3 @ S4, Rule 7 @ S2, Rule 7 @ S4 (+2 more) | 9626 | 944 | 5.5 |
| ministral-3-14b | hard_020 | 7 | 1 | 11 | Rule 3 @ S4, Rule 7 @ S4, Rule 7 @ S5, Rule 7 @ Series2 | Rule 3 @ S3, Rule 4 @ S3, Rule 7 @ S3 | 10956 | 944 | 5.5 |
| ministral-3-14b | hard_020 | 8 | 1 | 13 | Rule 3 @ S1, Rule 3 @ S3, Rule 7 @ S3 | Given facts @ B7, Given facts @ S2, Rule 3 @ S4, Rule 4 @ S4 (+2 more) | 12430 | 1151 | 6.8 |
| ministral-3-14b | hard_020 | 9 | 1 | 7 | Given facts @ B7, Given facts @ S2, Rule 3 @ S2, Rule 4 @ S3 (+4 more) | Rule 3 @ S1, Rule 3 @ S6, Rule 7 @ S6, Rule 7 @ Series2 | 14142 | 1181 | 7.0 |
| ministral-3-14b | hard_020 | 10 | 1 | 3 | Rule 3 @ S1, Rule 3 @ S4, Rule 3 @ S6, Rule 7 @ S4 (+2 more) | Given facts @ B5, Rule 4 @ S3, Rule 6 @ B4 | 15679 | 1221 | 7.3 |
| qwen3.6-36b | easy_005 | 1 | 1 | 2 | - | - | 2048 | 180 | 1.0 |
| qwen3.6-36b | easy_005 | 2 | 1 | 2 | none | none | 2358 | 179 | 1.0 |
| qwen3.6-36b | easy_005 | 3 | 1 | 2 | none | none | 2668 | 179 | 1.0 |
| qwen3.6-36b | easy_005 | 4 | 1 | 2 | none | none | 2978 | 179 | 1.0 |
| qwen3.6-36b | easy_005 | 5 | 1 | 2 | none | none | 3288 | 179 | 1.0 |
| qwen3.6-36b | easy_005 | 6 | 1 | 2 | none | none | 3598 | 179 | 1.0 |
| qwen3.6-36b | easy_005 | 7 | 1 | 2 | none | none | 3908 | 179 | 1.0 |
| qwen3.6-36b | easy_005 | 8 | 1 | 2 | none | none | 4218 | 179 | 1.1 |
| qwen3.6-36b | easy_005 | 9 | 1 | 2 | none | none | 4528 | 179 | 1.1 |
| qwen3.6-36b | easy_005 | 10 | 1 | 2 | none | none | 4838 | 179 | 1.1 |
| qwen3.6-36b | easy_009 | 1 | 1 | 1 | - | - | 2056 | 221 | 1.2 |
| qwen3.6-36b | easy_009 | 2 | 1 | 0 | Rule 3 @ S2 | none | 2359 | 220 | 1.2 |
| qwen3.6-36b | easy_010 | 1 | 1 | 0 | - | - | 2063 | 282 | 1.5 |
| qwen3.6-36b | easy_020 | 1 | 1 | 8 | - | - | 2069 | 304 | 1.7 |
| qwen3.6-36b | easy_020 | 2 | 1 | 9 | none | Rule 4 @ S3 | 2796 | 304 | 1.7 |
| qwen3.6-36b | easy_020 | 3 | 1 | 7 | Rule 4 @ S3 | Rule 3 @ S1, Rule 3 @ S2, Rule 4 @ S2 | 3560 | 304 | 1.7 |
| qwen3.6-36b | easy_020 | 4 | 1 | 8 | Rule 3 @ S1, Rule 3 @ S2, Rule 4 @ S2 | none | 4220 | 304 | 1.7 |
| qwen3.6-36b | easy_020 | 5 | 1 | 8 | none | none | 4947 | 304 | 1.7 |
| qwen3.6-36b | easy_020 | 6 | 1 | 8 | none | none | 5674 | 304 | 1.7 |
| qwen3.6-36b | easy_020 | 7 | 1 | 8 | none | none | 6401 | 304 | 1.7 |
| qwen3.6-36b | easy_020 | 8 | 1 | 9 | none | Rule 4 @ S3 | 7128 | 304 | 1.7 |
| qwen3.6-36b | easy_020 | 9 | 1 | 8 | Rule 4 @ S3 | none | 7892 | 304 | 1.7 |
| qwen3.6-36b | easy_020 | 10 | 1 | 8 | none | none | 8619 | 304 | 1.7 |
| qwen3.6-36b | medium_009 | 1 | 1 | 5 | - | - | 2447 | 550 | 2.9 |
| qwen3.6-36b | medium_009 | 2 | 1 | 7 | Rule 3 @ S3, Rule 6 @ B10, Rule 6 @ B9 | Rule 3 @ S2, Rule 4 @ S2 | 3253 | 550 | 2.9 |
| qwen3.6-36b | medium_009 | 3 | 1 | 4 | Rule 3 @ S2, Rule 4 @ S2 | Rule 3 @ S3, Rule 4 @ S4, Rule 6 @ B10, Rule 6 @ B9 | 4162 | 550 | 3.0 |
| qwen3.6-36b | medium_009 | 4 | 1 | 8 | Rule 4 @ S4, Rule 6 @ B10, Rule 6 @ B9 | Rule 3 @ S2, Rule 4 @ S2 | 4902 | 550 | 3.0 |
| qwen3.6-36b | medium_009 | 5 | 1 | 34 | Rule 3 @ S2, Rule 3 @ S3 | Given facts @ B1, Given facts @ B10, Given facts @ B2, Given facts @ B3 (+23 more) | 5860 | 4517 | 23.8 |
| qwen3.6-36b | medium_009 | 6 | 1 | 0 | Given facts @ B1, Given facts @ B10, Given facts @ B2, Given facts @ B3 (+24 more) | none | 11036 | 550 | 3.1 |
| qwen3.6-36b | medium_010 | 1 | 1 | 16 | - | - | 2422 | 466 | 2.5 |
| qwen3.6-36b | medium_010 | 2 | 1 | 2 | Given facts @ -, Given facts @ B1, Given facts @ B2, Given facts @ B3 (+10 more) | Rule 3 @ S2, Rule 3 @ S4 | 3508 | 435 | 2.3 |
| qwen3.6-36b | medium_010 | 3 | 1 | 4 | Rule 3 @ S2 | Rule 3 @ S3 | 4075 | 435 | 2.4 |
| qwen3.6-36b | medium_010 | 4 | 1 | 4 | Rule 3 @ S3, Rule 3 @ S4 | Rule 3 @ S2, Rule 4 @ S2 | 4739 | 435 | 2.4 |
| qwen3.6-36b | medium_010 | 5 | 1 | 2 | Rule 4 @ S2 | Rule 3 @ S4 | 5387 | 435 | 2.4 |
| qwen3.6-36b | medium_010 | 6 | 1 | 3 | none | none | 5954 | 435 | 2.4 |
| qwen3.6-36b | medium_010 | 7 | 1 | 4 | Rule 3 @ S2 | Rule 3 @ S3 | 6569 | 435 | 2.4 |
| qwen3.6-36b | medium_010 | 8 | 1 | 2 | Rule 3 @ S3 | Rule 3 @ S2 | 7233 | 435 | 2.4 |
| qwen3.6-36b | medium_010 | 9 | 1 | 2 | none | none | 7800 | 435 | 2.4 |
| qwen3.6-36b | medium_010 | 10 | 1 | 4 | Rule 3 @ S2 | Rule 3 @ S3 | 8367 | 435 | 2.4 |
| qwen3.6-36b | medium_016 | 1 | 0 | 1 | - | - | 2466 | 96 | 0.6 |
| qwen3.6-36b | medium_016 | 2 | 0 | 1 | none | none | 2692 | 90 | 0.6 |
| qwen3.6-36b | medium_016 | 3 | 0 | 1 | none | none | 2913 | 84 | 0.5 |
| qwen3.6-36b | medium_016 | 4 | 0 | 1 | none | none | 3128 | 84 | 0.5 |
| qwen3.6-36b | medium_016 | 5 | 0 | 1 | none | none | 3343 | 84 | 0.5 |
| qwen3.6-36b | medium_016 | 6 | 0 | 1 | none | none | 3558 | 85 | 0.5 |
| qwen3.6-36b | medium_016 | 7 | 0 | 1 | none | none | 3774 | 84 | 0.5 |
| qwen3.6-36b | medium_016 | 8 | 0 | 1 | none | none | 3989 | 84 | 0.5 |
| qwen3.6-36b | medium_016 | 9 | 0 | 1 | none | none | 4204 | 84 | 0.6 |
| qwen3.6-36b | medium_016 | 10 | 0 | 1 | none | none | 4419 | 84 | 0.5 |
| qwen3.6-36b | medium_020 | 1 | 0 | 1 | - | - | 2449 | 99 | 0.6 |
| qwen3.6-36b | medium_020 | 2 | 0 | 1 | none | none | 2672 | 99 | 0.6 |
| qwen3.6-36b | medium_020 | 3 | 0 | 1 | none | none | 2895 | 99 | 0.6 |
| qwen3.6-36b | medium_020 | 4 | 0 | 1 | none | none | 3118 | 99 | 0.6 |
| qwen3.6-36b | medium_020 | 5 | 0 | 1 | none | none | 3341 | 99 | 0.6 |
| qwen3.6-36b | medium_020 | 6 | 0 | 1 | none | none | 3564 | 99 | 0.6 |
| qwen3.6-36b | medium_020 | 7 | 0 | 1 | none | none | 3787 | 99 | 0.6 |
| qwen3.6-36b | medium_020 | 8 | 0 | 1 | none | none | 4010 | 99 | 0.6 |
| qwen3.6-36b | medium_020 | 9 | 0 | 1 | none | none | 4233 | 99 | 0.7 |
| qwen3.6-36b | medium_020 | 10 | 0 | 1 | none | none | 4456 | 99 | 0.6 |
| qwen3.6-36b | hard_016 | 1 | 1 | 4 | - | - | 2582 | 775 | 4.1 |
| qwen3.6-36b | hard_016 | 2 | 1 | 3 | Rule 3 @ S1, Rule 3 @ S2 | Rule 3 @ S3, Rule 4 @ S4 | 3596 | 775 | 4.1 |
| qwen3.6-36b | hard_016 | 3 | 1 | 2 | Rule 4 @ S4 | none | 4538 | 775 | 4.2 |
| qwen3.6-36b | hard_016 | 4 | 1 | 2 | none | none | 5447 | 775 | 4.2 |
| qwen3.6-36b | hard_016 | 5 | 1 | 2 | none | none | 6356 | 775 | 4.2 |
| qwen3.6-36b | hard_016 | 6 | 1 | 2 | none | none | 7265 | 775 | 4.2 |
| qwen3.6-36b | hard_016 | 7 | 1 | 2 | none | none | 8174 | 775 | 4.2 |
| qwen3.6-36b | hard_016 | 8 | 1 | 2 | none | none | 9083 | 775 | 4.3 |
| qwen3.6-36b | hard_016 | 9 | 1 | 2 | none | none | 9992 | 775 | 4.2 |
| qwen3.6-36b | hard_016 | 10 | 1 | 2 | none | none | 10901 | 775 | 4.2 |
| qwen3.6-36b | hard_018 | 1 | 1 | 13 | - | - | 2645 | 738 | 3.9 |
| qwen3.6-36b | hard_018 | 2 | 1 | 2 | Rule 3 @ S3, Rule 4 @ S3, Rule 4 @ S4, Rule 7 @ S4 | Rule 4 @ S1, Rule 7 @ S2 | 4033 | 737 | 3.9 |
| qwen3.6-36b | hard_018 | 3 | 1 | 5 | Rule 4 @ S1, Rule 7 @ S2 | Rule 3 @ S3, Rule 3 @ S6, Rule 4 @ S6 | 4886 | 737 | 4.0 |
| qwen3.6-36b | hard_018 | 4 | 1 | 1 | Rule 3 @ S3, Rule 3 @ S6, Rule 4 @ S6 | Rule 4 @ S1 | 5898 | 737 | 4.0 |
| qwen3.6-36b | hard_018 | 5 | 1 | 0 | Rule 4 @ S1 | none | 6703 | 737 | 4.0 |
| qwen3.6-36b | hard_019 | 1 | 1 | 20 | - | - | 2594 | 830 | 4.3 |
| qwen3.6-36b | hard_019 | 2 | 1 | 5 | Rule 3 @ S2, Rule 4 @ S1, Rule 4 @ S2, Rule 9 @ Genetics (+5 more) | Rule 4 @ S3, Rule 6 @ B7 | 4374 | 919 | 4.9 |
| qwen3.6-36b | hard_019 | 3 | 1 | 5 | none | none | 5536 | 919 | 4.9 |
| qwen3.6-36b | hard_019 | 4 | 1 | 5 | none | none | 6698 | 919 | 4.9 |
| qwen3.6-36b | hard_019 | 5 | 0 | 1 | Rule 3 @ S1, Rule 4 @ S3, Rule 6 @ B6, Rule 6 @ B7 | Turtle syntax @ - | 7860 | 1198 | 6.4 |
| qwen3.6-36b | hard_019 | 6 | 0 | 1 | none | none | 9182 | 584 | 3.3 |
| qwen3.6-36b | hard_019 | 7 | 0 | 1 | none | none | 9890 | 457 | 2.5 |
| qwen3.6-36b | hard_019 | 8 | 0 | 1 | none | none | 10471 | 457 | 2.6 |
| qwen3.6-36b | hard_019 | 9 | 0 | 1 | none | none | 11052 | 6 | 0.2 |
| qwen3.6-36b | hard_019 | 10 | 0 | 1 | none | none | 11168 | 6 | 0.2 |
| qwen3.6-36b | hard_020 | 1 | 0 | 1 | - | - | 2635 | 2121 | 11.2 |
| qwen3.6-36b | hard_020 | 2 | 0 | 1 | none | none | 4883 | 2121 | 11.3 |
| qwen3.6-36b | hard_020 | 3 | 1 | UNSOLVABLE | Turtle syntax @ - | none | 7131 | 160 | 1.0 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| qwen3.8-flash-next | easy_005 | 1 | 6.4 | 6.5 |
| qwen3.8-flash-next | easy_009 | 1 | 5.2 | 5.6 |
| qwen3.8-flash-next | easy_010 | 1 | 6.0 | 6.2 |
| qwen3.8-flash-next | easy_020 | 1 | 5.2 | 5.2 |
| qwen3.8-flash-next | medium_009 | 3 | 53.0 | 53.8 |
| qwen3.8-flash-next | medium_010 | 1 | 11.8 | 12.2 |
| qwen3.8-flash-next | medium_016 | 1 | 3.3 | 3.3 |
| qwen3.8-flash-next | medium_020 | 1 | 3.7 | 3.7 |
| qwen3.8-flash-next | hard_016 | 7 | 119.7 | 120.7 |
| qwen3.8-flash-next | hard_018 | 6 | 112.1 | 112.7 |
| qwen3.8-flash-next | hard_019 | 1 | 9.1 | 9.3 |
| qwen3.8-flash-next | hard_020 | 1 | 10.6 | 10.6 |
| ministral-3-14b | easy_005 | 9 | 11.3 | 12.4 |
| ministral-3-14b | easy_009 | 4 | 5.1 | 6.1 |
| ministral-3-14b | easy_010 | 2 | 2.4 | 2.6 |
| ministral-3-14b | easy_020 | 10 | 23.1 | 25.5 |
| ministral-3-14b | medium_009 | 8 | 21.8 | 23.5 |
| ministral-3-14b | medium_010 | 10 | 30.6 | 34.9 |
| ministral-3-14b | medium_016 | 10 | 21.6 | 23.3 |
| ministral-3-14b | medium_020 | 2 | 3.5 | 4.0 |
| ministral-3-14b | hard_016 | 3 | 6.5 | 8.1 |
| ministral-3-14b | hard_018 | 5 | 19.8 | 22.4 |
| ministral-3-14b | hard_019 | 2 | 4.8 | 5.3 |
| ministral-3-14b | hard_020 | 10 | 58.2 | 64.7 |
| qwen3.6-36b | easy_005 | 10 | 10.6 | 13.5 |
| qwen3.6-36b | easy_009 | 2 | 2.5 | 2.9 |
| qwen3.6-36b | easy_010 | 1 | 1.5 | 1.8 |
| qwen3.6-36b | easy_020 | 10 | 17.1 | 21.5 |
| qwen3.6-36b | medium_009 | 6 | 38.7 | 42.1 |
| qwen3.6-36b | medium_010 | 10 | 24.0 | 28.3 |
| qwen3.6-36b | medium_016 | 10 | 5.4 | 5.8 |
| qwen3.6-36b | medium_020 | 10 | 6.1 | 6.5 |
| qwen3.6-36b | hard_016 | 10 | 41.8 | 48.2 |
| qwen3.6-36b | hard_018 | 5 | 19.8 | 23.4 |
| qwen3.6-36b | hard_019 | 10 | 34.3 | 36.7 |
| qwen3.6-36b | hard_020 | 3 | 23.5 | 23.6 |
