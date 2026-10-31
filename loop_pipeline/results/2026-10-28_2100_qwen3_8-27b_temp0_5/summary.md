# Experiment 2026-10-28_2100_qwen3_8-27b_temp0_5

- **note**: Testing temperature 0.5
- **wall-clock seconds**: 141.2
- **started**: 2026-10-28T21:00:08+01:00
- **finished**: 2026-10-28T21:02:29+01:00
- **max_rounds**: 5
- **temperature**: 0.5
- **feedback_mode**: detailed
- **precheck**: False
- **case_ids**: ['easy_001', 'easy_002', 'easy_003', 'medium_001', 'medium_002', 'medium_004', 'hard_001', 'hard_002', 'hard_003', 'hard_004']

## 1. Outcome per case (rN = rounds used)

| model | easy_001 (solv) | easy_002 (unsolv) | easy_003 (solv) | medium_001 (solv) | medium_002 (solv) | medium_004 (unsolv) | hard_001 (solv) | hard_002 (unsolv) | hard_003 (solv) | hard_004 (solv) |
|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-27b | solved (r1) | UNSOLVABLE ok (r2) | UNSOLVABLE wrong (r2) | UNSOLVABLE wrong (r1) | solved (r1) | UNSOLVABLE ok (r1) | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | UNSOLVABLE wrong (r1) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-27b | 4/7 | 3 | 4 | 1.0 | 3/3 | 3 | 12/13 | 42844 | 6515 | 141 | 140 | 14.0 | 10.8 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| qwen3.8-27b | easy_001 | 0 | - |
| qwen3.8-27b | easy_002 | 4 -> UNSOLVABLE (-2/+0) | Rule 3 x4 |
| qwen3.8-27b | easy_003 | 3 -> UNSOLVABLE (-2/+0) | Rule 3 x3 |
| qwen3.8-27b | medium_001 | UNSOLVABLE | - |
| qwen3.8-27b | medium_002 | 0 | - |
| qwen3.8-27b | medium_004 | UNSOLVABLE | - |
| qwen3.8-27b | hard_001 | 0 | - |
| qwen3.8-27b | hard_002 | 1 -> UNSOLVABLE (-1/+0) | Turtle syntax x1 |
| qwen3.8-27b | hard_003 | 0 | - |
| qwen3.8-27b | hard_004 | UNSOLVABLE | - |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-27b | easy_001 | 1 | 1 | 0 | - | - | 2056 | 250 | 0.8 |
| qwen3.8-27b | easy_002 | 1 | 1 | 4 | - | - | 2062 | 304 | 0.9 |
| qwen3.8-27b | easy_002 | 2 | 1 | UNSOLVABLE | Rule 3 @ S1, Rule 3 @ S3 | none | 2597 | 232 | 1.1 |
| qwen3.8-27b | easy_003 | 1 | 1 | 3 | - | - | 2048 | 235 | 0.7 |
| qwen3.8-27b | easy_003 | 2 | 1 | UNSOLVABLE | Rule 3 @ S2, Rule 3 @ S3 | none | 2467 | 1163 | 3.6 |
| qwen3.8-27b | medium_001 | 1 | 1 | UNSOLVABLE | - | - | 2441 | 4168 | 13.3 |
| qwen3.8-27b | medium_002 | 1 | 1 | 0 | - | - | 2439 | 5107 | 15.8 |
| qwen3.8-27b | medium_004 | 1 | 1 | UNSOLVABLE | - | - | 2443 | 336 | 1.6 |
| qwen3.8-27b | hard_001 | 1 | 1 | 0 | - | - | 2615 | 9499 | 28.3 |
| qwen3.8-27b | hard_002 | 1 | 0 | 1 | - | - | 2592 | 10204 | 36.0 |
| qwen3.8-27b | hard_002 | 2 | 1 | UNSOLVABLE | Turtle syntax @ - | none | 12924 | 1329 | 5.3 |
| qwen3.8-27b | hard_003 | 1 | 1 | 0 | - | - | 2593 | 5123 | 16.1 |
| qwen3.8-27b | hard_004 | 1 | 1 | UNSOLVABLE | - | - | 2577 | 4894 | 16.6 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| qwen3.8-27b | easy_001 | 1 | 0.8 | 1.0 |
| qwen3.8-27b | easy_002 | 2 | 2.0 | 2.1 |
| qwen3.8-27b | easy_003 | 2 | 4.3 | 4.5 |
| qwen3.8-27b | medium_001 | 1 | 13.3 | 13.3 |
| qwen3.8-27b | medium_002 | 1 | 15.8 | 15.9 |
| qwen3.8-27b | medium_004 | 1 | 1.6 | 1.6 |
| qwen3.8-27b | hard_001 | 1 | 28.3 | 28.4 |
| qwen3.8-27b | hard_002 | 2 | 41.3 | 41.3 |
| qwen3.8-27b | hard_003 | 1 | 16.1 | 16.3 |
| qwen3.8-27b | hard_004 | 1 | 16.6 | 16.6 |
