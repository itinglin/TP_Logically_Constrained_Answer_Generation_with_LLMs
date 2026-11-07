# Experiment 2026-11-07_0154_baseline_rep1

- **note**: baseline repetition 1 of 3
- **wall-clock seconds**: 2531.8
- **started**: 2026-11-07T01:54:19+03:00
- **finished**: 2026-11-07T02:36:31+03:00
- **max_rounds**: 5
- **temperature**: 0.7
- **feedback_mode**: detailed
- **precheck**: False
- **case_ids**: ['easy_001', 'easy_002', 'easy_003', 'hard_001', 'hard_002', 'hard_003', 'hard_004', 'medium_001', 'medium_002', 'medium_004']
- **error** run: APITimeoutError: Request timed out.

## 1. Outcome per case (rN = rounds used)

| model | easy_001 (solv) | easy_002 (unsolv) | easy_003 (solv) | medium_001 (solv) | medium_002 (solv) | medium_004 (unsolv) | hard_001 (solv) | hard_002 (unsolv) | hard_003 (solv) | hard_004 (solv) |
|---|---|---|---|---|---|---|---|---|---|---|
| gemma4-12b | solved (r2) | UNSOLVABLE ok (r2) | UNSOLVABLE wrong (r3) | solved (r3) | UNSOLVABLE wrong (r2) | UNSOLVABLE ok (r1) | UNSOLVABLE wrong (r2) | UNSOLVABLE ok (r2) | UNSOLVABLE wrong (r4) | UNSOLVABLE wrong (r5) |
| gemma4-26b-thinking | solved (r1) | UNSOLVABLE ok (r1) | solved (r1) | solved (r3) | solved (r1) | UNSOLVABLE ok (r1) | solved (r3) | - | - | - |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| gemma4-12b | 2/7 | 5 | 0 | 2.5 | 3/3 | 5 | 24/26 | 16968 | 4032 | 358 | 354 | 35.4 | 13.6 |
| gemma4-26b-thinking | 5/5 | 0 | 3 | 1.8 | 2/2 | 0 | 7/11 | 73277 | 9359 | 2174 | 371 | 53.0 | 33.7 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| gemma4-12b | easy_001 | 2 -> 0 (-1/+0) | Rule 3 x2 |
| gemma4-12b | easy_002 | 5 -> UNSOLVABLE (-1/+0) | Rule 3 x5 |
| gemma4-12b | easy_003 | 3 -> 1 (-1/+0) -> UNSOLVABLE (-1/+0) | Rule 3 x4 |
| gemma4-12b | medium_001 | 2 -> 16 (-0/+7) -> 0 (-8/+0) | Rule 3 x12, Rule 2 x4, Rule 4 x2 |
| gemma4-12b | medium_002 | 1 -> UNSOLVABLE (-1/+0) | Turtle syntax x1 |
| gemma4-12b | medium_004 | UNSOLVABLE | - |
| gemma4-12b | hard_001 | 6 -> UNSOLVABLE (-5/+0) | Rule 3 x3, Given facts x1, Rule 4 x1 |
| gemma4-12b | hard_002 | 1 -> UNSOLVABLE (-1/+0) | Turtle syntax x1 |
| gemma4-12b | hard_003 | 2 -> 1 (-1/+1) -> 2 (-1/+1) -> UNSOLVABLE (-1/+0) | Rule 3 x4, Rule 4 x1 |
| gemma4-12b | hard_004 | 6 -> 1 (-2/+1) -> 3 (-1/+1) -> 1 (-1/+1) -> UNSOLVABLE (-1/+0) | Rule 3 x9, Rule 4 x2 |
| gemma4-26b-thinking | easy_001 | 0 | - |
| gemma4-26b-thinking | easy_002 | UNSOLVABLE | - |
| gemma4-26b-thinking | easy_003 | 0 | - |
| gemma4-26b-thinking | medium_001 | 1 -> 1 (-0/+0) -> 0 (-1/+0) | Turtle syntax x2 |
| gemma4-26b-thinking | medium_002 | 0 | - |
| gemma4-26b-thinking | medium_004 | UNSOLVABLE | - |
| gemma4-26b-thinking | hard_001 | 1 -> 1 (-0/+0) -> 0 (-1/+0) | Turtle syntax x2 |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| gemma4-12b | easy_001 | 1 | 1 | 2 | - | - | 2070 | 330 | 7.7 |
| gemma4-12b | easy_001 | 2 | 1 | 0 | Rule 3 @ S3 | none | 2532 | 1025 | 22.7 |
| gemma4-12b | easy_002 | 1 | 1 | 5 | - | - | 2076 | 360 | 8.2 |
| gemma4-12b | easy_002 | 2 | 1 | UNSOLVABLE | Rule 3 @ S1 | none | 2712 | 153 | 3.6 |
| gemma4-12b | easy_003 | 1 | 1 | 3 | - | - | 2062 | 310 | 7.1 |
| gemma4-12b | easy_003 | 2 | 1 | 1 | Rule 3 @ S3 | none | 2552 | 310 | 7.2 |
| gemma4-12b | easy_003 | 3 | 1 | UNSOLVABLE | Rule 3 @ S2 | none | 2946 | 705 | 16.1 |
| gemma4-12b | medium_001 | 1 | 1 | 2 | - | - | 2434 | 565 | 12.8 |
| gemma4-12b | medium_001 | 2 | 1 | 16 | none | Rule 2 @ B1, Rule 2 @ B2, Rule 2 @ B5, Rule 2 @ B7 (+3 more) | 3131 | 3278 | 75.0 |
| gemma4-12b | medium_001 | 3 | 1 | 0 | Rule 2 @ B1, Rule 2 @ B2, Rule 2 @ B5, Rule 2 @ B7 (+4 more) | none | 7111 | 565 | 12.3 |
| gemma4-12b | medium_002 | 1 | 0 | 1 | - | - | 2432 | 925 | 22.4 |
| gemma4-12b | medium_002 | 2 | 1 | UNSOLVABLE | Turtle syntax @ - | none | 3476 | 217 | 5.3 |
| gemma4-12b | medium_004 | 1 | 1 | UNSOLVABLE | - | - | 2436 | 147 | 3.6 |
| gemma4-12b | hard_001 | 1 | 1 | 6 | - | - | 2601 | 855 | 20.3 |
| gemma4-12b | hard_001 | 2 | 1 | UNSOLVABLE | Given facts @ B6, Rule 3 @ S1, Rule 3 @ S2, Rule 4 @ S5 (+1 more) | none | 3751 | 520 | 12.6 |
| gemma4-12b | hard_002 | 1 | 0 | 1 | - | - | 2579 | 965 | 23.1 |
| gemma4-12b | hard_002 | 2 | 1 | UNSOLVABLE | Turtle syntax @ - | none | 3664 | 90 | 2.4 |
| gemma4-12b | hard_003 | 1 | 1 | 2 | - | - | 2574 | 662 | 16.1 |
| gemma4-12b | hard_003 | 2 | 1 | 1 | Rule 3 @ S6 | Rule 4 @ S5 | 3374 | 662 | 16.6 |
| gemma4-12b | hard_003 | 3 | 1 | 2 | Rule 4 @ S5 | Rule 3 @ S6 | 4105 | 662 | 16.6 |
| gemma4-12b | hard_003 | 4 | 1 | UNSOLVABLE | Rule 3 @ S6 | none | 4905 | 528 | 7.2 |
| gemma4-12b | hard_004 | 1 | 1 | 6 | - | - | 2564 | 757 | 7.8 |
| gemma4-12b | hard_004 | 2 | 1 | 1 | Rule 3 @ S1, Rule 3 @ S4 | Rule 4 @ S4 | 3649 | 757 | 8.9 |
| gemma4-12b | hard_004 | 3 | 1 | 3 | Rule 4 @ S4 | Rule 3 @ S1 | 4475 | 757 | 8.3 |
| gemma4-12b | hard_004 | 4 | 1 | 1 | Rule 3 @ S1 | Rule 4 @ S4 | 5415 | 757 | 8.5 |
| gemma4-12b | hard_004 | 5 | 1 | UNSOLVABLE | Rule 4 @ S4 | none | 6241 | 106 | 1.5 |
| gemma4-26b-thinking | easy_001 | 1 | 1 | 0 | - | - | 2069 | 2953 | 11.8 |
| gemma4-26b-thinking | easy_002 | 1 | 1 | UNSOLVABLE | - | - | 2075 | 4458 | 19.9 |
| gemma4-26b-thinking | easy_003 | 1 | 1 | 0 | - | - | 2061 | 4643 | 20.4 |
| gemma4-26b-thinking | medium_001 | 1 | 0 | 1 | - | - | 2433 | 8482 | 42.9 |
| gemma4-26b-thinking | medium_001 | 2 | 0 | 1 | none | none | 2896 | 4820 | 21.6 |
| gemma4-26b-thinking | medium_001 | 3 | 1 | 0 | Turtle syntax @ - | none | 3359 | 9165 | 50.7 |
| gemma4-26b-thinking | medium_002 | 1 | 1 | 0 | - | - | 2431 | 9587 | 49.4 |
| gemma4-26b-thinking | medium_004 | 1 | 1 | UNSOLVABLE | - | - | 2435 | 2493 | 10.3 |
| gemma4-26b-thinking | hard_001 | 1 | 0 | 1 | - | - | 2600 | 9448 | 49.9 |
| gemma4-26b-thinking | hard_001 | 2 | 0 | 1 | none | none | 3304 | 8229 | 43.0 |
| gemma4-26b-thinking | hard_001 | 3 | 1 | 0 | Turtle syntax @ - | none | 4004 | 8999 | 50.9 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| gemma4-12b | easy_001 | 2 | 30.4 | 30.9 |
| gemma4-12b | easy_002 | 2 | 11.9 | 12.1 |
| gemma4-12b | easy_003 | 3 | 30.4 | 30.7 |
| gemma4-12b | medium_001 | 3 | 100.1 | 100.8 |
| gemma4-12b | medium_002 | 2 | 27.6 | 27.6 |
| gemma4-12b | medium_004 | 1 | 3.6 | 3.6 |
| gemma4-12b | hard_001 | 2 | 32.9 | 33.2 |
| gemma4-12b | hard_002 | 2 | 25.6 | 25.6 |
| gemma4-12b | hard_003 | 4 | 56.5 | 57.5 |
| gemma4-12b | hard_004 | 5 | 35.0 | 36.1 |
| gemma4-26b-thinking | easy_001 | 1 | 11.8 | 12.0 |
| gemma4-26b-thinking | easy_002 | 1 | 19.9 | 19.9 |
| gemma4-26b-thinking | easy_003 | 1 | 20.4 | 20.6 |
| gemma4-26b-thinking | medium_001 | 3 | 115.2 | 115.4 |
| gemma4-26b-thinking | medium_002 | 1 | 49.4 | 49.6 |
| gemma4-26b-thinking | medium_004 | 1 | 10.3 | 10.3 |
| gemma4-26b-thinking | hard_001 | 3 | 143.8 | 144.2 |
