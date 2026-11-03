# Experiment 2026-11-02_1927_qwen3_5-122b-thinking_temp0_5

- **note**: Testing temperature 0.5
- **wall-clock seconds**: 1944.3
- **started**: 2026-11-02T19:27:25+01:00
- **finished**: 2026-11-02T19:59:49+01:00
- **max_rounds**: 5
- **temperature**: 0.5
- **feedback_mode**: detailed
- **precheck**: False
- **case_ids**: ['easy_001', 'easy_002', 'easy_003', 'medium_001', 'medium_002', 'medium_004', 'hard_001', 'hard_002', 'hard_003', 'hard_004']

## 1. Outcome per case (rN = rounds used)

| model | easy_001 (solv) | easy_002 (unsolv) | easy_003 (solv) | medium_001 (solv) | medium_002 (solv) | medium_004 (unsolv) | hard_001 (solv) | hard_002 (unsolv) | hard_003 (solv) | hard_004 (solv) |
|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.5-122b-thinking | solved (r1) | UNSOLVABLE ok (r1) | solved (r1) | solved (r1) | solved (r1) | UNSOLVABLE ok (r1) | solved (r1) | UNSOLVABLE ok (r1) | solved (r1) | solved (r2) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.5-122b-thinking | 7/7 | 0 | 6 | 1.1 | 3/3 | 0 | 11/11 | 86690 | 10375 | 1944 | 1943 | 194.3 | 176.6 |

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
| qwen3.5-122b-thinking | hard_004 | 8 -> 0 (-8/+0) | Given facts x8 |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| qwen3.5-122b-thinking | easy_001 | 1 | 1 | 0 | - | - | 2054 | 5343 | 78.5 |
| qwen3.5-122b-thinking | easy_002 | 1 | 1 | UNSOLVABLE | - | - | 2060 | 8371 | 125.4 |
| qwen3.5-122b-thinking | easy_003 | 1 | 1 | 0 | - | - | 2046 | 827 | 12.9 |
| qwen3.5-122b-thinking | medium_001 | 1 | 1 | 0 | - | - | 2439 | 9857 | 149.0 |
| qwen3.5-122b-thinking | medium_002 | 1 | 1 | 0 | - | - | 2437 | 8369 | 128.7 |
| qwen3.5-122b-thinking | medium_004 | 1 | 1 | UNSOLVABLE | - | - | 2441 | 5707 | 683.5 |
| qwen3.5-122b-thinking | hard_001 | 1 | 1 | 0 | - | - | 2613 | 12534 | 185.7 |
| qwen3.5-122b-thinking | hard_002 | 1 | 1 | UNSOLVABLE | - | - | 2590 | 12486 | 189.5 |
| qwen3.5-122b-thinking | hard_003 | 1 | 1 | 0 | - | - | 2591 | 12687 | 198.2 |
| qwen3.5-122b-thinking | hard_004 | 1 | 1 | 8 | - | - | 2575 | 8931 | 161.5 |
| qwen3.5-122b-thinking | hard_004 | 2 | 1 | 0 | Given facts @ B1, Given facts @ B2, Given facts @ B3, Given facts @ B4 (+4 more) | none | 3594 | 1578 | 30.0 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| qwen3.5-122b-thinking | easy_001 | 1 | 78.5 | 78.7 |
| qwen3.5-122b-thinking | easy_002 | 1 | 125.4 | 125.4 |
| qwen3.5-122b-thinking | easy_003 | 1 | 12.9 | 13.0 |
| qwen3.5-122b-thinking | medium_001 | 1 | 149.0 | 149.1 |
| qwen3.5-122b-thinking | medium_002 | 1 | 128.7 | 128.9 |
| qwen3.5-122b-thinking | medium_004 | 1 | 683.5 | 683.5 |
| qwen3.5-122b-thinking | hard_001 | 1 | 185.7 | 185.9 |
| qwen3.5-122b-thinking | hard_002 | 1 | 189.5 | 189.5 |
| qwen3.5-122b-thinking | hard_003 | 1 | 198.2 | 198.4 |
| qwen3.5-122b-thinking | hard_004 | 2 | 191.5 | 191.8 |
