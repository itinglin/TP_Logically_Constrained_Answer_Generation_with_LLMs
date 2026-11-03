# Experiment 2026-10-28_2251_e4_b2_detailed_add

- **started**: 2026-10-28T22:51:19+01:00
- **wall-clock seconds**: 831.4
- **finished**: 2026-10-28T23:05:10+01:00
- **max_rounds**: 10
- **temperature**: 0.7
- **feedback_mode**: detailed
- **precheck**: False
- **case_ids**: ['easy_009', 'easy_010', 'easy_005', 'easy_020', 'medium_009', 'medium_010', 'medium_016', 'medium_020', 'hard_016', 'hard_018', 'hard_019', 'hard_020']

## 1. Outcome per case (rN = rounds used)

| model | easy_005 (unsolv) | easy_009 (solv) | easy_010 (solv) | easy_020 (unsolv) | medium_009 (solv) | medium_010 (solv) | medium_016 (unsolv) | medium_020 (unsolv) | hard_016 (solv) | hard_018 (solv) | hard_019 (unsolv) | hard_020 (unsolv) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| gemma4-12b | UNSOLVABLE ok (r3) | failed (r2) | solved (r3) | UNSOLVABLE ok (r2) | UNSOLVABLE wrong (r2) | UNSOLVABLE wrong (r2) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r2) | solved (r4) | UNSOLVABLE wrong (r3) | UNSOLVABLE ok (r3) | UNSOLVABLE ok (r3) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| gemma4-12b | 2/6 | 4 | 0 | 3.5 | 6/6 | 3 | 29/31 | 17683 | 3805 | 434 | 428 | 35.7 | 13.8 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| gemma4-12b | easy_005 | 2 -> 1 (-1/+1) -> UNSOLVABLE (-1/+0) | Rule 3 x2, Turtle syntax x1 |
| gemma4-12b | easy_009 | 2 -> 1 (-1/+0) | Rule 3 x3 |
| gemma4-12b | easy_010 | 2 -> 1 (-0/+0) -> 0 (-1/+0) | Rule 3 x3 |
| gemma4-12b | easy_020 | 10 -> UNSOLVABLE (-3/+0) | Rule 3 x10 |
| gemma4-12b | medium_009 | 6 -> UNSOLVABLE (-3/+0) | Rule 3 x5, Given facts x1 |
| gemma4-12b | medium_010 | 3 -> UNSOLVABLE (-3/+0) | Rule 4 x2, Given facts x1 |
| gemma4-12b | medium_016 | 1 -> UNSOLVABLE (-1/+0) | Turtle syntax x1 |
| gemma4-12b | medium_020 | 13 -> UNSOLVABLE (-5/+0) | Rule 3 x7, Rule 7 x6 |
| gemma4-12b | hard_016 | 6 -> 4 (-1/+0) -> 6 (-0/+2) -> 0 (-3/+0) | Rule 3 x14, Rule 2 x2 |
| gemma4-12b | hard_018 | 4 -> 4 (-0/+0) -> UNSOLVABLE (-3/+0) | Rule 3 x4, Rule 4 x2, Rule 7 x2 |
| gemma4-12b | hard_019 | 11 -> 6 (-4/+1) -> UNSOLVABLE (-3/+0) | Rule 3 x12, Given facts x3, Rule 4 x2 |
| gemma4-12b | hard_020 | 8 -> 8 (-1/+1) -> UNSOLVABLE (-5/+0) | Rule 3 x12, Rule 7 x4 |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| gemma4-12b | easy_005 | 1 | 1 | 2 | - | - | 2062 | 325 | 7.8 |
| gemma4-12b | easy_005 | 2 | 0 | 1 | Rule 3 @ S3 | Turtle syntax @ - | 2519 | 878 | 21.0 |
| gemma4-12b | easy_005 | 3 | 1 | UNSOLVABLE | Turtle syntax @ - | none | 3523 | 108 | 2.8 |
| gemma4-12b | easy_009 | 1 | 1 | 2 | - | - | 2070 | 325 | 7.7 |
| gemma4-12b | easy_009 | 2 | 1 | 1 | Rule 3 @ S4 | none | 2527 | 325 | 7.8 |
| gemma4-12b | easy_010 | 1 | 1 | 2 | - | - | 2077 | 350 | 8.3 |
| gemma4-12b | easy_010 | 2 | 1 | 1 | none | none | 2559 | 350 | 8.4 |
| gemma4-12b | easy_010 | 3 | 1 | 0 | Rule 3 @ S1 | none | 2993 | 350 | 8.4 |
| gemma4-12b | easy_020 | 1 | 1 | 10 | - | - | 2083 | 400 | 9.5 |
| gemma4-12b | easy_020 | 2 | 1 | UNSOLVABLE | Rule 3 @ S1, Rule 3 @ S2, Rule 3 @ S3 | none | 3001 | 376 | 9.1 |
| gemma4-12b | medium_009 | 1 | 1 | 6 | - | - | 2440 | 590 | 14.0 |
| gemma4-12b | medium_009 | 2 | 1 | UNSOLVABLE | Given facts @ B2, Rule 3 @ S2, Rule 3 @ S3 | none | 3336 | 829 | 19.9 |
| gemma4-12b | medium_010 | 1 | 1 | 3 | - | - | 2415 | 516 | 12.2 |
| gemma4-12b | medium_010 | 2 | 1 | UNSOLVABLE | Given facts @ B8, Rule 4 @ S1, Rule 4 @ S4 | none | 3062 | 324 | 7.8 |
| gemma4-12b | medium_016 | 1 | 0 | 1 | - | - | 2459 | 925 | 22.0 |
| gemma4-12b | medium_016 | 2 | 1 | UNSOLVABLE | Turtle syntax @ - | none | 3501 | 89 | 2.2 |
| gemma4-12b | medium_020 | 1 | 1 | 13 | - | - | 2442 | 601 | 14.3 |
| gemma4-12b | medium_020 | 2 | 1 | UNSOLVABLE | Rule 3 @ S3, Rule 3 @ S4, Rule 7 @ S3, Rule 7 @ S4 (+1 more) | none | 3695 | 60 | 1.6 |
| gemma4-12b | hard_016 | 1 | 1 | 6 | - | - | 2561 | 642 | 15.3 |
| gemma4-12b | hard_016 | 2 | 1 | 4 | Rule 3 @ S5 | none | 3542 | 642 | 15.5 |
| gemma4-12b | hard_016 | 3 | 1 | 6 | none | Rule 2 @ B5, Rule 2 @ B6 | 4422 | 1954 | 47.8 |
| gemma4-12b | hard_016 | 4 | 1 | 0 | Rule 2 @ B5, Rule 2 @ B6, Rule 3 @ S1 | none | 6670 | 642 | 16.7 |
| gemma4-12b | hard_018 | 1 | 1 | 4 | - | - | 2624 | 925 | 22.2 |
| gemma4-12b | hard_018 | 2 | 1 | 4 | none | none | 3771 | 925 | 22.5 |
| gemma4-12b | hard_018 | 3 | 1 | UNSOLVABLE | Rule 3 @ S1, Rule 4 @ S1, Rule 7 @ S1 | none | 4918 | 213 | 5.4 |
| gemma4-12b | hard_019 | 1 | 1 | 11 | - | - | 2579 | 767 | 18.2 |
| gemma4-12b | hard_019 | 2 | 1 | 6 | Given facts @ B10, Given facts @ B5, Given facts @ B8, Rule 4 @ S1 | Rule 4 @ S2 | 3852 | 791 | 19.2 |
| gemma4-12b | hard_019 | 3 | 1 | UNSOLVABLE | Rule 3 @ S1, Rule 3 @ S5, Rule 4 @ S2 | none | 4960 | 144 | 3.9 |
| gemma4-12b | hard_020 | 1 | 1 | 8 | - | - | 2621 | 830 | 19.9 |
| gemma4-12b | hard_020 | 2 | 1 | 8 | Rule 3 @ S1 | Rule 3 @ S5 | 3869 | 830 | 20.1 |
| gemma4-12b | hard_020 | 3 | 1 | UNSOLVABLE | Rule 3 @ S4, Rule 3 @ S5, Rule 3 @ S6, Rule 7 @ S4 (+1 more) | none | 5117 | 657 | 16.2 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| gemma4-12b | easy_005 | 3 | 31.5 | 31.7 |
| gemma4-12b | easy_009 | 2 | 15.5 | 15.9 |
| gemma4-12b | easy_010 | 3 | 25.2 | 25.8 |
| gemma4-12b | easy_020 | 2 | 18.6 | 18.9 |
| gemma4-12b | medium_009 | 2 | 34.0 | 34.2 |
| gemma4-12b | medium_010 | 2 | 20.1 | 20.3 |
| gemma4-12b | medium_016 | 2 | 24.2 | 24.2 |
| gemma4-12b | medium_020 | 2 | 16.0 | 16.2 |
| gemma4-12b | hard_016 | 4 | 95.4 | 96.5 |
| gemma4-12b | hard_018 | 3 | 50.1 | 50.8 |
| gemma4-12b | hard_019 | 3 | 41.4 | 42.0 |
| gemma4-12b | hard_020 | 3 | 56.2 | 57.0 |
