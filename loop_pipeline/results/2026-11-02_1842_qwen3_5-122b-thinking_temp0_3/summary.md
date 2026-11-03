# Experiment 2026-11-02_1842_qwen3_5-122b-thinking_temp0_3

- **note**: Testing temperature 0.3
- **wall-clock seconds**: 2669.2
- **started**: 2026-11-02T18:42:55+01:00
- **finished**: 2026-11-02T19:27:24+01:00
- **max_rounds**: 5
- **temperature**: 0.3
- **feedback_mode**: detailed
- **precheck**: False
- **case_ids**: ['easy_001', 'easy_002', 'easy_003', 'medium_001', 'medium_002', 'medium_004', 'hard_001', 'hard_002', 'hard_003', 'hard_004']

## 1. Outcome per case (rN = rounds used)

| model | easy_001 (solv) | easy_002 (unsolv) | easy_003 (solv) | medium_001 (solv) | medium_002 (solv) | medium_004 (unsolv) | hard_001 (solv) | hard_002 (unsolv) | hard_003 (solv) | hard_004 (solv) |
|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.5-122b-thinking | solved (r1) | UNSOLVABLE ok (r1) | solved (r1) | solved (r1) | solved (r1) | UNSOLVABLE ok (r1) | solved (r1) | UNSOLVABLE ok (r1) | solved (r1) | solved (r1) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.5-122b-thinking | 7/7 | 0 | 7 | 1.0 | 3/3 | 0 | 10/10 | 82079 | 10592 | 2669 | 2668 | 266.8 | 266.8 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| qwen3.5-122b-thinking | easy_001 | 0 | - |
| qwen3.5-122b-thinking | easy_002 | UNSOLVABLE | - |
| qwen3.5-122b-thinking | easy_003 | 0 | - |
| qwen3.5-122b-thinking | medium_001 | 0 | - |
| qwen3.5-122b-thinking | medium_002 | 0 | - |
| qwen3.5-122b-thinking | medium_004 | UNSOLVABLE | - |
| qwen3.5-122b-thinking | hard_001 | 0 | - |
| qwen3.5-122b-thinking | hard_002 | UNSOLVABLE | - |
| qwen3.5-122b-thinking | hard_003 | 0 | - |
| qwen3.5-122b-thinking | hard_004 | 0 | - |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| qwen3.5-122b-thinking | easy_001 | 1 | 1 | 0 | - | - | 2054 | 816 | 7.1 |
| qwen3.5-122b-thinking | easy_002 | 1 | 1 | UNSOLVABLE | - | - | 2060 | 6792 | 57.3 |
| qwen3.5-122b-thinking | easy_003 | 1 | 1 | 0 | - | - | 2046 | 1071 | 9.2 |
| qwen3.5-122b-thinking | medium_001 | 1 | 1 | 0 | - | - | 2439 | 8116 | 68.7 |
| qwen3.5-122b-thinking | medium_002 | 1 | 1 | 0 | - | - | 2437 | 10347 | 87.5 |
| qwen3.5-122b-thinking | medium_004 | 1 | 1 | UNSOLVABLE | - | - | 2441 | 5831 | 49.1 |
| qwen3.5-122b-thinking | hard_001 | 1 | 1 | 0 | - | - | 2613 | 12850 | 109.8 |
| qwen3.5-122b-thinking | hard_002 | 1 | 1 | UNSOLVABLE | - | - | 2590 | 11758 | 725.6 |
| qwen3.5-122b-thinking | hard_003 | 1 | 1 | 0 | - | - | 2591 | 9846 | 1341.9 |
| qwen3.5-122b-thinking | hard_004 | 1 | 1 | 0 | - | - | 2575 | 14652 | 211.8 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| qwen3.5-122b-thinking | easy_001 | 1 | 7.1 | 7.3 |
| qwen3.5-122b-thinking | easy_002 | 1 | 57.3 | 57.3 |
| qwen3.5-122b-thinking | easy_003 | 1 | 9.2 | 9.3 |
| qwen3.5-122b-thinking | medium_001 | 1 | 68.7 | 68.8 |
| qwen3.5-122b-thinking | medium_002 | 1 | 87.5 | 87.7 |
| qwen3.5-122b-thinking | medium_004 | 1 | 49.1 | 49.1 |
| qwen3.5-122b-thinking | hard_001 | 1 | 109.8 | 109.9 |
| qwen3.5-122b-thinking | hard_002 | 1 | 725.6 | 725.6 |
| qwen3.5-122b-thinking | hard_003 | 1 | 1341.9 | 1342.1 |
| qwen3.5-122b-thinking | hard_004 | 1 | 211.8 | 212.0 |
