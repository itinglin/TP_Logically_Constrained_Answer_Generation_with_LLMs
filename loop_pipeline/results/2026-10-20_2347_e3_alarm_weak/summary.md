# Experiment 2026-10-20_2347_e3_alarm_weak

- **started**: 2026-10-20T23:47:43
- **finished**: 2026-10-20T23:50:05
- **max_rounds**: 2
- **temperature**: 0.7
- **feedback_mode**: detailed
- **precheck**: False

## 1. Outcome per case (rN = rounds used)

| model | easy_001 (solv) | easy_003 (solv) | easy_006 (solv) | easy_009 (solv) | easy_010 (solv) | easy_011 (solv) | easy_014 (solv) | easy_016 (solv) | medium_001 (solv) | medium_002 (solv) | medium_003 (solv) | medium_006 (solv) | medium_008 (solv) | medium_009 (solv) | medium_010 (solv) | medium_013 (solv) | hard_001 (solv) | hard_003 (solv) | hard_004 (solv) | hard_005 (solv) | hard_006 (solv) | hard_012 (solv) | hard_014 (solv) | hard_016 (solv) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| gemma4-26b | UNSOLVABLE wrong (r2) | failed (r1) | UNSOLVABLE wrong (r2) | failed (r1) | UNSOLVABLE wrong (r2) | failed (r1) | failed (r1) | failed (r1) | failed (r1) | failed (r1) | failed (r1) | solved (r2) | failed (r1) | failed (r1) | failed (r1) | failed (r1) | failed (r1) | failed (r1) | failed (r1) | failed (r1) | failed (r1) | UNSOLVABLE wrong (r1) | failed (r1) | failed (r1) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | seconds | avg response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|
| gemma4-26b | 1/24 | 23 | 0 | 2.0 | 0/0 | 4 | 27/28 | 34631 | 3602 | 136 | 4.8 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| gemma4-26b | easy_001 | 0 -> UNSOLVABLE (-0/+0) | - |
| gemma4-26b | easy_003 | 1 | Rule 3 x1 |
| gemma4-26b | easy_006 | 0 -> UNSOLVABLE (-0/+0) | - |
| gemma4-26b | easy_009 | 2 | Rule 3 x2 |
| gemma4-26b | easy_010 | 0 -> UNSOLVABLE (-0/+0) | - |
| gemma4-26b | easy_011 | 2 | Rule 3 x2 |
| gemma4-26b | easy_014 | 1 | Rule 3 x1 |
| gemma4-26b | easy_016 | 9 | Rule 3 x5, Rule 2 x2, Rule 4 x2 |
| gemma4-26b | medium_001 | 1 | Turtle syntax x1 |
| gemma4-26b | medium_002 | 2 | Rule 7 x2 |
| gemma4-26b | medium_003 | 1 | Rule 3 x1 |
| gemma4-26b | medium_006 | 0 -> 0 (-0/+0) | - |
| gemma4-26b | medium_008 | 8 | Rule 3 x5, Rule 7 x2, Rule 4 x1 |
| gemma4-26b | medium_009 | 8 | Rule 3 x7, Rule 4 x1 |
| gemma4-26b | medium_010 | 7 | Rule 3 x3, Rule 2 x2, Rule 4 x2 |
| gemma4-26b | medium_013 | 12 | Rule 3 x6, Rule 2 x4, Rule 4 x2 |
| gemma4-26b | hard_001 | 31 | Rule 3 x14, Rule 2 x7, Rule 7 x6 |
| gemma4-26b | hard_003 | 7 | Rule 3 x6, Rule 4 x1 |
| gemma4-26b | hard_004 | 27 | Rule 3 x18, Rule 2 x6, Rule 4 x3 |
| gemma4-26b | hard_005 | 6 | Rule 3 x3, Rule 4 x2, Given facts x1 |
| gemma4-26b | hard_006 | 2 | Rule 4 x2 |
| gemma4-26b | hard_012 | UNSOLVABLE | - |
| gemma4-26b | hard_014 | 62 | Rule 3 x41, Rule 7 x10, Rule 2 x9 |
| gemma4-26b | hard_016 | 1 | Rule 3 x1 |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | response s |
|---|---|---|---|---|---|---|---|---|---|
| gemma4-26b | easy_001 | 1 | 1 | 0 | - | - | 2033 | 301 | 1.0 |
| gemma4-26b | easy_001 | 2 | 1 | UNSOLVABLE | none | none | 2403 | 540 | 2.5 |
| gemma4-26b | easy_003 | 1 | 1 | 1 | - | - | 2025 | 216 | 0.7 |
| gemma4-26b | easy_006 | 1 | 1 | 0 | - | - | 2032 | 340 | 1.1 |
| gemma4-26b | easy_006 | 2 | 1 | UNSOLVABLE | none | none | 2441 | 878 | 3.3 |
| gemma4-26b | easy_009 | 1 | 1 | 2 | - | - | 2033 | 301 | 1.0 |
| gemma4-26b | easy_010 | 1 | 1 | 0 | - | - | 2040 | 256 | 0.8 |
| gemma4-26b | easy_010 | 2 | 1 | UNSOLVABLE | none | none | 2365 | 1948 | 8.3 |
| gemma4-26b | easy_011 | 1 | 1 | 2 | - | - | 2040 | 1064 | 3.6 |
| gemma4-26b | easy_014 | 1 | 1 | 1 | - | - | 2032 | 241 | 0.8 |
| gemma4-26b | easy_016 | 1 | 1 | 9 | - | - | 2054 | 1104 | 3.8 |
| gemma4-26b | medium_001 | 1 | 0 | 1 | - | - | 2397 | 1484 | 5.8 |
| gemma4-26b | medium_002 | 1 | 1 | 2 | - | - | 2395 | 618 | 2.0 |
| gemma4-26b | medium_003 | 1 | 1 | 1 | - | - | 2405 | 599 | 2.0 |
| gemma4-26b | medium_006 | 1 | 1 | 0 | - | - | 2387 | 580 | 1.9 |
| gemma4-26b | medium_006 | 2 | 1 | 0 | none | none | 3036 | 566 | 2.0 |
| gemma4-26b | medium_008 | 1 | 1 | 8 | - | - | 2442 | 731 | 2.4 |
| gemma4-26b | medium_009 | 1 | 1 | 8 | - | - | 2403 | 2605 | 10.1 |
| gemma4-26b | medium_010 | 1 | 1 | 7 | - | - | 2378 | 1256 | 4.7 |
| gemma4-26b | medium_013 | 1 | 1 | 12 | - | - | 2399 | 2085 | 7.8 |
| gemma4-26b | hard_001 | 1 | 1 | 31 | - | - | 2564 | 2738 | 11.4 |
| gemma4-26b | hard_003 | 1 | 1 | 7 | - | - | 2537 | 667 | 2.3 |
| gemma4-26b | hard_004 | 1 | 1 | 27 | - | - | 2527 | 3259 | 14.1 |
| gemma4-26b | hard_005 | 1 | 1 | 6 | - | - | 2553 | 598 | 2.1 |
| gemma4-26b | hard_006 | 1 | 1 | 2 | - | - | 2585 | 686 | 2.3 |
| gemma4-26b | hard_012 | 1 | 1 | UNSOLVABLE | - | - | 2608 | 4496 | 19.7 |
| gemma4-26b | hard_014 | 1 | 1 | 62 | - | - | 2581 | 3807 | 15.7 |
| gemma4-26b | hard_016 | 1 | 1 | 1 | - | - | 2524 | 667 | 2.3 |

