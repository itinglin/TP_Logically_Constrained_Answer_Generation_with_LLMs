# Experiment 2026-10-29_2301_36b_t0_5_r1

- **note**: 36b T0.5 R1
- **wall-clock seconds**: 91.2
- **started**: 2026-10-29T23:01:38+01:00
- **finished**: 2026-10-29T23:03:09+01:00
- **max_rounds**: 1
- **temperature**: 0.5
- **feedback_mode**: detailed
- **precheck**: False
- **case_ids**: ['easy_001', 'easy_002', 'easy_003', 'medium_001', 'medium_002', 'medium_004', 'hard_001', 'hard_002', 'hard_003', 'hard_004']

## 1. Outcome per case (rN = rounds used)

| model | easy_001 (solv) | easy_002 (unsolv) | easy_003 (solv) | medium_001 (solv) | medium_002 (solv) | medium_004 (unsolv) | hard_001 (solv) | hard_002 (unsolv) | hard_003 (solv) | hard_004 (solv) |
|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.6-36b | solved (r1) | failed (r1) | failed (r1) | failed (r1) | solved (r1) | failed (r1) | failed (r1) | failed (r1) | failed (r1) | failed (r1) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.6-36b | 2/7 | 5 | 2 | 1.0 | 0/3 | 0 | 9/10 | 16662 | 4053 | 91 | 90 | 9.0 | 9.0 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| qwen3.6-36b | easy_001 | 0 | - |
| qwen3.6-36b | easy_002 | 13 | Rule 3 x8, Given facts x4, Rule 4 x1 |
| qwen3.6-36b | easy_003 | 1 | Rule 3 x1 |
| qwen3.6-36b | medium_001 | 9 | Rule 3 x8, Rule 4 x1 |
| qwen3.6-36b | medium_002 | 0 | - |
| qwen3.6-36b | medium_004 | 1 | Turtle syntax x1 |
| qwen3.6-36b | hard_001 | 12 | Rule 3 x6, Rule 7 x5, Rule 4 x1 |
| qwen3.6-36b | hard_002 | 8 | Rule 3 x5, Rule 7 x2, Rule 4 x1 |
| qwen3.6-36b | hard_003 | 2 | Given facts x2 |
| qwen3.6-36b | hard_004 | 9 | Rule 3 x6, Rule 4 x2, Rule 9 x1 |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| qwen3.6-36b | easy_001 | 1 | 1 | 0 | - | - | 2056 | 252 | 1.9 |
| qwen3.6-36b | easy_002 | 1 | 1 | 13 | - | - | 2062 | 292 | 1.7 |
| qwen3.6-36b | easy_003 | 1 | 1 | 1 | - | - | 2048 | 232 | 1.3 |
| qwen3.6-36b | medium_001 | 1 | 1 | 9 | - | - | 2441 | 393 | 2.3 |
| qwen3.6-36b | medium_002 | 1 | 1 | 0 | - | - | 2439 | 2893 | 15.1 |
| qwen3.6-36b | medium_004 | 1 | 0 | 1 | - | - | 2443 | 6 | 0.1 |
| qwen3.6-36b | hard_001 | 1 | 1 | 12 | - | - | 2615 | 882 | 5.2 |
| qwen3.6-36b | hard_002 | 1 | 1 | 8 | - | - | 2592 | 715 | 3.8 |
| qwen3.6-36b | hard_003 | 1 | 1 | 2 | - | - | 2593 | 10298 | 54.5 |
| qwen3.6-36b | hard_004 | 1 | 1 | 9 | - | - | 2577 | 699 | 3.8 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| qwen3.6-36b | easy_001 | 1 | 1.9 | 2.2 |
| qwen3.6-36b | easy_002 | 1 | 1.7 | 1.9 |
| qwen3.6-36b | easy_003 | 1 | 1.3 | 1.4 |
| qwen3.6-36b | medium_001 | 1 | 2.3 | 2.5 |
| qwen3.6-36b | medium_002 | 1 | 15.1 | 15.3 |
| qwen3.6-36b | medium_004 | 1 | 0.1 | 0.1 |
| qwen3.6-36b | hard_001 | 1 | 5.2 | 5.3 |
| qwen3.6-36b | hard_002 | 1 | 3.8 | 3.9 |
| qwen3.6-36b | hard_003 | 1 | 54.5 | 54.7 |
| qwen3.6-36b | hard_004 | 1 | 3.8 | 4.0 |
