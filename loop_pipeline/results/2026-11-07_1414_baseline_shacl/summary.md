# Experiment 2026-11-07_1414_baseline_shacl

- **started**: 2026-11-07T14:14:07+03:00
- **wall-clock seconds**: 1963.3
- **finished**: 2026-11-07T14:46:50+03:00
- **max_rounds**: 5
- **temperature**: 0.7
- **feedback_mode**: raw
- **precheck**: False
- **prompt_version**: final_answer_v1
- **case_ids**: ['easy_001', 'easy_002', 'easy_003', 'hard_001', 'hard_002', 'hard_003', 'hard_004', 'medium_001', 'medium_002', 'medium_004']

## 1. Outcome per case (rN = rounds used)

| model | easy_001 (solv) | easy_002 (unsolv) | easy_003 (solv) | medium_001 (solv) | medium_002 (solv) | medium_004 (unsolv) | hard_001 (solv) | hard_002 (unsolv) | hard_003 (solv) | hard_004 (solv) |
|---|---|---|---|---|---|---|---|---|---|---|
| ministral-3-14b | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | UNSOLVABLE wrong (r2) | solved (r1) | UNSOLVABLE ok (r2) | failed (r5) | UNSOLVABLE ok (r2) | UNSOLVABLE wrong (r5) | solved (r3) |
| maki-chat | solved (r1) | UNSOLVABLE ok (r2) | solved (r2) | solved (r1) | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | solved (r2) |
| qwen3.5-122b-thinking | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | solved (r1) | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | solved (r1) |
| qwen3.5-122b | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | solved (r1) | solved (r1) | UNSOLVABLE ok (r2) | solved (r2) | UNSOLVABLE ok (r2) | solved (r1) | solved (r2) |
| gemma4-12b | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | solved (r2) | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | solved (r2) |
| minicpm5-2b | solved (r1) | UNSOLVABLE ok (r2) | failed (r5) | solved (r2) | solved (r2) | UNSOLVABLE ok (r2) | failed (r5) | UNSOLVABLE ok (r2) | failed (r5) | solved (r1) |
| llama-3.3-70b | solved (r1) | failed (r5) | solved (r1) | failed (r5) | solved (r4) | failed (r5) | failed (r5) | failed (r5) | failed (r5) | failed (r5) |
| gemma4-26b-thinking | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | solved (r1) | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | solved (r1) |
| qwen3.6-36b | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | solved (r1) | solved (r2) | failed (r5) | failed (r5) | failed (r5) | solved (r2) | solved (r2) |
| qwen3.6-36b-thinking | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | solved (r1) | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | solved (r1) |
| qwen3.8-27b | solved (r1) | UNSOLVABLE ok (r2) | solved (r4) | solved (r1) | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | solved (r1) |
| qwen3.8-27b-short | solved (r1) | failed (r5) | solved (r2) | solved (r1) | solved (r1) | UNSOLVABLE ok (r2) | solved (r2) | UNSOLVABLE ok (r2) | solved (r1) | solved (r1) |
| qwen3.8-27b-thinking | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | solved (r1) | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | solved (r1) |
| qwen3.8-flash-next | solved (r2) | UNSOLVABLE ok (r2) | solved (r1) | solved (r2) | solved (r3) | UNSOLVABLE ok (r2) | failed (r5) | failed (r5) | failed (r5) | failed (r5) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ministral-3-14b | 4/7 | 3 | 3 | 1.5 | 3/3 | 2 | 23/24 | 29591 | 7449 | 201 | 174 | 17.4 | 7.2 |
| maki-chat | 7/7 | 0 | 5 | 1.3 | 3/3 | 0 | 15/15 | 53440 | 7581 | 190 | 172 | 17.2 | 11.4 |
| qwen3.5-122b-thinking | 7/7 | 0 | 7 | 1.0 | 3/3 | 0 | 13/13 | 100119 | 10390 | 1043 | 1027 | 102.7 | 79.0 |
| qwen3.5-122b | 7/7 | 0 | 5 | 1.3 | 3/3 | 0 | 15/15 | 64589 | 9185 | 1963 | 1942 | 194.2 | 129.5 |
| gemma4-12b | 7/7 | 0 | 5 | 1.3 | 3/3 | 0 | 15/15 | 24950 | 4687 | 550 | 531 | 53.1 | 35.4 |
| minicpm5-2b | 4/7 | 3 | 2 | 1.5 | 3/3 | 0 | 15/27 | 114077 | 9474 | 819 | 791 | 79.1 | 29.3 |
| llama-3.3-70b | 3/7 | 4 | 2 | 2.0 | 0/3 | 0 | 39/41 | 40772 | 10217 | 1549 | 1470 | 147.0 | 35.9 |
| gemma4-26b-thinking | 7/7 | 0 | 7 | 1.0 | 3/3 | 0 | 13/13 | 119945 | 11854 | 1048 | 1032 | 103.2 | 79.4 |
| qwen3.6-36b | 6/7 | 1 | 3 | 1.5 | 1/3 | 0 | 12/26 | 82727 | 12238 | 620 | 601 | 60.1 | 23.1 |
| qwen3.6-36b-thinking | 7/7 | 0 | 7 | 1.0 | 3/3 | 0 | 13/13 | 95223 | 9926 | 1357 | 1341 | 134.1 | 103.2 |
| qwen3.8-27b | 7/7 | 0 | 6 | 1.4 | 3/3 | 0 | 16/16 | 55820 | 7174 | 199 | 183 | 18.3 | 11.4 |
| qwen3.8-27b-short | 7/7 | 0 | 5 | 1.3 | 2/3 | 0 | 17/18 | 71606 | 9242 | 252 | 232 | 23.2 | 12.9 |
| qwen3.8-27b-thinking | 7/7 | 0 | 7 | 1.0 | 3/3 | 0 | 13/13 | 52219 | 6656 | 196 | 178 | 17.8 | 13.7 |
| qwen3.8-flash-next | 4/7 | 3 | 1 | 2.0 | 2/3 | 0 | 29/32 | 109925 | 9263 | 564 | 516 | 51.6 | 16.1 |

### Answer format and UNSOLVABLE confirmations

