# Experiment 2026-10-28_2107_qwen3_8-27b-thinking_temp0_0

- **note**: Testing temperature 0.0
- **wall-clock seconds**: 122.6
- **started**: 2026-10-28T21:07:53+01:00
- **finished**: 2026-10-28T21:09:56+01:00
- **max_rounds**: 5
- **temperature**: 0.0
- **feedback_mode**: detailed
- **precheck**: False
- **case_ids**: ['easy_001', 'easy_002', 'easy_003', 'medium_001', 'medium_002', 'medium_004', 'hard_001', 'hard_002', 'hard_003', 'hard_004']

## 1. Outcome per case (rN = rounds used)

| model | easy_001 (solv) | easy_002 (unsolv) | easy_003 (solv) | medium_001 (solv) | medium_002 (solv) | medium_004 (unsolv) | hard_001 (solv) | hard_002 (unsolv) | hard_003 (solv) | hard_004 (solv) |
|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-27b-thinking | solved (r1) | UNSOLVABLE ok (r1) | solved (r2) | solved (r1) | solved (r1) | UNSOLVABLE ok (r1) | solved (r1) | UNSOLVABLE ok (r1) | solved (r1) | solved (r1) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-27b-thinking | 7/7 | 0 | 6 | 1.1 | 3/3 | 0 | 11/11 | 39981 | 6022 | 122 | 121 | 12.1 | 11.0 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| qwen3.8-27b-thinking | easy_001 | 0 | - |
| qwen3.8-27b-thinking | easy_002 | UNSOLVABLE | - |
| qwen3.8-27b-thinking | easy_003 | 2 -> 0 (-2/+0) | Rule 3 x1, Rule 4 x1 |
| qwen3.8-27b-thinking | medium_001 | 0 | - |
| qwen3.8-27b-thinking | medium_002 | 0 | - |
| qwen3.8-27b-thinking | medium_004 | UNSOLVABLE | - |
| qwen3.8-27b-thinking | hard_001 | 0 | - |
| qwen3.8-27b-thinking | hard_002 | UNSOLVABLE | - |
| qwen3.8-27b-thinking | hard_003 | 0 | - |
| qwen3.8-27b-thinking | hard_004 | 0 | - |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-27b-thinking | easy_001 | 1 | 1 | 0 | - | - | 2054 | 853 | 2.5 |
| qwen3.8-27b-thinking | easy_002 | 1 | 1 | UNSOLVABLE | - | - | 2060 | 3876 | 12.6 |
| qwen3.8-27b-thinking | easy_003 | 1 | 1 | 2 | - | - | 2046 | 671 | 1.9 |
| qwen3.8-27b-thinking | easy_003 | 2 | 1 | 0 | Rule 3 @ S1, Rule 4 @ S1 | none | 2418 | 652 | 1.7 |
| qwen3.8-27b-thinking | medium_001 | 1 | 1 | 0 | - | - | 2439 | 2145 | 6.3 |
| qwen3.8-27b-thinking | medium_002 | 1 | 1 | 0 | - | - | 2437 | 2111 | 6.0 |
| qwen3.8-27b-thinking | medium_004 | 1 | 1 | UNSOLVABLE | - | - | 2441 | 800 | 2.4 |
| qwen3.8-27b-thinking | hard_001 | 1 | 1 | 0 | - | - | 2613 | 11869 | 36.0 |
| qwen3.8-27b-thinking | hard_002 | 1 | 1 | UNSOLVABLE | - | - | 2590 | 8326 | 27.4 |
| qwen3.8-27b-thinking | hard_003 | 1 | 1 | 0 | - | - | 2591 | 3114 | 8.8 |
| qwen3.8-27b-thinking | hard_004 | 1 | 1 | 0 | - | - | 2575 | 5564 | 15.7 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| qwen3.8-27b-thinking | easy_001 | 1 | 2.5 | 2.7 |
| qwen3.8-27b-thinking | easy_002 | 1 | 12.6 | 12.6 |
| qwen3.8-27b-thinking | easy_003 | 2 | 3.7 | 3.9 |
| qwen3.8-27b-thinking | medium_001 | 1 | 6.3 | 6.4 |
| qwen3.8-27b-thinking | medium_002 | 1 | 6.0 | 6.1 |
| qwen3.8-27b-thinking | medium_004 | 1 | 2.4 | 2.4 |
| qwen3.8-27b-thinking | hard_001 | 1 | 36.0 | 36.2 |
| qwen3.8-27b-thinking | hard_002 | 1 | 27.4 | 27.4 |
| qwen3.8-27b-thinking | hard_003 | 1 | 8.8 | 9.0 |
| qwen3.8-27b-thinking | hard_004 | 1 | 15.7 | 15.8 |
