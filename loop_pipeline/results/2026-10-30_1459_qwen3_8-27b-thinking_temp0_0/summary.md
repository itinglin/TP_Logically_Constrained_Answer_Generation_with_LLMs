# Experiment 2026-10-30_1459_qwen3_8-27b-thinking_temp0_0

- **note**: Temperature sensitivity: qwen3.8-27b-thinking temp 0.0
- **wall-clock seconds**: 118.4
- **started**: 2026-10-30T14:59:58+01:00
- **finished**: 2026-10-30T15:01:56+01:00
- **max_rounds**: 5
- **temperature**: 0.0
- **feedback_mode**: detailed
- **precheck**: False
- **case_ids**: ['easy_001', 'easy_002', 'easy_003', 'medium_001', 'medium_002', 'medium_004', 'hard_001', 'hard_002', 'hard_003', 'hard_004']

## 1. Outcome per case (rN = rounds used)

| model | easy_001 (solv) | easy_002 (unsolv) | easy_003 (solv) | medium_001 (solv) | medium_002 (solv) | medium_004 (unsolv) | hard_001 (solv) | hard_002 (unsolv) | hard_003 (solv) | hard_004 (solv) |
|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-27b-thinking | solved (r1) | UNSOLVABLE ok (r1) | solved (r1) | solved (r1) | solved (r1) | UNSOLVABLE ok (r1) | solved (r1) | UNSOLVABLE ok (r1) | solved (r1) | solved (r1) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-27b-thinking | 7/7 | 0 | 7 | 1.0 | 3/3 | 0 | 10/10 | 35784 | 5963 | 118 | 112 | 11.2 | 11.2 |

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
| qwen3.8-27b-thinking | hard_002 | UNSOLVABLE | - |
| qwen3.8-27b-thinking | hard_003 | 0 | - |
| qwen3.8-27b-thinking | hard_004 | 0 | - |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-27b-thinking | easy_001 | 1 | 1 | 0 | - | - | 2054 | 1002 | 3.5 |
| qwen3.8-27b-thinking | easy_002 | 1 | 1 | UNSOLVABLE | - | - | 2060 | 3730 | 12.1 |
| qwen3.8-27b-thinking | easy_003 | 1 | 1 | 0 | - | - | 2046 | 685 | 2.0 |
| qwen3.8-27b-thinking | medium_001 | 1 | 1 | 0 | - | - | 2439 | 2124 | 6.6 |
| qwen3.8-27b-thinking | medium_002 | 1 | 1 | 0 | - | - | 2437 | 3216 | 9.3 |
| qwen3.8-27b-thinking | medium_004 | 1 | 1 | UNSOLVABLE | - | - | 2441 | 765 | 2.2 |
| qwen3.8-27b-thinking | hard_001 | 1 | 1 | 0 | - | - | 2613 | 8157 | 25.5 |
| qwen3.8-27b-thinking | hard_002 | 1 | 1 | UNSOLVABLE | - | - | 2590 | 9218 | 30.6 |
| qwen3.8-27b-thinking | hard_003 | 1 | 1 | 0 | - | - | 2591 | 3716 | 10.7 |
| qwen3.8-27b-thinking | hard_004 | 1 | 1 | 0 | - | - | 2575 | 3171 | 8.9 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| qwen3.8-27b-thinking | easy_001 | 1 | 3.5 | 5.1 |
| qwen3.8-27b-thinking | easy_002 | 1 | 12.1 | 12.1 |
| qwen3.8-27b-thinking | easy_003 | 1 | 2.0 | 2.4 |
| qwen3.8-27b-thinking | medium_001 | 1 | 6.6 | 7.2 |
| qwen3.8-27b-thinking | medium_002 | 1 | 9.3 | 9.9 |
| qwen3.8-27b-thinking | medium_004 | 1 | 2.2 | 2.3 |
| qwen3.8-27b-thinking | hard_001 | 1 | 25.5 | 26.4 |
| qwen3.8-27b-thinking | hard_002 | 1 | 30.6 | 30.7 |
| qwen3.8-27b-thinking | hard_003 | 1 | 10.7 | 11.9 |
| qwen3.8-27b-thinking | hard_004 | 1 | 8.9 | 9.6 |
