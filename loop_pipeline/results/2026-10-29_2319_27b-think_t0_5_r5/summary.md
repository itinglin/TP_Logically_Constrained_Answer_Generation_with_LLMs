# Experiment 2026-10-29_2319_27b-think_t0_5_r5

- **note**: 27b-think T0.5 R5
- **wall-clock seconds**: 149.8
- **started**: 2026-10-29T23:19:23+01:00
- **finished**: 2026-10-29T23:21:53+01:00
- **max_rounds**: 5
- **temperature**: 0.5
- **feedback_mode**: detailed
- **precheck**: False
- **case_ids**: ['easy_001', 'easy_002', 'easy_003', 'medium_001', 'medium_002', 'medium_004', 'hard_001', 'hard_002', 'hard_003', 'hard_004']

## 1. Outcome per case (rN = rounds used)

| model | easy_001 (solv) | easy_002 (unsolv) | easy_003 (solv) | medium_001 (solv) | medium_002 (solv) | medium_004 (unsolv) | hard_001 (solv) | hard_002 (unsolv) | hard_003 (solv) | hard_004 (solv) |
|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-27b-thinking | solved (r1) | UNSOLVABLE ok (r1) | solved (r2) | solved (r2) | solved (r1) | UNSOLVABLE ok (r1) | solved (r1) | UNSOLVABLE ok (r1) | solved (r1) | solved (r1) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-27b-thinking | 7/7 | 0 | 5 | 1.3 | 3/3 | 0 | 12/12 | 47483 | 6416 | 150 | 148 | 14.8 | 12.4 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| qwen3.8-27b-thinking | easy_001 | 0 | - |
| qwen3.8-27b-thinking | easy_002 | UNSOLVABLE | - |
| qwen3.8-27b-thinking | easy_003 | 2 -> 0 (-2/+0) | Rule 3 x1, Rule 4 x1 |
| qwen3.8-27b-thinking | medium_001 | 8 -> 0 (-8/+0) | Given facts x8 |
| qwen3.8-27b-thinking | medium_002 | 0 | - |
| qwen3.8-27b-thinking | medium_004 | UNSOLVABLE | - |
| qwen3.8-27b-thinking | hard_001 | 0 | - |
| qwen3.8-27b-thinking | hard_002 | UNSOLVABLE | - |
| qwen3.8-27b-thinking | hard_003 | 0 | - |
| qwen3.8-27b-thinking | hard_004 | 0 | - |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-27b-thinking | easy_001 | 1 | 1 | 0 | - | - | 2054 | 862 | 2.5 |
| qwen3.8-27b-thinking | easy_002 | 1 | 1 | UNSOLVABLE | - | - | 2060 | 2114 | 6.8 |
| qwen3.8-27b-thinking | easy_003 | 1 | 1 | 2 | - | - | 2046 | 686 | 1.8 |
| qwen3.8-27b-thinking | easy_003 | 2 | 1 | 0 | Rule 3 @ S1, Rule 4 @ S1 | none | 2418 | 658 | 1.8 |
| qwen3.8-27b-thinking | medium_001 | 1 | 1 | 8 | - | - | 2439 | 2106 | 6.2 |
| qwen3.8-27b-thinking | medium_001 | 2 | 1 | 0 | Given facts @ B1, Given facts @ B2, Given facts @ B3, Given facts @ B4 (+4 more) | none | 3242 | 1186 | 3.2 |
| qwen3.8-27b-thinking | medium_002 | 1 | 1 | 0 | - | - | 2437 | 2271 | 7.0 |
| qwen3.8-27b-thinking | medium_004 | 1 | 1 | UNSOLVABLE | - | - | 2441 | 868 | 2.7 |
| qwen3.8-27b-thinking | hard_001 | 1 | 1 | 0 | - | - | 2613 | 14529 | 47.2 |
| qwen3.8-27b-thinking | hard_002 | 1 | 1 | UNSOLVABLE | - | - | 2590 | 13469 | 43.7 |
| qwen3.8-27b-thinking | hard_003 | 1 | 1 | 0 | - | - | 2591 | 3456 | 9.6 |
| qwen3.8-27b-thinking | hard_004 | 1 | 1 | 0 | - | - | 2575 | 5278 | 16.0 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| qwen3.8-27b-thinking | easy_001 | 1 | 2.5 | 2.8 |
| qwen3.8-27b-thinking | easy_002 | 1 | 6.8 | 6.8 |
| qwen3.8-27b-thinking | easy_003 | 2 | 3.6 | 3.8 |
| qwen3.8-27b-thinking | medium_001 | 2 | 9.4 | 9.7 |
| qwen3.8-27b-thinking | medium_002 | 1 | 7.0 | 7.1 |
| qwen3.8-27b-thinking | medium_004 | 1 | 2.7 | 2.7 |
| qwen3.8-27b-thinking | hard_001 | 1 | 47.2 | 47.3 |
| qwen3.8-27b-thinking | hard_002 | 1 | 43.7 | 43.7 |
| qwen3.8-27b-thinking | hard_003 | 1 | 9.6 | 9.8 |
| qwen3.8-27b-thinking | hard_004 | 1 | 16.0 | 16.2 |
