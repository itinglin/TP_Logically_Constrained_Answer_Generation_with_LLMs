# Experiment 2026-10-30_1502_qwen3_8-27b-thinking_temp0_3

- **note**: Temperature sensitivity: qwen3.8-27b-thinking temp 0.3
- **wall-clock seconds**: 140.8
- **started**: 2026-10-30T15:02:01+01:00
- **finished**: 2026-10-30T15:04:21+01:00
- **max_rounds**: 5
- **temperature**: 0.3
- **feedback_mode**: detailed
- **precheck**: False
- **case_ids**: ['easy_001', 'easy_002', 'easy_003', 'medium_001', 'medium_002', 'medium_004', 'hard_001', 'hard_002', 'hard_003', 'hard_004']

## 1. Outcome per case (rN = rounds used)

| model | easy_001 (solv) | easy_002 (unsolv) | easy_003 (solv) | medium_001 (solv) | medium_002 (solv) | medium_004 (unsolv) | hard_001 (solv) | hard_002 (unsolv) | hard_003 (solv) | hard_004 (solv) |
|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-27b-thinking | solved (r1) | UNSOLVABLE ok (r1) | solved (r1) | solved (r1) | solved (r1) | UNSOLVABLE ok (r1) | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | solved (r1) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-27b-thinking | 7/7 | 0 | 7 | 1.0 | 3/3 | 0 | 11/11 | 42397 | 6322 | 140 | 134 | 13.4 | 12.2 |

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
| qwen3.8-27b-thinking | hard_003 | 0 | - |
| qwen3.8-27b-thinking | hard_004 | 0 | - |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-27b-thinking | easy_001 | 1 | 1 | 0 | - | - | 2054 | 890 | 3.0 |
| qwen3.8-27b-thinking | easy_002 | 1 | 1 | UNSOLVABLE | - | - | 2060 | 2911 | 10.4 |
| qwen3.8-27b-thinking | easy_003 | 1 | 1 | 0 | - | - | 2046 | 830 | 2.2 |
| qwen3.8-27b-thinking | medium_001 | 1 | 1 | 0 | - | - | 2439 | 1897 | 5.7 |
| qwen3.8-27b-thinking | medium_002 | 1 | 1 | 0 | - | - | 2437 | 3829 | 10.5 |
| qwen3.8-27b-thinking | medium_004 | 1 | 1 | UNSOLVABLE | - | - | 2441 | 739 | 2.5 |
| qwen3.8-27b-thinking | hard_001 | 1 | 1 | 0 | - | - | 2613 | 10775 | 33.1 |
| qwen3.8-27b-thinking | hard_002 | 1 | 1 | 1 | - | - | 2590 | 3884 | 12.0 |
| qwen3.8-27b-thinking | hard_002 | 2 | 1 | UNSOLVABLE | Rule 4 @ S5 | none | 3302 | 9161 | 32.0 |
| qwen3.8-27b-thinking | hard_003 | 1 | 1 | 0 | - | - | 2591 | 3945 | 11.3 |
| qwen3.8-27b-thinking | hard_004 | 1 | 1 | 0 | - | - | 2575 | 3536 | 11.2 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| qwen3.8-27b-thinking | easy_001 | 1 | 3.0 | 4.4 |
| qwen3.8-27b-thinking | easy_002 | 1 | 10.4 | 10.4 |
| qwen3.8-27b-thinking | easy_003 | 1 | 2.2 | 2.6 |
| qwen3.8-27b-thinking | medium_001 | 1 | 5.7 | 6.4 |
| qwen3.8-27b-thinking | medium_002 | 1 | 10.5 | 11.1 |
| qwen3.8-27b-thinking | medium_004 | 1 | 2.5 | 2.5 |
| qwen3.8-27b-thinking | hard_001 | 1 | 33.1 | 34.0 |
| qwen3.8-27b-thinking | hard_002 | 2 | 44.0 | 44.8 |
| qwen3.8-27b-thinking | hard_003 | 1 | 11.3 | 12.0 |
| qwen3.8-27b-thinking | hard_004 | 1 | 11.2 | 12.0 |
