# Experiment 2026-10-28_2123_e4_b3_detailed

- **started**: 2026-10-28T21:23:33+01:00
- **wall-clock seconds**: 2631.1
- **finished**: 2026-10-28T22:07:25+01:00
- **max_rounds**: 10
- **temperature**: 0.7
- **feedback_mode**: detailed
- **precheck**: False
- **case_ids**: ['easy_009', 'easy_010', 'easy_005', 'easy_020', 'medium_009', 'medium_010', 'medium_016', 'medium_020', 'hard_016', 'hard_018', 'hard_019', 'hard_020']

## 1. Outcome per case (rN = rounds used)

| model | easy_005 (unsolv) | easy_009 (solv) | easy_010 (solv) | easy_020 (unsolv) | medium_009 (solv) | medium_010 (solv) | medium_016 (unsolv) | medium_020 (unsolv) | hard_016 (solv) | hard_018 (solv) | hard_019 (unsolv) | hard_020 (unsolv) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ministral-3-14b | UNSOLVABLE ok (r7) | UNSOLVABLE wrong (r5) | solved (r2) | UNSOLVABLE ok (r4) | failed (r10) | UNSOLVABLE wrong (r6) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r3) | UNSOLVABLE wrong (r7) | UNSOLVABLE wrong (r2) | failed (r10) | failed (r10) |
| qwen3.6-36b | failed (r10) | solved (r2) | solved (r1) | failed (r10) | solved (r7) | failed (r10) | failed (r10) | failed (r10) | solved (r2) | failed (r10) | failed (r10) | UNSOLVABLE ok (r3) |
| qwen3.8-flash-next | UNSOLVABLE ok (r1) | solved (r1) | solved (r1) | UNSOLVABLE ok (r1) | solved (r1) | solved (r1) | UNSOLVABLE ok (r1) | UNSOLVABLE ok (r1) | failed (r5) | failed (r7) | UNSOLVABLE ok (r1) | UNSOLVABLE ok (r1) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ministral-3-14b | 1/6 | 5 | 0 | 2.0 | 4/6 | 4 | 57/68 | 38683 | 5921 | 240 | 221 | 18.4 | 3.2 |
| qwen3.6-36b | 4/6 | 2 | 1 | 3.0 | 1/6 | 0 | 53/85 | 48040 | 6001 | 284 | 261 | 21.7 | 3.1 |
| qwen3.8-flash-next | 4/6 | 2 | 4 | 1.0 | 6/6 | 0 | 20/22 | 66871 | 5744 | 321 | 317 | 26.4 | 14.4 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| ministral-3-14b | easy_005 | 2 -> 1 (-1/+1) -> 4 (-0/+2) -> 3 (-3/+2) -> 1 (-2/+1) -> 2 (-1/+2) -> UNSOLVABLE (-2/+0) | Rule 3 x7, Rule 4 x3, Rule 2 x2 |
| ministral-3-14b | easy_009 | 1 -> 2 (-1/+2) -> 1 (-2/+1) -> 3 (-0/+2) -> UNSOLVABLE (-3/+0) | Rule 3 x4, Rule 4 x3 |
| ministral-3-14b | easy_010 | 1 -> 0 (-1/+0) | Rule 4 x1 |
| ministral-3-14b | easy_020 | 24 -> 8 (-23/+1) -> 1 (-1/+1) -> UNSOLVABLE (-1/+0) | Rule 2 x10, Rule 4 x9, Rule 3 x8 |
| ministral-3-14b | medium_009 | 11 -> 8 (-6/+2) -> 4 (-2/+2) -> 4 (-2/+1) -> 1 (-2/+1) -> 7 (-1/+4) -> 1 (-4/+1) -> 1 (-1/+1) -> 1 (-1/+1) -> 4 (-1/+4) | Rule 3 x26, Given facts x8, Rule 4 x4 |
| ministral-3-14b | medium_010 | 13 -> 1 (-9/+1) -> 1 (-1/+1) -> 4 (-1/+4) -> 2 (-4/+2) -> UNSOLVABLE (-2/+0) | Given facts x12, Rule 4 x5, Rule 3 x4 |
| ministral-3-14b | medium_016 | 26 -> UNSOLVABLE (-11/+0) | Given facts x11, Rule 3 x11, Rule 7 x3 |
| ministral-3-14b | medium_020 | 20 -> 11 (-2/+3) -> UNSOLVABLE (-5/+0) | Rule 3 x20, Rule 7 x6, Given facts x3 |
| ministral-3-14b | hard_016 | 11 -> 3 (-6/+2) -> 6 (-2/+4) -> 4 (-4/+3) -> 2 (-3/+0) -> 4 (-0/+2) -> UNSOLVABLE (-3/+0) | Rule 3 x13, Given facts x11, Rule 9 x3 |
| ministral-3-14b | hard_018 | 12 -> UNSOLVABLE (-7/+0) | Rule 3 x6, Rule 7 x3, Given facts x2 |
| ministral-3-14b | hard_019 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 10 (-1/+8) -> 7 (-8/+5) -> 1 (-4/+0) -> 6 (-1/+5) -> 1 (-5/+1) | Given facts x12, Rule 3 x7, Turtle syntax x6 |
| ministral-3-14b | hard_020 | 26 -> 10 (-14/+6) -> 11 (-6/+6) -> 16 (-6/+6) -> 15 (-4/+8) -> 1 (-12/+1) -> 13 (-1/+13) -> 1 (-13/+1) -> 15 (-1/+10) -> 13 (-10/+13) | Rule 3 x29, Rule 7 x26, Rule 2 x26 |
| qwen3.6-36b | easy_005 | 4 -> 2 (-0/+0) -> 2 (-0/+0) -> 2 (-0/+0) -> 2 (-0/+0) -> 2 (-0/+0) -> 2 (-0/+0) -> 4 (-0/+0) -> 1 (-1/+1) -> 2 (-1/+1) | Rule 3 x22, Rule 4 x1 |
| qwen3.6-36b | easy_009 | 2 -> 0 (-2/+0) | Rule 3 x2 |
| qwen3.6-36b | easy_010 | 0 | - |
| qwen3.6-36b | easy_020 | 8 -> 1 (-1/+1) -> 15 (-1/+2) -> 15 (-0/+0) -> 15 (-0/+0) -> 15 (-0/+0) -> 15 (-0/+0) -> 15 (-0/+0) -> 15 (-0/+0) -> 15 (-0/+0) | Rule 3 x120, Rule 4 x9 |
| qwen3.6-36b | medium_009 | 4 -> 8 (-2/+2) -> 7 (-1/+0) -> 4 (-2/+4) -> 8 (-3/+2) -> 1 (-3/+1) -> 0 (-1/+0) | Rule 3 x23, Rule 6 x4, Rule 4 x4 |
| qwen3.6-36b | medium_010 | 10 -> 4 (-6/+1) -> 5 (-2/+2) -> 3 (-2/+2) -> 2 (-2/+1) -> 2 (-0/+0) -> 1 (-2/+1) -> 1 (-0/+0) -> 2 (-0/+0) -> 1 (-0/+0) | Rule 3 x13, Given facts x9, Rule 4 x6 |
| qwen3.6-36b | medium_016 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x10 |
| qwen3.6-36b | medium_020 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x10 |
| qwen3.6-36b | hard_016 | 9 -> 0 (-9/+0) | Rule 4 x5, Rule 9 x3, Given facts x1 |
| qwen3.6-36b | hard_018 | 15 -> 2 (-5/+1) -> 2 (-0/+0) -> 2 (-0/+0) -> 1 (-1/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-1/+1) -> 1 (-1/+1) -> 1 (-0/+0) | Rule 7 x11, Rule 3 x8, Rule 4 x5 |
| qwen3.6-36b | hard_019 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x10 |
| qwen3.6-36b | hard_020 | 26 -> 1 (-8/+1) -> UNSOLVABLE (-1/+0) | Rule 3 x16, Rule 7 x6, Rule 9 x3 |
| qwen3.8-flash-next | easy_005 | UNSOLVABLE | - |
| qwen3.8-flash-next | easy_009 | 0 | - |
| qwen3.8-flash-next | easy_010 | 0 | - |
| qwen3.8-flash-next | easy_020 | UNSOLVABLE | - |
| qwen3.8-flash-next | medium_009 | 0 | - |
| qwen3.8-flash-next | medium_010 | 0 | - |
| qwen3.8-flash-next | medium_016 | UNSOLVABLE | - |
| qwen3.8-flash-next | medium_020 | UNSOLVABLE | - |
| qwen3.8-flash-next | hard_016 | 1 -> 1 (-1/+1) -> 1 (-1/+1) -> 1 (-1/+1) -> 2 (-1/+1) | Turtle syntax x2, Rule 3 x2, Given facts x1 |
| qwen3.8-flash-next | hard_018 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Given facts x7 |
| qwen3.8-flash-next | hard_019 | UNSOLVABLE | - |
| qwen3.8-flash-next | hard_020 | UNSOLVABLE | - |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| ministral-3-14b | easy_005 | 1 | 1 | 2 | - | - | 1994 | 224 | 1.3 |
| ministral-3-14b | easy_005 | 2 | 1 | 1 | Rule 3 @ S3 | Rule 4 @ S2 | 2340 | 246 | 1.4 |
| ministral-3-14b | easy_005 | 3 | 1 | 4 | none | Rule 2 @ B2, Rule 3 @ S3 | 2646 | 463 | 2.6 |
| ministral-3-14b | easy_005 | 4 | 1 | 3 | Rule 2 @ B2, Rule 3 @ S3, Rule 4 @ S2 | Rule 3 @ S1, Rule 4 @ S1 | 3290 | 237 | 1.4 |
| ministral-3-14b | easy_005 | 5 | 0 | 1 | Rule 3 @ S1, Rule 4 @ S1 | Turtle syntax @ - | 3681 | 1043 | 5.8 |
| ministral-3-14b | easy_005 | 6 | 1 | 2 | Turtle syntax @ - | Rule 2 @ B6, Rule 3 @ S3 | 4830 | 267 | 1.5 |
| ministral-3-14b | easy_005 | 7 | 1 | UNSOLVABLE | Rule 2 @ B6, Rule 3 @ S3 | none | 5191 | 155 | 0.9 |
| ministral-3-14b | easy_009 | 1 | 1 | 1 | - | - | 2002 | 236 | 1.4 |
| ministral-3-14b | easy_009 | 2 | 1 | 2 | Rule 4 @ S3 | Rule 3 @ S1, Rule 4 @ S1 | 2298 | 236 | 1.3 |
| ministral-3-14b | easy_009 | 3 | 1 | 1 | Rule 3 @ S1, Rule 4 @ S1 | Rule 3 @ S2 | 2641 | 236 | 1.3 |
| ministral-3-14b | easy_009 | 4 | 1 | 3 | none | Rule 3 @ S1, Rule 4 @ S1 | 2952 | 236 | 1.3 |
| ministral-3-14b | easy_009 | 5 | 1 | UNSOLVABLE | Rule 3 @ S1, Rule 3 @ S2, Rule 4 @ S1 | none | 3343 | 96 | 0.6 |
| ministral-3-14b | easy_010 | 1 | 1 | 1 | - | - | 2009 | 304 | 1.7 |
| ministral-3-14b | easy_010 | 2 | 1 | 0 | Rule 4 @ S4 | none | 2373 | 304 | 1.7 |
| ministral-3-14b | easy_020 | 1 | 1 | 24 | - | - | 2015 | 323 | 1.8 |
| ministral-3-14b | easy_020 | 2 | 1 | 8 | Given facts @ -, Rule 1 @ S1, Rule 1 @ S2, Rule 1 @ S3 (+19 more) | Rule 3 @ S3 | 2831 | 312 | 1.8 |
| ministral-3-14b | easy_020 | 3 | 0 | 1 | Rule 3 @ S3 | Turtle syntax @ - | 3551 | 310 | 1.8 |
| ministral-3-14b | easy_020 | 4 | 1 | UNSOLVABLE | Turtle syntax @ - | none | 3979 | 196 | 1.1 |
| ministral-3-14b | medium_009 | 1 | 1 | 11 | - | - | 2368 | 496 | 2.8 |
| ministral-3-14b | medium_009 | 2 | 1 | 8 | Given facts @ B4, Given facts @ B6, Given facts @ B7, Given facts @ B8 (+2 more) | Rule 3 @ S2, Rule 4 @ S2 | 3323 | 594 | 3.3 |
| ministral-3-14b | medium_009 | 3 | 1 | 4 | Rule 3 @ S3, Rule 4 @ S2 | Given facts @ -, Given facts @ S3 | 4309 | 916 | 5.2 |
| ministral-3-14b | medium_009 | 4 | 1 | 4 | Given facts @ -, Given facts @ S3 | Rule 3 @ S3 | 5413 | 709 | 4.0 |
| ministral-3-14b | medium_009 | 5 | 1 | 1 | Rule 3 @ S2, Rule 3 @ S3 | Rule 4 @ S1 | 6339 | 594 | 3.4 |
| ministral-3-14b | medium_009 | 6 | 1 | 7 | Rule 4 @ S1 | Rule 3 @ S1, Rule 3 @ S2, Rule 3 @ S3, Rule 6 @ B10 | 6993 | 742 | 4.2 |
| ministral-3-14b | medium_009 | 7 | 1 | 1 | Rule 3 @ S1, Rule 3 @ S2, Rule 3 @ S3, Rule 6 @ B10 | Given facts @ - | 8083 | 293 | 1.7 |
| ministral-3-14b | medium_009 | 8 | 0 | 1 | Given facts @ - | Turtle syntax @ - | 8429 | 579 | 3.3 |
| ministral-3-14b | medium_009 | 9 | 1 | 1 | Turtle syntax @ - | Given facts @ - | 9123 | 659 | 3.8 |
| ministral-3-14b | medium_009 | 10 | 1 | 4 | Given facts @ - | Rule 2 @ B10, Rule 2 @ B9, Rule 3 @ S4, Rule 4 @ S4 | 9844 | 851 | 4.9 |
| ministral-3-14b | medium_010 | 1 | 1 | 13 | - | - | 2342 | 324 | 1.8 |
| ministral-3-14b | medium_010 | 2 | 1 | 1 | Given facts @ B1, Given facts @ B2, Given facts @ B3, Given facts @ B4 (+5 more) | Rule 4 @ S1 | 3105 | 415 | 2.3 |
| ministral-3-14b | medium_010 | 3 | 1 | 1 | Rule 4 @ S1 | Rule 3 @ S3 | 3580 | 415 | 2.3 |
| ministral-3-14b | medium_010 | 4 | 1 | 4 | Rule 3 @ S3 | Given facts @ S2, Given facts @ S4, Rule 4 @ S1, Rule 4 @ S2 | 4070 | 415 | 2.4 |
| ministral-3-14b | medium_010 | 5 | 1 | 2 | Given facts @ S2, Given facts @ S4, Rule 4 @ S1, Rule 4 @ S2 | Rule 3 @ S3, Rule 4 @ S4 | 4633 | 493 | 2.8 |
| ministral-3-14b | medium_010 | 6 | 1 | UNSOLVABLE | Rule 3 @ S3, Rule 4 @ S4 | none | 5233 | 286 | 1.6 |
| ministral-3-14b | medium_016 | 1 | 1 | 26 | - | - | 2387 | 399 | 2.2 |
| ministral-3-14b | medium_016 | 2 | 1 | UNSOLVABLE | Given facts @ B1, Given facts @ B2, Given facts @ B3, Given facts @ B4 (+7 more) | none | 3577 | 90 | 0.6 |
| ministral-3-14b | medium_020 | 1 | 1 | 20 | - | - | 2369 | 555 | 3.1 |
| ministral-3-14b | medium_020 | 2 | 1 | 11 | Rule 3 @ S3, Rule 4 @ S4 | Given facts @ S1, Given facts @ S2, Rule 4 @ S1 | 3894 | 557 | 3.1 |
| ministral-3-14b | medium_020 | 3 | 1 | UNSOLVABLE | Given facts @ S1, Given facts @ S2, Rule 3 @ S4, Rule 4 @ S1 (+1 more) | none | 4931 | 225 | 1.3 |
| ministral-3-14b | hard_016 | 1 | 1 | 11 | - | - | 2502 | 604 | 3.5 |
| ministral-3-14b | hard_016 | 2 | 1 | 3 | Given facts @ B1, Given facts @ B10, Given facts @ B11, Given facts @ B5 (+2 more) | Given facts @ -, Rule 4 @ S2 | 3553 | 614 | 3.4 |
| ministral-3-14b | hard_016 | 3 | 1 | 6 | Given facts @ -, Rule 4 @ S2 | Rule 6 @ B8, Rule 9 @ Genetics, Rule 9 @ MolecularBiology, Rule 9 @ OrganicChemistry | 4300 | 610 | 3.4 |
| ministral-3-14b | hard_016 | 4 | 1 | 4 | Rule 6 @ B8, Rule 9 @ Genetics, Rule 9 @ MolecularBiology, Rule 9 @ OrganicChemistry | Given facts @ -, Given facts @ S3, Given facts @ S4 | 5187 | 688 | 3.9 |
| ministral-3-14b | hard_016 | 5 | 1 | 2 | Given facts @ -, Given facts @ S3, Given facts @ S4 | none | 6043 | 700 | 4.0 |
| ministral-3-14b | hard_016 | 6 | 1 | 4 | none | Given facts @ S3, Given facts @ S4 | 6868 | 781 | 4.5 |
| ministral-3-14b | hard_016 | 7 | 1 | UNSOLVABLE | Given facts @ S3, Given facts @ S4, Rule 3 @ S3 | none | 7832 | 153 | 0.9 |
| ministral-3-14b | hard_018 | 1 | 1 | 12 | - | - | 2566 | 800 | 4.4 |
| ministral-3-14b | hard_018 | 2 | 1 | UNSOLVABLE | Given facts @ B5, Given facts @ S2, Rule 3 @ S3, Rule 3 @ S4 (+3 more) | none | 3924 | 105 | 0.6 |
| ministral-3-14b | hard_019 | 1 | 0 | 1 | - | - | 2516 | 649 | 3.6 |
| ministral-3-14b | hard_019 | 2 | 0 | 1 | none | none | 3283 | 1497 | 8.3 |
| ministral-3-14b | hard_019 | 3 | 0 | 1 | none | none | 4898 | 826 | 4.7 |
| ministral-3-14b | hard_019 | 4 | 0 | 1 | none | none | 5844 | 838 | 4.8 |
| ministral-3-14b | hard_019 | 5 | 0 | 1 | none | none | 6802 | 807 | 4.6 |
| ministral-3-14b | hard_019 | 6 | 1 | 10 | Turtle syntax @ - | Given facts @ B1, Given facts @ B10, Given facts @ B11, Given facts @ B5 (+4 more) | 7729 | 886 | 5.1 |
| ministral-3-14b | hard_019 | 7 | 1 | 7 | Given facts @ B1, Given facts @ B10, Given facts @ B11, Given facts @ B5 (+4 more) | Given facts @ -, Given facts @ B6, Given facts @ S3, Given facts @ S4 (+1 more) | 9009 | 992 | 5.7 |
| ministral-3-14b | hard_019 | 8 | 1 | 1 | Given facts @ B6, Given facts @ S3, Given facts @ S4, Rule 6 @ B9 | none | 10248 | 393 | 2.3 |
| ministral-3-14b | hard_019 | 9 | 1 | 6 | Given facts @ - | Rule 3 @ S1, Rule 3 @ S5, Rule 4 @ S2, Rule 6 @ B7 (+1 more) | 10694 | 938 | 5.5 |
| ministral-3-14b | hard_019 | 10 | 0 | 1 | Rule 3 @ S1, Rule 3 @ S5, Rule 4 @ S2, Rule 6 @ B7 (+1 more) | Turtle syntax @ - | 11909 | 406 | 2.4 |
| ministral-3-14b | hard_020 | 1 | 1 | 26 | - | - | 2556 | 913 | 5.1 |
| ministral-3-14b | hard_020 | 2 | 1 | 10 | Rule 3 @ S1, Rule 3 @ S4, Rule 3 @ S6, Rule 4 @ S4 (+10 more) | Given facts @ S1, Given facts @ S4, Given facts @ S5, Given facts @ S6 (+2 more) | 4403 | 904 | 5.1 |
| ministral-3-14b | hard_020 | 3 | 1 | 11 | Given facts @ S1, Given facts @ S4, Given facts @ S5, Rule 4 @ S1 (+2 more) | Rule 3 @ S1, Rule 3 @ S2, Rule 3 @ S4, Rule 4 @ S2 (+2 more) | 5660 | 863 | 4.9 |
| ministral-3-14b | hard_020 | 4 | 1 | 16 | Given facts @ S6, Rule 3 @ S2, Rule 3 @ S4, Rule 6 @ B4 (+2 more) | Given facts @ -, Rule 1 @ S5, Rule 4 @ S1, Rule 4 @ Series1 (+2 more) | 7027 | 995 | 5.7 |
| ministral-3-14b | hard_020 | 5 | 1 | 15 | Given facts @ -, Rule 1 @ S5, Rule 4 @ Series1, Rule 5 @ B4 | Given facts @ B13, Given facts @ B4, Given facts @ S1, Rule 6 @ B4 (+4 more) | 8694 | 986 | 5.7 |
| ministral-3-14b | hard_020 | 6 | 0 | 1 | Given facts @ B13, Given facts @ B4, Given facts @ S1, Rule 3 @ S1 (+8 more) | Turtle syntax @ - | 10284 | 374 | 2.2 |
| ministral-3-14b | hard_020 | 7 | 1 | 13 | Turtle syntax @ - | Rule 2 @ B1, Rule 2 @ B10, Rule 2 @ B11, Rule 2 @ B12 (+9 more) | 10766 | 988 | 5.8 |
| ministral-3-14b | hard_020 | 8 | 0 | 1 | Rule 2 @ B1, Rule 2 @ B10, Rule 2 @ B11, Rule 2 @ B12 (+9 more) | Turtle syntax @ - | 12038 | 1194 | 7.0 |
| ministral-3-14b | hard_020 | 9 | 1 | 15 | Turtle syntax @ - | Rule 3 @ S1, Rule 3 @ S4, Rule 3 @ S6, Rule 4 @ S1 (+6 more) | 13344 | 1083 | 6.4 |
| ministral-3-14b | hard_020 | 10 | 1 | 13 | Rule 3 @ S1, Rule 3 @ S4, Rule 3 @ S6, Rule 4 @ S1 (+6 more) | Rule 2 @ B1, Rule 2 @ B10, Rule 2 @ B11, Rule 2 @ B12 (+9 more) | 15122 | 1065 | 6.4 |
| qwen3.6-36b | easy_005 | 1 | 1 | 4 | - | - | 2048 | 231 | 1.3 |
| qwen3.6-36b | easy_005 | 2 | 1 | 2 | none | none | 2505 | 230 | 1.3 |
| qwen3.6-36b | easy_005 | 3 | 1 | 2 | none | none | 2866 | 230 | 1.3 |
| qwen3.6-36b | easy_005 | 4 | 1 | 2 | none | none | 3227 | 230 | 1.3 |
| qwen3.6-36b | easy_005 | 5 | 1 | 2 | none | none | 3588 | 230 | 1.3 |
| qwen3.6-36b | easy_005 | 6 | 1 | 2 | none | none | 3949 | 230 | 1.4 |
| qwen3.6-36b | easy_005 | 7 | 1 | 2 | none | none | 4310 | 230 | 1.4 |
| qwen3.6-36b | easy_005 | 8 | 1 | 4 | none | none | 4671 | 230 | 1.3 |
| qwen3.6-36b | easy_005 | 9 | 1 | 1 | Rule 3 @ S3 | Rule 4 @ S2 | 5128 | 230 | 1.3 |
| qwen3.6-36b | easy_005 | 10 | 1 | 2 | Rule 4 @ S2 | Rule 3 @ S3 | 5426 | 230 | 1.3 |
| qwen3.6-36b | easy_009 | 1 | 1 | 2 | - | - | 2056 | 236 | 1.3 |
| qwen3.6-36b | easy_009 | 2 | 1 | 0 | Rule 3 @ S2, Rule 3 @ S4 | none | 2424 | 236 | 1.3 |
| qwen3.6-36b | easy_010 | 1 | 1 | 0 | - | - | 2063 | 275 | 1.6 |
| qwen3.6-36b | easy_020 | 1 | 1 | 8 | - | - | 2069 | 289 | 1.6 |
| qwen3.6-36b | easy_020 | 2 | 1 | 1 | Rule 3 @ S3 | Rule 4 @ S1 | 2781 | 289 | 1.6 |
| qwen3.6-36b | easy_020 | 3 | 1 | 15 | Rule 4 @ S1 | Rule 3 @ S3, Rule 4 @ S3 | 3138 | 289 | 1.6 |
| qwen3.6-36b | easy_020 | 4 | 1 | 15 | none | none | 4182 | 289 | 1.6 |
| qwen3.6-36b | easy_020 | 5 | 1 | 15 | none | none | 5226 | 289 | 1.7 |
| qwen3.6-36b | easy_020 | 6 | 1 | 15 | none | none | 6270 | 289 | 1.6 |
| qwen3.6-36b | easy_020 | 7 | 1 | 15 | none | none | 7314 | 289 | 1.7 |
| qwen3.6-36b | easy_020 | 8 | 1 | 15 | none | none | 8358 | 289 | 1.7 |
| qwen3.6-36b | easy_020 | 9 | 1 | 15 | none | none | 9402 | 289 | 1.8 |
| qwen3.6-36b | easy_020 | 10 | 1 | 15 | none | none | 10446 | 289 | 1.7 |
| qwen3.6-36b | medium_009 | 1 | 1 | 4 | - | - | 2447 | 570 | 3.0 |
| qwen3.6-36b | medium_009 | 2 | 1 | 8 | Rule 6 @ B10, Rule 6 @ B9 | Rule 3 @ S2, Rule 4 @ S2 | 3224 | 570 | 3.0 |
| qwen3.6-36b | medium_009 | 3 | 1 | 7 | Rule 3 @ S3 | none | 4202 | 570 | 3.1 |
| qwen3.6-36b | medium_009 | 4 | 1 | 4 | Rule 3 @ S2, Rule 4 @ S2 | Rule 3 @ S3, Rule 4 @ S4, Rule 6 @ B10, Rule 6 @ B9 | 5131 | 570 | 3.1 |
| qwen3.6-36b | medium_009 | 5 | 1 | 8 | Rule 4 @ S4, Rule 6 @ B10, Rule 6 @ B9 | Rule 3 @ S2, Rule 4 @ S2 | 5891 | 570 | 3.1 |
| qwen3.6-36b | medium_009 | 6 | 0 | 1 | Rule 3 @ S2, Rule 3 @ S3, Rule 4 @ S2 | Turtle syntax @ - | 6869 | 4266 | 22.6 |
| qwen3.6-36b | medium_009 | 7 | 1 | 0 | Turtle syntax @ - | none | 11265 | 570 | 3.2 |
| qwen3.6-36b | medium_010 | 1 | 1 | 10 | - | - | 2422 | 453 | 2.4 |
| qwen3.6-36b | medium_010 | 2 | 1 | 4 | Given facts @ S1, Given facts @ S2, Given facts @ S3, Given facts @ S4 (+2 more) | Rule 3 @ S2 | 3298 | 437 | 2.4 |
| qwen3.6-36b | medium_010 | 3 | 1 | 5 | Given facts @ -, Rule 6 @ Book5 | Rule 4 @ S2, Rule 4 @ S3 | 3946 | 429 | 2.3 |
| qwen3.6-36b | medium_010 | 4 | 1 | 3 | Rule 3 @ S2, Rule 4 @ S2 | Rule 3 @ S4, Rule 6 @ B5 | 4621 | 429 | 2.4 |
| qwen3.6-36b | medium_010 | 5 | 1 | 2 | Rule 3 @ S4, Rule 6 @ B5 | Rule 3 @ S2 | 5202 | 429 | 2.4 |
| qwen3.6-36b | medium_010 | 6 | 1 | 2 | none | none | 5748 | 429 | 2.4 |
| qwen3.6-36b | medium_010 | 7 | 1 | 1 | Rule 3 @ S2, Rule 4 @ S3 | Rule 3 @ S4 | 6294 | 429 | 2.4 |
| qwen3.6-36b | medium_010 | 8 | 1 | 1 | none | none | 6806 | 429 | 2.4 |
| qwen3.6-36b | medium_010 | 9 | 1 | 2 | none | none | 7318 | 429 | 2.4 |
| qwen3.6-36b | medium_010 | 10 | 1 | 1 | none | none | 7878 | 429 | 2.4 |
| qwen3.6-36b | medium_016 | 1 | 0 | 1 | - | - | 2466 | 6 | 0.1 |
| qwen3.6-36b | medium_016 | 2 | 0 | 1 | none | none | 2582 | 1014 | 5.3 |
| qwen3.6-36b | medium_016 | 3 | 0 | 1 | none | none | 3728 | 393 | 2.1 |
| qwen3.6-36b | medium_016 | 4 | 0 | 1 | none | none | 4253 | 272 | 1.5 |
| qwen3.6-36b | medium_016 | 5 | 0 | 1 | none | none | 4657 | 272 | 1.5 |
| qwen3.6-36b | medium_016 | 6 | 0 | 1 | none | none | 5061 | 233 | 1.3 |
| qwen3.6-36b | medium_016 | 7 | 0 | 1 | none | none | 5426 | 211 | 1.2 |
| qwen3.6-36b | medium_016 | 8 | 0 | 1 | none | none | 5767 | 289 | 1.6 |
| qwen3.6-36b | medium_016 | 9 | 0 | 1 | none | none | 6188 | 289 | 1.6 |
| qwen3.6-36b | medium_016 | 10 | 0 | 1 | none | none | 6609 | 210 | 1.2 |
| qwen3.6-36b | medium_020 | 1 | 0 | 1 | - | - | 2449 | 242 | 1.3 |
| qwen3.6-36b | medium_020 | 2 | 0 | 1 | none | none | 2819 | 215 | 1.2 |
| qwen3.6-36b | medium_020 | 3 | 0 | 1 | none | none | 3161 | 295 | 1.6 |
| qwen3.6-36b | medium_020 | 4 | 0 | 1 | none | none | 3584 | 228 | 1.3 |
| qwen3.6-36b | medium_020 | 5 | 0 | 1 | none | none | 3938 | 228 | 1.3 |
| qwen3.6-36b | medium_020 | 6 | 0 | 1 | none | none | 4292 | 283 | 1.6 |
| qwen3.6-36b | medium_020 | 7 | 0 | 1 | none | none | 4702 | 228 | 1.3 |
| qwen3.6-36b | medium_020 | 8 | 0 | 1 | none | none | 5056 | 228 | 1.3 |
| qwen3.6-36b | medium_020 | 9 | 0 | 1 | none | none | 5410 | 228 | 1.3 |
| qwen3.6-36b | medium_020 | 10 | 0 | 1 | none | none | 5764 | 228 | 1.3 |
| qwen3.6-36b | hard_016 | 1 | 1 | 9 | - | - | 2582 | 6552 | 34.2 |
| qwen3.6-36b | hard_016 | 2 | 1 | 0 | Given facts @ B1, Rule 4 @ S1, Rule 4 @ S2, Rule 4 @ S3 (+5 more) | none | 9526 | 724 | 4.0 |
| qwen3.6-36b | hard_018 | 1 | 1 | 15 | - | - | 2645 | 688 | 3.8 |
| qwen3.6-36b | hard_018 | 2 | 1 | 2 | Given facts @ B2, Given facts @ B3, Rule 3 @ S3, Rule 4 @ S3 (+1 more) | Rule 4 @ S6 | 4043 | 708 | 3.8 |
| qwen3.6-36b | hard_018 | 3 | 1 | 2 | none | none | 4867 | 708 | 3.9 |
| qwen3.6-36b | hard_018 | 4 | 1 | 2 | none | none | 5691 | 708 | 3.8 |
| qwen3.6-36b | hard_018 | 5 | 1 | 1 | Rule 4 @ S6 | none | 6515 | 708 | 3.8 |
| qwen3.6-36b | hard_018 | 6 | 1 | 1 | none | none | 7306 | 708 | 3.8 |
| qwen3.6-36b | hard_018 | 7 | 1 | 1 | none | none | 8097 | 708 | 3.8 |
| qwen3.6-36b | hard_018 | 8 | 1 | 1 | Rule 7 @ S4 | Rule 6 @ B8 | 8888 | 708 | 3.9 |
| qwen3.6-36b | hard_018 | 9 | 1 | 1 | Rule 6 @ B8 | Rule 7 @ S4 | 9667 | 708 | 3.8 |
| qwen3.6-36b | hard_018 | 10 | 1 | 1 | none | none | 10458 | 708 | 3.9 |
| qwen3.6-36b | hard_019 | 1 | 0 | 1 | - | - | 2594 | 4902 | 25.5 |
| qwen3.6-36b | hard_019 | 2 | 0 | 1 | none | none | 7607 | 196 | 1.2 |
| qwen3.6-36b | hard_019 | 3 | 0 | 1 | none | none | 7941 | 196 | 1.2 |
| qwen3.6-36b | hard_019 | 4 | 0 | 1 | none | none | 8275 | 268 | 1.5 |
| qwen3.6-36b | hard_019 | 5 | 0 | 1 | none | none | 8672 | 268 | 1.6 |
| qwen3.6-36b | hard_019 | 6 | 0 | 1 | none | none | 9069 | 201 | 1.2 |
| qwen3.6-36b | hard_019 | 7 | 0 | 1 | none | none | 9398 | 204 | 1.2 |
| qwen3.6-36b | hard_019 | 8 | 0 | 1 | none | none | 9730 | 204 | 1.2 |
| qwen3.6-36b | hard_019 | 9 | 0 | 1 | none | none | 10062 | 204 | 1.2 |
| qwen3.6-36b | hard_019 | 10 | 0 | 1 | none | none | 10394 | 204 | 1.2 |
| qwen3.6-36b | hard_020 | 1 | 1 | 26 | - | - | 2635 | 830 | 4.4 |
| qwen3.6-36b | hard_020 | 2 | 0 | 1 | Rule 3 @ S1, Rule 3 @ S4, Rule 4 @ S4, Rule 7 @ S4 (+4 more) | Turtle syntax @ - | 4491 | 2327 | 12.3 |
| qwen3.6-36b | hard_020 | 3 | 1 | UNSOLVABLE | Turtle syntax @ - | none | 6943 | 162 | 1.0 |
| qwen3.8-flash-next | easy_005 | 1 | 1 | UNSOLVABLE | - | - | 2084 | 1190 | 6.6 |
| qwen3.8-flash-next | easy_009 | 1 | 1 | 0 | - | - | 2092 | 1213 | 6.1 |
| qwen3.8-flash-next | easy_010 | 1 | 1 | 0 | - | - | 2099 | 1178 | 6.1 |
| qwen3.8-flash-next | easy_020 | 1 | 1 | UNSOLVABLE | - | - | 2105 | 2192 | 12.8 |
| qwen3.8-flash-next | medium_009 | 1 | 1 | 0 | - | - | 2483 | 3722 | 19.3 |
| qwen3.8-flash-next | medium_010 | 1 | 1 | 0 | - | - | 2458 | 3361 | 18.0 |
| qwen3.8-flash-next | medium_016 | 1 | 1 | UNSOLVABLE | - | - | 2502 | 928 | 5.0 |
| qwen3.8-flash-next | medium_020 | 1 | 1 | UNSOLVABLE | - | - | 2485 | 658 | 3.7 |
| qwen3.8-flash-next | hard_016 | 1 | 1 | 1 | - | - | 2618 | 4096 | 19.7 |
| qwen3.8-flash-next | hard_016 | 2 | 0 | 1 | Given facts @ - | Turtle syntax @ - | 2693 | 4096 | 19.0 |
| qwen3.8-flash-next | hard_016 | 3 | 1 | 1 | Turtle syntax @ - | Rule 4 @ S2 | 2850 | 3470 | 14.6 |
| qwen3.8-flash-next | hard_016 | 4 | 0 | 1 | Rule 4 @ S2 | Turtle syntax @ - | 3605 | 4096 | 19.0 |
| qwen3.8-flash-next | hard_016 | 5 | 1 | 2 | Turtle syntax @ - | Rule 3 @ S1 | 3772 | 2906 | 12.4 |
| qwen3.8-flash-next | hard_018 | 1 | 1 | 1 | - | - | 2681 | 4096 | 18.9 |
| qwen3.8-flash-next | hard_018 | 2 | 1 | 1 | none | none | 2756 | 4096 | 19.1 |
| qwen3.8-flash-next | hard_018 | 3 | 1 | 1 | none | none | 2831 | 4096 | 17.9 |
| qwen3.8-flash-next | hard_018 | 4 | 1 | 1 | none | none | 2906 | 4096 | 18.8 |
| qwen3.8-flash-next | hard_018 | 5 | 1 | 1 | none | none | 2981 | 4096 | 19.3 |
| qwen3.8-flash-next | hard_018 | 6 | 1 | 1 | none | none | 3056 | 4096 | 18.2 |
| qwen3.8-flash-next | hard_018 | 7 | 1 | 1 | none | none | 3131 | 4096 | 18.9 |
| qwen3.8-flash-next | hard_019 | 1 | 1 | UNSOLVABLE | - | - | 2630 | 2922 | 12.9 |
| qwen3.8-flash-next | hard_020 | 1 | 1 | UNSOLVABLE | - | - | 2671 | 2171 | 10.6 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| ministral-3-14b | easy_005 | 7 | 14.9 | 16.0 |
| ministral-3-14b | easy_009 | 5 | 5.9 | 7.2 |
| ministral-3-14b | easy_010 | 2 | 3.4 | 4.8 |
| ministral-3-14b | easy_020 | 4 | 6.5 | 7.2 |
| ministral-3-14b | medium_009 | 10 | 36.7 | 39.6 |
| ministral-3-14b | medium_010 | 6 | 13.3 | 15.1 |
| ministral-3-14b | medium_016 | 2 | 2.8 | 3.2 |
| ministral-3-14b | medium_020 | 3 | 7.5 | 8.3 |
| ministral-3-14b | hard_016 | 7 | 23.6 | 26.6 |
| ministral-3-14b | hard_018 | 2 | 5.1 | 5.8 |
| ministral-3-14b | hard_019 | 10 | 46.9 | 48.2 |
| ministral-3-14b | hard_020 | 10 | 54.3 | 58.2 |
| qwen3.6-36b | easy_005 | 10 | 13.1 | 15.1 |
| qwen3.6-36b | easy_009 | 2 | 2.6 | 3.6 |
| qwen3.6-36b | easy_010 | 1 | 1.6 | 2.0 |
| qwen3.6-36b | easy_020 | 10 | 16.6 | 19.5 |
| qwen3.6-36b | medium_009 | 7 | 41.1 | 43.0 |
| qwen3.6-36b | medium_010 | 10 | 23.6 | 27.6 |
| qwen3.6-36b | medium_016 | 10 | 17.6 | 18.2 |
| qwen3.6-36b | medium_020 | 10 | 13.5 | 13.8 |
| qwen3.6-36b | hard_016 | 2 | 38.2 | 39.5 |
| qwen3.6-36b | hard_018 | 10 | 38.4 | 46.8 |
| qwen3.6-36b | hard_019 | 10 | 37.0 | 37.2 |
| qwen3.6-36b | hard_020 | 3 | 17.7 | 18.1 |
| qwen3.8-flash-next | easy_005 | 1 | 6.6 | 6.6 |
| qwen3.8-flash-next | easy_009 | 1 | 6.1 | 6.5 |
| qwen3.8-flash-next | easy_010 | 1 | 6.1 | 6.4 |
| qwen3.8-flash-next | easy_020 | 1 | 12.8 | 12.9 |
| qwen3.8-flash-next | medium_009 | 1 | 19.3 | 19.5 |
| qwen3.8-flash-next | medium_010 | 1 | 18.0 | 18.4 |
| qwen3.8-flash-next | medium_016 | 1 | 5.0 | 5.0 |
| qwen3.8-flash-next | medium_020 | 1 | 3.7 | 3.7 |
| qwen3.8-flash-next | hard_016 | 5 | 84.8 | 86.2 |
| qwen3.8-flash-next | hard_018 | 7 | 131.0 | 132.3 |
| qwen3.8-flash-next | hard_019 | 1 | 12.9 | 13.0 |
| qwen3.8-flash-next | hard_020 | 1 | 10.6 | 10.6 |
