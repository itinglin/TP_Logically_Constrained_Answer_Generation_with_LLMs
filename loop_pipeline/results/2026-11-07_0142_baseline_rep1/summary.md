# Experiment 2026-11-07_0142_baseline_rep1

- **note**: baseline repetition 1 of 3
- **wall-clock seconds**: 654.9
- **started**: 2026-11-07T01:42:54+03:00
- **finished**: 2026-11-07T01:53:49+03:00
- **max_rounds**: 5
- **temperature**: 0.7
- **feedback_mode**: detailed
- **precheck**: False
- **case_ids**: ['easy_001', 'easy_002', 'easy_003', 'hard_001', 'hard_002', 'hard_003', 'hard_004', 'medium_001', 'medium_002', 'medium_004']

## 1. Outcome per case (rN = rounds used)

| model | easy_001 (solv) | easy_002 (unsolv) | easy_003 (solv) | medium_001 (solv) | medium_002 (solv) | medium_004 (unsolv) | hard_001 (solv) |
|---|---|---|---|---|---|---|---|
| gemma4-12b | UNSOLVABLE wrong (r2) | UNSOLVABLE ok (r3) | UNSOLVABLE wrong (r3) | UNSOLVABLE wrong (r3) | UNSOLVABLE wrong (r2) | UNSOLVABLE ok (r1) | incomplete (r1) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| gemma4-12b | 0/5 | 5 | 0 | - | 2/2 | 4 | 14/15 | 9512 | 3419 | 655 | 100 | 14.3 | 6.7 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| gemma4-12b | easy_001 | 2 -> UNSOLVABLE (-1/+0) | Rule 3 x2 |
| gemma4-12b | easy_002 | 5 -> 5 (-0/+0) -> UNSOLVABLE (-1/+0) | Rule 3 x10 |
| gemma4-12b | easy_003 | 3 -> 1 (-1/+0) -> UNSOLVABLE (-1/+0) | Rule 3 x4 |
| gemma4-12b | medium_001 | 2 -> 1 (-1/+1) -> UNSOLVABLE (-1/+0) | Rule 3 x2, Turtle syntax x1 |
| gemma4-12b | medium_002 | 8 -> UNSOLVABLE (-7/+0) | Given facts x4, Rule 3 x2, Rule 4 x1 |
| gemma4-12b | medium_004 | UNSOLVABLE | - |
| gemma4-12b | hard_001 | 9 | Rule 3 x4, Rule 7 x4, Rule 4 x1 |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| gemma4-12b | easy_001 | 1 | 1 | 2 | - | - | 2070 | 325 | 3.6 |
| gemma4-12b | easy_001 | 2 | 1 | UNSOLVABLE | Rule 3 @ S3 | none | 2527 | 939 | 9.6 |
| gemma4-12b | easy_002 | 1 | 1 | 5 | - | - | 2076 | 360 | 3.7 |
| gemma4-12b | easy_002 | 2 | 1 | 5 | none | none | 2712 | 360 | 3.8 |
| gemma4-12b | easy_002 | 3 | 1 | UNSOLVABLE | Rule 3 @ S1 | none | 3348 | 373 | 4.0 |
| gemma4-12b | easy_003 | 1 | 1 | 3 | - | - | 2062 | 310 | 3.2 |
| gemma4-12b | easy_003 | 2 | 1 | 1 | Rule 3 @ S3 | none | 2552 | 310 | 3.5 |
| gemma4-12b | easy_003 | 3 | 1 | UNSOLVABLE | Rule 3 @ S2 | none | 2946 | 889 | 9.2 |
| gemma4-12b | medium_001 | 1 | 1 | 2 | - | - | 2434 | 565 | 5.9 |
| gemma4-12b | medium_001 | 2 | 0 | 1 | Rule 3 @ S2 | Turtle syntax @ - | 3131 | 1889 | 19.6 |
| gemma4-12b | medium_001 | 3 | 1 | UNSOLVABLE | Turtle syntax @ - | none | 5154 | 88 | 1.2 |
| gemma4-12b | medium_002 | 1 | 1 | 8 | - | - | 2432 | 532 | 5.5 |
| gemma4-12b | medium_002 | 2 | 1 | UNSOLVABLE | Given facts @ B2, Given facts @ B3, Given facts @ B5, Given facts @ B8 (+3 more) | none | 3293 | 1742 | 18.4 |
| gemma4-12b | medium_004 | 1 | 1 | UNSOLVABLE | - | - | 2436 | 98 | 1.1 |
| gemma4-12b | hard_001 | 1 | 1 | 9 | - | - | 2601 | 732 | 7.5 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| gemma4-12b | easy_001 | 2 | 13.2 | 13.6 |
| gemma4-12b | easy_002 | 3 | 11.5 | 11.9 |
| gemma4-12b | easy_003 | 3 | 15.9 | 16.3 |
| gemma4-12b | medium_001 | 3 | 26.7 | 27.0 |
| gemma4-12b | medium_002 | 2 | 24.0 | 24.2 |
| gemma4-12b | medium_004 | 1 | 1.1 | 1.1 |
| gemma4-12b | hard_001 | 1 | 7.5 | - |
