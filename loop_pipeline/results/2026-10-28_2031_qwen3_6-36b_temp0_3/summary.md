# Experiment 2026-10-28_2031_qwen3_6-36b_temp0_3

- **note**: Testing temperature 0.3
- **wall-clock seconds**: 151.0
- **started**: 2026-10-28T20:31:29+01:00
- **finished**: 2026-10-28T20:34:00+01:00
- **max_rounds**: 5
- **temperature**: 0.3
- **feedback_mode**: detailed
- **precheck**: False
- **case_ids**: ['easy_001', 'easy_002', 'easy_003', 'medium_001', 'medium_002', 'medium_004', 'hard_001', 'hard_002', 'hard_003', 'hard_004']

## 1. Outcome per case (rN = rounds used)

| model | easy_001 (solv) | easy_002 (unsolv) | easy_003 (solv) | medium_001 (solv) | medium_002 (solv) | medium_004 (unsolv) | hard_001 (solv) | hard_002 (unsolv) | hard_003 (solv) | hard_004 (solv) |
|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.6-36b | solved (r1) | failed (r5) | failed (r5) | failed (r5) | failed (r5) | failed (r5) | solved (r1) | failed (r5) | solved (r2) | failed (r5) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.6-36b | 3/7 | 4 | 2 | 1.3 | 0/3 | 0 | 33/39 | 26665 | 4380 | 151 | 146 | 14.6 | 3.7 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| qwen3.6-36b | easy_001 | 0 | - |
| qwen3.6-36b | easy_002 | 10 -> 5 (-6/+1) -> 5 (-0/+0) -> 5 (-0/+0) -> 5 (-0/+0) | Rule 3 x24, Given facts x6 |
| qwen3.6-36b | easy_003 | 4 -> 4 (-2/+1) -> 4 (-0/+0) -> 4 (-0/+0) -> 4 (-0/+0) | Rule 3 x15, Rule 4 x5 |
| qwen3.6-36b | medium_001 | 1 -> 1 (-1/+1) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Rule 4 x4, Turtle syntax x1 |
| qwen3.6-36b | medium_002 | 3 -> 2 (-2/+1) -> 1 (-1/+1) -> 2 (-1/+1) -> 2 (-0/+0) | Rule 3 x6, Rule 4 x2, Rule 7 x2 |
| qwen3.6-36b | medium_004 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x5 |
| qwen3.6-36b | hard_001 | 0 | - |
| qwen3.6-36b | hard_002 | 9 -> 13 (-5/+4) -> 3 (-3/+0) -> 3 (-0/+0) -> 3 (-0/+0) | Rule 3 x19, Rule 4 x6, Rule 9 x3 |
| qwen3.6-36b | hard_003 | 10 -> 0 (-10/+0) | Given facts x7, Rule 9 x3 |
| qwen3.6-36b | hard_004 | 9 -> 7 (-0/+0) -> 1 (-2/+1) -> 1 (-1/+1) -> 4 (-1/+2) | Rule 3 x17, Rule 4 x5 |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| qwen3.6-36b | easy_001 | 1 | 1 | 0 | - | - | 2056 | 252 | 1.5 |
| qwen3.6-36b | easy_002 | 1 | 1 | 10 | - | - | 2062 | 316 | 1.7 |
| qwen3.6-36b | easy_002 | 2 | 1 | 5 | Given facts @ -, Given facts @ S1, Given facts @ S2, Given facts @ S3 (+2 more) | Rule 3 @ S1 | 2819 | 286 | 1.6 |
| qwen3.6-36b | easy_002 | 3 | 1 | 5 | none | none | 3381 | 286 | 1.7 |
| qwen3.6-36b | easy_002 | 4 | 1 | 5 | none | none | 3943 | 286 | 1.6 |
| qwen3.6-36b | easy_002 | 5 | 1 | 5 | none | none | 4505 | 286 | 1.6 |
| qwen3.6-36b | easy_003 | 1 | 1 | 4 | - | - | 2048 | 232 | 1.4 |
| qwen3.6-36b | easy_003 | 2 | 1 | 4 | Rule 3 @ S2, Rule 4 @ S2 | Rule 4 @ S3 | 2493 | 231 | 1.3 |
| qwen3.6-36b | easy_003 | 3 | 1 | 4 | none | none | 2936 | 231 | 1.6 |
| qwen3.6-36b | easy_003 | 4 | 1 | 4 | none | none | 3379 | 231 | 1.4 |
| qwen3.6-36b | easy_003 | 5 | 1 | 4 | none | none | 3822 | 231 | 3.0 |
| qwen3.6-36b | medium_001 | 1 | 0 | 1 | - | - | 2441 | 474 | 2.5 |
| qwen3.6-36b | medium_001 | 2 | 1 | 1 | Turtle syntax @ - | Rule 4 @ S5 | 3041 | 558 | 3.0 |
| qwen3.6-36b | medium_001 | 3 | 1 | 1 | none | none | 3667 | 558 | 3.3 |
| qwen3.6-36b | medium_001 | 4 | 1 | 1 | none | none | 4293 | 558 | 3.1 |
| qwen3.6-36b | medium_001 | 5 | 1 | 1 | none | none | 4919 | 558 | 3.1 |
| qwen3.6-36b | medium_002 | 1 | 1 | 3 | - | - | 2439 | 470 | 2.5 |
| qwen3.6-36b | medium_002 | 2 | 1 | 2 | Rule 4 @ S5, Rule 7 @ S5 | Rule 3 @ S3 | 3072 | 469 | 2.6 |
| qwen3.6-36b | medium_002 | 3 | 1 | 1 | Rule 3 @ S3 | Rule 4 @ S1 | 3674 | 469 | 2.5 |
| qwen3.6-36b | medium_002 | 4 | 1 | 2 | Rule 4 @ S1 | Rule 3 @ S3 | 4211 | 469 | 2.6 |
| qwen3.6-36b | medium_002 | 5 | 1 | 2 | none | none | 4813 | 469 | 2.6 |
| qwen3.6-36b | medium_004 | 1 | 0 | 1 | - | - | 2443 | 6 | 0.1 |
| qwen3.6-36b | medium_004 | 2 | 0 | 1 | none | none | 2559 | 328 | 1.7 |
| qwen3.6-36b | medium_004 | 3 | 0 | 1 | none | none | 3016 | 328 | 1.8 |
| qwen3.6-36b | medium_004 | 4 | 0 | 1 | none | none | 3473 | 144 | 0.9 |
| qwen3.6-36b | medium_004 | 5 | 0 | 1 | none | none | 3755 | 177 | 1.0 |
| qwen3.6-36b | hard_001 | 1 | 1 | 0 | - | - | 2615 | 6200 | 32.3 |
| qwen3.6-36b | hard_002 | 1 | 1 | 9 | - | - | 2592 | 661 | 3.5 |
| qwen3.6-36b | hard_002 | 2 | 1 | 13 | Rule 3 @ S1, Rule 4 @ S1, Rule 9 @ InorganicChemistry, Rule 9 @ Optics (+1 more) | Rule 3 @ S4, Rule 4 @ S2, Rule 4 @ S4, Rule 7 @ S4 | 3685 | 715 | 3.9 |
| qwen3.6-36b | hard_002 | 3 | 1 | 3 | Rule 3 @ S4, Rule 4 @ S4, Rule 7 @ S4 | none | 5049 | 715 | 4.0 |
| qwen3.6-36b | hard_002 | 4 | 1 | 3 | none | none | 5930 | 715 | 3.9 |
| qwen3.6-36b | hard_002 | 5 | 1 | 3 | none | none | 6811 | 715 | 4.0 |
| qwen3.6-36b | hard_003 | 1 | 1 | 10 | - | - | 2593 | 3899 | 20.3 |
| qwen3.6-36b | hard_003 | 2 | 1 | 0 | Given facts @ B1, Given facts @ B10, Given facts @ B3, Given facts @ B5 (+6 more) | none | 6850 | 787 | 4.3 |
| qwen3.6-36b | hard_004 | 1 | 1 | 9 | - | - | 2577 | 671 | 3.5 |
| qwen3.6-36b | hard_004 | 2 | 1 | 7 | none | none | 3714 | 671 | 3.6 |
| qwen3.6-36b | hard_004 | 3 | 1 | 1 | Rule 3 @ S4, Rule 4 @ S4 | Rule 4 @ S3 | 4751 | 671 | 3.7 |
| qwen3.6-36b | hard_004 | 4 | 1 | 1 | Rule 4 @ S3 | Rule 4 @ S2 | 5490 | 671 | 3.7 |
| qwen3.6-36b | hard_004 | 5 | 1 | 4 | Rule 4 @ S2 | Rule 3 @ S4, Rule 4 @ S4 | 6229 | 671 | 3.6 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| qwen3.6-36b | easy_001 | 1 | 1.5 | 1.8 |
| qwen3.6-36b | easy_002 | 5 | 8.2 | 8.8 |
| qwen3.6-36b | easy_003 | 5 | 8.7 | 9.2 |
| qwen3.6-36b | medium_001 | 5 | 14.9 | 15.5 |
| qwen3.6-36b | medium_002 | 5 | 12.7 | 13.4 |
| qwen3.6-36b | medium_004 | 5 | 5.5 | 5.5 |
| qwen3.6-36b | hard_001 | 1 | 32.3 | 32.5 |
| qwen3.6-36b | hard_002 | 5 | 19.4 | 20.2 |
| qwen3.6-36b | hard_003 | 2 | 24.6 | 24.9 |
| qwen3.6-36b | hard_004 | 5 | 18.2 | 19.0 |
