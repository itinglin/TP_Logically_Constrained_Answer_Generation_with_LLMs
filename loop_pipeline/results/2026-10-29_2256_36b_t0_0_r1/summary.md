# Experiment 2026-10-29_2256_36b_t0_0_r1

- **note**: 36b T0.0 R1
- **wall-clock seconds**: 55.2
- **started**: 2026-10-29T22:56:18+01:00
- **finished**: 2026-10-29T22:57:13+01:00
- **max_rounds**: 1
- **temperature**: 0.0
- **feedback_mode**: detailed
- **precheck**: False
- **case_ids**: ['easy_001', 'easy_002', 'easy_003', 'medium_001', 'medium_002', 'medium_004', 'hard_001', 'hard_002', 'hard_003', 'hard_004']

## 1. Outcome per case (rN = rounds used)

| model | easy_001 (solv) | easy_002 (unsolv) | easy_003 (solv) | medium_001 (solv) | medium_002 (solv) | medium_004 (unsolv) | hard_001 (solv) | hard_002 (unsolv) | hard_003 (solv) | hard_004 (solv) |
|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.6-36b | solved (r1) | failed (r1) | failed (r1) | failed (r1) | failed (r1) | failed (r1) | failed (r1) | failed (r1) | failed (r1) | failed (r1) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.6-36b | 1/7 | 6 | 1 | 1.0 | 0/3 | 0 | 8/10 | 10625 | 3449 | 55 | 54 | 5.4 | 5.4 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| qwen3.6-36b | easy_001 | 0 | - |
| qwen3.6-36b | easy_002 | 10 | Given facts x6, Rule 3 x4 |
| qwen3.6-36b | easy_003 | 4 | Rule 3 x3, Rule 4 x1 |
| qwen3.6-36b | medium_001 | 1 | Turtle syntax x1 |
| qwen3.6-36b | medium_002 | 7 | Rule 3 x5, Rule 4 x1, Rule 7 x1 |
| qwen3.6-36b | medium_004 | 1 | Turtle syntax x1 |
| qwen3.6-36b | hard_001 | 8 | Rule 3 x3, Rule 4 x2, Rule 7 x2 |
| qwen3.6-36b | hard_002 | 11 | Rule 3 x5, Rule 9 x3, Rule 7 x2 |
| qwen3.6-36b | hard_003 | 2 | Rule 9 x2 |
| qwen3.6-36b | hard_004 | 10 | Rule 3 x8, Rule 9 x1, Rule 4 x1 |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| qwen3.6-36b | easy_001 | 1 | 1 | 0 | - | - | 2056 | 252 | 1.5 |
| qwen3.6-36b | easy_002 | 1 | 1 | 10 | - | - | 2062 | 316 | 1.7 |
| qwen3.6-36b | easy_003 | 1 | 1 | 4 | - | - | 2048 | 232 | 1.3 |
| qwen3.6-36b | medium_001 | 1 | 0 | 1 | - | - | 2441 | 419 | 2.1 |
| qwen3.6-36b | medium_002 | 1 | 1 | 7 | - | - | 2439 | 422 | 2.1 |
| qwen3.6-36b | medium_004 | 1 | 0 | 1 | - | - | 2443 | 6 | 0.1 |
| qwen3.6-36b | hard_001 | 1 | 1 | 8 | - | - | 2615 | 837 | 4.1 |
| qwen3.6-36b | hard_002 | 1 | 1 | 11 | - | - | 2592 | 661 | 3.2 |
| qwen3.6-36b | hard_003 | 1 | 1 | 2 | - | - | 2593 | 6781 | 34.3 |
| qwen3.6-36b | hard_004 | 1 | 1 | 10 | - | - | 2577 | 699 | 3.5 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| qwen3.6-36b | easy_001 | 1 | 1.5 | 1.7 |
| qwen3.6-36b | easy_002 | 1 | 1.7 | 1.8 |
| qwen3.6-36b | easy_003 | 1 | 1.3 | 1.4 |
| qwen3.6-36b | medium_001 | 1 | 2.1 | 2.1 |
| qwen3.6-36b | medium_002 | 1 | 2.1 | 2.2 |
| qwen3.6-36b | medium_004 | 1 | 0.1 | 0.1 |
| qwen3.6-36b | hard_001 | 1 | 4.1 | 4.3 |
| qwen3.6-36b | hard_002 | 1 | 3.2 | 3.4 |
| qwen3.6-36b | hard_003 | 1 | 34.3 | 34.5 |
| qwen3.6-36b | hard_004 | 1 | 3.5 | 3.7 |
