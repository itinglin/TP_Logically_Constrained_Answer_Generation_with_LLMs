# Experiment 2026-10-29_2309_27b-think_t0_0_r1

- **note**: 27b-think T0.0 R1
- **wall-clock seconds**: 115.6
- **started**: 2026-10-29T23:09:55+01:00
- **finished**: 2026-10-29T23:11:50+01:00
- **max_rounds**: 1
- **temperature**: 0.0
- **feedback_mode**: detailed
- **precheck**: False
- **case_ids**: ['easy_001', 'easy_002', 'easy_003', 'medium_001', 'medium_002', 'medium_004', 'hard_001', 'hard_002', 'hard_003', 'hard_004']

## 1. Outcome per case (rN = rounds used)

| model | easy_001 (solv) | easy_002 (unsolv) | easy_003 (solv) | medium_001 (solv) | medium_002 (solv) | medium_004 (unsolv) | hard_001 (solv) | hard_002 (unsolv) | hard_003 (solv) | hard_004 (solv) |
|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-27b-thinking | solved (r1) | UNSOLVABLE ok (r1) | failed (r1) | solved (r1) | solved (r1) | UNSOLVABLE ok (r1) | solved (r1) | UNSOLVABLE ok (r1) | solved (r1) | solved (r1) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-27b-thinking | 6/7 | 1 | 6 | 1.0 | 3/3 | 0 | 10/10 | 32683 | 5653 | 116 | 114 | 11.4 | 11.4 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| qwen3.8-27b-thinking | easy_001 | 0 | - |
| qwen3.8-27b-thinking | easy_002 | UNSOLVABLE | - |
| qwen3.8-27b-thinking | easy_003 | 2 | Rule 3 x1, Rule 4 x1 |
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
| qwen3.8-27b-thinking | easy_001 | 1 | 1 | 0 | - | - | 2054 | 937 | 3.4 |
| qwen3.8-27b-thinking | easy_002 | 1 | 1 | UNSOLVABLE | - | - | 2060 | 2376 | 8.8 |
| qwen3.8-27b-thinking | easy_003 | 1 | 1 | 2 | - | - | 2046 | 686 | 2.3 |
| qwen3.8-27b-thinking | medium_001 | 1 | 1 | 0 | - | - | 2439 | 2091 | 7.2 |
| qwen3.8-27b-thinking | medium_002 | 1 | 1 | 0 | - | - | 2437 | 2291 | 7.8 |
| qwen3.8-27b-thinking | medium_004 | 1 | 1 | UNSOLVABLE | - | - | 2441 | 903 | 5.5 |
| qwen3.8-27b-thinking | hard_001 | 1 | 1 | 0 | - | - | 2613 | 7446 | 27.4 |
| qwen3.8-27b-thinking | hard_002 | 1 | 1 | UNSOLVABLE | - | - | 2590 | 9230 | 32.7 |
| qwen3.8-27b-thinking | hard_003 | 1 | 1 | 0 | - | - | 2591 | 3552 | 10.5 |
| qwen3.8-27b-thinking | hard_004 | 1 | 1 | 0 | - | - | 2575 | 3171 | 9.1 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| qwen3.8-27b-thinking | easy_001 | 1 | 3.4 | 3.6 |
| qwen3.8-27b-thinking | easy_002 | 1 | 8.8 | 8.8 |
| qwen3.8-27b-thinking | easy_003 | 1 | 2.3 | 2.4 |
| qwen3.8-27b-thinking | medium_001 | 1 | 7.2 | 7.3 |
| qwen3.8-27b-thinking | medium_002 | 1 | 7.8 | 7.9 |
| qwen3.8-27b-thinking | medium_004 | 1 | 5.5 | 5.5 |
| qwen3.8-27b-thinking | hard_001 | 1 | 27.4 | 27.5 |
| qwen3.8-27b-thinking | hard_002 | 1 | 32.7 | 32.7 |
| qwen3.8-27b-thinking | hard_003 | 1 | 10.5 | 10.7 |
| qwen3.8-27b-thinking | hard_004 | 1 | 9.1 | 9.2 |
