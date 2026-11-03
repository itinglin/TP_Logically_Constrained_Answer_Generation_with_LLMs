# Experiment 2026-11-01_2159_qwen3_5-122b-thinking_temp0_0

- **note**: Testing temperature 0.0
- **wall-clock seconds**: 3641.9
- **started**: 2026-11-01T21:59:39+01:00
- **finished**: 2026-11-01T23:00:21+01:00
- **max_rounds**: 5
- **temperature**: 0.0
- **feedback_mode**: detailed
- **precheck**: False
- **case_ids**: ['easy_001', 'easy_002', 'easy_003', 'medium_001', 'medium_002', 'medium_004', 'hard_001', 'hard_002', 'hard_003', 'hard_004']

## 1. Outcome per case (rN = rounds used)

| model | easy_001 (solv) | easy_002 (unsolv) | easy_003 (solv) | medium_001 (solv) | medium_002 (solv) | medium_004 (unsolv) | hard_001 (solv) | hard_002 (unsolv) | hard_003 (solv) | hard_004 (solv) |
|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.5-122b-thinking | solved (r1) | UNSOLVABLE ok (r1) | solved (r1) | solved (r1) | solved (r1) | UNSOLVABLE ok (r1) | solved (r2) | UNSOLVABLE ok (r1) | solved (r1) | solved (r2) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.5-122b-thinking | 7/7 | 0 | 5 | 1.3 | 3/3 | 0 | 12/12 | 93220 | 10349 | 3642 | 3640 | 364.0 | 303.4 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| qwen3.5-122b-thinking | easy_001 | 0 | - |
| qwen3.5-122b-thinking | easy_002 | UNSOLVABLE | - |
| qwen3.5-122b-thinking | easy_003 | 0 | - |
| qwen3.5-122b-thinking | medium_001 | 0 | - |
| qwen3.5-122b-thinking | medium_002 | 0 | - |
| qwen3.5-122b-thinking | medium_004 | UNSOLVABLE | - |
| qwen3.5-122b-thinking | hard_001 | 8 -> 0 (-8/+0) | Given facts x8 |
| qwen3.5-122b-thinking | hard_002 | UNSOLVABLE | - |
| qwen3.5-122b-thinking | hard_003 | 0 | - |
| qwen3.5-122b-thinking | hard_004 | 3 -> 0 (-3/+0) | Rule 9 x3 |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| qwen3.5-122b-thinking | easy_001 | 1 | 1 | 0 | - | - | 2054 | 888 | 9.5 |
| qwen3.5-122b-thinking | easy_002 | 1 | 1 | UNSOLVABLE | - | - | 2060 | 2793 | 26.9 |
| qwen3.5-122b-thinking | easy_003 | 1 | 1 | 0 | - | - | 2046 | 2795 | 27.8 |
| qwen3.5-122b-thinking | medium_001 | 1 | 1 | 0 | - | - | 2439 | 9612 | 93.1 |
| qwen3.5-122b-thinking | medium_002 | 1 | 1 | 0 | - | - | 2437 | 15111 | 149.0 |
| qwen3.5-122b-thinking | medium_004 | 1 | 1 | UNSOLVABLE | - | - | 2441 | 4292 | 43.4 |
| qwen3.5-122b-thinking | hard_001 | 1 | 1 | 8 | - | - | 2613 | 11578 | 748.0 |
| qwen3.5-122b-thinking | hard_001 | 2 | 1 | 0 | Given facts @ B10, Given facts @ B12, Given facts @ B3, Given facts @ B4 (+4 more) | none | 3736 | 2334 | 30.2 |
| qwen3.5-122b-thinking | hard_002 | 1 | 1 | UNSOLVABLE | - | - | 2590 | 21187 | 930.1 |
| qwen3.5-122b-thinking | hard_003 | 1 | 1 | 0 | - | - | 2591 | 10477 | 152.4 |
| qwen3.5-122b-thinking | hard_004 | 1 | 1 | 3 | - | - | 2575 | 10781 | 1406.9 |
| qwen3.5-122b-thinking | hard_004 | 2 | 1 | 0 | Rule 9 @ Genetics, Rule 9 @ InorganicChemistry, Rule 9 @ OrganicChemistry | none | 3391 | 1372 | 23.1 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| qwen3.5-122b-thinking | easy_001 | 1 | 9.5 | 9.7 |
| qwen3.5-122b-thinking | easy_002 | 1 | 26.9 | 26.9 |
| qwen3.5-122b-thinking | easy_003 | 1 | 27.8 | 27.9 |
| qwen3.5-122b-thinking | medium_001 | 1 | 93.1 | 93.3 |
| qwen3.5-122b-thinking | medium_002 | 1 | 149.0 | 149.2 |
| qwen3.5-122b-thinking | medium_004 | 1 | 43.4 | 43.4 |
| qwen3.5-122b-thinking | hard_001 | 2 | 778.2 | 778.6 |
| qwen3.5-122b-thinking | hard_002 | 1 | 930.1 | 930.1 |
| qwen3.5-122b-thinking | hard_003 | 1 | 152.4 | 152.6 |
| qwen3.5-122b-thinking | hard_004 | 2 | 1430.0 | 1430.3 |
