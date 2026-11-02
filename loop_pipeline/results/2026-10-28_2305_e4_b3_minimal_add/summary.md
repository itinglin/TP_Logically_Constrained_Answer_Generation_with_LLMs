# Experiment 2026-10-28_2305_e4_b3_minimal_add

- **started**: 2026-10-28T23:05:10+01:00
- **wall-clock seconds**: 1042.4
- **finished**: 2026-10-28T23:22:33+01:00
- **max_rounds**: 10
- **temperature**: 0.7
- **feedback_mode**: minimal
- **precheck**: False
- **case_ids**: ['easy_009', 'easy_010', 'easy_005', 'easy_020', 'medium_009', 'medium_010', 'medium_016', 'medium_020', 'hard_016', 'hard_018', 'hard_019', 'hard_020']

## 1. Outcome per case (rN = rounds used)

| model | easy_005 (unsolv) | easy_009 (solv) | easy_010 (solv) | easy_020 (unsolv) | medium_009 (solv) | medium_010 (solv) | medium_016 (unsolv) | medium_020 (unsolv) | hard_016 (solv) | hard_018 (solv) | hard_019 (unsolv) | hard_020 (unsolv) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| gemma4-12b | UNSOLVABLE ok (r3) | UNSOLVABLE wrong (r3) | UNSOLVABLE wrong (r2) | UNSOLVABLE ok (r2) | UNSOLVABLE wrong (r2) | UNSOLVABLE wrong (r2) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r2) | UNSOLVABLE wrong (r2) | UNSOLVABLE wrong (r2) | UNSOLVABLE ok (r3) | UNSOLVABLE ok (r2) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| gemma4-12b | 0/6 | 6 | 0 | - | 6/6 | 6 | 24/27 | 18043 | 3483 | 435 | 431 | 35.9 | 16.0 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| gemma4-12b | easy_005 | 2 -> 2 (-0/+0) -> UNSOLVABLE (-1/+0) | Rule 3 x4 |
| gemma4-12b | easy_009 | 2 -> 1 (-1/+0) -> UNSOLVABLE (-1/+0) | Rule 3 x3 |
| gemma4-12b | easy_010 | 2 -> UNSOLVABLE (-1/+0) | Rule 3 x2 |
| gemma4-12b | easy_020 | 10 -> UNSOLVABLE (-3/+0) | Rule 3 x10 |
| gemma4-12b | medium_009 | 7 -> UNSOLVABLE (-4/+0) | Rule 3 x5, Given facts x1, Rule 4 x1 |
| gemma4-12b | medium_010 | 1 -> UNSOLVABLE (-1/+0) | Turtle syntax x1 |
| gemma4-12b | medium_016 | 1 -> UNSOLVABLE (-1/+0) | Turtle syntax x1 |
| gemma4-12b | medium_020 | 13 -> UNSOLVABLE (-4/+0) | Rule 3 x9, Rule 7 x3, Rule 4 x1 |
| gemma4-12b | hard_016 | 5 -> UNSOLVABLE (-1/+0) | Rule 3 x5 |
| gemma4-12b | hard_018 | 13 -> UNSOLVABLE (-6/+0) | Rule 3 x9, Rule 7 x3, Rule 4 x1 |
| gemma4-12b | hard_019 | 8 -> 1 (-3/+1) -> UNSOLVABLE (-1/+0) | Rule 3 x7, Rule 4 x1, Turtle syntax x1 |
| gemma4-12b | hard_020 | 10 -> UNSOLVABLE (-6/+0) | Rule 3 x8, Rule 7 x2 |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| gemma4-12b | easy_005 | 1 | 1 | 2 | - | - | 2062 | 325 | 7.8 |
| gemma4-12b | easy_005 | 2 | 1 | 2 | none | none | 2415 | 325 | 7.8 |
| gemma4-12b | easy_005 | 3 | 1 | UNSOLVABLE | Rule 3 @ S3 | none | 2768 | 133 | 3.2 |
| gemma4-12b | easy_009 | 1 | 1 | 2 | - | - | 2070 | 325 | 7.7 |
| gemma4-12b | easy_009 | 2 | 1 | 1 | Rule 3 @ S4 | none | 2423 | 329 | 7.9 |
| gemma4-12b | easy_009 | 3 | 1 | UNSOLVABLE | Rule 3 @ S2 | none | 2776 | 1501 | 35.9 |
| gemma4-12b | easy_010 | 1 | 1 | 2 | - | - | 2077 | 370 | 8.9 |
| gemma4-12b | easy_010 | 2 | 1 | UNSOLVABLE | Rule 3 @ S1 | none | 2475 | 871 | 20.8 |
| gemma4-12b | easy_020 | 1 | 1 | 10 | - | - | 2083 | 385 | 9.2 |
| gemma4-12b | easy_020 | 2 | 1 | UNSOLVABLE | Rule 3 @ S1, Rule 3 @ S2, Rule 3 @ S3 | none | 2496 | 347 | 8.3 |
| gemma4-12b | medium_009 | 1 | 1 | 7 | - | - | 2440 | 590 | 14.1 |
| gemma4-12b | medium_009 | 2 | 1 | UNSOLVABLE | Given facts @ B2, Rule 3 @ S1, Rule 3 @ S2, Rule 4 @ S2 | none | 3058 | 1738 | 41.7 |
| gemma4-12b | medium_010 | 1 | 0 | 1 | - | - | 2415 | 666 | 15.9 |
| gemma4-12b | medium_010 | 2 | 1 | UNSOLVABLE | Turtle syntax @ - | none | 3109 | 149 | 3.6 |
| gemma4-12b | medium_016 | 1 | 0 | 1 | - | - | 2459 | 1153 | 27.5 |
| gemma4-12b | medium_016 | 2 | 1 | UNSOLVABLE | Turtle syntax @ - | none | 3640 | 87 | 2.2 |
| gemma4-12b | medium_020 | 1 | 1 | 13 | - | - | 2442 | 601 | 14.3 |
| gemma4-12b | medium_020 | 2 | 1 | UNSOLVABLE | Rule 3 @ S3, Rule 3 @ S4, Rule 4 @ S4, Rule 7 @ S4 | none | 3071 | 130 | 3.2 |
| gemma4-12b | hard_016 | 1 | 1 | 5 | - | - | 2561 | 642 | 15.3 |
| gemma4-12b | hard_016 | 2 | 1 | UNSOLVABLE | Rule 3 @ S5 | none | 3231 | 230 | 5.6 |
| gemma4-12b | hard_018 | 1 | 1 | 13 | - | - | 2624 | 837 | 19.9 |
| gemma4-12b | hard_018 | 2 | 1 | UNSOLVABLE | Rule 3 @ S3, Rule 3 @ S4, Rule 4 @ S3, Rule 7 @ S2 (+2 more) | none | 3489 | 385 | 9.3 |
| gemma4-12b | hard_019 | 1 | 1 | 8 | - | - | 2579 | 791 | 18.7 |
| gemma4-12b | hard_019 | 2 | 0 | 1 | Rule 3 @ S1, Rule 3 @ S5, Rule 4 @ S1 | Turtle syntax @ - | 3398 | 2303 | 54.9 |
| gemma4-12b | hard_019 | 3 | 1 | UNSOLVABLE | Turtle syntax @ - | none | 5729 | 144 | 3.9 |
| gemma4-12b | hard_020 | 1 | 1 | 10 | - | - | 2621 | 830 | 19.6 |
| gemma4-12b | hard_020 | 2 | 1 | UNSOLVABLE | Rule 3 @ S1, Rule 3 @ S3, Rule 3 @ S4, Rule 3 @ S6 (+2 more) | none | 3479 | 1856 | 44.1 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| gemma4-12b | easy_005 | 3 | 18.8 | 19.2 |
| gemma4-12b | easy_009 | 3 | 51.5 | 52.0 |
| gemma4-12b | easy_010 | 2 | 29.6 | 29.9 |
| gemma4-12b | easy_020 | 2 | 17.4 | 17.7 |
| gemma4-12b | medium_009 | 2 | 55.8 | 56.1 |
| gemma4-12b | medium_010 | 2 | 19.5 | 19.5 |
| gemma4-12b | medium_016 | 2 | 29.7 | 29.7 |
| gemma4-12b | medium_020 | 2 | 17.5 | 17.7 |
| gemma4-12b | hard_016 | 2 | 20.9 | 21.3 |
| gemma4-12b | hard_018 | 2 | 29.2 | 29.7 |
| gemma4-12b | hard_019 | 3 | 77.5 | 77.8 |
| gemma4-12b | hard_020 | 2 | 63.7 | 64.1 |
