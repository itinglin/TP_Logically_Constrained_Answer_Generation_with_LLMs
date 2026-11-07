# Experiment 2026-11-07_1809_qwen3_6-36b-thinking_2

- **started**: 2026-11-07T18:09:48+03:00
- **wall-clock seconds**: 2439.2
- **finished**: 2026-11-07T18:50:43+03:00
- **max_rounds**: 5
- **temperature**: 0.7
- **feedback_mode**: minimal
- **precheck**: False
- **prompt_version**: final_answer_v1
- **case_ids**: ['easy_001', 'easy_002', 'easy_003', 'hard_001', 'hard_002', 'hard_003', 'hard_004', 'medium_001', 'medium_002', 'medium_004']

## 1. Outcome per case (rN = rounds used)

| model | easy_001 (solv) | easy_002 (unsolv) | easy_003 (solv) | medium_001 (solv) | medium_002 (solv) | medium_004 (unsolv) | hard_001 (solv) | hard_002 (unsolv) | hard_003 (solv) | hard_004 (solv) |
|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.6-36b-thinking | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | solved (r1) | solved (r1) | UNSOLVABLE ok (r2) | failed (r5) | UNSOLVABLE ok (r2) | solved (r1) | solved (r1) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.6-36b-thinking | 6/7 | 1 | 6 | 1.0 | 3/3 | 0 | 14/17 | 138763 | 11268 | 2439 | 2427 | 242.7 | 142.8 |

### Answer format and UNSOLVABLE confirmations

| model | rounds with final answer format | UNSOLVABLE confirmations asked | UNSOLVABLE withdrawn | withdrawn, then solved |
|---|---|---|---|---|
| qwen3.6-36b-thinking | 14/17 | 4 | 1 | 0 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| qwen3.6-36b-thinking | easy_001 | 0 | - |
| qwen3.6-36b-thinking | easy_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.6-36b-thinking | easy_003 | 0 | - |
| qwen3.6-36b-thinking | medium_001 | 0 | - |
| qwen3.6-36b-thinking | medium_002 | 0 | - |
| qwen3.6-36b-thinking | medium_004 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.6-36b-thinking | hard_001 | 1 -> 1 (-1/+1) -> UNSOLVABLE? (-1/+0) -> 1 (-0/+1) -> 1 (-0/+0) | Turtle syntax x3, Rule 7 x1 |
| qwen3.6-36b-thinking | hard_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.6-36b-thinking | hard_003 | 0 | - |
| qwen3.6-36b-thinking | hard_004 | 0 | - |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| qwen3.6-36b-thinking | easy_001 | 1 | 1 | 0 | - | - | 2168 | 3741 | 22.4 |
| qwen3.6-36b-thinking | easy_002 | 1 | 1 | UNSOLVABLE? | - | - | 2174 | 4835 | 29.0 |
| qwen3.6-36b-thinking | easy_002 | 2 | 1 | UNSOLVABLE | none | none | 2651 | 2115 | 12.8 |
| qwen3.6-36b-thinking | easy_003 | 1 | 1 | 0 | - | - | 2160 | 4419 | 28.4 |
| qwen3.6-36b-thinking | medium_001 | 1 | 1 | 0 | - | - | 2553 | 10228 | 62.6 |
| qwen3.6-36b-thinking | medium_002 | 1 | 1 | 0 | - | - | 2551 | 7675 | 46.8 |
| qwen3.6-36b-thinking | medium_004 | 1 | 1 | UNSOLVABLE? | - | - | 2555 | 3593 | 22.4 |
| qwen3.6-36b-thinking | medium_004 | 2 | 1 | UNSOLVABLE | none | none | 2995 | 3156 | 19.8 |
| qwen3.6-36b-thinking | hard_001 | 1 | 1 | 1 | - | - | 2727 | 13460 | 85.0 |
| qwen3.6-36b-thinking | hard_001 | 2 | 0 | 1 | Rule 7 @ S1 | Turtle syntax @ - | 3626 | 9027 | 59.0 |
| qwen3.6-36b-thinking | hard_001 | 3 | 1 | UNSOLVABLE? | Turtle syntax @ - | none | 4251 | 12529 | 1329.1 |
| qwen3.6-36b-thinking | hard_001 | 4 | 0 | 1 | none | Turtle syntax @ - | 5265 | 10314 | 108.7 |
| qwen3.6-36b-thinking | hard_001 | 5 | 0 | 1 | none | none | 5713 | 10758 | 126.5 |
| qwen3.6-36b-thinking | hard_002 | 1 | 1 | UNSOLVABLE? | - | - | 2704 | 13190 | 146.7 |
| qwen3.6-36b-thinking | hard_002 | 2 | 1 | UNSOLVABLE | none | none | 3312 | 10730 | 139.9 |
| qwen3.6-36b-thinking | hard_003 | 1 | 1 | 0 | - | - | 2705 | 9555 | 101.6 |
| qwen3.6-36b-thinking | hard_004 | 1 | 1 | 0 | - | - | 2689 | 9438 | 86.2 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| qwen3.6-36b-thinking | easy_001 | 1 | 22.4 | 23.8 |
| qwen3.6-36b-thinking | easy_002 | 2 | 41.8 | 41.8 |
| qwen3.6-36b-thinking | easy_003 | 1 | 28.4 | 29.6 |
| qwen3.6-36b-thinking | medium_001 | 1 | 62.6 | 64.3 |
| qwen3.6-36b-thinking | medium_002 | 1 | 46.8 | 48.5 |
| qwen3.6-36b-thinking | medium_004 | 2 | 42.2 | 42.2 |
| qwen3.6-36b-thinking | hard_001 | 5 | 1708.2 | 1710.4 |
| qwen3.6-36b-thinking | hard_002 | 2 | 286.6 | 286.6 |
| qwen3.6-36b-thinking | hard_003 | 1 | 101.6 | 103.8 |
| qwen3.6-36b-thinking | hard_004 | 1 | 86.2 | 88.2 |
