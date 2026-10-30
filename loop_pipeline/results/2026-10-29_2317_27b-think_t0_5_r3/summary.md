# Experiment 2026-10-29_2317_27b-think_t0_5_r3

- **note**: 27b-think T0.5 R3
- **wall-clock seconds**: 120.2
- **started**: 2026-10-29T23:17:22+01:00
- **finished**: 2026-10-29T23:19:22+01:00
- **max_rounds**: 3
- **temperature**: 0.5
- **feedback_mode**: detailed
- **precheck**: False
- **case_ids**: ['easy_001', 'easy_002', 'easy_003', 'medium_001', 'medium_002', 'medium_004', 'hard_001', 'hard_002', 'hard_003', 'hard_004']

## 1. Outcome per case (rN = rounds used)

| model | easy_001 (solv) | easy_002 (unsolv) | easy_003 (solv) | medium_001 (solv) | medium_002 (solv) | medium_004 (unsolv) | hard_001 (solv) | hard_002 (unsolv) | hard_003 (solv) | hard_004 (solv) |
|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-27b-thinking | solved (r1) | UNSOLVABLE ok (r1) | solved (r1) | solved (r1) | solved (r1) | UNSOLVABLE ok (r1) | solved (r1) | UNSOLVABLE ok (r2) | solved (r2) | solved (r1) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-27b-thinking | 7/7 | 0 | 6 | 1.1 | 3/3 | 0 | 12/12 | 38076 | 5718 | 120 | 119 | 11.9 | 9.9 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| qwen3.8-27b-thinking | easy_001 | 0 | - |
| qwen3.8-27b-thinking | easy_002 | UNSOLVABLE | - |
| qwen3.8-27b-thinking | easy_003 | 0 | - |
| qwen3.8-27b-thinking | medium_001 | 0 | - |
| qwen3.8-27b-thinking | medium_002 | 0 | - |
| qwen3.8-27b-thinking | medium_004 | UNSOLVABLE | - |
| qwen3.8-27b-thinking | hard_001 | 0 | - |
| qwen3.8-27b-thinking | hard_002 | 1 -> UNSOLVABLE (-1/+0) | Rule 4 x1 |
| qwen3.8-27b-thinking | hard_003 | 1 -> 0 (-1/+0) | Rule 4 x1 |
| qwen3.8-27b-thinking | hard_004 | 0 | - |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-27b-thinking | easy_001 | 1 | 1 | 0 | - | - | 2054 | 813 | 2.6 |
| qwen3.8-27b-thinking | easy_002 | 1 | 1 | UNSOLVABLE | - | - | 2060 | 2443 | 8.3 |
| qwen3.8-27b-thinking | easy_003 | 1 | 1 | 0 | - | - | 2046 | 885 | 2.5 |
| qwen3.8-27b-thinking | medium_001 | 1 | 1 | 0 | - | - | 2439 | 2695 | 8.7 |
| qwen3.8-27b-thinking | medium_002 | 1 | 1 | 0 | - | - | 2437 | 2111 | 6.5 |
| qwen3.8-27b-thinking | medium_004 | 1 | 1 | UNSOLVABLE | - | - | 2441 | 812 | 2.6 |
| qwen3.8-27b-thinking | hard_001 | 1 | 1 | 0 | - | - | 2613 | 5570 | 17.2 |
| qwen3.8-27b-thinking | hard_002 | 1 | 1 | 1 | - | - | 2590 | 3634 | 10.8 |
| qwen3.8-27b-thinking | hard_002 | 2 | 1 | UNSOLVABLE | Rule 4 @ S2 | none | 3414 | 6980 | 23.5 |
| qwen3.8-27b-thinking | hard_003 | 1 | 1 | 1 | - | - | 2591 | 3474 | 10.0 |
| qwen3.8-27b-thinking | hard_003 | 2 | 1 | 0 | Rule 4 @ S1 | none | 3285 | 4108 | 12.3 |
| qwen3.8-27b-thinking | hard_004 | 1 | 1 | 0 | - | - | 2575 | 4551 | 13.7 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| qwen3.8-27b-thinking | easy_001 | 1 | 2.6 | 2.9 |
| qwen3.8-27b-thinking | easy_002 | 1 | 8.3 | 8.3 |
| qwen3.8-27b-thinking | easy_003 | 1 | 2.5 | 2.6 |
| qwen3.8-27b-thinking | medium_001 | 1 | 8.7 | 8.8 |
| qwen3.8-27b-thinking | medium_002 | 1 | 6.5 | 6.7 |
| qwen3.8-27b-thinking | medium_004 | 1 | 2.6 | 2.6 |
| qwen3.8-27b-thinking | hard_001 | 1 | 17.2 | 17.4 |
| qwen3.8-27b-thinking | hard_002 | 2 | 34.3 | 34.5 |
| qwen3.8-27b-thinking | hard_003 | 2 | 22.3 | 22.7 |
| qwen3.8-27b-thinking | hard_004 | 1 | 13.7 | 13.9 |
