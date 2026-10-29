# Experiment 2026-10-28_2102_qwen3_8-27b_temp1_0

- **note**: Testing temperature 1.0
- **wall-clock seconds**: 209.6
- **started**: 2026-10-28T21:02:30+01:00
- **finished**: 2026-10-28T21:05:59+01:00
- **max_rounds**: 5
- **temperature**: 1.0
- **feedback_mode**: detailed
- **precheck**: False
- **case_ids**: ['easy_001', 'easy_002', 'easy_003', 'medium_001', 'medium_002', 'medium_004', 'hard_001', 'hard_002', 'hard_003', 'hard_004']

## 1. Outcome per case (rN = rounds used)

| model | easy_001 (solv) | easy_002 (unsolv) | easy_003 (solv) | medium_001 (solv) | medium_002 (solv) | medium_004 (unsolv) | hard_001 (solv) | hard_002 (unsolv) | hard_003 (solv) | hard_004 (solv) |
|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-27b | solved (r2) | UNSOLVABLE ok (r2) | UNSOLVABLE wrong (r4) | solved (r1) | solved (r1) | UNSOLVABLE ok (r1) | failed (r5) | UNSOLVABLE ok (r2) | solved (r1) | solved (r1) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-27b | 5/7 | 2 | 4 | 1.2 | 3/3 | 1 | 13/20 | 54146 | 7976 | 210 | 208 | 20.8 | 10.4 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| qwen3.8-27b | easy_001 | 2 -> 0 (-1/+0) | Rule 3 x2 |
| qwen3.8-27b | easy_002 | 1 -> UNSOLVABLE (-1/+0) | Turtle syntax x1 |
| qwen3.8-27b | easy_003 | 4 -> 1 (-2/+1) -> 4 (-1/+2) -> UNSOLVABLE (-2/+0) | Rule 3 x7, Rule 4 x2 |
| qwen3.8-27b | medium_001 | 0 | - |
| qwen3.8-27b | medium_002 | 0 | - |
| qwen3.8-27b | medium_004 | UNSOLVABLE | - |
| qwen3.8-27b | hard_001 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x5 |
| qwen3.8-27b | hard_002 | 1 -> UNSOLVABLE (-1/+0) | Turtle syntax x1 |
| qwen3.8-27b | hard_003 | 0 | - |
| qwen3.8-27b | hard_004 | 0 | - |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-27b | easy_001 | 1 | 1 | 2 | - | - | 2056 | 278 | 1.0 |
| qwen3.8-27b | easy_001 | 2 | 1 | 0 | Rule 3 @ S3 | none | 2471 | 272 | 0.8 |
| qwen3.8-27b | easy_002 | 1 | 0 | 1 | - | - | 2062 | 3171 | 12.9 |
| qwen3.8-27b | easy_002 | 2 | 1 | UNSOLVABLE | Turtle syntax @ - | none | 5357 | 300 | 1.2 |
| qwen3.8-27b | easy_003 | 1 | 1 | 4 | - | - | 2048 | 257 | 0.9 |
| qwen3.8-27b | easy_003 | 2 | 1 | 1 | Rule 3 @ S3, Rule 4 @ S3 | Rule 3 @ S2 | 2521 | 257 | 0.8 |
| qwen3.8-27b | easy_003 | 3 | 1 | 4 | Rule 3 @ S2 | Rule 3 @ S3, Rule 4 @ S3 | 2865 | 257 | 0.8 |
| qwen3.8-27b | easy_003 | 4 | 1 | UNSOLVABLE | Rule 3 @ S3, Rule 4 @ S3 | none | 3338 | 161 | 1.1 |
| qwen3.8-27b | medium_001 | 1 | 1 | 0 | - | - | 2441 | 4022 | 13.3 |
| qwen3.8-27b | medium_002 | 1 | 1 | 0 | - | - | 2439 | 4993 | 17.8 |
| qwen3.8-27b | medium_004 | 1 | 1 | UNSOLVABLE | - | - | 2443 | 143 | 0.8 |
| qwen3.8-27b | hard_001 | 1 | 0 | 1 | - | - | 2615 | 6684 | 26.7 |
| qwen3.8-27b | hard_001 | 2 | 0 | 1 | none | none | 9423 | 3127 | 15.9 |
| qwen3.8-27b | hard_001 | 3 | 0 | 1 | none | none | 12671 | 484 | 3.4 |
| qwen3.8-27b | hard_001 | 4 | 0 | 1 | none | none | 13282 | 1020 | 5.2 |
| qwen3.8-27b | hard_001 | 5 | 0 | 1 | none | none | 14428 | 1110 | 6.5 |
| qwen3.8-27b | hard_002 | 1 | 0 | 1 | - | - | 2592 | 12446 | 46.8 |
| qwen3.8-27b | hard_002 | 2 | 1 | UNSOLVABLE | Turtle syntax @ - | none | 15162 | 2331 | 10.2 |
| qwen3.8-27b | hard_003 | 1 | 1 | 0 | - | - | 2593 | 6246 | 21.1 |
| qwen3.8-27b | hard_004 | 1 | 1 | 0 | - | - | 2577 | 6587 | 21.2 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| qwen3.8-27b | easy_001 | 2 | 1.7 | 2.1 |
| qwen3.8-27b | easy_002 | 2 | 14.1 | 14.1 |
| qwen3.8-27b | easy_003 | 4 | 3.6 | 3.9 |
| qwen3.8-27b | medium_001 | 1 | 13.3 | 13.5 |
| qwen3.8-27b | medium_002 | 1 | 17.8 | 17.9 |
| qwen3.8-27b | medium_004 | 1 | 0.8 | 0.8 |
| qwen3.8-27b | hard_001 | 5 | 57.6 | 57.7 |
| qwen3.8-27b | hard_002 | 2 | 57.0 | 57.0 |
| qwen3.8-27b | hard_003 | 1 | 21.1 | 21.3 |
| qwen3.8-27b | hard_004 | 1 | 21.2 | 21.4 |
