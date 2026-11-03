# Experiment 2026-10-28_2219_e4_b1_detailed_add

- **started**: 2026-10-28T22:19:41+01:00
- **wall-clock seconds**: 1897.5
- **finished**: 2026-10-28T22:51:19+01:00
- **max_rounds**: 10
- **temperature**: 0.7
- **feedback_mode**: detailed
- **precheck**: False
- **case_ids**: ['easy_009', 'easy_010', 'easy_005', 'easy_020', 'medium_009', 'medium_010', 'medium_016', 'medium_020', 'hard_016', 'hard_018', 'hard_019', 'hard_020']

## 1. Outcome per case (rN = rounds used)

| model | easy_005 (unsolv) | easy_009 (solv) | easy_010 (solv) | easy_020 (unsolv) | medium_009 (solv) | medium_010 (solv) | medium_016 (unsolv) | medium_020 (unsolv) | hard_016 (solv) | hard_018 (solv) | hard_019 (unsolv) | hard_020 (unsolv) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| gemma4-12b | UNSOLVABLE ok (r3) | UNSOLVABLE wrong (r3) | failed (r1) | UNSOLVABLE ok (r2) | UNSOLVABLE wrong (r2) | UNSOLVABLE wrong (r2) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r2) | failed (r2) | failed (r5) | UNSOLVABLE ok (r3) | UNSOLVABLE ok (r2) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| gemma4-12b | 0/6 | 6 | 0 | - | 6/6 | 3 | 26/29 | 21335 | 4000 | 529 | 523 | 43.6 | 18.0 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| gemma4-12b | easy_005 | 2 -> 1 (-1/+1) -> UNSOLVABLE (-1/+0) | Rule 3 x2, Turtle syntax x1 |
| gemma4-12b | easy_009 | 2 -> 1 (-1/+0) -> UNSOLVABLE (-1/+0) | Rule 3 x3 |
| gemma4-12b | easy_010 | 2 | Rule 3 x2 |
| gemma4-12b | easy_020 | 10 -> UNSOLVABLE (-3/+0) | Rule 3 x10 |
| gemma4-12b | medium_009 | 9 -> UNSOLVABLE (-4/+0) | Rule 3 x7, Given facts x1, Rule 4 x1 |
| gemma4-12b | medium_010 | 1 -> UNSOLVABLE (-1/+0) | Turtle syntax x1 |
| gemma4-12b | medium_016 | 1 -> UNSOLVABLE (-1/+0) | Turtle syntax x1 |
| gemma4-12b | medium_020 | 12 -> UNSOLVABLE (-6/+0) | Rule 3 x7, Rule 7 x5 |
| gemma4-12b | hard_016 | 8 -> 14 (-1/+8) | Rule 3 x14, Rule 2 x5, Rule 4 x3 |
| gemma4-12b | hard_018 | 6 -> 1 (-4/+1) -> 2 (-1/+1) -> 1 (-1/+1) -> 4 (-1/+3) | Rule 3 x8, Rule 4 x4, Rule 7 x2 |
| gemma4-12b | hard_019 | 9 -> 3 (-6/+0) -> UNSOLVABLE (-1/+0) | Given facts x6, Rule 3 x6 |
| gemma4-12b | hard_020 | 20 -> UNSOLVABLE (-13/+0) | Given facts x14, Rule 3 x4, Rule 4 x1 |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| gemma4-12b | easy_005 | 1 | 1 | 2 | - | - | 2062 | 310 | 7.4 |
| gemma4-12b | easy_005 | 2 | 0 | 1 | Rule 3 @ S3 | Turtle syntax @ - | 2504 | 1150 | 27.5 |
| gemma4-12b | easy_005 | 3 | 1 | UNSOLVABLE | Turtle syntax @ - | none | 3772 | 71 | 1.9 |
| gemma4-12b | easy_009 | 1 | 1 | 2 | - | - | 2070 | 325 | 7.9 |
| gemma4-12b | easy_009 | 2 | 1 | 1 | Rule 3 @ S4 | none | 2527 | 325 | 7.8 |
| gemma4-12b | easy_009 | 3 | 1 | UNSOLVABLE | Rule 3 @ S2 | none | 2936 | 1267 | 30.4 |
| gemma4-12b | easy_010 | 1 | 1 | 2 | - | - | 2077 | 370 | 8.8 |
| gemma4-12b | easy_020 | 1 | 1 | 10 | - | - | 2083 | 400 | 9.6 |
| gemma4-12b | easy_020 | 2 | 1 | UNSOLVABLE | Rule 3 @ S1, Rule 3 @ S2, Rule 3 @ S3 | none | 3001 | 403 | 9.7 |
| gemma4-12b | medium_009 | 1 | 1 | 9 | - | - | 2440 | 590 | 14.1 |
| gemma4-12b | medium_009 | 2 | 1 | UNSOLVABLE | Given facts @ B2, Rule 3 @ S1, Rule 3 @ S3, Rule 4 @ S1 | none | 3466 | 476 | 11.6 |
| gemma4-12b | medium_010 | 1 | 0 | 1 | - | - | 2415 | 680 | 16.3 |
| gemma4-12b | medium_010 | 2 | 1 | UNSOLVABLE | Turtle syntax @ - | none | 3217 | 229 | 5.6 |
| gemma4-12b | medium_016 | 1 | 0 | 1 | - | - | 2459 | 799 | 19.1 |
| gemma4-12b | medium_016 | 2 | 1 | UNSOLVABLE | Turtle syntax @ - | none | 3381 | 75 | 2.0 |
| gemma4-12b | medium_020 | 1 | 1 | 12 | - | - | 2442 | 601 | 14.4 |
| gemma4-12b | medium_020 | 2 | 1 | UNSOLVABLE | Rule 3 @ S2, Rule 3 @ S3, Rule 3 @ S4, Rule 7 @ S3 (+2 more) | none | 3646 | 157 | 3.9 |
| gemma4-12b | hard_016 | 1 | 1 | 8 | - | - | 2561 | 754 | 18.1 |
| gemma4-12b | hard_016 | 2 | 1 | 14 | Rule 4 @ S5 | Rule 2 @ B10, Rule 2 @ B11, Rule 2 @ B4, Rule 2 @ B7 (+4 more) | 3738 | 4766 | 120.1 |
| gemma4-12b | hard_018 | 1 | 1 | 6 | - | - | 2624 | 925 | 22.2 |
| gemma4-12b | hard_018 | 2 | 1 | 1 | Rule 3 @ S4, Rule 3 @ S6, Rule 4 @ S6, Rule 7 @ S4 | Rule 4 @ S2 | 3869 | 925 | 22.5 |
| gemma4-12b | hard_018 | 3 | 1 | 2 | Rule 4 @ S2 | Rule 3 @ S3 | 4863 | 925 | 22.9 |
| gemma4-12b | hard_018 | 4 | 1 | 1 | Rule 3 @ S3 | Rule 4 @ S2 | 5929 | 925 | 23.3 |
| gemma4-12b | hard_018 | 5 | 1 | 4 | Rule 4 @ S2 | Rule 3 @ S1, Rule 4 @ S1, Rule 7 @ S1 | 6923 | 925 | 24.4 |
| gemma4-12b | hard_019 | 1 | 1 | 9 | - | - | 2579 | 743 | 17.9 |
| gemma4-12b | hard_019 | 2 | 1 | 3 | Given facts @ B10, Given facts @ B11, Given facts @ B5, Given facts @ B6 (+2 more) | none | 3682 | 791 | 19.3 |
| gemma4-12b | hard_019 | 3 | 1 | UNSOLVABLE | Rule 3 @ S1 | none | 4657 | 212 | 5.5 |
| gemma4-12b | hard_020 | 1 | 1 | 20 | - | - | 2621 | 753 | 17.9 |
| gemma4-12b | hard_020 | 2 | 1 | UNSOLVABLE | Given facts @ B10, Given facts @ B11, Given facts @ B12, Given facts @ B2 (+9 more) | none | 4113 | 463 | 11.3 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| gemma4-12b | easy_005 | 3 | 36.8 | 37.0 |
| gemma4-12b | easy_009 | 3 | 46.0 | 47.0 |
| gemma4-12b | easy_010 | 1 | 8.8 | 9.0 |
| gemma4-12b | easy_020 | 2 | 19.3 | 19.5 |
| gemma4-12b | medium_009 | 2 | 25.7 | 26.0 |
| gemma4-12b | medium_010 | 2 | 21.9 | 21.9 |
| gemma4-12b | medium_016 | 2 | 21.1 | 21.1 |
| gemma4-12b | medium_020 | 2 | 18.3 | 18.6 |
| gemma4-12b | hard_016 | 2 | 138.2 | 138.9 |
| gemma4-12b | hard_018 | 5 | 115.3 | 117.2 |
| gemma4-12b | hard_019 | 3 | 42.7 | 43.4 |
| gemma4-12b | hard_020 | 2 | 29.2 | 29.5 |
