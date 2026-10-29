# Experiment 2026-10-28_2305_e4_b3_detailed_add

- **started**: 2026-10-28T23:05:10+01:00
- **wall-clock seconds**: 1042.4
- **finished**: 2026-10-28T23:22:33+01:00
- **max_rounds**: 10
- **temperature**: 0.7
- **feedback_mode**: detailed
- **precheck**: False
- **case_ids**: ['easy_009', 'easy_010', 'easy_005', 'easy_020', 'medium_009', 'medium_010', 'medium_016', 'medium_020', 'hard_016', 'hard_018', 'hard_019', 'hard_020']

## 1. Outcome per case (rN = rounds used)

| model | easy_005 (unsolv) | easy_009 (solv) | easy_010 (solv) | easy_020 (unsolv) | medium_009 (solv) | medium_010 (solv) | medium_016 (unsolv) | medium_020 (unsolv) | hard_016 (solv) | hard_018 (solv) | hard_019 (unsolv) | hard_020 (unsolv) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| gemma4-12b | UNSOLVABLE ok (r3) | UNSOLVABLE wrong (r3) | UNSOLVABLE wrong (r4) | UNSOLVABLE ok (r2) | UNSOLVABLE wrong (r3) | UNSOLVABLE wrong (r2) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r2) | failed (r3) | failed (r6) | UNSOLVABLE ok (r3) | UNSOLVABLE ok (r3) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| gemma4-12b | 0/6 | 6 | 0 | - | 6/6 | 4 | 35/36 | 24089 | 4253 | 606 | 598 | 49.8 | 16.6 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| gemma4-12b | easy_005 | 2 -> 1 (-1/+1) -> UNSOLVABLE (-1/+0) | Rule 3 x2, Turtle syntax x1 |
| gemma4-12b | easy_009 | 2 -> 1 (-1/+0) -> UNSOLVABLE (-1/+0) | Rule 3 x3 |
| gemma4-12b | easy_010 | 2 -> 2 (-1/+1) -> 2 (-0/+0) -> UNSOLVABLE (-1/+0) | Rule 3 x6 |
| gemma4-12b | easy_020 | 10 -> UNSOLVABLE (-3/+0) | Rule 3 x10 |
| gemma4-12b | medium_009 | 5 -> 5 (-2/+1) -> UNSOLVABLE (-2/+0) | Rule 3 x9, Given facts x1 |
| gemma4-12b | medium_010 | 3 -> UNSOLVABLE (-3/+0) | Rule 4 x2, Given facts x1 |
| gemma4-12b | medium_016 | 12 -> UNSOLVABLE (-10/+0) | Rule 3 x4, Rule 7 x4, Given facts x2 |
| gemma4-12b | medium_020 | 13 -> UNSOLVABLE (-4/+0) | Rule 3 x9, Rule 7 x3, Rule 4 x1 |
| gemma4-12b | hard_016 | 3 -> 4 (-0/+1) -> 1 (-3/+1) | Rule 3 x4, Rule 4 x2, Rule 2 x1 |
| gemma4-12b | hard_018 | 13 -> 7 (-2/+0) -> 5 (-2/+2) -> 8 (-1/+3) -> 8 (-1/+0) -> 34 (-2/+15) | Rule 3 x47, Rule 7 x14, Rule 2 x9 |
| gemma4-12b | hard_019 | 3 -> 4 (-0/+1) -> UNSOLVABLE (-2/+0) | Rule 3 x6, Given facts x1 |
| gemma4-12b | hard_020 | 17 -> 9 (-8/+0) -> UNSOLVABLE (-5/+0) | Rule 3 x15, Given facts x7, Rule 7 x4 |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| gemma4-12b | easy_005 | 1 | 1 | 2 | - | - | 2062 | 310 | 7.4 |
| gemma4-12b | easy_005 | 2 | 0 | 1 | Rule 3 @ S3 | Turtle syntax @ - | 2504 | 392 | 9.4 |
| gemma4-12b | easy_005 | 3 | 1 | UNSOLVABLE | Turtle syntax @ - | none | 3025 | 82 | 2.1 |
| gemma4-12b | easy_009 | 1 | 1 | 2 | - | - | 2070 | 330 | 7.8 |
| gemma4-12b | easy_009 | 2 | 1 | 1 | Rule 3 @ S4 | none | 2532 | 330 | 7.9 |
| gemma4-12b | easy_009 | 3 | 1 | UNSOLVABLE | Rule 3 @ S2 | none | 2946 | 666 | 15.9 |
| gemma4-12b | easy_010 | 1 | 1 | 2 | - | - | 2077 | 350 | 8.3 |
| gemma4-12b | easy_010 | 2 | 1 | 2 | Rule 3 @ S1 | Rule 3 @ S3 | 2559 | 350 | 8.4 |
| gemma4-12b | easy_010 | 3 | 1 | 2 | none | none | 3041 | 350 | 8.4 |
| gemma4-12b | easy_010 | 4 | 1 | UNSOLVABLE | Rule 3 @ S3 | none | 3523 | 328 | 7.9 |
| gemma4-12b | easy_020 | 1 | 1 | 10 | - | - | 2083 | 400 | 9.5 |
| gemma4-12b | easy_020 | 2 | 1 | UNSOLVABLE | Rule 3 @ S1, Rule 3 @ S2, Rule 3 @ S3 | none | 3001 | 180 | 4.3 |
| gemma4-12b | medium_009 | 1 | 1 | 5 | - | - | 2440 | 590 | 14.1 |
| gemma4-12b | medium_009 | 2 | 1 | 5 | Given facts @ B2, Rule 3 @ S1 | Rule 3 @ S3 | 3289 | 598 | 14.4 |
| gemma4-12b | medium_009 | 3 | 1 | UNSOLVABLE | Rule 3 @ S2, Rule 3 @ S3 | none | 4164 | 246 | 6.1 |
| gemma4-12b | medium_010 | 1 | 1 | 3 | - | - | 2415 | 516 | 12.3 |
| gemma4-12b | medium_010 | 2 | 1 | UNSOLVABLE | Given facts @ B8, Rule 4 @ S1, Rule 4 @ S4 | none | 3062 | 562 | 13.5 |
| gemma4-12b | medium_016 | 1 | 1 | 12 | - | - | 2459 | 632 | 15.1 |
| gemma4-12b | medium_016 | 2 | 1 | UNSOLVABLE | Given facts @ B4, Given facts @ B6, Rule 3 @ S2, Rule 3 @ S4 (+6 more) | none | 3616 | 282 | 6.9 |
| gemma4-12b | medium_020 | 1 | 1 | 13 | - | - | 2442 | 601 | 14.2 |
| gemma4-12b | medium_020 | 2 | 1 | UNSOLVABLE | Rule 3 @ S3, Rule 3 @ S4, Rule 4 @ S4, Rule 7 @ S4 | none | 3693 | 73 | 1.9 |
| gemma4-12b | hard_016 | 1 | 1 | 3 | - | - | 2561 | 754 | 17.8 |
| gemma4-12b | hard_016 | 2 | 1 | 4 | none | Rule 2 @ B9 | 3483 | 2201 | 52.9 |
| gemma4-12b | hard_016 | 3 | 1 | 1 | Rule 2 @ B9, Rule 3 @ S2, Rule 4 @ S2 | Given facts @ B10 | 5880 | 747 | 18.7 |
| gemma4-12b | hard_018 | 1 | 1 | 13 | - | - | 2624 | 837 | 19.9 |
| gemma4-12b | hard_018 | 2 | 1 | 7 | Rule 4 @ S3, Rule 7 @ S2 | none | 4127 | 837 | 20.2 |
| gemma4-12b | hard_018 | 3 | 1 | 5 | Rule 3 @ S3, Rule 7 @ Series2 | Rule 4 @ S1, Rule 7 @ S2 | 5335 | 837 | 20.5 |
| gemma4-12b | hard_018 | 4 | 1 | 8 | Rule 4 @ S1 | Rule 3 @ S2, Rule 3 @ S3, Rule 7 @ Series2 | 6438 | 837 | 21.4 |
| gemma4-12b | hard_018 | 5 | 1 | 8 | Rule 7 @ Series2 | none | 7697 | 837 | 22.9 |
| gemma4-12b | hard_018 | 6 | 1 | 34 | Rule 3 @ S2, Rule 7 @ S2 | Rule 2 @ B1, Rule 2 @ B10, Rule 2 @ B11, Rule 2 @ B12 (+11 more) | 8972 | 4156 | 114.5 |
| gemma4-12b | hard_019 | 1 | 1 | 3 | - | - | 2579 | 791 | 18.8 |
| gemma4-12b | hard_019 | 2 | 1 | 4 | none | Given facts @ B11 | 3554 | 784 | 18.9 |
| gemma4-12b | hard_019 | 3 | 1 | UNSOLVABLE | Given facts @ B11, Rule 3 @ S1 | none | 4552 | 251 | 6.2 |
| gemma4-12b | hard_020 | 1 | 1 | 17 | - | - | 2621 | 788 | 18.6 |
| gemma4-12b | hard_020 | 2 | 1 | 9 | Given facts @ B11, Given facts @ B12, Given facts @ B2, Given facts @ B3 (+4 more) | none | 4141 | 830 | 20.0 |
| gemma4-12b | hard_020 | 3 | 1 | UNSOLVABLE | Rule 3 @ S3, Rule 3 @ S4, Rule 3 @ S6, Rule 7 @ S4 (+1 more) | none | 5440 | 434 | 10.9 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| gemma4-12b | easy_005 | 3 | 18.9 | 19.1 |
| gemma4-12b | easy_009 | 3 | 31.6 | 32.0 |
| gemma4-12b | easy_010 | 4 | 33.1 | 33.7 |
| gemma4-12b | easy_020 | 2 | 13.8 | 14.1 |
| gemma4-12b | medium_009 | 3 | 34.6 | 35.1 |
| gemma4-12b | medium_010 | 2 | 25.8 | 26.0 |
| gemma4-12b | medium_016 | 2 | 21.9 | 22.2 |
| gemma4-12b | medium_020 | 2 | 16.1 | 16.4 |
| gemma4-12b | hard_016 | 3 | 89.4 | 90.3 |
| gemma4-12b | hard_018 | 6 | 219.3 | 221.6 |
| gemma4-12b | hard_019 | 3 | 43.9 | 44.6 |
| gemma4-12b | hard_020 | 3 | 49.5 | 50.5 |
