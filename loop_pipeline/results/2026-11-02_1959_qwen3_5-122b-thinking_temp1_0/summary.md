# Experiment 2026-11-02_1959_qwen3_5-122b-thinking_temp1_0

- **note**: Testing temperature 1.0
- **wall-clock seconds**: 1532.9
- **started**: 2026-11-02T19:59:50+01:00
- **finished**: 2026-11-02T20:25:22+01:00
- **max_rounds**: 5
- **temperature**: 1.0
- **feedback_mode**: detailed
- **precheck**: False
- **case_ids**: ['easy_001', 'easy_002', 'easy_003', 'medium_001', 'medium_002', 'medium_004', 'hard_001', 'hard_002', 'hard_003', 'hard_004']

## 1. Outcome per case (rN = rounds used)

| model | easy_001 (solv) | easy_002 (unsolv) | easy_003 (solv) | medium_001 (solv) | medium_002 (solv) | medium_004 (unsolv) | hard_001 (solv) | hard_002 (unsolv) | hard_003 (solv) | hard_004 (solv) |
|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.5-122b-thinking | solved (r1) | UNSOLVABLE ok (r4) | solved (r1) | solved (r1) | solved (r1) | UNSOLVABLE ok (r1) | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | solved (r1) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.5-122b-thinking | 7/7 | 0 | 7 | 1.0 | 3/3 | 0 | 13/14 | 109585 | 10550 | 1533 | 1531 | 153.1 | 109.4 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| qwen3.5-122b-thinking | easy_001 | 0 | - |
| qwen3.5-122b-thinking | easy_002 | 8 -> 8 (-0/+0) -> 1 (-7/+0) -> UNSOLVABLE (-1/+0) | Rule 2 x17 |
| qwen3.5-122b-thinking | easy_003 | 0 | - |
| qwen3.5-122b-thinking | medium_001 | 0 | - |
| qwen3.5-122b-thinking | medium_002 | 0 | - |
| qwen3.5-122b-thinking | medium_004 | UNSOLVABLE | - |
| qwen3.5-122b-thinking | hard_001 | 0 | - |
| qwen3.5-122b-thinking | hard_002 | 1 -> UNSOLVABLE (-1/+0) | Turtle syntax x1 |
| qwen3.5-122b-thinking | hard_003 | 0 | - |
| qwen3.5-122b-thinking | hard_004 | 0 | - |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| qwen3.5-122b-thinking | easy_001 | 1 | 1 | 0 | - | - | 2054 | 3613 | 66.4 |
| qwen3.5-122b-thinking | easy_002 | 1 | 1 | 8 | - | - | 2060 | 1493 | 23.9 |
| qwen3.5-122b-thinking | easy_002 | 2 | 1 | 8 | none | none | 2686 | 2489 | 40.1 |
| qwen3.5-122b-thinking | easy_002 | 3 | 1 | 1 | Rule 2 @ B2, Rule 2 @ B3, Rule 2 @ B4, Rule 2 @ B5 (+3 more) | none | 3319 | 1293 | 21.2 |
| qwen3.5-122b-thinking | easy_002 | 4 | 1 | UNSOLVABLE | Rule 2 @ B1 | none | 3832 | 8109 | 118.5 |
| qwen3.5-122b-thinking | easy_003 | 1 | 1 | 0 | - | - | 2046 | 4940 | 71.9 |
| qwen3.5-122b-thinking | medium_001 | 1 | 1 | 0 | - | - | 2439 | 10302 | 151.1 |
| qwen3.5-122b-thinking | medium_002 | 1 | 1 | 0 | - | - | 2437 | 10663 | 158.8 |
| qwen3.5-122b-thinking | medium_004 | 1 | 1 | UNSOLVABLE | - | - | 2441 | 6407 | 97.8 |
| qwen3.5-122b-thinking | hard_001 | 1 | 1 | 0 | - | - | 2613 | 14751 | 222.9 |
| qwen3.5-122b-thinking | hard_002 | 1 | 0 | 1 | - | - | 2590 | 16289 | 195.6 |
| qwen3.5-122b-thinking | hard_002 | 2 | 1 | UNSOLVABLE | Turtle syntax @ - | none | 4431 | 5594 | 68.6 |
| qwen3.5-122b-thinking | hard_003 | 1 | 1 | 0 | - | - | 2591 | 11292 | 140.6 |
| qwen3.5-122b-thinking | hard_004 | 1 | 1 | 0 | - | - | 2575 | 12350 | 154.1 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| qwen3.5-122b-thinking | easy_001 | 1 | 66.4 | 66.6 |
| qwen3.5-122b-thinking | easy_002 | 4 | 203.7 | 204.1 |
| qwen3.5-122b-thinking | easy_003 | 1 | 71.9 | 72.0 |
| qwen3.5-122b-thinking | medium_001 | 1 | 151.1 | 151.2 |
| qwen3.5-122b-thinking | medium_002 | 1 | 158.8 | 158.9 |
| qwen3.5-122b-thinking | medium_004 | 1 | 97.8 | 97.8 |
| qwen3.5-122b-thinking | hard_001 | 1 | 222.9 | 223.1 |
| qwen3.5-122b-thinking | hard_002 | 2 | 264.2 | 264.2 |
| qwen3.5-122b-thinking | hard_003 | 1 | 140.6 | 140.8 |
| qwen3.5-122b-thinking | hard_004 | 1 | 154.1 | 154.3 |
