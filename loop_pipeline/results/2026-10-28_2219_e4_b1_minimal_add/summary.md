# Experiment 2026-10-28_2219_e4_b1_minimal_add

- **started**: 2026-10-28T22:19:41+01:00
- **wall-clock seconds**: 1897.5
- **finished**: 2026-10-28T22:51:19+01:00
- **max_rounds**: 10
- **temperature**: 0.7
- **feedback_mode**: minimal
- **precheck**: False
- **case_ids**: ['easy_009', 'easy_010', 'easy_005', 'easy_020', 'medium_009', 'medium_010', 'medium_016', 'medium_020', 'hard_016', 'hard_018', 'hard_019', 'hard_020']

## 1. Outcome per case (rN = rounds used)

| model | easy_005 (unsolv) | easy_009 (solv) | easy_010 (solv) | easy_020 (unsolv) | medium_009 (solv) | medium_010 (solv) | medium_016 (unsolv) | medium_020 (unsolv) | hard_016 (solv) | hard_018 (solv) | hard_019 (unsolv) | hard_020 (unsolv) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| gemma4-12b | UNSOLVABLE ok (r3) | UNSOLVABLE wrong (r3) | failed (r1) | UNSOLVABLE ok (r2) | UNSOLVABLE wrong (r2) | UNSOLVABLE wrong (r2) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r2) | UNSOLVABLE wrong (r3) | UNSOLVABLE wrong (r4) | UNSOLVABLE ok (r3) | UNSOLVABLE ok (r2) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| gemma4-12b | 0/6 | 6 | 0 | - | 6/6 | 5 | 27/29 | 16908 | 3661 | 417 | 412 | 34.3 | 14.2 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| gemma4-12b | easy_005 | 2 -> 2 (-0/+0) -> UNSOLVABLE (-1/+0) | Rule 3 x4 |
| gemma4-12b | easy_009 | 2 -> 1 (-1/+0) -> UNSOLVABLE (-1/+0) | Rule 3 x3 |
| gemma4-12b | easy_010 | 2 | Rule 3 x2 |
| gemma4-12b | easy_020 | 10 -> UNSOLVABLE (-3/+0) | Rule 3 x10 |
| gemma4-12b | medium_009 | 14 -> UNSOLVABLE (-8/+0) | Rule 3 x7, Given facts x6, Rule 4 x1 |
| gemma4-12b | medium_010 | 3 -> UNSOLVABLE (-3/+0) | Given facts x1, Rule 3 x1, Rule 4 x1 |
| gemma4-12b | medium_016 | 1 -> UNSOLVABLE (-1/+0) | Turtle syntax x1 |
| gemma4-12b | medium_020 | 12 -> UNSOLVABLE (-6/+0) | Rule 3 x7, Rule 7 x5 |
| gemma4-12b | hard_016 | 6 -> 6 (-0/+0) -> UNSOLVABLE (-2/+0) | Rule 3 x12 |
| gemma4-12b | hard_018 | 19 -> 1 (-9/+0) -> 1 (-0/+0) -> UNSOLVABLE (-1/+0) | Rule 3 x10, Rule 7 x6, Rule 2 x4 |
| gemma4-12b | hard_019 | 3 -> 1 (-1/+1) -> UNSOLVABLE (-1/+0) | Rule 3 x3, Turtle syntax x1 |
| gemma4-12b | hard_020 | 17 -> UNSOLVABLE (-13/+0) | Rule 3 x8, Given facts x7, Rule 7 x2 |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| gemma4-12b | easy_005 | 1 | 1 | 2 | - | - | 2062 | 325 | 7.7 |
| gemma4-12b | easy_005 | 2 | 1 | 2 | none | none | 2415 | 325 | 7.8 |
| gemma4-12b | easy_005 | 3 | 1 | UNSOLVABLE | Rule 3 @ S3 | none | 2768 | 625 | 15.0 |
| gemma4-12b | easy_009 | 1 | 1 | 2 | - | - | 2070 | 325 | 7.8 |
| gemma4-12b | easy_009 | 2 | 1 | 1 | Rule 3 @ S4 | none | 2423 | 329 | 7.9 |
| gemma4-12b | easy_009 | 3 | 1 | UNSOLVABLE | Rule 3 @ S2 | none | 2776 | 207 | 5.0 |
| gemma4-12b | easy_010 | 1 | 1 | 2 | - | - | 2077 | 370 | 8.8 |
| gemma4-12b | easy_020 | 1 | 1 | 10 | - | - | 2083 | 400 | 9.5 |
| gemma4-12b | easy_020 | 2 | 1 | UNSOLVABLE | Rule 3 @ S1, Rule 3 @ S2, Rule 3 @ S3 | none | 2511 | 226 | 5.5 |
| gemma4-12b | medium_009 | 1 | 1 | 14 | - | - | 2440 | 554 | 13.2 |
| gemma4-12b | medium_009 | 2 | 1 | UNSOLVABLE | Given facts @ B2, Given facts @ B4, Given facts @ B6, Given facts @ B7 (+4 more) | none | 3022 | 476 | 11.5 |
| gemma4-12b | medium_010 | 1 | 1 | 3 | - | - | 2415 | 516 | 12.4 |
| gemma4-12b | medium_010 | 2 | 1 | UNSOLVABLE | Given facts @ B8, Rule 3 @ S3, Rule 4 @ S4 | none | 2959 | 118 | 2.9 |
| gemma4-12b | medium_016 | 1 | 0 | 1 | - | - | 2459 | 992 | 23.7 |
| gemma4-12b | medium_016 | 2 | 1 | UNSOLVABLE | Turtle syntax @ - | none | 3479 | 75 | 1.9 |
| gemma4-12b | medium_020 | 1 | 1 | 12 | - | - | 2442 | 601 | 14.4 |
| gemma4-12b | medium_020 | 2 | 1 | UNSOLVABLE | Rule 3 @ S2, Rule 3 @ S3, Rule 3 @ S4, Rule 7 @ S3 (+2 more) | none | 3071 | 95 | 2.4 |
| gemma4-12b | hard_016 | 1 | 1 | 6 | - | - | 2561 | 642 | 15.4 |
| gemma4-12b | hard_016 | 2 | 1 | 6 | none | none | 3231 | 646 | 15.6 |
| gemma4-12b | hard_016 | 3 | 1 | UNSOLVABLE | Rule 3 @ S1, Rule 3 @ S5 | none | 3901 | 158 | 4.0 |
| gemma4-12b | hard_018 | 1 | 1 | 19 | - | - | 2624 | 2065 | 49.8 |
| gemma4-12b | hard_018 | 2 | 1 | 1 | Rule 2 @ B10, Rule 2 @ B12, Rule 2 @ B7, Rule 2 @ B9 (+5 more) | none | 4717 | 837 | 20.7 |
| gemma4-12b | hard_018 | 3 | 1 | 1 | none | none | 5582 | 841 | 21.1 |
| gemma4-12b | hard_018 | 4 | 1 | UNSOLVABLE | Rule 7 @ S2 | none | 6447 | 1516 | 39.7 |
| gemma4-12b | hard_019 | 1 | 1 | 3 | - | - | 2579 | 791 | 18.9 |
| gemma4-12b | hard_019 | 2 | 0 | 1 | Rule 3 @ S1 | Turtle syntax @ - | 3398 | 1272 | 30.8 |
| gemma4-12b | hard_019 | 3 | 1 | UNSOLVABLE | Turtle syntax @ - | none | 4698 | 175 | 4.6 |
| gemma4-12b | hard_020 | 1 | 1 | 17 | - | - | 2621 | 788 | 18.9 |
| gemma4-12b | hard_020 | 2 | 1 | UNSOLVABLE | Given facts @ B11, Given facts @ B12, Given facts @ B2, Given facts @ B3 (+9 more) | none | 3437 | 618 | 15.0 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| gemma4-12b | easy_005 | 3 | 30.5 | 30.8 |
| gemma4-12b | easy_009 | 3 | 20.7 | 21.1 |
| gemma4-12b | easy_010 | 1 | 8.8 | 9.1 |
| gemma4-12b | easy_020 | 2 | 15.0 | 15.2 |
| gemma4-12b | medium_009 | 2 | 24.7 | 25.0 |
| gemma4-12b | medium_010 | 2 | 15.3 | 15.8 |
| gemma4-12b | medium_016 | 2 | 25.6 | 25.6 |
| gemma4-12b | medium_020 | 2 | 16.8 | 17.1 |
| gemma4-12b | hard_016 | 3 | 35.0 | 35.7 |
| gemma4-12b | hard_018 | 4 | 131.4 | 132.6 |
| gemma4-12b | hard_019 | 3 | 54.3 | 54.7 |
| gemma4-12b | hard_020 | 2 | 33.9 | 34.2 |
