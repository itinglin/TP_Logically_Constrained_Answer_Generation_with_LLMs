# Experiment 2026-10-20_2255_e1_strong

- **started**: 2026-10-20T22:55:36
- **finished**: 2026-10-20T23:39:42
- **max_rounds**: 1
- **temperature**: 0.7
- **feedback_mode**: detailed
- **precheck**: False
- **case_ids**: ['easy_001', 'easy_003', 'easy_002', 'easy_004', 'medium_001', 'medium_002', 'medium_004', 'medium_005', 'hard_001', 'hard_003', 'hard_002', 'hard_007']

## 1. Outcome per case (rN = rounds used)

| model | easy_001 (solv) | easy_002 (unsolv) | easy_003 (solv) | easy_004 (unsolv) | medium_001 (solv) | medium_002 (solv) | medium_004 (unsolv) | medium_005 (unsolv) | hard_001 (solv) | hard_002 (unsolv) |
|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.5-122b-thinking | solved (r1) | UNSOLVABLE ok (r1) | solved (r1) | failed (r1) | solved (r1) | solved (r1) | UNSOLVABLE ok (r1) | UNSOLVABLE ok (r1) | solved (r1) | UNSOLVABLE ok (r1) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | seconds | avg response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.5-122b-thinking | 5/5 | 0 | 5 | 1.0 | 4/5 | 0 | 10/10 | 81872 | 10470 | 2641 | 264.1 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| qwen3.5-122b-thinking | easy_001 | 0 | - |
| qwen3.5-122b-thinking | easy_002 | UNSOLVABLE | - |
| qwen3.5-122b-thinking | easy_003 | 0 | - |
| qwen3.5-122b-thinking | easy_004 | 11 | Rule 3 x10, Rule 4 x1 |
| qwen3.5-122b-thinking | medium_001 | 0 | - |
| qwen3.5-122b-thinking | medium_002 | 0 | - |
| qwen3.5-122b-thinking | medium_004 | UNSOLVABLE | - |
| qwen3.5-122b-thinking | medium_005 | UNSOLVABLE | - |
| qwen3.5-122b-thinking | hard_001 | 0 | - |
| qwen3.5-122b-thinking | hard_002 | UNSOLVABLE | - |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | response s |
|---|---|---|---|---|---|---|---|---|---|
| qwen3.5-122b-thinking | easy_001 | 1 | 1 | 0 | - | - | 2016 | 3357 | 45.7 |
| qwen3.5-122b-thinking | easy_002 | 1 | 1 | UNSOLVABLE | - | - | 2022 | 9144 | 124.4 |
| qwen3.5-122b-thinking | easy_003 | 1 | 1 | 0 | - | - | 2008 | 4499 | 63.2 |
| qwen3.5-122b-thinking | easy_004 | 1 | 1 | 11 | - | - | 2029 | 1284 | 18.2 |
| qwen3.5-122b-thinking | medium_001 | 1 | 1 | 0 | - | - | 2401 | 11999 | 169.6 |
| qwen3.5-122b-thinking | medium_002 | 1 | 1 | 0 | - | - | 2399 | 10822 | 154.9 |
| qwen3.5-122b-thinking | medium_004 | 1 | 1 | UNSOLVABLE | - | - | 2403 | 5038 | 72.8 |
| qwen3.5-122b-thinking | medium_005 | 1 | 1 | UNSOLVABLE | - | - | 2423 | 7987 | 115.6 |
| qwen3.5-122b-thinking | hard_001 | 1 | 1 | 0 | - | - | 2575 | 12214 | 177.8 |
| qwen3.5-122b-thinking | hard_002 | 1 | 1 | UNSOLVABLE | - | - | 2552 | 15528 | 1698.8 |