| model | rounds with final answer format | UNSOLVABLE confirmations asked | UNSOLVABLE withdrawn | withdrawn, then solved |
|---|---|---|---|---|
| ministral-3-14b | 23/24 | 7 | 3 | 1 |
| maki-chat | 15/15 | 3 | 0 | 0 |
| qwen3.5-122b-thinking | 13/13 | 3 | 0 | 0 |
| qwen3.5-122b | 15/15 | 3 | 0 | 0 |
| gemma4-12b | 15/15 | 5 | 2 | 2 |
| minicpm5-2b | 27/27 | 3 | 0 | 0 |
| llama-3.3-70b | 39/41 | 1 | 1 | 0 |
| gemma4-26b-thinking | 13/13 | 3 | 0 | 0 |
| qwen3.6-36b | 12/26 | 2 | 1 | 0 |
| qwen3.6-36b-thinking | 13/13 | 3 | 0 | 0 |
| qwen3.8-27b | 16/16 | 3 | 0 | 0 |
| qwen3.8-27b-short | 17/18 | 3 | 1 | 1 |
| qwen3.8-27b-thinking | 13/13 | 3 | 0 | 0 |
| qwen3.8-flash-next | 9/32 | 3 | 1 | 1 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| ministral-3-14b | easy_001 | 0 | - |
| ministral-3-14b | easy_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | easy_003 | 0 | - |
| ministral-3-14b | medium_001 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | medium_002 | 0 | - |
| ministral-3-14b | medium_004 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | hard_001 | 22 -> 12 (-5/+3) -> UNSOLVABLE? (-7/+0) -> 13 (-0/+8) -> 1 (-8/+1) | Rule 3 x20, Rule 7 x13, Topic Hierarchy Consistency x6 |
| ministral-3-14b | hard_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | hard_003 | 2 -> 2 (-2/+2) -> UNSOLVABLE? (-2/+0) -> 3 (-0/+2) -> UNSOLVABLE (-2/+0) | Rule 3 x3, Rule 4 x2, Shelf Consistency x1 |
| ministral-3-14b | hard_004 | UNSOLVABLE? -> 4 (-0/+1) -> 0 (-1/+0) | Topic Hierarchy Consistency x4 |
| maki-chat | easy_001 | 0 | - |
| maki-chat | easy_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| maki-chat | easy_003 | 1 -> 0 (-1/+0) | Rule 3 x1 |
| maki-chat | medium_001 | 0 | - |
| maki-chat | medium_002 | 0 | - |
| maki-chat | medium_004 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| maki-chat | hard_001 | 0 | - |
| maki-chat | hard_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| maki-chat | hard_003 | 0 | - |
| maki-chat | hard_004 | 4 -> 0 (-1/+0) | Topic Hierarchy Consistency x4 |
| qwen3.5-122b-thinking | easy_001 | 0 | - |
| qwen3.5-122b-thinking | easy_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.5-122b-thinking | easy_003 | 0 | - |
| qwen3.5-122b-thinking | medium_001 | 0 | - |
| qwen3.5-122b-thinking | medium_002 | 0 | - |
| qwen3.5-122b-thinking | medium_004 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.5-122b-thinking | hard_001 | 0 | - |
| qwen3.5-122b-thinking | hard_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.5-122b-thinking | hard_003 | 0 | - |
| qwen3.5-122b-thinking | hard_004 | 0 | - |
| qwen3.5-122b | easy_001 | 0 | - |
| qwen3.5-122b | easy_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.5-122b | easy_003 | 0 | - |
| qwen3.5-122b | medium_001 | 0 | - |
| qwen3.5-122b | medium_002 | 0 | - |
| qwen3.5-122b | medium_004 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.5-122b | hard_001 | 1 -> 0 (-1/+0) | Topic Hierarchy Consistency x1 |
| qwen3.5-122b | hard_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.5-122b | hard_003 | 0 | - |
| qwen3.5-122b | hard_004 | 4 -> 0 (-1/+0) | Topic Hierarchy Consistency x4 |
| gemma4-12b | easy_001 | 0 | - |
| gemma4-12b | easy_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| gemma4-12b | easy_003 | 0 | - |
| gemma4-12b | medium_001 | UNSOLVABLE? -> 0 (-0/+0) | - |
| gemma4-12b | medium_002 | 0 | - |
| gemma4-12b | medium_004 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| gemma4-12b | hard_001 | 0 | - |
| gemma4-12b | hard_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| gemma4-12b | hard_003 | 0 | - |
| gemma4-12b | hard_004 | UNSOLVABLE? -> 0 (-0/+0) | - |
| minicpm5-2b | easy_001 | 0 | - |
| minicpm5-2b | easy_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| minicpm5-2b | easy_003 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x5 |
| minicpm5-2b | medium_001 | 4 -> 0 (-2/+0) | Book Consistency x2, Shelf Consistency x2 |
| minicpm5-2b | medium_002 | 1 -> 0 (-1/+0) | Turtle syntax x1 |
| minicpm5-2b | medium_004 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| minicpm5-2b | hard_001 | 1 -> 25 (-1/+14) -> 1 (-13/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Book Consistency x12, Topic Hierarchy Consistency x11, Rule 7 x5 |
| minicpm5-2b | hard_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| minicpm5-2b | hard_003 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x5 |
| minicpm5-2b | hard_004 | 0 | - |
| llama-3.3-70b | easy_001 | 0 | - |
| llama-3.3-70b | easy_002 | 1 -> 1 (-1/+1) -> UNSOLVABLE? (-1/+0) -> 1 (-0/+1) -> 1 (-0/+0) | Rule 3 x3, Turtle syntax x1 |
| llama-3.3-70b | easy_003 | 0 | - |
| llama-3.3-70b | medium_001 | 1 -> 2 (-1/+1) -> 1 (-1/+1) -> 2 (-1/+1) -> 2 (-0/+0) | Rule 3 x6, Rule 4 x2 |
| llama-3.3-70b | medium_002 | 13 -> 2 (-2/+0) -> 1 (-1/+1) -> 0 (-1/+0) | Rule 3 x8, Rule 7 x6, Rule 4 x1 |
| llama-3.3-70b | medium_004 | 21 -> 20 (-1/+0) -> 20 (-0/+0) -> 20 (-0/+0) -> 20 (-0/+0) | Shelf Consistency x35, Rule 4 x20, Rule 7 x16 |
| llama-3.3-70b | hard_001 | 27 -> 27 (-4/+3) -> 26 (-1/+0) -> 25 (-2/+2) -> 25 (-0/+0) | Shelf Consistency x38, Rule 4 x21, Rule 7 x17 |
| llama-3.3-70b | hard_002 | 6 -> 11 (-2/+6) -> 3 (-7/+2) -> 13 (-2/+7) -> 6 (-6/+2) | Rule 3 x12, Topic Hierarchy Consistency x9, Shelf Consistency x6 |
| llama-3.3-70b | hard_003 | 4 -> 1 (-3/+1) -> 1 (-1/+1) -> 3 (-0/+1) -> 2 (-1/+0) | Rule 4 x5, Rule 3 x4, Topic Hierarchy Consistency x2 |
| llama-3.3-70b | hard_004 | 29 -> 6 (-3/+3) -> 4 (-3/+1) -> 5 (-0/+1) -> 3 (-2/+0) | Rule 3 x22, Book Consistency x10, Rule 4 x7 |
| gemma4-26b-thinking | easy_001 | 0 | - |
| gemma4-26b-thinking | easy_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| gemma4-26b-thinking | easy_003 | 0 | - |
| gemma4-26b-thinking | medium_001 | 0 | - |
| gemma4-26b-thinking | medium_002 | 0 | - |
| gemma4-26b-thinking | medium_004 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| gemma4-26b-thinking | hard_001 | 0 | - |
| gemma4-26b-thinking | hard_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| gemma4-26b-thinking | hard_003 | 0 | - |
| gemma4-26b-thinking | hard_004 | 0 | - |
| qwen3.6-36b | easy_001 | 0 | - |
| qwen3.6-36b | easy_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.6-36b | easy_003 | 0 | - |
| qwen3.6-36b | medium_001 | 0 | - |
| qwen3.6-36b | medium_002 | 1 -> 0 (-1/+0) | Shelf Consistency x1 |
| qwen3.6-36b | medium_004 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x5 |
| qwen3.6-36b | hard_001 | UNSOLVABLE? -> 1 (-0/+1) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x4 |
| qwen3.6-36b | hard_002 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x5 |
| qwen3.6-36b | hard_003 | 11 -> 0 (-3/+0) | Topic Hierarchy Consistency x6, Rule 3 x5 |
| qwen3.6-36b | hard_004 | 5 -> 0 (-2/+0) | Rule 3 x4, Rule 4 x1 |
| qwen3.6-36b-thinking | easy_001 | 0 | - |
| qwen3.6-36b-thinking | easy_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.6-36b-thinking | easy_003 | 0 | - |
| qwen3.6-36b-thinking | medium_001 | 0 | - |
| qwen3.6-36b-thinking | medium_002 | 0 | - |
| qwen3.6-36b-thinking | medium_004 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.6-36b-thinking | hard_001 | 0 | - |
| qwen3.6-36b-thinking | hard_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.6-36b-thinking | hard_003 | 0 | - |
| qwen3.6-36b-thinking | hard_004 | 0 | - |
| qwen3.8-27b | easy_001 | 0 | - |
| qwen3.8-27b | easy_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-27b | easy_003 | 1 -> 4 (-1/+2) -> 1 (-2/+1) -> 0 (-1/+0) | Rule 3 x5, Rule 4 x1 |
| qwen3.8-27b | medium_001 | 0 | - |
| qwen3.8-27b | medium_002 | 0 | - |
| qwen3.8-27b | medium_004 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-27b | hard_001 | 0 | - |
| qwen3.8-27b | hard_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-27b | hard_003 | 0 | - |
| qwen3.8-27b | hard_004 | 0 | - |
| qwen3.8-27b-short | easy_001 | 0 | - |
| qwen3.8-27b-short | easy_002 | 12 -> 4 (-8/+0) -> 4 (-0/+0) -> 4 (-0/+0) -> 1 (-2/+1) | Rule 3 x16, Book Consistency x8, Turtle syntax x1 |
| qwen3.8-27b-short | easy_003 | 3 -> 0 (-2/+0) | Rule 3 x3 |
| qwen3.8-27b-short | medium_001 | 0 | - |
| qwen3.8-27b-short | medium_002 | 0 | - |
| qwen3.8-27b-short | medium_004 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-27b-short | hard_001 | UNSOLVABLE? -> 0 (-0/+0) | - |
| qwen3.8-27b-short | hard_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-27b-short | hard_003 | 0 | - |
| qwen3.8-27b-short | hard_004 | 0 | - |
| qwen3.8-27b-thinking | easy_001 | 0 | - |
| qwen3.8-27b-thinking | easy_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-27b-thinking | easy_003 | 0 | - |
| qwen3.8-27b-thinking | medium_001 | 0 | - |
| qwen3.8-27b-thinking | medium_002 | 0 | - |
| qwen3.8-27b-thinking | medium_004 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-27b-thinking | hard_001 | 0 | - |
| qwen3.8-27b-thinking | hard_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-27b-thinking | hard_003 | 0 | - |
| qwen3.8-27b-thinking | hard_004 | 0 | - |
| qwen3.8-flash-next | easy_001 | UNSOLVABLE? -> 0 (-0/+0) | - |
| qwen3.8-flash-next | easy_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-flash-next | easy_003 | 0 | - |
| qwen3.8-flash-next | medium_001 | 2 -> 0 (-2/+0) | Book Consistency x1, Shelf Consistency x1 |
| qwen3.8-flash-next | medium_002 | 1 -> 2 (-1/+2) -> 0 (-2/+0) | Turtle syntax x1, Book Consistency x1, Shelf Consistency x1 |
| qwen3.8-flash-next | medium_004 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-flash-next | hard_001 | 8 -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) | Topic Hierarchy Consistency x30, Book Consistency x5, Shelf Consistency x5 |
| qwen3.8-flash-next | hard_002 | 8 -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) | Topic Hierarchy Consistency x30, Book Consistency x5, Shelf Consistency x5 |
| qwen3.8-flash-next | hard_003 | 8 -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) | Topic Hierarchy Consistency x30, Book Consistency x5, Shelf Consistency x5 |
| qwen3.8-flash-next | hard_004 | 8 -> 8 (-0/+0) -> 1 (-3/+1) -> 1 (-0/+0) -> 8 (-1/+3) | Topic Hierarchy Consistency x18, Book Consistency x3, Shelf Consistency x3 |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| ministral-3-14b | easy_001 | 1 | 1 | 0 | - | - | 2109 | 819 | 5.1 |
| ministral-3-14b | easy_002 | 1 | 1 | UNSOLVABLE? | - | - | 2115 | 944 | 5.3 |
| ministral-3-14b | easy_002 | 2 | 1 | UNSOLVABLE | none | none | 3111 | 1422 | 8.0 |
| ministral-3-14b | easy_003 | 1 | 1 | 0 | - | - | 2101 | 1052 | 5.9 |
| ministral-3-14b | medium_001 | 1 | 1 | UNSOLVABLE? | - | - | 2467 | 855 | 4.8 |
| ministral-3-14b | medium_001 | 2 | 1 | UNSOLVABLE | none | none | 3374 | 1396 | 7.8 |
| ministral-3-14b | medium_002 | 1 | 1 | 0 | - | - | 2467 | 1680 | 9.4 |
| ministral-3-14b | medium_004 | 1 | 1 | UNSOLVABLE? | - | - | 2470 | 517 | 3.2 |
| ministral-3-14b | medium_004 | 2 | 1 | UNSOLVABLE | none | none | 3039 | 589 | 3.6 |
| ministral-3-14b | hard_001 | 1 | 1 | 22 | - | - | 2644 | 883 | 5.0 |
| ministral-3-14b | hard_001 | 2 | 1 | 12 | Rule 3 @ S2, Rule 3 @ S5, Rule 4 @ S5, Rule 7 @ S5 (+1 more) | Rule 4 @ S3, Rule 6 @ B3, Shelf Consistency @ S3 | 10677 | 3838 | 22.8 |
| ministral-3-14b | hard_001 | 3 | 1 | UNSOLVABLE? | Rule 3 @ S1, Rule 3 @ S3, Rule 4 @ S3, Rule 6 @ B3 (+3 more) | none | 18190 | 266 | 2.1 |
| ministral-3-14b | hard_001 | 4 | 1 | 13 | none | Book Consistency @ http://example.org/problem#BookPresenceCheck, Rule 3 @ S1, Rule 3 @ S3, Rule 4 @ S3 (+4 more) | 18508 | 1883 | 11.7 |
| ministral-3-14b | hard_001 | 5 | 0 | 1 | Book Consistency @ http://example.org/problem#BookPresenceCheck, Rule 3 @ S1, Rule 3 @ S3, Rule 4 @ S3 (+4 more) | Turtle syntax @ - | 24338 | 320 | 2.5 |
| ministral-3-14b | hard_002 | 1 | 1 | UNSOLVABLE? | - | - | 2619 | 1054 | 6.2 |
| ministral-3-14b | hard_002 | 2 | 1 | UNSOLVABLE | none | none | 3724 | 1054 | 5.9 |
| ministral-3-14b | hard_003 | 1 | 1 | 2 | - | - | 2620 | 786 | 5.2 |
| ministral-3-14b | hard_003 | 2 | 1 | 2 | Rule 4 @ S4, Rule 4 @ S6 | Rule 3 @ S6, Shelf Consistency @ http://example.org/problem#ShelfPresenceCheck | 3957 | 1205 | 6.9 |
| ministral-3-14b | hard_003 | 3 | 1 | UNSOLVABLE? | Rule 3 @ S6, Shelf Consistency @ http://example.org/problem#ShelfPresenceCheck | none | 5852 | 1327 | 7.7 |
| ministral-3-14b | hard_003 | 4 | 1 | 3 | none | Book Consistency @ B8, Rule 3 @ S6 | 7231 | 1861 | 10.7 |
| ministral-3-14b | hard_003 | 5 | 1 | UNSOLVABLE | Book Consistency @ B8, Rule 3 @ S6 | none | 10123 | 375 | 2.5 |
| ministral-3-14b | hard_004 | 1 | 1 | UNSOLVABLE? | - | - | 2604 | 1746 | 9.9 |
| ministral-3-14b | hard_004 | 2 | 1 | 4 | none | Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | 4402 | 2631 | 14.9 |
| ministral-3-14b | hard_004 | 3 | 1 | 0 | Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 8443 | 1088 | 6.5 |
| maki-chat | easy_001 | 1 | 1 | 0 | - | - | 2170 | 1453 | 5.1 |
| maki-chat | easy_002 | 1 | 1 | UNSOLVABLE? | - | - | 2176 | 2265 | 7.7 |
| maki-chat | easy_002 | 2 | 1 | UNSOLVABLE | none | none | 4502 | 1550 | 5.4 |
| maki-chat | easy_003 | 1 | 1 | 1 | - | - | 2162 | 257 | 0.8 |
| maki-chat | easy_003 | 2 | 1 | 0 | Rule 3 @ S2 | none | 2830 | 595 | 1.9 |
| maki-chat | medium_001 | 1 | 1 | 0 | - | - | 2555 | 3456 | 10.7 |
| maki-chat | medium_002 | 1 | 1 | 0 | - | - | 2553 | 4873 | 15.4 |
| maki-chat | medium_004 | 1 | 1 | UNSOLVABLE? | - | - | 2557 | 714 | 2.5 |
| maki-chat | medium_004 | 2 | 1 | UNSOLVABLE | none | none | 3332 | 357 | 1.1 |
| maki-chat | hard_001 | 1 | 1 | 0 | - | - | 2729 | 8130 | 25.1 |
| maki-chat | hard_002 | 1 | 1 | UNSOLVABLE? | - | - | 2706 | 11773 | 40.2 |
| maki-chat | hard_002 | 2 | 1 | UNSOLVABLE | none | none | 14540 | 4109 | 14.3 |
| maki-chat | hard_003 | 1 | 1 | 0 | - | - | 2707 | 7192 | 20.8 |
| maki-chat | hard_004 | 1 | 1 | 4 | - | - | 2691 | 5986 | 18.6 |
| maki-chat | hard_004 | 2 | 1 | 0 | Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 10058 | 730 | 1.9 |
| qwen3.5-122b-thinking | easy_001 | 1 | 1 | 0 | - | - | 2168 | 1261 | 12.5 |
| qwen3.5-122b-thinking | easy_002 | 1 | 1 | UNSOLVABLE? | - | - | 2174 | 4195 | 40.2 |
| qwen3.5-122b-thinking | easy_002 | 2 | 1 | UNSOLVABLE | none | none | 2769 | 1466 | 14.8 |
| qwen3.5-122b-thinking | easy_003 | 1 | 1 | 0 | - | - | 2160 | 4562 | 43.7 |
| qwen3.5-122b-thinking | medium_001 | 1 | 1 | 0 | - | - | 2553 | 4664 | 44.5 |
| qwen3.5-122b-thinking | medium_002 | 1 | 1 | 0 | - | - | 2551 | 9308 | 89.2 |
| qwen3.5-122b-thinking | medium_004 | 1 | 1 | UNSOLVABLE? | - | - | 2555 | 5776 | 56.0 |
| qwen3.5-122b-thinking | medium_004 | 2 | 1 | UNSOLVABLE | none | none | 3087 | 864 | 8.6 |
| qwen3.5-122b-thinking | hard_001 | 1 | 1 | 0 | - | - | 2727 | 15249 | 147.1 |
| qwen3.5-122b-thinking | hard_002 | 1 | 1 | UNSOLVABLE? | - | - | 2704 | 18665 | 197.2 |
| qwen3.5-122b-thinking | hard_002 | 2 | 1 | UNSOLVABLE | none | none | 4114 | 10400 | 106.4 |
| qwen3.5-122b-thinking | hard_003 | 1 | 1 | 0 | - | - | 2705 | 10526 | 108.6 |
| qwen3.5-122b-thinking | hard_004 | 1 | 1 | 0 | - | - | 2689 | 13183 | 158.5 |
| qwen3.5-122b | easy_001 | 1 | 1 | 0 | - | - | 2170 | 1280 | 12.7 |
| qwen3.5-122b | easy_002 | 1 | 1 | UNSOLVABLE? | - | - | 2176 | 1902 | 18.1 |
| qwen3.5-122b | easy_002 | 2 | 1 | UNSOLVABLE | none | none | 4135 | 1035 | 10.2 |
| qwen3.5-122b | easy_003 | 1 | 1 | 0 | - | - | 2162 | 757 | 7.5 |
| qwen3.5-122b | medium_001 | 1 | 1 | 0 | - | - | 2555 | 6747 | 64.4 |
| qwen3.5-122b | medium_002 | 1 | 1 | 0 | - | - | 2553 | 6943 | 65.9 |
| qwen3.5-122b | medium_004 | 1 | 1 | UNSOLVABLE? | - | - | 2557 | 1014 | 10.0 |
| qwen3.5-122b | medium_004 | 2 | 1 | UNSOLVABLE | none | none | 3627 | 358 | 3.7 |
| qwen3.5-122b | hard_001 | 1 | 1 | 1 | - | - | 2729 | 7977 | 76.4 |
| qwen3.5-122b | hard_001 | 2 | 1 | 0 | Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 11112 | 1191 | 12.7 |
| qwen3.5-122b | hard_002 | 1 | 1 | UNSOLVABLE? | - | - | 2706 | 10822 | 731.4 |
| qwen3.5-122b | hard_002 | 2 | 1 | UNSOLVABLE | none | none | 13585 | 2691 | 636.5 |
| qwen3.5-122b | hard_003 | 1 | 1 | 0 | - | - | 2707 | 9103 | 120.4 |
| qwen3.5-122b | hard_004 | 1 | 1 | 4 | - | - | 2691 | 11646 | 155.6 |
| qwen3.5-122b | hard_004 | 2 | 1 | 0 | Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 15714 | 1123 | 17.0 |
| gemma4-12b | easy_001 | 1 | 1 | 0 | - | - | 2184 | 856 | 17.9 |
| gemma4-12b | easy_002 | 1 | 1 | UNSOLVABLE? | - | - | 2190 | 962 | 19.8 |
| gemma4-12b | easy_002 | 2 | 1 | UNSOLVABLE | none | none | 3209 | 603 | 12.8 |
| gemma4-12b | easy_003 | 1 | 1 | 0 | - | - | 2176 | 782 | 16.4 |
| gemma4-12b | medium_001 | 1 | 1 | UNSOLVABLE? | - | - | 2548 | 1446 | 27.8 |
| gemma4-12b | medium_001 | 2 | 1 | 0 | none | none | 4051 | 1547 | 33.9 |
| gemma4-12b | medium_002 | 1 | 1 | 0 | - | - | 2546 | 1530 | 33.6 |
| gemma4-12b | medium_004 | 1 | 1 | UNSOLVABLE? | - | - | 2550 | 415 | 10.2 |
| gemma4-12b | medium_004 | 2 | 1 | UNSOLVABLE | none | none | 3022 | 300 | 6.6 |
| gemma4-12b | hard_001 | 1 | 1 | 0 | - | - | 2715 | 2930 | 59.4 |
| gemma4-12b | hard_002 | 1 | 1 | UNSOLVABLE? | - | - | 2693 | 1988 | 41.1 |
| gemma4-12b | hard_002 | 2 | 1 | UNSOLVABLE | none | none | 4738 | 895 | 19.6 |
| gemma4-12b | hard_003 | 1 | 1 | 0 | - | - | 2688 | 5972 | 129.9 |
| gemma4-12b | hard_004 | 1 | 1 | UNSOLVABLE? | - | - | 2678 | 2638 | 56.3 |
| gemma4-12b | hard_004 | 2 | 1 | 0 | none | none | 5373 | 2086 | 46.1 |
| minicpm5-2b | easy_001 | 1 | 1 | 0 | - | - | 2110 | 3335 | 23.9 |
| minicpm5-2b | easy_002 | 1 | 1 | UNSOLVABLE? | - | - | 2116 | 1343 | 7.5 |
| minicpm5-2b | easy_002 | 2 | 1 | UNSOLVABLE | none | none | 2278 | 742 | 5.4 |
| minicpm5-2b | easy_003 | 1 | 0 | 1 | - | - | 2102 | 2779 | 19.4 |
| minicpm5-2b | easy_003 | 2 | 0 | 1 | none | none | 2473 | 2315 | 14.0 |
| minicpm5-2b | easy_003 | 3 | 0 | 1 | none | none | 2844 | 211 | 1.6 |
| minicpm5-2b | easy_003 | 4 | 0 | 1 | none | none | 3215 | 211 | 1.6 |
| minicpm5-2b | easy_003 | 5 | 0 | 1 | none | none | 3586 | 211 | 1.6 |
| minicpm5-2b | medium_001 | 1 | 1 | 4 | - | - | 2489 | 5340 | 37.3 |
| minicpm5-2b | medium_001 | 2 | 1 | 0 | Book Consistency @ http://example.org/problem#BookPresenceCheck, Shelf Consistency @ http://example.org/problem#ShelfPresenceCheck | none | 4367 | 5752 | 41.1 |
| minicpm5-2b | medium_002 | 1 | 0 | 1 | - | - | 2487 | 3787 | 26.6 |
| minicpm5-2b | medium_002 | 2 | 1 | 0 | Turtle syntax @ - | none | 3170 | 4457 | 31.2 |
| minicpm5-2b | medium_004 | 1 | 1 | UNSOLVABLE? | - | - | 2491 | 801 | 4.0 |
| minicpm5-2b | medium_004 | 2 | 1 | UNSOLVABLE | none | none | 2618 | 670 | 4.8 |
| minicpm5-2b | hard_001 | 1 | 0 | 1 | - | - | 2653 | 10540 | 74.0 |
| minicpm5-2b | hard_001 | 2 | 1 | 25 | Turtle syntax @ - | Book Consistency @ B1, Book Consistency @ B10, Book Consistency @ B11, Book Consistency @ B12 (+10 more) | 4981 | 3398 | 23.8 |
| minicpm5-2b | hard_001 | 3 | 1 | 1 | Book Consistency @ B1, Book Consistency @ B10, Book Consistency @ B11, Book Consistency @ B12 (+9 more) | none | 15161 | 5934 | 44.8 |
| minicpm5-2b | hard_001 | 4 | 1 | 1 | none | none | 17546 | 1997 | 15.6 |
| minicpm5-2b | hard_001 | 5 | 1 | 1 | none | none | 19931 | 1997 | 16.0 |
| minicpm5-2b | hard_002 | 1 | 1 | UNSOLVABLE? | - | - | 2634 | 9632 | 66.7 |
| minicpm5-2b | hard_002 | 2 | 1 | UNSOLVABLE | none | none | 2702 | 15867 | 107.5 |
| minicpm5-2b | hard_003 | 1 | 0 | 1 | - | - | 2629 | 8163 | 54.0 |
| minicpm5-2b | hard_003 | 2 | 0 | 1 | none | none | 4836 | 5471 | 36.7 |
| minicpm5-2b | hard_003 | 3 | 0 | 1 | none | none | 7033 | 6069 | 42.5 |
| minicpm5-2b | hard_003 | 4 | 0 | 1 | none | none | 9231 | 2044 | 15.0 |
| minicpm5-2b | hard_003 | 5 | 0 | 1 | none | none | 11425 | 2044 | 15.0 |
| minicpm5-2b | hard_004 | 1 | 1 | 0 | - | - | 2618 | 8967 | 59.2 |
| llama-3.3-70b | easy_001 | 1 | 1 | 0 | - | - | 2054 | 550 | 28.3 |
| llama-3.3-70b | easy_002 | 1 | 1 | 1 | - | - | 2060 | 708 | 37.1 |
| llama-3.3-70b | easy_002 | 2 | 0 | 1 | Rule 3 @ S2 | Turtle syntax @ - | 3159 | 661 | 35.6 |
| llama-3.3-70b | easy_002 | 3 | 1 | UNSOLVABLE? | Turtle syntax @ - | none | 4006 | 269 | 12.7 |
| llama-3.3-70b | easy_002 | 4 | 1 | 1 | none | Rule 3 @ S2 | 4332 | 2014 | 104.0 |
| llama-3.3-70b | easy_002 | 5 | 1 | 1 | none | none | 6737 | 1955 | 107.4 |
| llama-3.3-70b | easy_003 | 1 | 1 | 0 | - | - | 2046 | 473 | 25.7 |
| llama-3.3-70b | medium_001 | 1 | 1 | 1 | - | - | 2427 | 1702 | 78.4 |
| llama-3.3-70b | medium_001 | 2 | 1 | 2 | Rule 4 @ S4 | Rule 3 @ S2 | 4425 | 1092 | 60.1 |
| llama-3.3-70b | medium_001 | 3 | 1 | 1 | Rule 3 @ S2 | Rule 4 @ S4 | 6219 | 814 | 45.9 |
| llama-3.3-70b | medium_001 | 4 | 1 | 2 | Rule 4 @ S4 | Rule 3 @ S2 | 7329 | 882 | 51.1 |
| llama-3.3-70b | medium_001 | 5 | 1 | 2 | none | none | 8913 | 859 | 49.6 |
| llama-3.3-70b | medium_002 | 1 | 1 | 13 | - | - | 2425 | 1284 | 69.5 |
| llama-3.3-70b | medium_002 | 2 | 1 | 2 | Rule 3 @ S3, Rule 4 @ S3 | none | 7605 | 885 | 49.2 |
| llama-3.3-70b | medium_002 | 3 | 0 | 1 | Rule 7 @ S3 | Turtle syntax @ - | 9116 | 1224 | 53.7 |
| llama-3.3-70b | medium_002 | 4 | 1 | 0 | Turtle syntax @ - | none | 10524 | 725 | 18.2 |
| llama-3.3-70b | medium_004 | 1 | 1 | 21 | - | - | 2429 | 1796 | 43.7 |
| llama-3.3-70b | medium_004 | 2 | 1 | 20 | Rule 7 @ S1 | none | 8891 | 863 | 23.1 |
| llama-3.3-70b | medium_004 | 3 | 1 | 20 | none | none | 14136 | 895 | 25.2 |
| llama-3.3-70b | medium_004 | 4 | 1 | 20 | none | none | 19413 | 915 | 25.8 |
| llama-3.3-70b | medium_004 | 5 | 1 | 20 | none | none | 24710 | 915 | 26.6 |
| llama-3.3-70b | hard_001 | 1 | 1 | 27 | - | - | 2597 | 1370 | 33.1 |
| llama-3.3-70b | hard_001 | 2 | 1 | 27 | Rule 3 @ S1, Rule 3 @ S3, Rule 4 @ S4, Shelf Consistency @ S4 | Rule 3 @ S5, Rule 7 @ S1, Rule 7 @ Series1 | 10091 | 928 | 25.1 |
| llama-3.3-70b | hard_001 | 3 | 1 | 26 | Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 17206 | 700 | 20.2 |
| llama-3.3-70b | hard_001 | 4 | 1 | 25 | Rule 4 @ S3, Shelf Consistency @ S3 | Rule 4 @ S4, Shelf Consistency @ S4 | 23804 | 844 | 24.5 |
| llama-3.3-70b | hard_001 | 5 | 1 | 25 | none | none | 30290 | 1051 | 30.4 |
| llama-3.3-70b | hard_002 | 1 | 1 | 6 | - | - | 2575 | 1271 | 30.7 |
| llama-3.3-70b | hard_002 | 2 | 1 | 11 | Rule 3 @ S5, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | Rule 3 @ S4, Rule 4 @ S4, Rule 5 @ B8, Rule 5 @ B9 (+2 more) | 5687 | 1415 | 35.5 |
| llama-3.3-70b | hard_002 | 3 | 1 | 3 | Rule 3 @ S4, Rule 4 @ S2, Rule 4 @ S4, Rule 5 @ B8 (+3 more) | Rule 3 @ S5, Rule 4 @ S1 | 10072 | 1058 | 27.1 |
| llama-3.3-70b | hard_002 | 4 | 1 | 13 | Rule 3 @ S5, Rule 4 @ S1 | Book Consistency @ B9, Book Consistency @ http://example.org/problem#BookPresenceCheck, Rule 1 @ B9, Rule 4 @ S3 (+3 more) | 12050 | 514 | 13.2 |
| llama-3.3-70b | hard_002 | 5 | 1 | 6 | Book Consistency @ B9, Book Consistency @ http://example.org/problem#BookPresenceCheck, Rule 1 @ B9, Rule 4 @ S3 (+2 more) | Rule 3 @ S1, Shelf Consistency @ S1 | 15931 | 1488 | 39.0 |
| llama-3.3-70b | hard_003 | 1 | 1 | 4 | - | - | 2576 | 1172 | 28.4 |
| llama-3.3-70b | hard_003 | 2 | 1 | 1 | Rule 4 @ S5, Rule 4 @ S6, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | Rule 4 @ S3 | 4874 | 858 | 21.3 |
| llama-3.3-70b | hard_003 | 3 | 1 | 1 | Rule 4 @ S3 | Rule 4 @ S5 | 6028 | 694 | 17.2 |
| llama-3.3-70b | hard_003 | 4 | 1 | 3 | none | Rule 3 @ S6 | 7018 | 670 | 16.7 |
| llama-3.3-70b | hard_003 | 5 | 1 | 2 | Rule 4 @ S5 | none | 8616 | 688 | 17.5 |
| llama-3.3-70b | hard_004 | 1 | 1 | 29 | - | - | 2560 | 1150 | 27.8 |
| llama-3.3-70b | hard_004 | 2 | 1 | 6 | Rule 1 @ S3, Rule 3 @ S1, Shelf Consistency @ S1 | Rule 4 @ S2, Rule 4 @ S3, Shelf Consistency @ http://example.org/problem#ShelfPresenceCheck | 12433 | 956 | 26.9 |
| llama-3.3-70b | hard_004 | 3 | 1 | 4 | Rule 4 @ S2, Shelf Consistency @ http://example.org/problem#ShelfPresenceCheck, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | Rule 4 @ S5 | 14963 | 848 | 22.3 |
| llama-3.3-70b | hard_004 | 4 | 1 | 5 | none | Rule 3 @ S4 | 16844 | 770 | 20.3 |
| llama-3.3-70b | hard_004 | 5 | 1 | 3 | Rule 3 @ S4, Rule 4 @ S3 | none | 18961 | 846 | 22.4 |
| gemma4-26b-thinking | easy_001 | 1 | 1 | 0 | - | - | 2183 | 7246 | 77.3 |
| gemma4-26b-thinking | easy_002 | 1 | 1 | UNSOLVABLE? | - | - | 2189 | 8222 | 101.3 |
| gemma4-26b-thinking | easy_002 | 2 | 1 | UNSOLVABLE | none | none | 2940 | 3035 | 32.3 |
| gemma4-26b-thinking | easy_003 | 1 | 1 | 0 | - | - | 2175 | 3180 | 31.0 |
| gemma4-26b-thinking | medium_001 | 1 | 1 | 0 | - | - | 2547 | 9185 | 108.4 |
| gemma4-26b-thinking | medium_002 | 1 | 1 | 0 | - | - | 2545 | 11006 | 143.5 |
| gemma4-26b-thinking | medium_004 | 1 | 1 | UNSOLVABLE? | - | - | 2549 | 1921 | 18.1 |
| gemma4-26b-thinking | medium_004 | 2 | 1 | UNSOLVABLE | none | none | 2844 | 2922 | 29.9 |
| gemma4-26b-thinking | hard_001 | 1 | 1 | 0 | - | - | 2714 | 10789 | 64.3 |
| gemma4-26b-thinking | hard_002 | 1 | 1 | UNSOLVABLE? | - | - | 2692 | 22502 | 175.4 |
| gemma4-26b-thinking | hard_002 | 2 | 1 | UNSOLVABLE | none | none | 3415 | 18519 | 135.3 |
| gemma4-26b-thinking | hard_003 | 1 | 1 | 0 | - | - | 2687 | 9701 | 50.2 |
| gemma4-26b-thinking | hard_004 | 1 | 1 | 0 | - | - | 2677 | 11717 | 65.0 |
| qwen3.6-36b | easy_001 | 1 | 1 | 0 | - | - | 2170 | 1971 | 18.9 |
| qwen3.6-36b | easy_002 | 1 | 1 | UNSOLVABLE? | - | - | 2176 | 1568 | 15.1 |
| qwen3.6-36b | easy_002 | 2 | 1 | UNSOLVABLE | none | none | 3801 | 1176 | 11.5 |
| qwen3.6-36b | easy_003 | 1 | 1 | 0 | - | - | 2162 | 1202 | 11.6 |
| qwen3.6-36b | medium_001 | 1 | 1 | 0 | - | - | 2555 | 3885 | 37.5 |
| qwen3.6-36b | medium_002 | 1 | 1 | 1 | - | - | 2553 | 7002 | 68.7 |
| qwen3.6-36b | medium_002 | 2 | 1 | 0 | Shelf Consistency @ S1 | none | 9897 | 1316 | 13.3 |
| qwen3.6-36b | medium_004 | 1 | 0 | 1 | - | - | 2557 | 1170 | 11.3 |
| qwen3.6-36b | medium_004 | 2 | 0 | 1 | none | none | 3922 | 441 | 2.9 |
| qwen3.6-36b | medium_004 | 3 | 0 | 1 | none | none | 4552 | 441 | 3.6 |
| qwen3.6-36b | medium_004 | 4 | 0 | 1 | none | none | 5182 | 732 | 4.8 |
| qwen3.6-36b | medium_004 | 5 | 0 | 1 | none | none | 6105 | 426 | 2.8 |
| qwen3.6-36b | hard_001 | 1 | 1 | UNSOLVABLE? | - | - | 2729 | 11986 | 73.3 |
| qwen3.6-36b | hard_001 | 2 | 0 | 1 | none | Turtle syntax @ - | 14772 | 4908 | 32.2 |
| qwen3.6-36b | hard_001 | 3 | 0 | 1 | none | none | 19871 | 3551 | 22.5 |
| qwen3.6-36b | hard_001 | 4 | 0 | 1 | none | none | 23613 | 1811 | 11.6 |
| qwen3.6-36b | hard_001 | 5 | 0 | 1 | none | none | 25613 | 1827 | 12.1 |
| qwen3.6-36b | hard_002 | 1 | 0 | 1 | - | - | 2706 | 10835 | 65.3 |
| qwen3.6-36b | hard_002 | 2 | 0 | 1 | none | none | 13736 | 2354 | 15.0 |
| qwen3.6-36b | hard_002 | 3 | 0 | 1 | none | none | 16279 | 2390 | 16.4 |
| qwen3.6-36b | hard_002 | 4 | 0 | 1 | none | none | 18858 | 2390 | 16.5 |
| qwen3.6-36b | hard_002 | 5 | 0 | 1 | none | none | 21437 | 2390 | 16.5 |
| qwen3.6-36b | hard_003 | 1 | 1 | 11 | - | - | 2707 | 5421 | 36.3 |
| qwen3.6-36b | hard_003 | 2 | 1 | 0 | Rule 3 @ S5, Rule 3 @ S6, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 11805 | 2284 | 16.4 |
| qwen3.6-36b | hard_004 | 1 | 1 | 5 | - | - | 2691 | 6700 | 46.0 |
| qwen3.6-36b | hard_004 | 2 | 1 | 0 | Rule 3 @ S1, Rule 4 @ S1 | none | 11014 | 2550 | 18.4 |
| qwen3.6-36b-thinking | easy_001 | 1 | 1 | 0 | - | - | 2168 | 4486 | 42.9 |
| qwen3.6-36b-thinking | easy_002 | 1 | 1 | UNSOLVABLE? | - | - | 2174 | 4929 | 47.6 |
| qwen3.6-36b-thinking | easy_002 | 2 | 1 | UNSOLVABLE | none | none | 2568 | 2067 | 20.6 |
| qwen3.6-36b-thinking | easy_003 | 1 | 1 | 0 | - | - | 2160 | 3229 | 31.4 |
| qwen3.6-36b-thinking | medium_001 | 1 | 1 | 0 | - | - | 2553 | 8027 | 62.5 |
| qwen3.6-36b-thinking | medium_002 | 1 | 1 | 0 | - | - | 2551 | 6933 | 41.8 |
| qwen3.6-36b-thinking | medium_004 | 1 | 1 | UNSOLVABLE? | - | - | 2555 | 5184 | 34.5 |
| qwen3.6-36b-thinking | medium_004 | 2 | 1 | UNSOLVABLE | none | none | 2956 | 3591 | 22.5 |
| qwen3.6-36b-thinking | hard_001 | 1 | 1 | 0 | - | - | 2727 | 13308 | 81.5 |
| qwen3.6-36b-thinking | hard_002 | 1 | 1 | UNSOLVABLE? | - | - | 2704 | 16425 | 730.9 |
| qwen3.6-36b-thinking | hard_002 | 2 | 1 | UNSOLVABLE | none | none | 3310 | 8682 | 70.6 |
| qwen3.6-36b-thinking | hard_003 | 1 | 1 | 0 | - | - | 2705 | 10691 | 89.9 |
| qwen3.6-36b-thinking | hard_004 | 1 | 1 | 0 | - | - | 2689 | 7671 | 64.6 |
| qwen3.8-27b | easy_001 | 1 | 1 | 0 | - | - | 2170 | 1670 | 5.3 |
| qwen3.8-27b | easy_002 | 1 | 1 | UNSOLVABLE? | - | - | 2176 | 2546 | 10.0 |
| qwen3.8-27b | easy_002 | 2 | 1 | UNSOLVABLE | none | none | 4783 | 2156 | 8.4 |
| qwen3.8-27b | easy_003 | 1 | 1 | 1 | - | - | 2162 | 235 | 1.4 |
| qwen3.8-27b | easy_003 | 2 | 1 | 4 | Rule 3 @ S2 | Rule 3 @ S3, Rule 4 @ S3 | 2808 | 235 | 0.9 |
| qwen3.8-27b | easy_003 | 3 | 1 | 1 | Rule 3 @ S3, Rule 4 @ S3 | Rule 3 @ S2 | 4340 | 235 | 0.9 |
| qwen3.8-27b | easy_003 | 4 | 1 | 0 | Rule 3 @ S2 | none | 4986 | 1771 | 5.6 |
| qwen3.8-27b | medium_001 | 1 | 1 | 0 | - | - | 2555 | 3856 | 12.2 |
| qwen3.8-27b | medium_002 | 1 | 1 | 0 | - | - | 2553 | 4229 | 13.9 |
| qwen3.8-27b | medium_004 | 1 | 1 | UNSOLVABLE? | - | - | 2557 | 2090 | 6.7 |
| qwen3.8-27b | medium_004 | 2 | 1 | UNSOLVABLE | none | none | 4708 | 388 | 2.0 |
| qwen3.8-27b | hard_001 | 1 | 1 | 0 | - | - | 2729 | 10356 | 32.9 |
| qwen3.8-27b | hard_002 | 1 | 1 | UNSOLVABLE? | - | - | 2706 | 9560 | 31.1 |
| qwen3.8-27b | hard_002 | 2 | 1 | UNSOLVABLE | none | none | 12327 | 4394 | 15.0 |
| qwen3.8-27b | hard_003 | 1 | 1 | 0 | - | - | 2707 | 5812 | 16.9 |
| qwen3.8-27b | hard_004 | 1 | 1 | 0 | - | - | 2691 | 6287 | 19.9 |
| qwen3.8-27b-short | easy_001 | 1 | 1 | 0 | - | - | 2170 | 1432 | 4.4 |
| qwen3.8-27b-short | easy_002 | 1 | 1 | 12 | - | - | 2176 | 311 | 0.9 |
| qwen3.8-27b-short | easy_002 | 2 | 1 | 4 | Book Consistency @ B1, Book Consistency @ B2, Book Consistency @ B3, Book Consistency @ B4 (+4 more) | none | 6104 | 312 | 1.4 |
| qwen3.8-27b-short | easy_002 | 3 | 1 | 4 | none | none | 7808 | 312 | 1.0 |
| qwen3.8-27b-short | easy_002 | 4 | 1 | 4 | none | none | 9512 | 312 | 1.0 |
| qwen3.8-27b-short | easy_002 | 5 | 0 | 1 | Rule 3 @ S1, Rule 3 @ S3 | Turtle syntax @ - | 11216 | 6700 | 17.6 |
| qwen3.8-27b-short | easy_003 | 1 | 1 | 3 | - | - | 2162 | 235 | 0.9 |
| qwen3.8-27b-short | easy_003 | 2 | 1 | 0 | Rule 3 @ S2, Rule 3 @ S3 | none | 3463 | 789 | 2.7 |
| qwen3.8-27b-short | medium_001 | 1 | 1 | 0 | - | - | 2555 | 5648 | 17.3 |
| qwen3.8-27b-short | medium_002 | 1 | 1 | 0 | - | - | 2553 | 4635 | 15.1 |
| qwen3.8-27b-short | medium_004 | 1 | 1 | UNSOLVABLE? | - | - | 2557 | 1152 | 4.1 |
| qwen3.8-27b-short | medium_004 | 2 | 1 | UNSOLVABLE | none | none | 3770 | 728 | 2.7 |
| qwen3.8-27b-short | hard_001 | 1 | 1 | UNSOLVABLE? | - | - | 2729 | 10892 | 36.7 |
| qwen3.8-27b-short | hard_001 | 2 | 1 | 0 | none | none | 13682 | 5767 | 19.4 |
| qwen3.8-27b-short | hard_002 | 1 | 1 | UNSOLVABLE? | - | - | 2706 | 11417 | 38.3 |
| qwen3.8-27b-short | hard_002 | 2 | 1 | UNSOLVABLE | none | none | 14184 | 8106 | 28.6 |
| qwen3.8-27b-short | hard_003 | 1 | 1 | 0 | - | - | 2707 | 5180 | 15.6 |
| qwen3.8-27b-short | hard_004 | 1 | 1 | 0 | - | - | 2691 | 7678 | 24.7 |
| qwen3.8-27b-thinking | easy_001 | 1 | 1 | 0 | - | - | 2168 | 1584 | 4.8 |
| qwen3.8-27b-thinking | easy_002 | 1 | 1 | UNSOLVABLE? | - | - | 2174 | 4867 | 16.8 |
| qwen3.8-27b-thinking | easy_002 | 2 | 1 | UNSOLVABLE | none | none | 2809 | 3074 | 11.8 |
| qwen3.8-27b-thinking | easy_003 | 1 | 1 | 0 | - | - | 2160 | 1306 | 3.9 |
| qwen3.8-27b-thinking | medium_001 | 1 | 1 | 0 | - | - | 2553 | 2651 | 8.8 |
| qwen3.8-27b-thinking | medium_002 | 1 | 1 | 0 | - | - | 2551 | 2959 | 9.5 |
| qwen3.8-27b-thinking | medium_004 | 1 | 1 | UNSOLVABLE? | - | - | 2555 | 1154 | 3.9 |
| qwen3.8-27b-thinking | medium_004 | 2 | 1 | UNSOLVABLE | none | none | 2939 | 1045 | 3.7 |
| qwen3.8-27b-thinking | hard_001 | 1 | 1 | 0 | - | - | 2727 | 9428 | 29.4 |
| qwen3.8-27b-thinking | hard_002 | 1 | 1 | UNSOLVABLE? | - | - | 2704 | 11171 | 42.1 |
| qwen3.8-27b-thinking | hard_002 | 2 | 1 | UNSOLVABLE | none | none | 3579 | 4410 | 16.2 |
| qwen3.8-27b-thinking | hard_003 | 1 | 1 | 0 | - | - | 2705 | 4274 | 14.1 |
| qwen3.8-27b-thinking | hard_004 | 1 | 1 | 0 | - | - | 2689 | 4296 | 12.7 |
| qwen3.8-flash-next | easy_001 | 1 | 1 | UNSOLVABLE? | - | - | 2206 | 1083 | 5.4 |
| qwen3.8-flash-next | easy_001 | 2 | 1 | 0 | none | none | 2433 | 1078 | 4.8 |
| qwen3.8-flash-next | easy_002 | 1 | 1 | UNSOLVABLE? | - | - | 2212 | 2235 | 11.0 |
| qwen3.8-flash-next | easy_002 | 2 | 1 | UNSOLVABLE | none | none | 2495 | 1288 | 6.6 |
| qwen3.8-flash-next | easy_003 | 1 | 1 | 0 | - | - | 2198 | 1113 | 4.8 |
| qwen3.8-flash-next | medium_001 | 1 | 1 | 2 | - | - | 2591 | 4096 | 19.4 |
| qwen3.8-flash-next | medium_001 | 2 | 1 | 0 | Book Consistency @ http://example.org/problem#BookPresenceCheck, Shelf Consistency @ http://example.org/problem#ShelfPresenceCheck | none | 3281 | 3203 | 14.5 |
| qwen3.8-flash-next | medium_002 | 1 | 0 | 1 | - | - | 2589 | 4096 | 18.6 |
| qwen3.8-flash-next | medium_002 | 2 | 1 | 2 | Turtle syntax @ - | Book Consistency @ http://example.org/problem#BookPresenceCheck, Shelf Consistency @ http://example.org/problem#ShelfPresenceCheck | 3151 | 4096 | 19.7 |
| qwen3.8-flash-next | medium_002 | 3 | 1 | 0 | Book Consistency @ http://example.org/problem#BookPresenceCheck, Shelf Consistency @ http://example.org/problem#ShelfPresenceCheck | none | 3841 | 3918 | 17.1 |
| qwen3.8-flash-next | medium_004 | 1 | 1 | UNSOLVABLE? | - | - | 2593 | 899 | 4.3 |
| qwen3.8-flash-next | medium_004 | 2 | 1 | UNSOLVABLE | none | none | 2792 | 900 | 4.6 |
| qwen3.8-flash-next | hard_001 | 1 | 1 | 8 | - | - | 2765 | 4096 | 19.7 |
| qwen3.8-flash-next | hard_001 | 2 | 1 | 8 | none | none | 5416 | 4096 | 19.9 |
| qwen3.8-flash-next | hard_001 | 3 | 1 | 8 | none | none | 8067 | 4096 | 19.9 |
| qwen3.8-flash-next | hard_001 | 4 | 1 | 8 | none | none | 10718 | 4096 | 19.0 |
| qwen3.8-flash-next | hard_001 | 5 | 1 | 8 | none | none | 13369 | 4096 | 20.1 |
| qwen3.8-flash-next | hard_002 | 1 | 1 | 8 | - | - | 2742 | 4096 | 19.9 |
| qwen3.8-flash-next | hard_002 | 2 | 1 | 8 | none | none | 5389 | 4096 | 19.2 |
| qwen3.8-flash-next | hard_002 | 3 | 1 | 8 | none | none | 8036 | 4096 | 20.5 |
| qwen3.8-flash-next | hard_002 | 4 | 1 | 8 | none | none | 10683 | 4096 | 19.6 |
| qwen3.8-flash-next | hard_002 | 5 | 1 | 8 | none | none | 13330 | 4096 | 20.5 |
| qwen3.8-flash-next | hard_003 | 1 | 1 | 8 | - | - | 2743 | 4096 | 18.2 |
| qwen3.8-flash-next | hard_003 | 2 | 1 | 8 | none | none | 5393 | 4096 | 19.4 |
| qwen3.8-flash-next | hard_003 | 3 | 1 | 8 | none | none | 8043 | 4096 | 19.1 |
| qwen3.8-flash-next | hard_003 | 4 | 1 | 8 | none | none | 10693 | 4096 | 18.9 |
| qwen3.8-flash-next | hard_003 | 5 | 1 | 8 | none | none | 13343 | 4096 | 18.5 |
| qwen3.8-flash-next | hard_004 | 1 | 1 | 8 | - | - | 2727 | 4096 | 18.4 |
| qwen3.8-flash-next | hard_004 | 2 | 1 | 8 | none | none | 5374 | 4096 | 19.3 |
| qwen3.8-flash-next | hard_004 | 3 | 0 | 1 | Book Consistency @ http://example.org/problem#BookPresenceCheck, Shelf Consistency @ http://example.org/problem#ShelfPresenceCheck, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | Turtle syntax @ - | 8021 | 4096 | 18.4 |
| qwen3.8-flash-next | hard_004 | 4 | 0 | 1 | none | none | 8264 | 4096 | 17.5 |
| qwen3.8-flash-next | hard_004 | 5 | 1 | 8 | Turtle syntax @ - | Book Consistency @ http://example.org/problem#BookPresenceCheck, Shelf Consistency @ http://example.org/problem#ShelfPresenceCheck, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | 9006 | 4096 | 19.3 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| ministral-3-14b | easy_001 | 1 | 5.1 | 6.6 |
| ministral-3-14b | easy_002 | 2 | 13.3 | 13.3 |
| ministral-3-14b | easy_003 | 1 | 5.9 | 7.7 |
| ministral-3-14b | medium_001 | 2 | 12.6 | 12.6 |
| ministral-3-14b | medium_002 | 1 | 9.4 | 11.0 |
| ministral-3-14b | medium_004 | 2 | 6.8 | 8.3 |
| ministral-3-14b | hard_001 | 5 | 44.0 | 51.0 |
| ministral-3-14b | hard_002 | 2 | 12.1 | 13.7 |
| ministral-3-14b | hard_003 | 5 | 33.0 | 41.3 |
| ministral-3-14b | hard_004 | 3 | 31.4 | 35.4 |
| maki-chat | easy_001 | 1 | 5.1 | 8.0 |
| maki-chat | easy_002 | 2 | 13.1 | 13.1 |
| maki-chat | easy_003 | 2 | 2.7 | 5.4 |
| maki-chat | medium_001 | 1 | 10.7 | 12.6 |
| maki-chat | medium_002 | 1 | 15.4 | 17.1 |
| maki-chat | medium_004 | 2 | 3.6 | 3.6 |
| maki-chat | hard_001 | 1 | 25.1 | 27.3 |
| maki-chat | hard_002 | 2 | 54.5 | 54.5 |
| maki-chat | hard_003 | 1 | 20.8 | 24.1 |
| maki-chat | hard_004 | 2 | 20.5 | 24.8 |
| qwen3.5-122b-thinking | easy_001 | 1 | 12.5 | 13.9 |
| qwen3.5-122b-thinking | easy_002 | 2 | 55.1 | 56.1 |
| qwen3.5-122b-thinking | easy_003 | 1 | 43.7 | 44.9 |
| qwen3.5-122b-thinking | medium_001 | 1 | 44.5 | 48.6 |
| qwen3.5-122b-thinking | medium_002 | 1 | 89.2 | 90.9 |
| qwen3.5-122b-thinking | medium_004 | 2 | 64.6 | 64.6 |
| qwen3.5-122b-thinking | hard_001 | 1 | 147.1 | 149.3 |
| qwen3.5-122b-thinking | hard_002 | 2 | 303.6 | 303.6 |
| qwen3.5-122b-thinking | hard_003 | 1 | 108.6 | 110.7 |
| qwen3.5-122b-thinking | hard_004 | 1 | 158.5 | 160.5 |
| qwen3.5-122b | easy_001 | 1 | 12.7 | 15.1 |
| qwen3.5-122b | easy_002 | 2 | 28.3 | 28.3 |
| qwen3.5-122b | easy_003 | 1 | 7.5 | 9.0 |
| qwen3.5-122b | medium_001 | 1 | 64.4 | 66.0 |
| qwen3.5-122b | medium_002 | 1 | 65.9 | 69.9 |
| qwen3.5-122b | medium_004 | 2 | 13.7 | 13.7 |
| qwen3.5-122b | hard_001 | 2 | 89.1 | 93.5 |
| qwen3.5-122b | hard_002 | 2 | 1367.8 | 1367.9 |
| qwen3.5-122b | hard_003 | 1 | 120.4 | 122.6 |
| qwen3.5-122b | hard_004 | 2 | 172.6 | 177.2 |
| gemma4-12b | easy_001 | 1 | 17.9 | 19.2 |
| gemma4-12b | easy_002 | 2 | 32.5 | 33.2 |
| gemma4-12b | easy_003 | 1 | 16.4 | 17.6 |
| gemma4-12b | medium_001 | 2 | 61.8 | 63.4 |
| gemma4-12b | medium_002 | 1 | 33.6 | 35.2 |
| gemma4-12b | medium_004 | 2 | 16.8 | 19.7 |
| gemma4-12b | hard_001 | 1 | 59.4 | 61.4 |
| gemma4-12b | hard_002 | 2 | 60.7 | 60.7 |
| gemma4-12b | hard_003 | 1 | 129.9 | 132.0 |
| gemma4-12b | hard_004 | 2 | 102.4 | 107.0 |
| minicpm5-2b | easy_001 | 1 | 23.9 | 25.3 |
| minicpm5-2b | easy_002 | 2 | 12.9 | 13.7 |
| minicpm5-2b | easy_003 | 5 | 38.3 | 38.4 |
| minicpm5-2b | medium_001 | 2 | 78.4 | 82.1 |
| minicpm5-2b | medium_002 | 2 | 57.9 | 61.7 |
| minicpm5-2b | medium_004 | 2 | 8.8 | 8.8 |
| minicpm5-2b | hard_001 | 5 | 174.1 | 185.0 |
| minicpm5-2b | hard_002 | 2 | 174.2 | 174.2 |
| minicpm5-2b | hard_003 | 5 | 163.2 | 167.8 |
| minicpm5-2b | hard_004 | 1 | 59.2 | 61.7 |
| llama-3.3-70b | easy_001 | 1 | 28.3 | 29.6 |
| llama-3.3-70b | easy_002 | 5 | 296.7 | 301.6 |
| llama-3.3-70b | easy_003 | 1 | 25.7 | 26.9 |
| llama-3.3-70b | medium_001 | 5 | 285.1 | 293.5 |
| llama-3.3-70b | medium_002 | 4 | 190.6 | 198.6 |
| llama-3.3-70b | medium_004 | 5 | 144.4 | 154.0 |
| llama-3.3-70b | hard_001 | 5 | 133.3 | 145.8 |
| llama-3.3-70b | hard_002 | 5 | 145.6 | 156.9 |
| llama-3.3-70b | hard_003 | 5 | 101.0 | 111.8 |
| llama-3.3-70b | hard_004 | 5 | 119.7 | 129.8 |
| gemma4-26b-thinking | easy_001 | 1 | 77.3 | 78.7 |
| gemma4-26b-thinking | easy_002 | 2 | 133.7 | 133.7 |
| gemma4-26b-thinking | easy_003 | 1 | 31.0 | 32.2 |
| gemma4-26b-thinking | medium_001 | 1 | 108.4 | 110.1 |
| gemma4-26b-thinking | medium_002 | 1 | 143.5 | 146.8 |
| gemma4-26b-thinking | medium_004 | 2 | 48.0 | 48.1 |
| gemma4-26b-thinking | hard_001 | 1 | 64.3 | 66.5 |
| gemma4-26b-thinking | hard_002 | 2 | 310.7 | 310.7 |
| gemma4-26b-thinking | hard_003 | 1 | 50.2 | 52.3 |
| gemma4-26b-thinking | hard_004 | 1 | 65.0 | 68.5 |
| qwen3.6-36b | easy_001 | 1 | 18.9 | 20.2 |
| qwen3.6-36b | easy_002 | 2 | 26.7 | 26.7 |
| qwen3.6-36b | easy_003 | 1 | 11.6 | 13.6 |
| qwen3.6-36b | medium_001 | 1 | 37.5 | 39.2 |
| qwen3.6-36b | medium_002 | 2 | 82.0 | 85.4 |
| qwen3.6-36b | medium_004 | 5 | 25.4 | 27.4 |
| qwen3.6-36b | hard_001 | 5 | 151.7 | 151.8 |
| qwen3.6-36b | hard_002 | 5 | 129.6 | 129.9 |
| qwen3.6-36b | hard_003 | 2 | 52.7 | 57.5 |
| qwen3.6-36b | hard_004 | 2 | 64.4 | 68.5 |
| qwen3.6-36b-thinking | easy_001 | 1 | 42.9 | 44.8 |
| qwen3.6-36b-thinking | easy_002 | 2 | 68.3 | 70.3 |
| qwen3.6-36b-thinking | easy_003 | 1 | 31.4 | 32.6 |
| qwen3.6-36b-thinking | medium_001 | 1 | 62.5 | 64.2 |
| qwen3.6-36b-thinking | medium_002 | 1 | 41.8 | 43.4 |
| qwen3.6-36b-thinking | medium_004 | 2 | 57.0 | 57.0 |
| qwen3.6-36b-thinking | hard_001 | 1 | 81.5 | 83.5 |
| qwen3.6-36b-thinking | hard_002 | 2 | 801.4 | 802.2 |
| qwen3.6-36b-thinking | hard_003 | 1 | 89.9 | 92.0 |
| qwen3.6-36b-thinking | hard_004 | 1 | 64.6 | 66.6 |
| qwen3.8-27b | easy_001 | 1 | 5.3 | 6.5 |
| qwen3.8-27b | easy_002 | 2 | 18.4 | 18.4 |
| qwen3.8-27b | easy_003 | 4 | 8.8 | 13.5 |
| qwen3.8-27b | medium_001 | 1 | 12.2 | 14.0 |
| qwen3.8-27b | medium_002 | 1 | 13.9 | 15.7 |
| qwen3.8-27b | medium_004 | 2 | 8.7 | 8.8 |
| qwen3.8-27b | hard_001 | 1 | 32.9 | 35.0 |
| qwen3.8-27b | hard_002 | 2 | 46.2 | 46.2 |
| qwen3.8-27b | hard_003 | 1 | 16.9 | 19.3 |
| qwen3.8-27b | hard_004 | 1 | 19.9 | 21.8 |
| qwen3.8-27b-short | easy_001 | 1 | 4.4 | 5.6 |
| qwen3.8-27b-short | easy_002 | 5 | 22.0 | 27.7 |
| qwen3.8-27b-short | easy_003 | 2 | 3.6 | 6.0 |
| qwen3.8-27b-short | medium_001 | 1 | 17.3 | 18.9 |
| qwen3.8-27b-short | medium_002 | 1 | 15.1 | 16.7 |
| qwen3.8-27b-short | medium_004 | 2 | 6.8 | 6.9 |
| qwen3.8-27b-short | hard_001 | 2 | 56.1 | 58.3 |
| qwen3.8-27b-short | hard_002 | 2 | 66.9 | 66.9 |
| qwen3.8-27b-short | hard_003 | 1 | 15.6 | 17.7 |
| qwen3.8-27b-short | hard_004 | 1 | 24.7 | 26.8 |
| qwen3.8-27b-thinking | easy_001 | 1 | 4.8 | 6.1 |
| qwen3.8-27b-thinking | easy_002 | 2 | 28.6 | 28.6 |
| qwen3.8-27b-thinking | easy_003 | 1 | 3.9 | 5.9 |
| qwen3.8-27b-thinking | medium_001 | 1 | 8.8 | 10.5 |
| qwen3.8-27b-thinking | medium_002 | 1 | 9.5 | 11.2 |
| qwen3.8-27b-thinking | medium_004 | 2 | 7.7 | 9.5 |
| qwen3.8-27b-thinking | hard_001 | 1 | 29.4 | 31.6 |
| qwen3.8-27b-thinking | hard_002 | 2 | 58.4 | 59.1 |
| qwen3.8-27b-thinking | hard_003 | 1 | 14.1 | 16.3 |
| qwen3.8-27b-thinking | hard_004 | 1 | 12.7 | 16.6 |
| qwen3.8-flash-next | easy_001 | 2 | 10.3 | 11.6 |
| qwen3.8-flash-next | easy_002 | 2 | 17.6 | 17.6 |
| qwen3.8-flash-next | easy_003 | 1 | 4.8 | 6.0 |
| qwen3.8-flash-next | medium_001 | 2 | 34.0 | 37.0 |
| qwen3.8-flash-next | medium_002 | 3 | 55.5 | 58.6 |
| qwen3.8-flash-next | medium_004 | 2 | 8.9 | 8.9 |
| qwen3.8-flash-next | hard_001 | 5 | 98.6 | 110.6 |
| qwen3.8-flash-next | hard_002 | 5 | 99.8 | 110.1 |
| qwen3.8-flash-next | hard_003 | 5 | 94.2 | 105.7 |
| qwen3.8-flash-next | hard_004 | 5 | 92.9 | 98.3 |
