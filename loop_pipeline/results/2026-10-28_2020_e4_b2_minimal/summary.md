# Experiment 2026-10-28_2020_e4_b2_minimal

- **started**: 2026-10-28T20:20:29+01:00
- **wall-clock seconds**: 3784.8
- **finished**: 2026-10-28T21:23:33+01:00
- **max_rounds**: 10
- **temperature**: 0.7
- **feedback_mode**: minimal
- **precheck**: False
- **case_ids**: ['easy_009', 'easy_010', 'easy_005', 'easy_020', 'medium_009', 'medium_010', 'medium_016', 'medium_020', 'hard_016', 'hard_018', 'hard_019', 'hard_020']

## 1. Outcome per case (rN = rounds used)

| model | easy_005 (unsolv) | easy_009 (solv) | easy_010 (solv) | easy_020 (unsolv) | medium_009 (solv) | medium_010 (solv) | medium_016 (unsolv) | medium_020 (unsolv) | hard_016 (solv) | hard_018 (solv) | hard_019 (unsolv) | hard_020 (unsolv) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-flash-next | UNSOLVABLE ok (r1) | solved (r1) | solved (r1) | UNSOLVABLE ok (r1) | solved (r1) | solved (r1) | UNSOLVABLE ok (r1) | UNSOLVABLE ok (r1) | solved (r6) | solved (r4) | UNSOLVABLE ok (r1) | UNSOLVABLE ok (r1) |
| ministral-3-14b | failed (r10) | failed (r6) | UNSOLVABLE wrong (r2) | UNSOLVABLE ok (r4) | UNSOLVABLE wrong (r4) | UNSOLVABLE wrong (r4) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r5) | UNSOLVABLE wrong (r3) | UNSOLVABLE wrong (r3) | UNSOLVABLE ok (r5) | UNSOLVABLE ok (r6) |
| qwen3.6-36b | failed (r10) | solved (r2) | solved (r1) | failed (r8) | solved (r2) | solved (r2) | failed (r10) | failed (r10) | failed (r9) | UNSOLVABLE wrong (r3) | UNSOLVABLE ok (r2) | failed (r10) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-flash-next | 6/6 | 0 | 4 | 2.3 | 6/6 | 0 | 18/20 | 59596 | 5570 | 274 | 272 | 22.7 | 13.6 |
| ministral-3-14b | 0/6 | 6 | 0 | - | 5/6 | 5 | 52/54 | 26744 | 4006 | 167 | 150 | 12.5 | 2.8 |
| qwen3.6-36b | 4/6 | 2 | 1 | 1.8 | 1/6 | 1 | 48/69 | 71550 | 6657 | 405 | 387 | 32.3 | 5.6 |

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
| qwen3.8-flash-next | hard_016 | 1 -> 1 (-0/+0) -> 1 (-1/+1) -> 1 (-0/+0) -> 1 (-1/+1) -> 0 (-1/+0) | Given facts x3, Turtle syntax x2 |
| qwen3.8-flash-next | hard_018 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 0 (-1/+0) | Given facts x3 |
| qwen3.8-flash-next | hard_019 | UNSOLVABLE | - |
| qwen3.8-flash-next | hard_020 | UNSOLVABLE | - |
| ministral-3-14b | easy_005 | 1 -> 1 (-1/+1) -> 4 (-1/+4) -> 2 (-2/+0) -> 4 (-2/+3) -> 2 (-2/+0) -> 2 (-0/+0) -> 2 (-0/+0) -> 2 (-0/+0) -> 3 (-0/+1) | Rule 3 x16, Rule 4 x4, Given facts x2 |
| ministral-3-14b | easy_009 | 7 -> 3 (-6/+3) -> 1 (-3/+1) -> 2 (-0/+1) -> 3 (-1/+2) -> 1 (-3/+1) | Given facts x7, Rule 1 x4, Rule 3 x4 |
| ministral-3-14b | easy_010 | 3 -> UNSOLVABLE (-3/+0) | Rule 2 x2, Rule 4 x1 |
| ministral-3-14b | easy_020 | 8 -> 5 (-0/+1) -> 4 (-1/+3) -> UNSOLVABLE (-4/+0) | Rule 3 x12, Given facts x4, Rule 2 x1 |
| ministral-3-14b | medium_009 | 11 -> 12 (-1/+2) -> 16 (-3/+6) -> UNSOLVABLE (-11/+0) | Given facts x18, Rule 3 x18, Rule 4 x3 |
| ministral-3-14b | medium_010 | 9 -> 10 (-1/+2) -> 11 (-0/+1) -> UNSOLVABLE (-10/+0) | Given facts x25, Rule 4 x4, Rule 3 x1 |
| ministral-3-14b | medium_016 | 24 -> UNSOLVABLE (-18/+0) | Given facts x11, Rule 3 x4, Rule 7 x4 |
| ministral-3-14b | medium_020 | 13 -> 23 (-1/+10) -> 18 (-8/+3) -> 22 (-2/+5) -> UNSOLVABLE (-14/+0) | Given facts x48, Rule 3 x18, Rule 7 x9 |
| ministral-3-14b | hard_016 | 11 -> 16 (-2/+4) -> UNSOLVABLE (-9/+0) | Given facts x14, Rule 3 x11, Rule 4 x2 |
| ministral-3-14b | hard_018 | 19 -> 20 (-1/+2) -> UNSOLVABLE (-14/+0) | Given facts x31, Rule 3 x4, Rule 4 x2 |
| ministral-3-14b | hard_019 | 20 -> 14 (-4/+1) -> 14 (-2/+0) -> 1 (-8/+1) -> UNSOLVABLE (-1/+0) | Given facts x23, Rule 3 x16, Rule 4 x6 |
| ministral-3-14b | hard_020 | 35 -> 31 (-9/+7) -> 26 (-6/+1) -> 34 (-4/+8) -> 28 (-7/+5) -> UNSOLVABLE (-21/+0) | Given facts x80, Rule 7 x25, Rule 3 x20 |
| qwen3.6-36b | easy_005 | 2 -> 4 (-0/+0) -> 2 (-0/+0) -> 4 (-0/+0) -> 2 (-0/+0) -> 4 (-0/+0) -> 2 (-0/+0) -> 4 (-0/+0) -> 4 (-0/+0) -> 2 (-0/+0) | Rule 3 x30 |
| qwen3.6-36b | easy_009 | 2 -> 0 (-2/+0) | Rule 3 x2 |
| qwen3.6-36b | easy_010 | 0 | - |
| qwen3.6-36b | easy_020 | 8 -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) | Rule 3 x64 |
| qwen3.6-36b | medium_009 | 4 -> 0 (-3/+0) | Rule 3 x2, Rule 6 x2 |
| qwen3.6-36b | medium_010 | 3 -> 0 (-2/+0) | Rule 3 x2, Rule 4 x1 |
| qwen3.6-36b | medium_016 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x10 |
| qwen3.6-36b | medium_020 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x10 |
| qwen3.6-36b | hard_016 | 6 -> 4 (-2/+0) -> 4 (-0/+0) -> 4 (-0/+0) -> 4 (-0/+0) -> 4 (-0/+0) -> 4 (-0/+0) -> 4 (-0/+0) -> 4 (-0/+0) | Rule 9 x36, Rule 3 x1, Rule 4 x1 |
| qwen3.6-36b | hard_018 | 15 -> 15 (-0/+0) -> UNSOLVABLE (-5/+0) | Rule 3 x16, Rule 7 x8, Rule 4 x4 |
| qwen3.6-36b | hard_019 | 1 -> UNSOLVABLE (-1/+0) | Turtle syntax x1 |
| qwen3.6-36b | hard_020 | 12 -> 9 (-3/+5) -> 4 (-3/+0) -> 9 (-0/+3) -> 4 (-3/+0) -> 4 (-0/+0) -> 9 (-0/+3) -> 4 (-3/+0) -> 9 (-0/+3) -> 4 (-3/+0) | Rule 3 x28, Rule 4 x20, Rule 7 x16 |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-flash-next | easy_005 | 1 | 1 | UNSOLVABLE | - | - | 2084 | 1502 | 7.5 |
| qwen3.8-flash-next | easy_009 | 1 | 1 | 0 | - | - | 2092 | 1147 | 5.3 |
| qwen3.8-flash-next | easy_010 | 1 | 1 | 0 | - | - | 2099 | 1724 | 7.8 |
| qwen3.8-flash-next | easy_020 | 1 | 1 | UNSOLVABLE | - | - | 2105 | 1225 | 6.3 |
| qwen3.8-flash-next | medium_009 | 1 | 1 | 0 | - | - | 2483 | 2863 | 12.7 |
| qwen3.8-flash-next | medium_010 | 1 | 1 | 0 | - | - | 2458 | 2362 | 10.0 |
| qwen3.8-flash-next | medium_016 | 1 | 1 | UNSOLVABLE | - | - | 2502 | 1852 | 8.6 |
| qwen3.8-flash-next | medium_020 | 1 | 1 | UNSOLVABLE | - | - | 2485 | 1210 | 5.6 |
| qwen3.8-flash-next | hard_016 | 1 | 1 | 1 | - | - | 2618 | 4096 | 18.0 |
| qwen3.8-flash-next | hard_016 | 2 | 1 | 1 | none | none | 2662 | 4096 | 18.3 |
| qwen3.8-flash-next | hard_016 | 3 | 0 | 1 | Given facts @ - | Turtle syntax @ - | 2706 | 4096 | 18.7 |
| qwen3.8-flash-next | hard_016 | 4 | 0 | 1 | none | none | 2876 | 4096 | 17.4 |
| qwen3.8-flash-next | hard_016 | 5 | 1 | 1 | Turtle syntax @ - | Given facts @ - | 3153 | 4096 | 18.9 |
| qwen3.8-flash-next | hard_016 | 6 | 1 | 0 | Given facts @ - | none | 3197 | 3863 | 16.2 |
| qwen3.8-flash-next | hard_018 | 1 | 1 | 1 | - | - | 2681 | 4096 | 19.4 |
| qwen3.8-flash-next | hard_018 | 2 | 1 | 1 | none | none | 2725 | 4096 | 18.8 |
| qwen3.8-flash-next | hard_018 | 3 | 1 | 1 | none | none | 2769 | 4096 | 19.2 |
| qwen3.8-flash-next | hard_018 | 4 | 1 | 0 | Given facts @ - | none | 2813 | 3395 | 12.0 |
| qwen3.8-flash-next | hard_019 | 1 | 1 | UNSOLVABLE | - | - | 2630 | 2011 | 11.4 |
| qwen3.8-flash-next | hard_020 | 1 | 1 | UNSOLVABLE | - | - | 2671 | 3674 | 19.9 |
| ministral-3-14b | easy_005 | 1 | 1 | 1 | - | - | 1994 | 239 | 1.3 |
| ministral-3-14b | easy_005 | 2 | 0 | 1 | Rule 4 @ S2 | Turtle syntax @ - | 2254 | 577 | 3.2 |
| ministral-3-14b | easy_005 | 3 | 1 | 4 | Turtle syntax @ - | Given facts @ -, Rule 3 @ S1, Rule 3 @ S3, Rule 4 @ UNSOLVABLE | 2853 | 659 | 3.7 |
| ministral-3-14b | easy_005 | 4 | 1 | 2 | Rule 3 @ S1, Rule 3 @ S3 | none | 3533 | 617 | 3.5 |
| ministral-3-14b | easy_005 | 5 | 1 | 4 | Given facts @ -, Rule 4 @ UNSOLVABLE | Rule 3 @ S1, Rule 3 @ S3, Rule 4 @ S1 | 4171 | 469 | 2.6 |
| ministral-3-14b | easy_005 | 6 | 1 | 2 | Rule 3 @ S1, Rule 4 @ S1 | none | 4661 | 886 | 5.0 |
| ministral-3-14b | easy_005 | 7 | 1 | 2 | none | none | 5568 | 754 | 4.3 |
| ministral-3-14b | easy_005 | 8 | 1 | 2 | none | none | 6343 | 860 | 4.9 |
| ministral-3-14b | easy_005 | 9 | 1 | 2 | none | none | 7224 | 1412 | 8.0 |
| ministral-3-14b | easy_005 | 10 | 1 | 3 | none | Rule 3 @ S1 | 8657 | 1061 | 6.1 |
| ministral-3-14b | easy_009 | 1 | 1 | 7 | - | - | 2002 | 380 | 2.1 |
| ministral-3-14b | easy_009 | 2 | 1 | 3 | Given facts @ -, Rule 1 @ S1, Rule 1 @ S2, Rule 1 @ S3 (+2 more) | Rule 3 @ S1, Rule 3 @ S2, Rule 4 @ S1 | 2403 | 269 | 1.5 |
| ministral-3-14b | easy_009 | 3 | 1 | 1 | Rule 3 @ S1, Rule 3 @ S2, Rule 4 @ S1 | Given facts @ S3 | 2693 | 253 | 1.4 |
| ministral-3-14b | easy_009 | 4 | 1 | 2 | none | Rule 3 @ S2 | 2967 | 253 | 1.4 |
| ministral-3-14b | easy_009 | 5 | 1 | 3 | Rule 3 @ S2 | Given facts @ S1, Given facts @ S4 | 3241 | 253 | 1.4 |
| ministral-3-14b | easy_009 | 6 | 1 | 1 | Given facts @ S1, Given facts @ S3, Given facts @ S4 | Rule 3 @ S2 | 3515 | 241 | 1.4 |
| ministral-3-14b | easy_010 | 1 | 1 | 3 | - | - | 2009 | 242 | 1.4 |
| ministral-3-14b | easy_010 | 2 | 1 | UNSOLVABLE | Rule 2 @ B6, Rule 2 @ B7, Rule 4 @ S2 | none | 2272 | 91 | 0.5 |
| ministral-3-14b | easy_020 | 1 | 1 | 8 | - | - | 2015 | 328 | 1.8 |
| ministral-3-14b | easy_020 | 2 | 1 | 5 | none | Given facts @ S2 | 2364 | 328 | 1.8 |
| ministral-3-14b | easy_020 | 3 | 1 | 4 | Rule 3 @ S3 | Given facts @ S1, Given facts @ S3, Rule 2 @ B6 | 2713 | 317 | 1.8 |
| ministral-3-14b | easy_020 | 4 | 1 | UNSOLVABLE | Given facts @ S1, Given facts @ S2, Given facts @ S3, Rule 2 @ B6 | none | 3051 | 123 | 0.7 |
| ministral-3-14b | medium_009 | 1 | 1 | 11 | - | - | 2368 | 493 | 2.7 |
| ministral-3-14b | medium_009 | 2 | 1 | 12 | Rule 3 @ S3 | Given facts @ S1, Rule 3 @ S2 | 2882 | 499 | 2.8 |
| ministral-3-14b | medium_009 | 3 | 1 | 16 | Rule 3 @ S1, Rule 3 @ S2, Rule 4 @ S1 | Given facts @ -, Given facts @ S2, Given facts @ S3, Given facts @ S4 (+2 more) | 3402 | 615 | 3.4 |
| ministral-3-14b | medium_009 | 4 | 1 | UNSOLVABLE | Given facts @ -, Given facts @ B4, Given facts @ B6, Given facts @ B7 (+7 more) | none | 4038 | 260 | 1.5 |
| ministral-3-14b | medium_010 | 1 | 1 | 9 | - | - | 2342 | 474 | 2.7 |
| ministral-3-14b | medium_010 | 2 | 1 | 10 | Rule 3 @ S3 | Given facts @ S1, Given facts @ S3 | 2837 | 383 | 2.1 |
| ministral-3-14b | medium_010 | 3 | 1 | 11 | none | Rule 4 @ S4 | 3241 | 417 | 2.4 |
| ministral-3-14b | medium_010 | 4 | 1 | UNSOLVABLE | Given facts @ B2, Given facts @ B3, Given facts @ B4, Given facts @ B6 (+6 more) | none | 3679 | 168 | 1.0 |
| ministral-3-14b | medium_016 | 1 | 1 | 24 | - | - | 2387 | 1224 | 6.8 |
| ministral-3-14b | medium_016 | 2 | 1 | UNSOLVABLE | Given facts @ -, Given facts @ B1, Given facts @ B2, Given facts @ B3 (+14 more) | none | 3632 | 251 | 1.4 |
| ministral-3-14b | medium_020 | 1 | 1 | 13 | - | - | 2369 | 637 | 3.5 |
| ministral-3-14b | medium_020 | 2 | 1 | 23 | Given facts @ B8 | Given facts @ -, Given facts @ B3, Given facts @ B4, Given facts @ S1 (+6 more) | 3027 | 430 | 2.4 |
| ministral-3-14b | medium_020 | 3 | 1 | 18 | Given facts @ -, Given facts @ B3, Given facts @ B4, Given facts @ S3 (+4 more) | Given facts @ B8, Rule 3 @ S1, Rule 4 @ S1 | 3478 | 509 | 2.9 |
| ministral-3-14b | medium_020 | 4 | 1 | 22 | Rule 3 @ S1, Rule 4 @ S1 | Given facts @ B3, Given facts @ B4, Given facts @ S3, Rule 7 @ S3 (+1 more) | 4008 | 471 | 2.6 |
| ministral-3-14b | medium_020 | 5 | 1 | UNSOLVABLE | Given facts @ B1, Given facts @ B2, Given facts @ B3, Given facts @ B4 (+10 more) | none | 4500 | 104 | 0.6 |
| ministral-3-14b | hard_016 | 1 | 1 | 11 | - | - | 2502 | 582 | 3.2 |
| ministral-3-14b | hard_016 | 2 | 1 | 16 | Rule 4 @ S3, Rule 4 @ S4 | Given facts @ B11, Given facts @ B4, Given facts @ B6, Rule 3 @ S5 | 3105 | 540 | 3.0 |
| ministral-3-14b | hard_016 | 3 | 1 | UNSOLVABLE | Given facts @ B11, Given facts @ B2, Given facts @ B4, Given facts @ B5 (+5 more) | none | 3666 | 163 | 0.9 |
| ministral-3-14b | hard_018 | 1 | 1 | 19 | - | - | 2566 | 612 | 3.4 |
| ministral-3-14b | hard_018 | 2 | 1 | 20 | Rule 4 @ S6 | Given facts @ S6, Rule 4 @ S1 | 3199 | 840 | 4.7 |
| ministral-3-14b | hard_018 | 3 | 1 | UNSOLVABLE | Given facts @ B1, Given facts @ B11, Given facts @ B12, Given facts @ B13 (+10 more) | none | 4060 | 288 | 1.6 |
| ministral-3-14b | hard_019 | 1 | 1 | 20 | - | - | 2516 | 589 | 3.3 |
| ministral-3-14b | hard_019 | 2 | 1 | 14 | Rule 3 @ S1, Rule 9 @ Biology, Rule 9 @ Chemistry, Rule 9 @ Physics | Rule 4 @ S3 | 3126 | 542 | 3.0 |
| ministral-3-14b | hard_019 | 3 | 1 | 14 | Rule 4 @ S3, Rule 4 @ S6 | none | 3689 | 507 | 2.8 |
| ministral-3-14b | hard_019 | 4 | 0 | 1 | Given facts @ B1, Given facts @ B10, Given facts @ B11, Given facts @ B5 (+4 more) | Turtle syntax @ - | 4217 | 504 | 2.8 |
| ministral-3-14b | hard_019 | 5 | 1 | UNSOLVABLE | Turtle syntax @ - | none | 4742 | 392 | 2.2 |
| ministral-3-14b | hard_020 | 1 | 1 | 35 | - | - | 2556 | 664 | 3.7 |
| ministral-3-14b | hard_020 | 2 | 1 | 31 | Rule 3 @ S1, Rule 3 @ S4, Rule 4 @ S1, Rule 7 @ S1 (+5 more) | Given facts @ S3, Given facts @ S5, Rule 3 @ S6, Rule 6 @ B4 (+3 more) | 3241 | 604 | 3.4 |
| ministral-3-14b | hard_020 | 3 | 1 | 26 | Given facts @ S5, Rule 7 @ S3, Rule 9 @ InorganicChemistry, Rule 9 @ Mechanics (+2 more) | Rule 7 @ S5 | 3866 | 669 | 3.8 |
| ministral-3-14b | hard_020 | 4 | 1 | 34 | Given facts @ B12, Rule 3 @ S6, Rule 6 @ B4, Rule 7 @ S6 | Given facts @ -, Rule 3 @ S2, Rule 3 @ S4, Rule 4 @ S4 (+4 more) | 4556 | 640 | 3.6 |
| ministral-3-14b | hard_020 | 5 | 1 | 28 | Given facts @ -, Given facts @ S3, Rule 3 @ S2, Rule 3 @ S4 (+3 more) | Given facts @ B12, Given facts @ S5, Rule 3 @ S6, Rule 6 @ B4 (+1 more) | 5217 | 803 | 4.5 |
| ministral-3-14b | hard_020 | 6 | 1 | UNSOLVABLE | Given facts @ B1, Given facts @ B10, Given facts @ B11, Given facts @ B12 (+17 more) | none | 6041 | 258 | 1.5 |
| qwen3.6-36b | easy_005 | 1 | 1 | 2 | - | - | 2048 | 231 | 1.5 |
| qwen3.6-36b | easy_005 | 2 | 1 | 4 | none | none | 2306 | 230 | 1.5 |
| qwen3.6-36b | easy_005 | 3 | 1 | 2 | none | none | 2564 | 230 | 1.4 |
| qwen3.6-36b | easy_005 | 4 | 1 | 4 | none | none | 2822 | 230 | 1.5 |
| qwen3.6-36b | easy_005 | 5 | 1 | 2 | none | none | 3080 | 230 | 1.5 |
| qwen3.6-36b | easy_005 | 6 | 1 | 4 | none | none | 3338 | 230 | 1.5 |
| qwen3.6-36b | easy_005 | 7 | 1 | 2 | none | none | 3596 | 230 | 1.5 |
| qwen3.6-36b | easy_005 | 8 | 1 | 4 | none | none | 3854 | 230 | 1.5 |
| qwen3.6-36b | easy_005 | 9 | 1 | 4 | none | none | 4112 | 230 | 1.5 |
| qwen3.6-36b | easy_005 | 10 | 1 | 2 | none | none | 4370 | 230 | 1.5 |
| qwen3.6-36b | easy_009 | 1 | 1 | 2 | - | - | 2056 | 236 | 1.3 |
| qwen3.6-36b | easy_009 | 2 | 1 | 0 | Rule 3 @ S2, Rule 3 @ S4 | none | 2320 | 1278 | 6.7 |
| qwen3.6-36b | easy_010 | 1 | 1 | 0 | - | - | 2063 | 275 | 1.5 |
| qwen3.6-36b | easy_020 | 1 | 1 | 8 | - | - | 2069 | 304 | 1.7 |
| qwen3.6-36b | easy_020 | 2 | 1 | 8 | none | none | 2401 | 304 | 1.6 |
| qwen3.6-36b | easy_020 | 3 | 1 | 8 | none | none | 2733 | 304 | 1.7 |
| qwen3.6-36b | easy_020 | 4 | 1 | 8 | none | none | 3065 | 304 | 1.7 |
| qwen3.6-36b | easy_020 | 5 | 1 | 8 | none | none | 3397 | 304 | 1.7 |
| qwen3.6-36b | easy_020 | 6 | 1 | 8 | none | none | 3729 | 304 | 1.7 |
| qwen3.6-36b | easy_020 | 7 | 1 | 8 | none | none | 4061 | 304 | 1.7 |
| qwen3.6-36b | easy_020 | 8 | 1 | 8 | none | none | 4393 | 304 | 1.7 |
| qwen3.6-36b | medium_009 | 1 | 1 | 4 | - | - | 2447 | 570 | 3.0 |
| qwen3.6-36b | medium_009 | 2 | 1 | 0 | Rule 3 @ S3, Rule 6 @ B10, Rule 6 @ B9 | none | 3045 | 4968 | 25.9 |
| qwen3.6-36b | medium_010 | 1 | 1 | 3 | - | - | 2422 | 437 | 2.3 |
| qwen3.6-36b | medium_010 | 2 | 1 | 0 | Rule 3 @ S1, Rule 4 @ S1 | none | 2887 | 4830 | 25.3 |
| qwen3.6-36b | medium_016 | 1 | 0 | 1 | - | - | 2466 | 392 | 2.1 |
| qwen3.6-36b | medium_016 | 2 | 0 | 1 | none | none | 2886 | 575 | 3.1 |
| qwen3.6-36b | medium_016 | 3 | 0 | 1 | none | none | 3489 | 325 | 1.8 |
| qwen3.6-36b | medium_016 | 4 | 0 | 1 | none | none | 3842 | 249 | 1.4 |
| qwen3.6-36b | medium_016 | 5 | 0 | 1 | none | none | 4119 | 298 | 1.7 |
| qwen3.6-36b | medium_016 | 6 | 0 | 1 | none | none | 4445 | 266 | 1.5 |
| qwen3.6-36b | medium_016 | 7 | 0 | 1 | none | none | 4739 | 266 | 1.5 |
| qwen3.6-36b | medium_016 | 8 | 0 | 1 | none | none | 5033 | 266 | 1.5 |
| qwen3.6-36b | medium_016 | 9 | 0 | 1 | none | none | 5327 | 309 | 2.2 |
| qwen3.6-36b | medium_016 | 10 | 0 | 1 | none | none | 5664 | 546 | 3.0 |
| qwen3.6-36b | medium_020 | 1 | 0 | 1 | - | - | 2449 | 320 | 1.7 |
| qwen3.6-36b | medium_020 | 2 | 0 | 1 | none | none | 2797 | 175 | 1.0 |
| qwen3.6-36b | medium_020 | 3 | 0 | 1 | none | none | 3000 | 464 | 2.5 |
| qwen3.6-36b | medium_020 | 4 | 0 | 1 | none | none | 3492 | 311 | 1.7 |
| qwen3.6-36b | medium_020 | 5 | 0 | 1 | none | none | 3831 | 183 | 1.1 |
| qwen3.6-36b | medium_020 | 6 | 0 | 1 | none | none | 4042 | 153 | 0.9 |
| qwen3.6-36b | medium_020 | 7 | 0 | 1 | none | none | 4223 | 190 | 1.1 |
| qwen3.6-36b | medium_020 | 8 | 0 | 1 | none | none | 4441 | 292 | 1.6 |
| qwen3.6-36b | medium_020 | 9 | 0 | 1 | none | none | 4761 | 208 | 1.2 |
| qwen3.6-36b | medium_020 | 10 | 0 | 1 | none | none | 4997 | 194 | 1.1 |
| qwen3.6-36b | hard_016 | 1 | 1 | 6 | - | - | 2582 | 702 | 3.7 |
| qwen3.6-36b | hard_016 | 2 | 1 | 4 | Rule 3 @ S5, Rule 4 @ S4 | none | 3312 | 8009 | 42.0 |
| qwen3.6-36b | hard_016 | 3 | 1 | 4 | none | none | 11349 | 2708 | 14.6 |
| qwen3.6-36b | hard_016 | 4 | 1 | 4 | none | none | 14085 | 2708 | 14.7 |
| qwen3.6-36b | hard_016 | 5 | 1 | 4 | none | none | 16821 | 2708 | 14.7 |
| qwen3.6-36b | hard_016 | 6 | 1 | 4 | none | none | 19557 | 2708 | 14.9 |
| qwen3.6-36b | hard_016 | 7 | 1 | 4 | none | none | 22293 | 2708 | 15.0 |
| qwen3.6-36b | hard_016 | 8 | 1 | 4 | none | none | 25029 | 2708 | 15.1 |
| qwen3.6-36b | hard_016 | 9 | 1 | 4 | none | none | 27765 | 2708 | 15.2 |
| qwen3.6-36b | hard_018 | 1 | 1 | 15 | - | - | 2645 | 2192 | 11.4 |
| qwen3.6-36b | hard_018 | 2 | 1 | 15 | none | none | 4865 | 2185 | 11.6 |
| qwen3.6-36b | hard_018 | 3 | 1 | UNSOLVABLE | Rule 3 @ S3, Rule 4 @ S3, Rule 4 @ S6, Rule 5 @ B4 (+1 more) | none | 7078 | 4702 | 24.9 |
| qwen3.6-36b | hard_019 | 1 | 0 | 1 | - | - | 2594 | 2680 | 13.9 |
| qwen3.6-36b | hard_019 | 2 | 1 | UNSOLVABLE | Turtle syntax @ - | none | 5302 | 5 | 0.2 |
| qwen3.6-36b | hard_020 | 1 | 1 | 12 | - | - | 2635 | 881 | 4.7 |
| qwen3.6-36b | hard_020 | 2 | 1 | 9 | Rule 3 @ S4, Rule 4 @ S4, Rule 7 @ S4 | Rule 3 @ S1, Rule 3 @ S6, Rule 4 @ S3, Rule 6 @ B4 (+1 more) | 3544 | 881 | 4.7 |
| qwen3.6-36b | hard_020 | 3 | 1 | 4 | Rule 3 @ S6, Rule 6 @ B4, Rule 7 @ S6 | none | 4453 | 881 | 4.7 |
| qwen3.6-36b | hard_020 | 4 | 1 | 9 | none | Rule 3 @ S6, Rule 6 @ B4, Rule 7 @ S6 | 5362 | 881 | 4.7 |
| qwen3.6-36b | hard_020 | 5 | 1 | 4 | Rule 3 @ S6, Rule 6 @ B4, Rule 7 @ S6 | none | 6271 | 881 | 4.7 |
| qwen3.6-36b | hard_020 | 6 | 1 | 4 | none | none | 7180 | 881 | 4.8 |
| qwen3.6-36b | hard_020 | 7 | 1 | 9 | none | Rule 3 @ S6, Rule 6 @ B4, Rule 7 @ S6 | 8089 | 881 | 4.8 |
| qwen3.6-36b | hard_020 | 8 | 1 | 4 | Rule 3 @ S6, Rule 6 @ B4, Rule 7 @ S6 | none | 8998 | 881 | 4.8 |
| qwen3.6-36b | hard_020 | 9 | 1 | 9 | none | Rule 3 @ S6, Rule 6 @ B4, Rule 7 @ S6 | 9907 | 881 | 4.8 |
| qwen3.6-36b | hard_020 | 10 | 1 | 4 | Rule 3 @ S6, Rule 6 @ B4, Rule 7 @ S6 | none | 10816 | 881 | 4.8 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| qwen3.8-flash-next | easy_005 | 1 | 7.5 | 7.5 |
| qwen3.8-flash-next | easy_009 | 1 | 5.3 | 5.7 |
| qwen3.8-flash-next | easy_010 | 1 | 7.8 | 8.1 |
| qwen3.8-flash-next | easy_020 | 1 | 6.3 | 6.3 |
| qwen3.8-flash-next | medium_009 | 1 | 12.7 | 13.1 |
| qwen3.8-flash-next | medium_010 | 1 | 10.0 | 10.3 |
| qwen3.8-flash-next | medium_016 | 1 | 8.6 | 8.6 |
| qwen3.8-flash-next | medium_020 | 1 | 5.6 | 5.6 |
| qwen3.8-flash-next | hard_016 | 6 | 107.6 | 108.0 |
| qwen3.8-flash-next | hard_018 | 4 | 69.4 | 69.9 |
| qwen3.8-flash-next | hard_019 | 1 | 11.4 | 11.4 |
| qwen3.8-flash-next | hard_020 | 1 | 19.9 | 19.9 |
| ministral-3-14b | easy_005 | 10 | 42.6 | 45.0 |
| ministral-3-14b | easy_009 | 6 | 9.3 | 11.7 |
| ministral-3-14b | easy_010 | 2 | 1.9 | 2.2 |
| ministral-3-14b | easy_020 | 4 | 6.2 | 7.1 |
| ministral-3-14b | medium_009 | 4 | 10.4 | 11.9 |
| ministral-3-14b | medium_010 | 4 | 8.2 | 9.4 |
| ministral-3-14b | medium_016 | 2 | 8.2 | 8.7 |
| ministral-3-14b | medium_020 | 5 | 12.0 | 13.3 |
| ministral-3-14b | hard_016 | 3 | 7.2 | 7.7 |
| ministral-3-14b | hard_018 | 3 | 9.7 | 10.4 |
| ministral-3-14b | hard_019 | 5 | 14.2 | 15.9 |
| ministral-3-14b | hard_020 | 6 | 20.4 | 23.5 |
| qwen3.6-36b | easy_005 | 10 | 14.8 | 18.0 |
| qwen3.6-36b | easy_009 | 2 | 8.1 | 8.8 |
| qwen3.6-36b | easy_010 | 1 | 1.5 | 1.9 |
| qwen3.6-36b | easy_020 | 8 | 13.4 | 16.1 |
| qwen3.6-36b | medium_009 | 2 | 28.9 | 29.7 |
| qwen3.6-36b | medium_010 | 2 | 27.6 | 28.3 |
| qwen3.6-36b | medium_016 | 10 | 19.7 | 19.9 |
| qwen3.6-36b | medium_020 | 10 | 13.8 | 14.2 |
| qwen3.6-36b | hard_016 | 9 | 149.7 | 152.3 |
| qwen3.6-36b | hard_018 | 3 | 47.9 | 48.7 |
| qwen3.6-36b | hard_019 | 2 | 14.1 | 14.1 |
| qwen3.6-36b | hard_020 | 10 | 47.5 | 53.2 |
