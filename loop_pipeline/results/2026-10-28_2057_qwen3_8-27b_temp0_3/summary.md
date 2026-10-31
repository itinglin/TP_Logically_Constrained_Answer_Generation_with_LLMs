# Experiment 2026-10-28_2057_qwen3_8-27b_temp0_3

- **note**: Testing temperature 0.3
- **wall-clock seconds**: 142.7
- **started**: 2026-10-28T20:57:45+01:00
- **finished**: 2026-10-28T21:00:08+01:00
- **max_rounds**: 5
- **temperature**: 0.3
- **feedback_mode**: detailed
- **precheck**: False
- **case_ids**: ['easy_001', 'easy_002', 'easy_003', 'medium_001', 'medium_002', 'medium_004', 'hard_001', 'hard_002', 'hard_003', 'hard_004']

## 1. Outcome per case (rN = rounds used)

| model | easy_001 (solv) | easy_002 (unsolv) | easy_003 (solv) | medium_001 (solv) | medium_002 (solv) | medium_004 (unsolv) | hard_001 (solv) | hard_002 (unsolv) | hard_003 (solv) | hard_004 (solv) |
|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-27b | UNSOLVABLE wrong (r2) | UNSOLVABLE ok (r2) | UNSOLVABLE wrong (r2) | UNSOLVABLE wrong (r1) | solved (r1) | UNSOLVABLE ok (r1) | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | solved (r1) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-27b | 4/7 | 3 | 4 | 1.0 | 3/3 | 3 | 12/14 | 46700 | 6683 | 143 | 142 | 14.2 | 10.1 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| qwen3.8-27b | easy_001 | 2 -> UNSOLVABLE (-1/+0) | Rule 3 x2 |
| qwen3.8-27b | easy_002 | 1 -> UNSOLVABLE (-1/+0) | Turtle syntax x1 |
| qwen3.8-27b | easy_003 | 1 -> UNSOLVABLE (-1/+0) | Rule 3 x1 |
| qwen3.8-27b | medium_001 | UNSOLVABLE | - |
| qwen3.8-27b | medium_002 | 0 | - |
| qwen3.8-27b | medium_004 | UNSOLVABLE | - |
| qwen3.8-27b | hard_001 | 0 | - |
| qwen3.8-27b | hard_002 | 1 -> UNSOLVABLE (-1/+0) | Turtle syntax x1 |
| qwen3.8-27b | hard_003 | 0 | - |
| qwen3.8-27b | hard_004 | 0 | - |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-27b | easy_001 | 1 | 1 | 2 | - | - | 2056 | 250 | 0.8 |
| qwen3.8-27b | easy_001 | 2 | 1 | UNSOLVABLE | Rule 3 @ S3 | none | 2441 | 936 | 3.0 |
| qwen3.8-27b | easy_002 | 1 | 0 | 1 | - | - | 2062 | 2774 | 9.7 |
| qwen3.8-27b | easy_002 | 2 | 1 | UNSOLVABLE | Turtle syntax @ - | none | 4960 | 173 | 0.8 |
| qwen3.8-27b | easy_003 | 1 | 1 | 1 | - | - | 2048 | 235 | 0.7 |
| qwen3.8-27b | easy_003 | 2 | 1 | UNSOLVABLE | Rule 3 @ S2 | none | 2370 | 964 | 2.9 |
| qwen3.8-27b | medium_001 | 1 | 1 | UNSOLVABLE | - | - | 2441 | 2494 | 8.1 |
| qwen3.8-27b | medium_002 | 1 | 1 | 0 | - | - | 2439 | 5596 | 16.6 |
| qwen3.8-27b | medium_004 | 1 | 1 | UNSOLVABLE | - | - | 2443 | 190 | 0.8 |
| qwen3.8-27b | hard_001 | 1 | 1 | 0 | - | - | 2615 | 10301 | 29.9 |
| qwen3.8-27b | hard_002 | 1 | 0 | 1 | - | - | 2592 | 10510 | 32.5 |
| qwen3.8-27b | hard_002 | 2 | 1 | UNSOLVABLE | Turtle syntax @ - | none | 13226 | 330 | 1.1 |
| qwen3.8-27b | hard_003 | 1 | 1 | 0 | - | - | 2593 | 5289 | 15.5 |
| qwen3.8-27b | hard_004 | 1 | 1 | 0 | - | - | 2577 | 6658 | 19.2 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| qwen3.8-27b | easy_001 | 2 | 3.9 | 4.1 |
| qwen3.8-27b | easy_002 | 2 | 10.5 | 10.5 |
| qwen3.8-27b | easy_003 | 2 | 3.6 | 3.7 |
| qwen3.8-27b | medium_001 | 1 | 8.1 | 8.1 |
| qwen3.8-27b | medium_002 | 1 | 16.6 | 16.7 |
| qwen3.8-27b | medium_004 | 1 | 0.8 | 0.8 |
| qwen3.8-27b | hard_001 | 1 | 29.9 | 30.1 |
| qwen3.8-27b | hard_002 | 2 | 33.7 | 33.7 |
| qwen3.8-27b | hard_003 | 1 | 15.5 | 15.7 |
| qwen3.8-27b | hard_004 | 1 | 19.2 | 19.4 |
