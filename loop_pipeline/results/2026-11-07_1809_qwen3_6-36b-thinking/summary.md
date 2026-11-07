# Experiment 2026-11-07_1809_qwen3_6-36b-thinking

- **started**: 2026-11-07T18:09:34+03:00
- **wall-clock seconds**: 1602.0
- **finished**: 2026-11-07T18:36:31+03:00
- **max_rounds**: 5
- **temperature**: 0.7
- **feedback_mode**: minimal
- **precheck**: False
- **prompt_version**: final_answer_v1
- **case_ids**: ['easy_001', 'easy_002', 'easy_003', 'hard_001', 'hard_002', 'hard_003', 'hard_004', 'medium_001', 'medium_002', 'medium_004']

## 1. Outcome per case (rN = rounds used)

| model | easy_001 (solv) | easy_002 (unsolv) | easy_003 (solv) | medium_001 (solv) | medium_002 (solv) | medium_004 (unsolv) | hard_001 (solv) | hard_002 (unsolv) | hard_003 (solv) | hard_004 (solv) |
|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.6-36b-thinking | solved (r1) | failed (r5) | solved (r2) | solved (r1) | solved (r1) | UNSOLVABLE ok (r2) | solved (r3) | UNSOLVABLE ok (r2) | solved (r1) | solved (r1) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.6-36b-thinking | 7/7 | 0 | 5 | 1.4 | 2/3 | 0 | 12/19 | 123638 | 9458 | 1602 | 1588 | 158.8 | 83.6 |

### Answer format and UNSOLVABLE confirmations

| model | rounds with final answer format | UNSOLVABLE confirmations asked | UNSOLVABLE withdrawn | withdrawn, then solved |
|---|---|---|---|---|
| qwen3.6-36b-thinking | 14/19 | 2 | 0 | 0 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| qwen3.6-36b-thinking | easy_001 | 0 | - |
| qwen3.6-36b-thinking | easy_002 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x5 |
| qwen3.6-36b-thinking | easy_003 | 6 -> 0 (-6/+0) | Rule 4 x3, Shelf Consistency x3 |
| qwen3.6-36b-thinking | medium_001 | 0 | - |
| qwen3.6-36b-thinking | medium_002 | 0 | - |
| qwen3.6-36b-thinking | medium_004 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.6-36b-thinking | hard_001 | 1 -> 1 (-0/+0) -> 0 (-1/+0) | Turtle syntax x2 |
| qwen3.6-36b-thinking | hard_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.6-36b-thinking | hard_003 | 0 | - |
| qwen3.6-36b-thinking | hard_004 | 0 | - |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| qwen3.6-36b-thinking | easy_001 | 1 | 1 | 0 | - | - | 2168 | 4279 | 23.8 |
| qwen3.6-36b-thinking | easy_002 | 1 | 0 | 1 | - | - | 2174 | 5722 | 34.0 |
| qwen3.6-36b-thinking | easy_002 | 2 | 0 | 1 | none | none | 2719 | 4033 | 24.2 |
| qwen3.6-36b-thinking | easy_002 | 3 | 0 | 1 | none | none | 3185 | 3520 | 22.9 |
| qwen3.6-36b-thinking | easy_002 | 4 | 0 | 1 | none | none | 3689 | 4084 | 27.0 |
| qwen3.6-36b-thinking | easy_002 | 5 | 0 | 1 | none | none | 4189 | 2313 | 618.6 |
| qwen3.6-36b-thinking | easy_003 | 1 | 1 | 6 | - | - | 2160 | 3084 | 24.1 |
| qwen3.6-36b-thinking | easy_003 | 2 | 1 | 0 | Rule 4 @ S1, Rule 4 @ S2, Rule 4 @ S3, Shelf Consistency @ S1 (+2 more) | none | 2874 | 3759 | 29.8 |
| qwen3.6-36b-thinking | medium_001 | 1 | 1 | 0 | - | - | 2553 | 6859 | 54.4 |
| qwen3.6-36b-thinking | medium_002 | 1 | 1 | 0 | - | - | 2551 | 8544 | 67.8 |
| qwen3.6-36b-thinking | medium_004 | 1 | 1 | UNSOLVABLE? | - | - | 2555 | 4323 | 34.8 |
| qwen3.6-36b-thinking | medium_004 | 2 | 1 | UNSOLVABLE | none | none | 3080 | 2862 | 23.3 |
| qwen3.6-36b-thinking | hard_001 | 1 | 0 | 1 | - | - | 2727 | 10360 | 85.3 |
| qwen3.6-36b-thinking | hard_001 | 2 | 0 | 1 | none | none | 3527 | 12287 | 105.4 |
| qwen3.6-36b-thinking | hard_001 | 3 | 1 | 0 | Turtle syntax @ - | none | 4327 | 7866 | 58.4 |
| qwen3.6-36b-thinking | hard_002 | 1 | 1 | UNSOLVABLE? | - | - | 2704 | 14854 | 130.0 |
| qwen3.6-36b-thinking | hard_002 | 2 | 1 | UNSOLVABLE | none | none | 3486 | 5620 | 49.6 |
| qwen3.6-36b-thinking | hard_003 | 1 | 1 | 0 | - | - | 2705 | 9826 | 87.3 |
| qwen3.6-36b-thinking | hard_004 | 1 | 1 | 0 | - | - | 2689 | 9443 | 87.1 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| qwen3.6-36b-thinking | easy_001 | 1 | 23.8 | 25.2 |
| qwen3.6-36b-thinking | easy_002 | 5 | 726.8 | 726.8 |
| qwen3.6-36b-thinking | easy_003 | 2 | 53.9 | 56.3 |
| qwen3.6-36b-thinking | medium_001 | 1 | 54.4 | 56.1 |
| qwen3.6-36b-thinking | medium_002 | 1 | 67.8 | 69.4 |
| qwen3.6-36b-thinking | medium_004 | 2 | 58.2 | 58.2 |
| qwen3.6-36b-thinking | hard_001 | 3 | 249.1 | 251.3 |
| qwen3.6-36b-thinking | hard_002 | 2 | 179.6 | 179.6 |
| qwen3.6-36b-thinking | hard_003 | 1 | 87.3 | 89.7 |
| qwen3.6-36b-thinking | hard_004 | 1 | 87.1 | 89.3 |
