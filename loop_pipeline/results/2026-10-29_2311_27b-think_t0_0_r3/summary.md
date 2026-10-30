# Experiment 2026-10-29_2311_27b-think_t0_0_r3

- **note**: 27b-think T0.0 R3
- **wall-clock seconds**: 117.0
- **started**: 2026-10-29T23:11:51+01:00
- **finished**: 2026-10-29T23:13:48+01:00
- **max_rounds**: 3
- **temperature**: 0.0
- **feedback_mode**: detailed
- **precheck**: False
- **case_ids**: ['easy_001', 'easy_002', 'easy_003', 'medium_001', 'medium_002', 'medium_004', 'hard_001', 'hard_002', 'hard_003', 'hard_004']

## 1. Outcome per case (rN = rounds used)

| model | easy_001 (solv) | easy_002 (unsolv) | easy_003 (solv) | medium_001 (solv) | medium_002 (solv) | medium_004 (unsolv) | hard_001 (solv) | hard_002 (unsolv) | hard_003 (solv) | hard_004 (solv) |
|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-27b-thinking | solved (r1) | UNSOLVABLE ok (r1) | solved (r2) | solved (r1) | solved (r1) | UNSOLVABLE ok (r1) | solved (r1) | UNSOLVABLE ok (r1) | solved (r1) | solved (r2) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-27b-thinking | 7/7 | 0 | 5 | 1.3 | 3/3 | 0 | 12/12 | 37560 | 5597 | 117 | 116 | 11.6 | 9.6 |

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
| qwen3.8-27b-thinking | hard_004 | 1 -> 0 (-1/+0) | Given facts x1 |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-27b-thinking | easy_001 | 1 | 1 | 0 | - | - | 2054 | 930 | 2.9 |
| qwen3.8-27b-thinking | easy_002 | 1 | 1 | UNSOLVABLE | - | - | 2060 | 3243 | 10.5 |
| qwen3.8-27b-thinking | easy_003 | 1 | 1 | 2 | - | - | 2046 | 705 | 2.0 |
| qwen3.8-27b-thinking | easy_003 | 2 | 1 | 0 | Rule 3 @ S1, Rule 4 @ S1 | none | 2418 | 717 | 1.9 |
| qwen3.8-27b-thinking | medium_001 | 1 | 1 | 0 | - | - | 2439 | 3686 | 10.9 |
| qwen3.8-27b-thinking | medium_002 | 1 | 1 | 0 | - | - | 2437 | 2092 | 5.7 |
| qwen3.8-27b-thinking | medium_004 | 1 | 1 | UNSOLVABLE | - | - | 2441 | 834 | 2.5 |
| qwen3.8-27b-thinking | hard_001 | 1 | 1 | 0 | - | - | 2613 | 5880 | 17.5 |
| qwen3.8-27b-thinking | hard_002 | 1 | 1 | UNSOLVABLE | - | - | 2590 | 10212 | 35.3 |
| qwen3.8-27b-thinking | hard_003 | 1 | 1 | 0 | - | - | 2591 | 3826 | 10.9 |
| qwen3.8-27b-thinking | hard_004 | 1 | 1 | 1 | - | - | 2575 | 3826 | 11.2 |
| qwen3.8-27b-thinking | hard_004 | 2 | 1 | 0 | Given facts @ B8 | none | 3341 | 1609 | 4.2 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| qwen3.8-27b-thinking | easy_001 | 1 | 2.9 | 3.1 |
| qwen3.8-27b-thinking | easy_002 | 1 | 10.5 | 10.5 |
| qwen3.8-27b-thinking | easy_003 | 2 | 3.9 | 4.1 |
| qwen3.8-27b-thinking | medium_001 | 1 | 10.9 | 11.1 |
| qwen3.8-27b-thinking | medium_002 | 1 | 5.7 | 5.9 |
| qwen3.8-27b-thinking | medium_004 | 1 | 2.5 | 2.5 |
| qwen3.8-27b-thinking | hard_001 | 1 | 17.5 | 17.7 |
| qwen3.8-27b-thinking | hard_002 | 1 | 35.3 | 35.3 |
| qwen3.8-27b-thinking | hard_003 | 1 | 10.9 | 11.1 |
| qwen3.8-27b-thinking | hard_004 | 2 | 15.4 | 15.7 |
