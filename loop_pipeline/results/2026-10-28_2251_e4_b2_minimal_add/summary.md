# Experiment 2026-10-28_2251_e4_b2_minimal_add

- **started**: 2026-10-28T22:51:19+01:00
- **wall-clock seconds**: 831.4
- **finished**: 2026-10-28T23:05:10+01:00
- **max_rounds**: 10
- **temperature**: 0.7
- **feedback_mode**: minimal
- **precheck**: False
- **case_ids**: ['easy_009', 'easy_010', 'easy_005', 'easy_020', 'medium_009', 'medium_010', 'medium_016', 'medium_020', 'hard_016', 'hard_018', 'hard_019', 'hard_020']

## 1. Outcome per case (rN = rounds used)

| model | easy_005 (unsolv) | easy_009 (solv) | easy_010 (solv) | easy_020 (unsolv) | medium_009 (solv) | medium_010 (solv) | medium_016 (unsolv) | medium_020 (unsolv) | hard_016 (solv) | hard_018 (solv) | hard_019 (unsolv) | hard_020 (unsolv) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| gemma4-12b | UNSOLVABLE ok (r3) | failed (r2) | UNSOLVABLE wrong (r2) | UNSOLVABLE ok (r2) | UNSOLVABLE wrong (r2) | UNSOLVABLE wrong (r2) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r2) | UNSOLVABLE wrong (r2) | UNSOLVABLE wrong (r3) | UNSOLVABLE ok (r3) | failed (r2) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| gemma4-12b | 0/6 | 6 | 0 | - | 5/6 | 5 | 22/27 | 16418 | 3438 | 397 | 393 | 32.8 | 14.6 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| gemma4-12b | easy_005 | 2 -> 2 (-0/+0) -> UNSOLVABLE (-1/+0) | Rule 3 x4 |
| gemma4-12b | easy_009 | 2 -> 1 (-2/+1) | Rule 3 x2, Turtle syntax x1 |
| gemma4-12b | easy_010 | 2 -> UNSOLVABLE (-1/+0) | Rule 3 x2 |
| gemma4-12b | easy_020 | 10 -> UNSOLVABLE (-3/+0) | Rule 3 x10 |
| gemma4-12b | medium_009 | 8 -> UNSOLVABLE (-4/+0) | Rule 3 x6, Given facts x1, Rule 4 x1 |
| gemma4-12b | medium_010 | 3 -> UNSOLVABLE (-3/+0) | Given facts x1, Rule 3 x1, Rule 4 x1 |
| gemma4-12b | medium_016 | 1 -> UNSOLVABLE (-1/+0) | Turtle syntax x1 |
| gemma4-12b | medium_020 | 12 -> UNSOLVABLE (-6/+0) | Rule 3 x7, Rule 7 x5 |
| gemma4-12b | hard_016 | 5 -> UNSOLVABLE (-1/+0) | Rule 3 x5 |
| gemma4-12b | hard_018 | 7 -> 1 (-5/+1) -> UNSOLVABLE (-1/+0) | Rule 3 x5, Rule 7 x2, Turtle syntax x1 |
| gemma4-12b | hard_019 | 6 -> 1 (-4/+1) -> UNSOLVABLE (-1/+0) | Given facts x3, Rule 3 x3, Turtle syntax x1 |
| gemma4-12b | hard_020 | 21 -> 1 (-14/+1) | Given facts x14, Rule 3 x5, Rule 4 x1 |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| gemma4-12b | easy_005 | 1 | 1 | 2 | - | - | 2062 | 310 | 7.4 |
| gemma4-12b | easy_005 | 2 | 1 | 2 | none | none | 2400 | 310 | 7.4 |
| gemma4-12b | easy_005 | 3 | 1 | UNSOLVABLE | Rule 3 @ S3 | none | 2738 | 850 | 20.4 |
| gemma4-12b | easy_009 | 1 | 1 | 2 | - | - | 2070 | 325 | 7.7 |
| gemma4-12b | easy_009 | 2 | 0 | 1 | Rule 3 @ S2, Rule 3 @ S4 | Turtle syntax @ - | 2423 | 361 | 8.6 |
| gemma4-12b | easy_010 | 1 | 1 | 2 | - | - | 2077 | 350 | 8.3 |
| gemma4-12b | easy_010 | 2 | 1 | UNSOLVABLE | Rule 3 @ S1 | none | 2455 | 813 | 19.4 |
| gemma4-12b | easy_020 | 1 | 1 | 10 | - | - | 2083 | 400 | 9.6 |
| gemma4-12b | easy_020 | 2 | 1 | UNSOLVABLE | Rule 3 @ S1, Rule 3 @ S2, Rule 3 @ S3 | none | 2511 | 193 | 4.6 |
| gemma4-12b | medium_009 | 1 | 1 | 8 | - | - | 2440 | 590 | 14.0 |
| gemma4-12b | medium_009 | 2 | 1 | UNSOLVABLE | Given facts @ B2, Rule 3 @ S1, Rule 3 @ S3, Rule 4 @ S1 | none | 3058 | 1093 | 26.2 |
| gemma4-12b | medium_010 | 1 | 1 | 3 | - | - | 2415 | 516 | 12.2 |
| gemma4-12b | medium_010 | 2 | 1 | UNSOLVABLE | Given facts @ B8, Rule 3 @ S3, Rule 4 @ S4 | none | 2959 | 62 | 1.6 |
| gemma4-12b | medium_016 | 1 | 0 | 1 | - | - | 2459 | 827 | 19.6 |
| gemma4-12b | medium_016 | 2 | 1 | UNSOLVABLE | Turtle syntax @ - | none | 3314 | 128 | 3.2 |
| gemma4-12b | medium_020 | 1 | 1 | 12 | - | - | 2442 | 601 | 14.3 |
| gemma4-12b | medium_020 | 2 | 1 | UNSOLVABLE | Rule 3 @ S2, Rule 3 @ S3, Rule 3 @ S4, Rule 7 @ S3 (+2 more) | none | 3071 | 111 | 2.8 |
| gemma4-12b | hard_016 | 1 | 1 | 5 | - | - | 2561 | 798 | 19.1 |
| gemma4-12b | hard_016 | 2 | 1 | UNSOLVABLE | Rule 3 @ S5 | none | 3387 | 123 | 3.1 |
| gemma4-12b | hard_018 | 1 | 1 | 7 | - | - | 2624 | 925 | 22.1 |
| gemma4-12b | hard_018 | 2 | 0 | 1 | Rule 3 @ S3, Rule 3 @ S4, Rule 3 @ S6, Rule 7 @ S2 (+1 more) | Turtle syntax @ - | 3577 | 1061 | 25.6 |
| gemma4-12b | hard_018 | 3 | 1 | UNSOLVABLE | Turtle syntax @ - | none | 4666 | 434 | 10.8 |
| gemma4-12b | hard_019 | 1 | 1 | 6 | - | - | 2579 | 767 | 18.2 |
| gemma4-12b | hard_019 | 2 | 0 | 1 | Given facts @ B10, Given facts @ B5, Given facts @ B8, Rule 3 @ S1 | Turtle syntax @ - | 3374 | 1234 | 29.5 |
| gemma4-12b | hard_019 | 3 | 1 | UNSOLVABLE | Turtle syntax @ - | none | 4636 | 211 | 5.3 |
| gemma4-12b | hard_020 | 1 | 1 | 21 | - | - | 2621 | 753 | 18.0 |
| gemma4-12b | hard_020 | 2 | 0 | 1 | Given facts @ B10, Given facts @ B11, Given facts @ B12, Given facts @ B2 (+10 more) | Turtle syntax @ - | 3402 | 2272 | 54.4 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| gemma4-12b | easy_005 | 3 | 35.2 | 35.6 |
| gemma4-12b | easy_009 | 2 | 16.4 | 16.6 |
| gemma4-12b | easy_010 | 2 | 27.7 | 28.0 |
| gemma4-12b | easy_020 | 2 | 14.2 | 14.4 |
| gemma4-12b | medium_009 | 2 | 40.2 | 40.5 |
| gemma4-12b | medium_010 | 2 | 13.8 | 14.0 |
| gemma4-12b | medium_016 | 2 | 22.8 | 22.8 |
| gemma4-12b | medium_020 | 2 | 17.1 | 17.4 |
| gemma4-12b | hard_016 | 2 | 22.1 | 22.4 |
| gemma4-12b | hard_018 | 3 | 58.5 | 58.9 |
| gemma4-12b | hard_019 | 3 | 53.0 | 53.4 |
| gemma4-12b | hard_020 | 2 | 72.4 | 72.8 |
