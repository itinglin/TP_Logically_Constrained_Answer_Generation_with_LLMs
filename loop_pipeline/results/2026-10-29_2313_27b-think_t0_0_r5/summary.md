# Experiment 2026-10-29_2313_27b-think_t0_0_r5

- **note**: 27b-think T0.0 R5
- **wall-clock seconds**: 106.1
- **started**: 2026-10-29T23:13:48+01:00
- **finished**: 2026-10-29T23:15:34+01:00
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
| qwen3.8-27b-thinking | 7/7 | 0 | 6 | 1.1 | 3/3 | 0 | 11/11 | 33342 | 5419 | 106 | 105 | 10.5 | 9.5 |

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
| qwen3.8-27b-thinking | easy_001 | 1 | 1 | 0 | - | - | 2054 | 972 | 3.0 |
| qwen3.8-27b-thinking | easy_002 | 1 | 1 | UNSOLVABLE | - | - | 2060 | 2291 | 7.6 |
| qwen3.8-27b-thinking | easy_003 | 1 | 1 | 2 | - | - | 2046 | 705 | 2.0 |
| qwen3.8-27b-thinking | easy_003 | 2 | 1 | 0 | Rule 3 @ S1, Rule 4 @ S1 | none | 2418 | 648 | 1.9 |
| qwen3.8-27b-thinking | medium_001 | 1 | 1 | 0 | - | - | 2439 | 2233 | 6.5 |
| qwen3.8-27b-thinking | medium_002 | 1 | 1 | 0 | - | - | 2437 | 2092 | 6.0 |
| qwen3.8-27b-thinking | medium_004 | 1 | 1 | UNSOLVABLE | - | - | 2441 | 834 | 2.6 |
| qwen3.8-27b-thinking | hard_001 | 1 | 1 | 0 | - | - | 2613 | 5880 | 17.4 |
| qwen3.8-27b-thinking | hard_002 | 1 | 1 | UNSOLVABLE | - | - | 2590 | 10212 | 35.2 |
| qwen3.8-27b-thinking | hard_003 | 1 | 1 | 0 | - | - | 2591 | 3826 | 10.9 |
| qwen3.8-27b-thinking | hard_004 | 1 | 1 | 0 | - | - | 2575 | 3649 | 11.8 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| qwen3.8-27b-thinking | easy_001 | 1 | 3.0 | 3.2 |
| qwen3.8-27b-thinking | easy_002 | 1 | 7.6 | 7.6 |
| qwen3.8-27b-thinking | easy_003 | 2 | 3.8 | 4.0 |
| qwen3.8-27b-thinking | medium_001 | 1 | 6.5 | 6.7 |
| qwen3.8-27b-thinking | medium_002 | 1 | 6.0 | 6.2 |
| qwen3.8-27b-thinking | medium_004 | 1 | 2.6 | 2.6 |
| qwen3.8-27b-thinking | hard_001 | 1 | 17.4 | 17.6 |
| qwen3.8-27b-thinking | hard_002 | 1 | 35.2 | 35.2 |
| qwen3.8-27b-thinking | hard_003 | 1 | 10.9 | 11.1 |
| qwen3.8-27b-thinking | hard_004 | 1 | 11.8 | 11.9 |
