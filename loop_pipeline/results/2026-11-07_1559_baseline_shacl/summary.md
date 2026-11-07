# Experiment 2026-11-07_1559_baseline_shacl

- **started**: 2026-11-07T15:59:55+03:00
- **wall-clock seconds**: 3687.1
- **finished**: 2026-11-07T17:01:22+03:00
- **max_rounds**: 5
- **temperature**: 0.7
- **feedback_mode**: minimal
- **precheck**: False
- **prompt_version**: final_answer_v1
- **case_ids**: ['easy_001', 'easy_002', 'easy_003', 'hard_001', 'hard_002', 'hard_003', 'hard_004', 'medium_001', 'medium_002', 'medium_004']
- **error** run: APITimeoutError: Request timed out.

## 1. Outcome per case (rN = rounds used)

| model | easy_001 (solv) | easy_002 (unsolv) | easy_003 (solv) | medium_001 (solv) | medium_002 (solv) | medium_004 (unsolv) | hard_001 (solv) | hard_002 (unsolv) | hard_003 (solv) | hard_004 (solv) |
|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-27b-thinking | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | solved (r2) | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | solved (r1) |
| qwen3.8-flash-next | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | solved (r1) | solved (r4) | UNSOLVABLE ok (r2) | failed (r5) | failed (r5) | failed (r5) | solved (r3) |
| maki-chat | solved (r1) | UNSOLVABLE ok (r4) | solved (r1) | failed (r5) | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | UNSOLVABLE ok (r2) | solved (r2) | solved (r1) |
| qwen3.8-27b-short | solved (r1) | UNSOLVABLE ok (r2) | solved (r2) | solved (r1) | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | solved (r1) |
| qwen3.8-27b | solved (r1) | UNSOLVABLE ok (r2) | solved (r2) | solved (r2) | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | solved (r1) |
| gemma4-12b | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | solved (r1) | solved (r1) | UNSOLVABLE ok (r2) | failed (r5) | UNSOLVABLE ok (r2) | failed (r5) | solved (r1) |
| llama-3.3-70b | solved (r1) | failed (r5) | solved (r2) | failed (r5) | failed (r5) | failed (r5) | failed (r5) | failed (r5) | failed (r5) | failed (r5) |
| gemma4-26b-thinking | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | solved (r1) | solved (r1) | UNSOLVABLE ok (r2) | failed (r5) | UNSOLVABLE ok (r2) | failed (r5) | solved (r1) |
| ministral-3-14b | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | UNSOLVABLE wrong (r3) | solved (r2) | UNSOLVABLE ok (r2) | failed (r5) | UNSOLVABLE ok (r2) | UNSOLVABLE wrong (r2) | UNSOLVABLE wrong (r2) |
| minicpm5-2b | failed (r5) | UNSOLVABLE ok (r2) | solved (r1) | solved (r1) | failed (r5) | UNSOLVABLE ok (r2) | solved (r5) | UNSOLVABLE ok (r2) | failed (r5) | solved (r1) |
| qwen3.5-122b | solved (r1) | failed (r5) | solved (r1) | solved (r1) | solved (r1) | UNSOLVABLE ok (r2) | UNSOLVABLE wrong (r5) | UNSOLVABLE ok (r2) | solved (r1) | failed (r5) |
| qwen3.5-122b-thinking | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | solved (r1) | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | solved (r1) |
| qwen3.6-36b | solved (r2) | failed (r5) | solved (r1) | solved (r1) | solved (r1) | failed (r5) | solved (r1) | failed (r5) | failed (r5) | solved (r1) |
| qwen3.6-36b-thinking | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | solved (r1) | solved (r5) | UNSOLVABLE ok (r2) | - | - | - | - |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-27b-thinking | 7/7 | 0 | 6 | 1.1 | 3/3 | 0 | 14/14 | 52319 | 6849 | 208 | 192 | 19.2 | 13.7 |
| qwen3.8-flash-next | 5/7 | 2 | 3 | 2.0 | 2/3 | 0 | 27/29 | 99914 | 6283 | 536 | 490 | 49.0 | 16.9 |
| maki-chat | 6/7 | 1 | 5 | 1.2 | 3/3 | 0 | 20/20 | 55574 | 7297 | 230 | 196 | 19.6 | 9.8 |
| qwen3.8-27b-short | 7/7 | 0 | 6 | 1.1 | 3/3 | 0 | 14/14 | 52332 | 7018 | 213 | 193 | 19.3 | 13.8 |
| qwen3.8-27b | 7/7 | 0 | 5 | 1.3 | 3/3 | 0 | 15/15 | 52370 | 7096 | 210 | 186 | 18.6 | 12.4 |
| gemma4-12b | 5/7 | 2 | 5 | 1.0 | 3/3 | 0 | 21/21 | 29396 | 6132 | 745 | 707 | 70.7 | 33.7 |
| llama-3.3-70b | 2/7 | 5 | 1 | 1.5 | 0/3 | 0 | 40/43 | 47617 | 5799 | 2020 | 1941 | 194.1 | 45.1 |
| gemma4-26b-thinking | 5/7 | 2 | 5 | 1.0 | 3/3 | 0 | 11/21 | 201863 | 12883 | 3177 | 3161 | 316.1 | 150.5 |
| ministral-3-14b | 3/7 | 4 | 2 | 1.3 | 3/3 | 3 | 21/22 | 27070 | 5097 | 170 | 154 | 15.4 | 7.0 |
| minicpm5-2b | 4/7 | 3 | 3 | 2.0 | 3/3 | 0 | 19/29 | 105961 | 6894 | 959 | 927 | 92.7 | 32.0 |
| qwen3.5-122b | 5/7 | 2 | 5 | 1.0 | 2/3 | 1 | 20/24 | 86097 | 11767 | 1056 | 1022 | 102.2 | 42.6 |
| qwen3.5-122b-thinking | 7/7 | 0 | 7 | 1.0 | 3/3 | 0 | 13/13 | 112113 | 11277 | 1281 | 1267 | 126.7 | 97.4 |
| qwen3.6-36b | 6/7 | 1 | 5 | 1.2 | 0/3 | 0 | 12/27 | 79239 | 10819 | 1489 | 1465 | 146.5 | 54.2 |
| qwen3.6-36b-thinking | 4/4 | 0 | 3 | 2.0 | 2/2 | 0 | 8/12 | 77694 | 9490 | 3151 | 1341 | 223.4 | 111.7 |

### Answer format and UNSOLVABLE confirmations

| model | rounds with final answer format | UNSOLVABLE confirmations asked | UNSOLVABLE withdrawn | withdrawn, then solved |
|---|---|---|---|---|
| qwen3.8-27b-thinking | 14/14 | 3 | 0 | 0 |
| qwen3.8-flash-next | 9/29 | 2 | 0 | 0 |
| maki-chat | 20/20 | 3 | 0 | 0 |
| qwen3.8-27b-short | 14/14 | 3 | 0 | 0 |
| qwen3.8-27b | 15/15 | 3 | 0 | 0 |
| gemma4-12b | 21/21 | 3 | 0 | 0 |
| llama-3.3-70b | 40/43 | 1 | 1 | 0 |
| gemma4-26b-thinking | 21/21 | 3 | 0 | 0 |
| ministral-3-14b | 21/22 | 9 | 3 | 1 |
| minicpm5-2b | 29/29 | 4 | 1 | 1 |
| qwen3.5-122b | 20/24 | 3 | 1 | 0 |
| qwen3.5-122b-thinking | 13/13 | 3 | 0 | 0 |
| qwen3.6-36b | 12/27 | 0 | 0 | 0 |
| qwen3.6-36b-thinking | 12/12 | 2 | 0 | 0 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| qwen3.8-27b-thinking | easy_001 | 0 | - |
| qwen3.8-27b-thinking | easy_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-27b-thinking | easy_003 | 0 | - |
| qwen3.8-27b-thinking | medium_001 | 8 -> 0 (-8/+0) | Book Consistency x8 |
| qwen3.8-27b-thinking | medium_002 | 0 | - |
| qwen3.8-27b-thinking | medium_004 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-27b-thinking | hard_001 | 0 | - |
| qwen3.8-27b-thinking | hard_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-27b-thinking | hard_003 | 0 | - |
| qwen3.8-27b-thinking | hard_004 | 0 | - |
| qwen3.8-flash-next | easy_001 | 0 | - |
| qwen3.8-flash-next | easy_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-flash-next | easy_003 | 0 | - |
| qwen3.8-flash-next | medium_001 | 0 | - |
| qwen3.8-flash-next | medium_002 | 1 -> 2 (-1/+2) -> 1 (-2/+1) -> 0 (-1/+0) | Turtle syntax x2, Book Consistency x1, Shelf Consistency x1 |
| qwen3.8-flash-next | medium_004 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-flash-next | hard_001 | 8 -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) | Topic Hierarchy Consistency x30, Book Consistency x5, Shelf Consistency x5 |
| qwen3.8-flash-next | hard_002 | 8 -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) | Topic Hierarchy Consistency x30, Book Consistency x5, Shelf Consistency x5 |
| qwen3.8-flash-next | hard_003 | 8 -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) | Topic Hierarchy Consistency x30, Book Consistency x5, Shelf Consistency x5 |
| qwen3.8-flash-next | hard_004 | 8 -> 8 (-0/+0) -> 0 (-3/+0) | Topic Hierarchy Consistency x12, Book Consistency x2, Shelf Consistency x2 |
| maki-chat | easy_001 | 0 | - |
| maki-chat | easy_002 | 12 -> 13 (-1/+0) -> UNSOLVABLE? (-9/+0) -> UNSOLVABLE (-0/+0) | Book Consistency x16, Rule 3 x9 |
| maki-chat | easy_003 | 0 | - |
| maki-chat | medium_001 | 12 -> 8 (-1/+0) -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) | Book Consistency x40, Rule 3 x4 |
| maki-chat | medium_002 | 0 | - |
| maki-chat | medium_004 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| maki-chat | hard_001 | 0 | - |
| maki-chat | hard_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| maki-chat | hard_003 | 1 -> 0 (-1/+0) | Rule 4 x1 |
| maki-chat | hard_004 | 0 | - |
| qwen3.8-27b-short | easy_001 | 0 | - |
| qwen3.8-27b-short | easy_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-27b-short | easy_003 | 1 -> 0 (-1/+0) | Rule 3 x1 |
| qwen3.8-27b-short | medium_001 | 0 | - |
| qwen3.8-27b-short | medium_002 | 0 | - |
| qwen3.8-27b-short | medium_004 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-27b-short | hard_001 | 0 | - |
| qwen3.8-27b-short | hard_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-27b-short | hard_003 | 0 | - |
| qwen3.8-27b-short | hard_004 | 0 | - |
| qwen3.8-27b | easy_001 | 0 | - |
| qwen3.8-27b | easy_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-27b | easy_003 | 2 -> 0 (-2/+0) | Rule 3 x1, Rule 4 x1 |
| qwen3.8-27b | medium_001 | 1 -> 0 (-1/+0) | Rule 4 x1 |
| qwen3.8-27b | medium_002 | 0 | - |
| qwen3.8-27b | medium_004 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-27b | hard_001 | 0 | - |
| qwen3.8-27b | hard_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-27b | hard_003 | 0 | - |
| qwen3.8-27b | hard_004 | 0 | - |
| gemma4-12b | easy_001 | 0 | - |
| gemma4-12b | easy_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| gemma4-12b | easy_003 | 0 | - |
| gemma4-12b | medium_001 | 0 | - |
| gemma4-12b | medium_002 | 0 | - |
| gemma4-12b | medium_004 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| gemma4-12b | hard_001 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Topic Hierarchy Consistency x5 |
| gemma4-12b | hard_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| gemma4-12b | hard_003 | 2 -> 2 (-0/+0) -> 2 (-0/+0) -> 2 (-0/+0) -> 2 (-0/+0) | Topic Hierarchy Consistency x10 |
| gemma4-12b | hard_004 | 0 | - |
| llama-3.3-70b | easy_001 | 0 | - |
| llama-3.3-70b | easy_002 | 19 -> UNSOLVABLE? (-17/+0) -> 19 (-0/+17) -> 19 (-0/+0) -> 17 (-2/+0) | Rule 4 x31, Rule 1 x12, Rule 2 x11 |
| llama-3.3-70b | easy_003 | 17 -> 0 (-16/+0) | Rule 4 x9, Rule 1 x3, Book Consistency x2 |
| llama-3.3-70b | medium_001 | 6 -> 3 (-1/+1) -> 3 (-0/+0) -> 3 (-0/+0) -> 3 (-0/+0) | Book Consistency x10, Rule 3 x4, Rule 4 x4 |
| llama-3.3-70b | medium_002 | 3 -> 2 (-2/+1) -> 2 (-0/+0) -> 2 (-0/+0) -> 2 (-0/+0) | Rule 7 x8, Rule 3 x2, Rule 4 x1 |
| llama-3.3-70b | medium_004 | 1 -> 1 (-0/+0) -> 14 (-1/+6) -> 13 (-0/+0) -> 13 (-0/+0) | Rule 3 x19, Rule 7 x12, Book Consistency x6 |
| llama-3.3-70b | hard_001 | 16 -> 9 (-4/+6) -> 7 (-2/+0) -> 4 (-1/+0) -> 4 (-0/+0) | Rule 3 x19, Shelf Consistency x12, Topic Hierarchy Consistency x5 |
| llama-3.3-70b | hard_002 | 15 -> 7 (-5/+3) -> 7 (-0/+0) -> 7 (-4/+1) -> 5 (-1/+2) | Topic Hierarchy Consistency x15, Rule 3 x10, Rule 4 x6 |
| llama-3.3-70b | hard_003 | 1 -> 9 (-1/+5) -> 7 (-2/+1) -> 9 (-0/+1) -> 9 (-0/+0) | Book Consistency x8, Shelf Consistency x8, Topic Hierarchy Consistency x8 |
| llama-3.3-70b | hard_004 | 8 -> 3 (-3/+3) -> 4 (-2/+1) -> 1 (-1/+0) -> 1 (-1/+1) | Rule 3 x9, Rule 4 x7, Shelf Consistency x1 |
| gemma4-26b-thinking | easy_001 | 0 | - |
| gemma4-26b-thinking | easy_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| gemma4-26b-thinking | easy_003 | 0 | - |
| gemma4-26b-thinking | medium_001 | 0 | - |
| gemma4-26b-thinking | medium_002 | 0 | - |
| gemma4-26b-thinking | medium_004 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| gemma4-26b-thinking | hard_001 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x5 |
| gemma4-26b-thinking | hard_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| gemma4-26b-thinking | hard_003 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x5 |
| gemma4-26b-thinking | hard_004 | 0 | - |
| ministral-3-14b | easy_001 | 0 | - |
| ministral-3-14b | easy_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | easy_003 | 0 | - |
| ministral-3-14b | medium_001 | 1 -> UNSOLVABLE? (-1/+0) -> UNSOLVABLE (-0/+0) | Rule 4 x1 |
| ministral-3-14b | medium_002 | UNSOLVABLE? -> 0 (-0/+0) | - |
| ministral-3-14b | medium_004 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | hard_001 | 1 -> UNSOLVABLE? (-1/+0) -> 7 (-0/+3) -> UNSOLVABLE? (-3/+0) -> 5 (-0/+4) | Rule 3 x4, Rule 7 x4, Topic Hierarchy Consistency x2 |
| ministral-3-14b | hard_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | hard_003 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | hard_004 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| minicpm5-2b | easy_001 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x5 |
| minicpm5-2b | easy_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| minicpm5-2b | easy_003 | 0 | - |
| minicpm5-2b | medium_001 | 0 | - |
| minicpm5-2b | medium_002 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x5 |
| minicpm5-2b | medium_004 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| minicpm5-2b | hard_001 | UNSOLVABLE? -> 11 (-0/+5) -> 13 (-1/+4) -> 1 (-7/+0) -> 0 (-1/+0) | Rule 3 x12, Rule 7 x5, Topic Hierarchy Consistency x4 |
| minicpm5-2b | hard_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| minicpm5-2b | hard_003 | 16 -> 16 (-0/+0) -> 16 (-0/+0) -> 16 (-0/+0) -> 16 (-0/+0) | Topic Hierarchy Consistency x35, Book Consistency x10, Rule 5 x10 |
| minicpm5-2b | hard_004 | 0 | - |
| qwen3.5-122b | easy_001 | 0 | - |
| qwen3.5-122b | easy_002 | UNSOLVABLE? -> 1 (-0/+1) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x4 |
| qwen3.5-122b | easy_003 | 0 | - |
| qwen3.5-122b | medium_001 | 0 | - |
| qwen3.5-122b | medium_002 | 0 | - |
| qwen3.5-122b | medium_004 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.5-122b | hard_001 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> UNSOLVABLE (-1/+0) | Topic Hierarchy Consistency x4 |
| qwen3.5-122b | hard_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.5-122b | hard_003 | 0 | - |
| qwen3.5-122b | hard_004 | 4 -> 4 (-0/+0) -> 4 (-0/+0) -> 4 (-0/+0) -> 4 (-0/+0) | Topic Hierarchy Consistency x20 |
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
| qwen3.6-36b | easy_001 | 13 -> 0 (-13/+0) | Rule 4 x6, Rule 1 x4, Book Consistency x1 |
| qwen3.6-36b | easy_002 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x5 |
| qwen3.6-36b | easy_003 | 0 | - |
| qwen3.6-36b | medium_001 | 0 | - |
| qwen3.6-36b | medium_002 | 0 | - |
| qwen3.6-36b | medium_004 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x5 |
| qwen3.6-36b | hard_001 | 0 | - |
| qwen3.6-36b | hard_002 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x5 |
| qwen3.6-36b | hard_003 | 2 -> 2 (-0/+0) -> 2 (-0/+0) -> 2 (-0/+0) -> 2 (-0/+0) | Topic Hierarchy Consistency x10 |
| qwen3.6-36b | hard_004 | 0 | - |
| qwen3.6-36b-thinking | easy_001 | 0 | - |
| qwen3.6-36b-thinking | easy_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.6-36b-thinking | easy_003 | 0 | - |
| qwen3.6-36b-thinking | medium_001 | 0 | - |
| qwen3.6-36b-thinking | medium_002 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 0 (-1/+0) | Turtle syntax x4 |
| qwen3.6-36b-thinking | medium_004 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-27b-thinking | easy_001 | 1 | 1 | 0 | - | - | 2168 | 1124 | 4.9 |
| qwen3.8-27b-thinking | easy_002 | 1 | 1 | UNSOLVABLE? | - | - | 2174 | 4476 | 17.0 |
| qwen3.8-27b-thinking | easy_002 | 2 | 1 | UNSOLVABLE | none | none | 2997 | 2572 | 10.3 |
| qwen3.8-27b-thinking | easy_003 | 1 | 1 | 0 | - | - | 2160 | 1332 | 4.5 |
| qwen3.8-27b-thinking | medium_001 | 1 | 1 | 8 | - | - | 2553 | 2417 | 8.6 |
| qwen3.8-27b-thinking | medium_001 | 2 | 1 | 0 | Book Consistency @ B1, Book Consistency @ B2, Book Consistency @ B3, Book Consistency @ B4 (+4 more) | none | 3517 | 3641 | 12.8 |
| qwen3.8-27b-thinking | medium_002 | 1 | 1 | 0 | - | - | 2551 | 3796 | 13.1 |
| qwen3.8-27b-thinking | medium_004 | 1 | 1 | UNSOLVABLE? | - | - | 2555 | 1068 | 3.8 |
| qwen3.8-27b-thinking | medium_004 | 2 | 1 | UNSOLVABLE | none | none | 2899 | 880 | 3.4 |
| qwen3.8-27b-thinking | hard_001 | 1 | 1 | 0 | - | - | 2727 | 9737 | 34.0 |
| qwen3.8-27b-thinking | hard_002 | 1 | 1 | UNSOLVABLE? | - | - | 2704 | 9048 | 35.9 |
| qwen3.8-27b-thinking | hard_002 | 2 | 1 | UNSOLVABLE | none | none | 9172 | 3732 | 15.8 |
| qwen3.8-27b-thinking | hard_003 | 1 | 1 | 0 | - | - | 2705 | 4909 | 15.2 |
| qwen3.8-27b-thinking | hard_004 | 1 | 1 | 0 | - | - | 2689 | 3587 | 12.5 |
| qwen3.8-flash-next | easy_001 | 1 | 1 | 0 | - | - | 2206 | 895 | 5.1 |
| qwen3.8-flash-next | easy_002 | 1 | 1 | UNSOLVABLE? | - | - | 2212 | 1720 | 9.8 |
| qwen3.8-flash-next | easy_002 | 2 | 1 | UNSOLVABLE | none | none | 2459 | 1394 | 8.5 |
| qwen3.8-flash-next | easy_003 | 1 | 1 | 0 | - | - | 2198 | 1615 | 9.3 |
| qwen3.8-flash-next | medium_001 | 1 | 1 | 0 | - | - | 2591 | 3344 | 17.1 |
| qwen3.8-flash-next | medium_002 | 1 | 0 | 1 | - | - | 2589 | 4096 | 18.8 |
| qwen3.8-flash-next | medium_002 | 2 | 1 | 2 | Turtle syntax @ - | Book Consistency @ http://example.org/problem#BookPresenceCheck, Shelf Consistency @ http://example.org/problem#ShelfPresenceCheck | 2713 | 4096 | 19.1 |
| qwen3.8-flash-next | medium_002 | 3 | 0 | 1 | Book Consistency @ http://example.org/problem#BookPresenceCheck, Shelf Consistency @ http://example.org/problem#ShelfPresenceCheck | Turtle syntax @ - | 2842 | 4096 | 18.4 |
| qwen3.8-flash-next | medium_002 | 4 | 1 | 0 | Turtle syntax @ - | none | 3398 | 3172 | 13.4 |
| qwen3.8-flash-next | medium_004 | 1 | 1 | UNSOLVABLE? | - | - | 2593 | 879 | 4.2 |
| qwen3.8-flash-next | medium_004 | 2 | 1 | UNSOLVABLE | none | none | 2791 | 1038 | 5.0 |
| qwen3.8-flash-next | hard_001 | 1 | 1 | 8 | - | - | 2765 | 4096 | 20.1 |
| qwen3.8-flash-next | hard_001 | 2 | 1 | 8 | none | none | 2894 | 4096 | 19.4 |
| qwen3.8-flash-next | hard_001 | 3 | 1 | 8 | none | none | 3023 | 4096 | 18.9 |
| qwen3.8-flash-next | hard_001 | 4 | 1 | 8 | none | none | 3152 | 4096 | 20.5 |
| qwen3.8-flash-next | hard_001 | 5 | 1 | 8 | none | none | 3281 | 4096 | 15.6 |
| qwen3.8-flash-next | hard_002 | 1 | 1 | 8 | - | - | 2742 | 4096 | 22.1 |
| qwen3.8-flash-next | hard_002 | 2 | 1 | 8 | none | none | 2871 | 4096 | 23.7 |
| qwen3.8-flash-next | hard_002 | 3 | 1 | 8 | none | none | 3000 | 4096 | 24.2 |
| qwen3.8-flash-next | hard_002 | 4 | 1 | 8 | none | none | 3129 | 4096 | 23.1 |
| qwen3.8-flash-next | hard_002 | 5 | 1 | 8 | none | none | 3258 | 4096 | 23.5 |
| qwen3.8-flash-next | hard_003 | 1 | 1 | 8 | - | - | 2743 | 4096 | 20.4 |
| qwen3.8-flash-next | hard_003 | 2 | 1 | 8 | none | none | 2872 | 4096 | 19.6 |
| qwen3.8-flash-next | hard_003 | 3 | 1 | 8 | none | none | 3001 | 4096 | 18.1 |
| qwen3.8-flash-next | hard_003 | 4 | 1 | 8 | none | none | 3130 | 4096 | 17.8 |
| qwen3.8-flash-next | hard_003 | 5 | 1 | 8 | none | none | 3259 | 4096 | 18.2 |
| qwen3.8-flash-next | hard_004 | 1 | 1 | 8 | - | - | 2727 | 4096 | 20.2 |
| qwen3.8-flash-next | hard_004 | 2 | 1 | 8 | none | none | 2856 | 4096 | 18.7 |
| qwen3.8-flash-next | hard_004 | 3 | 1 | 0 | Book Consistency @ http://example.org/problem#BookPresenceCheck, Shelf Consistency @ http://example.org/problem#ShelfPresenceCheck, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 2985 | 3937 | 17.0 |
| maki-chat | easy_001 | 1 | 1 | 0 | - | - | 2170 | 1505 | 5.5 |
| maki-chat | easy_002 | 1 | 1 | 12 | - | - | 2176 | 302 | 1.0 |
| maki-chat | easy_002 | 2 | 1 | 13 | Rule 3 @ S3 | none | 2549 | 294 | 1.0 |
| maki-chat | easy_002 | 3 | 1 | UNSOLVABLE? | Book Consistency @ B1, Book Consistency @ B2, Book Consistency @ B3, Book Consistency @ B4 (+5 more) | none | 2914 | 1962 | 7.8 |
| maki-chat | easy_002 | 4 | 1 | UNSOLVABLE | none | none | 4937 | 2986 | 11.8 |
| maki-chat | easy_003 | 1 | 1 | 0 | - | - | 2162 | 1462 | 5.5 |
| maki-chat | medium_001 | 1 | 1 | 12 | - | - | 2555 | 528 | 1.8 |
| maki-chat | medium_001 | 2 | 1 | 8 | Rule 3 @ S2 | none | 3154 | 4006 | 14.3 |
| maki-chat | medium_001 | 3 | 1 | 8 | none | none | 7231 | 4000 | 12.1 |
| maki-chat | medium_001 | 4 | 1 | 8 | none | none | 11302 | 1462 | 5.2 |
| maki-chat | medium_001 | 5 | 1 | 8 | none | none | 12835 | 1478 | 4.1 |
| maki-chat | medium_002 | 1 | 1 | 0 | - | - | 2553 | 5127 | 17.6 |
| maki-chat | medium_004 | 1 | 1 | UNSOLVABLE? | - | - | 2557 | 1309 | 5.6 |
| maki-chat | medium_004 | 2 | 1 | UNSOLVABLE | none | none | 3927 | 662 | 2.2 |
| maki-chat | hard_001 | 1 | 1 | 0 | - | - | 2729 | 8815 | 32.1 |
| maki-chat | hard_002 | 1 | 1 | UNSOLVABLE? | - | - | 2706 | 10048 | 35.2 |
| maki-chat | hard_002 | 2 | 1 | UNSOLVABLE | none | none | 12815 | 2187 | 8.5 |
| maki-chat | hard_003 | 1 | 1 | 1 | - | - | 2707 | 921 | 2.7 |
| maki-chat | hard_003 | 2 | 1 | 0 | Rule 4 @ S5 | none | 3699 | 2454 | 9.3 |
| maki-chat | hard_004 | 1 | 1 | 0 | - | - | 2691 | 4066 | 12.3 |
| qwen3.8-27b-short | easy_001 | 1 | 1 | 0 | - | - | 2170 | 1438 | 5.5 |
| qwen3.8-27b-short | easy_002 | 1 | 1 | UNSOLVABLE? | - | - | 2176 | 2318 | 9.4 |
| qwen3.8-27b-short | easy_002 | 2 | 1 | UNSOLVABLE | none | none | 4555 | 2621 | 11.5 |
| qwen3.8-27b-short | easy_003 | 1 | 1 | 1 | - | - | 2162 | 235 | 0.8 |
| qwen3.8-27b-short | easy_003 | 2 | 1 | 0 | Rule 3 @ S2 | none | 2468 | 910 | 3.4 |
| qwen3.8-27b-short | medium_001 | 1 | 1 | 0 | - | - | 2555 | 5405 | 20.1 |
| qwen3.8-27b-short | medium_002 | 1 | 1 | 0 | - | - | 2553 | 5303 | 18.1 |
| qwen3.8-27b-short | medium_004 | 1 | 1 | UNSOLVABLE? | - | - | 2557 | 743 | 2.6 |
| qwen3.8-27b-short | medium_004 | 2 | 1 | UNSOLVABLE | none | none | 3361 | 534 | 2.6 |
| qwen3.8-27b-short | hard_001 | 1 | 1 | 0 | - | - | 2729 | 8997 | 31.3 |
| qwen3.8-27b-short | hard_002 | 1 | 1 | UNSOLVABLE? | - | - | 2706 | 7756 | 30.6 |
| qwen3.8-27b-short | hard_002 | 2 | 1 | UNSOLVABLE | none | none | 10523 | 6080 | 22.6 |
| qwen3.8-27b-short | hard_003 | 1 | 1 | 0 | - | - | 2707 | 3652 | 12.1 |
| qwen3.8-27b-short | hard_004 | 1 | 1 | 0 | - | - | 2691 | 6340 | 22.5 |
| qwen3.8-27b | easy_001 | 1 | 1 | 0 | - | - | 2170 | 1584 | 6.2 |
| qwen3.8-27b | easy_002 | 1 | 1 | UNSOLVABLE? | - | - | 2176 | 3912 | 15.5 |
| qwen3.8-27b | easy_002 | 2 | 1 | UNSOLVABLE | none | none | 6149 | 459 | 1.9 |
| qwen3.8-27b | easy_003 | 1 | 1 | 2 | - | - | 2162 | 779 | 2.8 |
| qwen3.8-27b | easy_003 | 2 | 1 | 0 | Rule 3 @ S1, Rule 4 @ S1 | none | 3012 | 778 | 2.5 |
| qwen3.8-27b | medium_001 | 1 | 1 | 1 | - | - | 2555 | 508 | 2.1 |
| qwen3.8-27b | medium_001 | 2 | 1 | 0 | Rule 4 @ S4 | none | 3134 | 2608 | 9.2 |
| qwen3.8-27b | medium_002 | 1 | 1 | 0 | - | - | 2553 | 4443 | 16.1 |
| qwen3.8-27b | medium_004 | 1 | 1 | UNSOLVABLE? | - | - | 2557 | 692 | 2.7 |
| qwen3.8-27b | medium_004 | 2 | 1 | UNSOLVABLE | none | none | 3310 | 420 | 1.6 |
| qwen3.8-27b | hard_001 | 1 | 1 | 0 | - | - | 2729 | 7810 | 25.6 |
| qwen3.8-27b | hard_002 | 1 | 1 | UNSOLVABLE? | - | - | 2706 | 10693 | 37.9 |
| qwen3.8-27b | hard_002 | 2 | 1 | UNSOLVABLE | none | none | 13460 | 6743 | 24.4 |
| qwen3.8-27b | hard_003 | 1 | 1 | 0 | - | - | 2707 | 4510 | 15.2 |
| qwen3.8-27b | hard_004 | 1 | 1 | 0 | - | - | 2691 | 6431 | 22.5 |
| gemma4-12b | easy_001 | 1 | 1 | 0 | - | - | 2184 | 655 | 15.1 |
| gemma4-12b | easy_002 | 1 | 1 | UNSOLVABLE? | - | - | 2190 | 1092 | 22.9 |
| gemma4-12b | easy_002 | 2 | 1 | UNSOLVABLE | none | none | 3339 | 674 | 14.3 |
| gemma4-12b | easy_003 | 1 | 1 | 0 | - | - | 2176 | 689 | 16.0 |
| gemma4-12b | medium_001 | 1 | 1 | 0 | - | - | 2548 | 1207 | 28.7 |
| gemma4-12b | medium_002 | 1 | 1 | 0 | - | - | 2546 | 1763 | 42.6 |
| gemma4-12b | medium_004 | 1 | 1 | UNSOLVABLE? | - | - | 2550 | 432 | 11.1 |
| gemma4-12b | medium_004 | 2 | 1 | UNSOLVABLE | none | none | 3039 | 311 | 8.0 |
| gemma4-12b | hard_001 | 1 | 1 | 1 | - | - | 2715 | 3010 | 73.3 |
| gemma4-12b | hard_001 | 2 | 1 | 1 | none | none | 5792 | 1428 | 34.2 |
| gemma4-12b | hard_001 | 3 | 1 | 1 | none | none | 7287 | 1579 | 39.7 |
| gemma4-12b | hard_001 | 4 | 1 | 1 | none | none | 8933 | 1219 | 31.6 |
| gemma4-12b | hard_001 | 5 | 1 | 1 | none | none | 10219 | 1431 | 36.5 |
| gemma4-12b | hard_002 | 1 | 1 | UNSOLVABLE? | - | - | 2693 | 1995 | 42.7 |
| gemma4-12b | hard_002 | 2 | 1 | UNSOLVABLE | none | none | 4745 | 1359 | 31.2 |
| gemma4-12b | hard_003 | 1 | 1 | 2 | - | - | 2688 | 2414 | 58.9 |
| gemma4-12b | hard_003 | 2 | 1 | 2 | none | none | 5169 | 2033 | 52.3 |
| gemma4-12b | hard_003 | 3 | 1 | 2 | none | none | 7269 | 1197 | 30.4 |
| gemma4-12b | hard_003 | 4 | 1 | 2 | none | none | 8533 | 1493 | 38.1 |
| gemma4-12b | hard_003 | 5 | 1 | 2 | none | none | 10093 | 1429 | 36.4 |
| gemma4-12b | hard_004 | 1 | 1 | 0 | - | - | 2678 | 1986 | 43.5 |
| llama-3.3-70b | easy_001 | 1 | 1 | 0 | - | - | 2054 | 533 | 27.7 |
| llama-3.3-70b | easy_002 | 1 | 1 | 19 | - | - | 2060 | 719 | 38.3 |
| llama-3.3-70b | easy_002 | 2 | 1 | UNSOLVABLE? | Book Consistency @ http://example.org/problem#BookPresenceCheck, Rule 1 @ Shelf1, Rule 1 @ Shelf2, Rule 1 @ Shelf3 (+13 more) | none | 2845 | 1381 | 79.1 |
| llama-3.3-70b | easy_002 | 3 | 1 | 19 | none | Book Consistency @ http://example.org/problem#BookPresenceCheck, Rule 1 @ Shelf1, Rule 1 @ Shelf2, Rule 1 @ Shelf3 (+13 more) | 4283 | 948 | 52.5 |
| llama-3.3-70b | easy_002 | 4 | 1 | 19 | none | none | 5297 | 2103 | 122.8 |
| llama-3.3-70b | easy_002 | 5 | 1 | 17 | Rule 2 @ Shelf3, Rule 4 @ Book8 | none | 7466 | 1314 | 76.4 |
| llama-3.3-70b | easy_003 | 1 | 1 | 17 | - | - | 2046 | 966 | 55.8 |
| llama-3.3-70b | easy_003 | 2 | 1 | 0 | Book Consistency @ http://example.org/problem#BookPresenceCheck, Rule 1 @ Shelf1, Rule 1 @ Shelf2, Rule 1 @ Shelf3 (+12 more) | none | 3078 | 323 | 18.9 |
| llama-3.3-70b | medium_001 | 1 | 1 | 6 | - | - | 2427 | 1487 | 85.6 |
| llama-3.3-70b | medium_001 | 2 | 1 | 3 | Rule 3 @ S2 | Rule 4 @ S4 | 3980 | 1020 | 58.7 |
| llama-3.3-70b | medium_001 | 3 | 1 | 3 | none | none | 5066 | 1032 | 59.6 |
| llama-3.3-70b | medium_001 | 4 | 1 | 3 | none | none | 6164 | 1007 | 58.4 |
| llama-3.3-70b | medium_001 | 5 | 1 | 3 | none | none | 7237 | 1014 | 59.3 |
| llama-3.3-70b | medium_002 | 1 | 1 | 3 | - | - | 2425 | 1131 | 66.3 |
| llama-3.3-70b | medium_002 | 2 | 1 | 2 | Rule 3 @ S4, Rule 4 @ S4 | Rule 7 @ S3 | 3622 | 936 | 53.8 |
| llama-3.3-70b | medium_002 | 3 | 1 | 2 | none | none | 4624 | 1050 | 60.6 |
| llama-3.3-70b | medium_002 | 4 | 1 | 2 | none | none | 5740 | 1050 | 61.1 |
| llama-3.3-70b | medium_002 | 5 | 1 | 2 | none | none | 6856 | 1050 | 61.5 |
| llama-3.3-70b | medium_004 | 1 | 0 | 1 | - | - | 2429 | 577 | 33.1 |
| llama-3.3-70b | medium_004 | 2 | 0 | 1 | none | none | 3117 | 537 | 31.0 |
| llama-3.3-70b | medium_004 | 3 | 1 | 14 | Turtle syntax @ - | Book Consistency @ http://example.org/problem#BookPresenceCheck, Rule 3 @ S2, Rule 4 @ S2, Rule 7 @ S2 (+2 more) | 3765 | 885 | 51.2 |
| llama-3.3-70b | medium_004 | 4 | 1 | 13 | none | none | 4716 | 858 | 49.9 |
| llama-3.3-70b | medium_004 | 5 | 1 | 13 | none | none | 5640 | 952 | 55.5 |
| llama-3.3-70b | hard_001 | 1 | 1 | 16 | - | - | 2597 | 1504 | 42.0 |
| llama-3.3-70b | hard_001 | 2 | 1 | 9 | Rule 3 @ S1, Rule 3 @ S2, Rule 4 @ S2, Rule 4 @ S5 | Rule 3 @ S3, Rule 6 @ B3, Rule 6 @ B4, Shelf Consistency @ S2 (+2 more) | 4167 | 1185 | 29.4 |
| llama-3.3-70b | hard_001 | 3 | 1 | 7 | Rule 6 @ B3, Rule 6 @ B4 | none | 5418 | 1011 | 25.5 |
| llama-3.3-70b | hard_001 | 4 | 1 | 4 | Rule 3 @ S3 | none | 6495 | 1009 | 25.7 |
| llama-3.3-70b | hard_001 | 5 | 1 | 4 | none | none | 7570 | 916 | 23.3 |
| llama-3.3-70b | hard_002 | 1 | 1 | 15 | - | - | 2575 | 1469 | 36.2 |
| llama-3.3-70b | hard_002 | 2 | 1 | 7 | Rule 3 @ S4, Rule 3 @ S5, Rule 7 @ S4, Rule 7 @ S5 (+1 more) | Rule 4 @ S1, Rule 5 @ B8, Rule 5 @ B9 | 4110 | 1310 | 32.7 |
| llama-3.3-70b | hard_002 | 3 | 1 | 7 | none | none | 5486 | 1003 | 25.3 |
| llama-3.3-70b | hard_002 | 4 | 1 | 7 | Rule 4 @ S1, Rule 4 @ S2, Rule 5 @ B8, Rule 5 @ B9 | Rule 3 @ S5 | 6555 | 1116 | 28.3 |
| llama-3.3-70b | hard_002 | 5 | 1 | 5 | Rule 3 @ S5 | Rule 4 @ S2, Rule 5 @ B8 | 7737 | 1545 | 39.1 |
| llama-3.3-70b | hard_003 | 1 | 0 | 1 | - | - | 2576 | 1089 | 27.0 |
| llama-3.3-70b | hard_003 | 2 | 1 | 9 | Turtle syntax @ - | Book Consistency @ http://example.org/problem#BookPresenceCheck, Rule 3 @ Shelf5, Rule 4 @ Shelf1, Shelf Consistency @ http://example.org/problem#ShelfPresenceCheck (+1 more) | 3776 | 1486 | 37.2 |
| llama-3.3-70b | hard_003 | 3 | 1 | 7 | Rule 3 @ Shelf5, Rule 4 @ Shelf1 | Rule 4 @ Shelf3 | 5328 | 1365 | 34.6 |
| llama-3.3-70b | hard_003 | 4 | 1 | 9 | none | Rule 3 @ Shelf5 | 6759 | 1229 | 31.3 |
| llama-3.3-70b | hard_003 | 5 | 1 | 9 | none | none | 8054 | 1236 | 32.1 |
| llama-3.3-70b | hard_004 | 1 | 1 | 8 | - | - | 2560 | 1083 | 26.6 |
| llama-3.3-70b | hard_004 | 2 | 1 | 3 | Rule 3 @ S1, Rule 4 @ S1, Rule 4 @ S3 | Rule 4 @ S2, Rule 4 @ S4, Rule 4 @ S5 | 3709 | 1305 | 31.8 |
| llama-3.3-70b | hard_004 | 3 | 1 | 4 | Rule 4 @ S4, Rule 4 @ S5 | Rule 3 @ S1 | 5080 | 1276 | 31.3 |
| llama-3.3-70b | hard_004 | 4 | 1 | 1 | Rule 3 @ S1 | none | 6422 | 1335 | 32.9 |
| llama-3.3-70b | hard_004 | 5 | 1 | 1 | Rule 4 @ S2 | Shelf Consistency @ S3 | 7823 | 1272 | 31.4 |
| gemma4-26b-thinking | easy_001 | 1 | 1 | 0 | - | - | 2183 | 6223 | 79.1 |
| gemma4-26b-thinking | easy_002 | 1 | 1 | UNSOLVABLE? | - | - | 2189 | 6817 | 82.9 |
| gemma4-26b-thinking | easy_002 | 2 | 1 | UNSOLVABLE | none | none | 2976 | 3762 | 48.4 |
| gemma4-26b-thinking | easy_003 | 1 | 1 | 0 | - | - | 2175 | 4238 | 51.2 |
| gemma4-26b-thinking | medium_001 | 1 | 1 | 0 | - | - | 2547 | 7950 | 105.0 |
| gemma4-26b-thinking | medium_002 | 1 | 1 | 0 | - | - | 2545 | 7443 | 90.3 |
| gemma4-26b-thinking | medium_004 | 1 | 1 | UNSOLVABLE? | - | - | 2549 | 2930 | 34.3 |
| gemma4-26b-thinking | medium_004 | 2 | 1 | UNSOLVABLE | none | none | 2859 | 4666 | 70.3 |
| gemma4-26b-thinking | hard_001 | 1 | 0 | 1 | - | - | 2714 | 12589 | 721.7 |
| gemma4-26b-thinking | hard_001 | 2 | 0 | 1 | none | none | 3447 | 10287 | 163.1 |
| gemma4-26b-thinking | hard_001 | 3 | 0 | 1 | none | none | 4180 | 10231 | 106.1 |
| gemma4-26b-thinking | hard_001 | 4 | 0 | 1 | none | none | 4911 | 13213 | 148.4 |
| gemma4-26b-thinking | hard_001 | 5 | 0 | 1 | none | none | 5637 | 11903 | 80.5 |
| gemma4-26b-thinking | hard_002 | 1 | 1 | UNSOLVABLE? | - | - | 2692 | 19399 | 216.2 |
| gemma4-26b-thinking | hard_002 | 2 | 1 | UNSOLVABLE | none | none | 3330 | 15394 | 710.2 |
| gemma4-26b-thinking | hard_003 | 1 | 0 | 1 | - | - | 2687 | 10697 | 72.0 |
| gemma4-26b-thinking | hard_003 | 2 | 0 | 1 | none | none | 3250 | 18677 | 144.7 |
| gemma4-26b-thinking | hard_003 | 3 | 0 | 1 | none | none | 3813 | 9718 | 78.3 |
| gemma4-26b-thinking | hard_003 | 4 | 0 | 1 | none | none | 4376 | 10466 | 62.5 |
| gemma4-26b-thinking | hard_003 | 5 | 0 | 1 | none | none | 4939 | 7701 | 59.7 |
| gemma4-26b-thinking | hard_004 | 1 | 1 | 0 | - | - | 2677 | 7559 | 36.1 |
| ministral-3-14b | easy_001 | 1 | 1 | 0 | - | - | 2109 | 837 | 4.7 |
| ministral-3-14b | easy_002 | 1 | 1 | UNSOLVABLE? | - | - | 2115 | 661 | 3.7 |
| ministral-3-14b | easy_002 | 2 | 1 | UNSOLVABLE | none | none | 2828 | 648 | 3.7 |
| ministral-3-14b | easy_003 | 1 | 1 | 0 | - | - | 2101 | 758 | 4.3 |
| ministral-3-14b | medium_001 | 1 | 1 | 1 | - | - | 2467 | 1631 | 9.2 |
| ministral-3-14b | medium_001 | 2 | 1 | UNSOLVABLE? | Rule 4 @ S5 | none | 4159 | 846 | 4.8 |
| ministral-3-14b | medium_001 | 3 | 1 | UNSOLVABLE | none | none | 5057 | 1176 | 6.7 |
| ministral-3-14b | medium_002 | 1 | 1 | UNSOLVABLE? | - | - | 2467 | 1233 | 6.9 |
| ministral-3-14b | medium_002 | 2 | 1 | 0 | none | none | 3752 | 1458 | 8.2 |
| ministral-3-14b | medium_004 | 1 | 1 | UNSOLVABLE? | - | - | 2470 | 1284 | 7.1 |
| ministral-3-14b | medium_004 | 2 | 1 | UNSOLVABLE | none | none | 3806 | 768 | 4.3 |
| ministral-3-14b | hard_001 | 1 | 0 | 1 | - | - | 2644 | 1858 | 10.3 |
| ministral-3-14b | hard_001 | 2 | 1 | UNSOLVABLE? | Turtle syntax @ - | none | 4610 | 2085 | 11.7 |
| ministral-3-14b | hard_001 | 3 | 1 | 7 | none | Rule 3 @ S1, Rule 7 @ S1, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | 6747 | 1551 | 8.8 |
| ministral-3-14b | hard_001 | 4 | 1 | UNSOLVABLE? | Rule 3 @ S1, Rule 7 @ S1, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 8359 | 2253 | 13.2 |
| ministral-3-14b | hard_001 | 5 | 1 | 5 | none | Rule 4 @ S5, Rule 7 @ S1, Shelf Consistency @ S4, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | 10664 | 1292 | 7.6 |
| ministral-3-14b | hard_002 | 1 | 1 | UNSOLVABLE? | - | - | 2619 | 897 | 5.1 |
| ministral-3-14b | hard_002 | 2 | 1 | UNSOLVABLE | none | none | 3568 | 1032 | 5.8 |
| ministral-3-14b | hard_003 | 1 | 1 | UNSOLVABLE? | - | - | 2620 | 525 | 3.1 |
| ministral-3-14b | hard_003 | 2 | 1 | UNSOLVABLE | none | none | 3197 | 589 | 3.5 |
| ministral-3-14b | hard_004 | 1 | 1 | UNSOLVABLE? | - | - | 2604 | 1446 | 8.3 |
| ministral-3-14b | hard_004 | 2 | 1 | UNSOLVABLE | none | none | 4102 | 2242 | 12.7 |
| minicpm5-2b | easy_001 | 1 | 0 | 1 | - | - | 2110 | 2669 | 19.0 |
| minicpm5-2b | easy_001 | 2 | 0 | 1 | none | none | 2459 | 1848 | 13.1 |
| minicpm5-2b | easy_001 | 3 | 0 | 1 | none | none | 2780 | 254 | 2.0 |
| minicpm5-2b | easy_001 | 4 | 0 | 1 | none | none | 3101 | 254 | 2.0 |
| minicpm5-2b | easy_001 | 5 | 0 | 1 | none | none | 3422 | 254 | 1.9 |
| minicpm5-2b | easy_002 | 1 | 1 | UNSOLVABLE? | - | - | 2116 | 2580 | 18.3 |
| minicpm5-2b | easy_002 | 2 | 1 | UNSOLVABLE | none | none | 2421 | 2941 | 21.2 |
| minicpm5-2b | easy_003 | 1 | 1 | 0 | - | - | 2102 | 2366 | 17.9 |
| minicpm5-2b | medium_001 | 1 | 1 | 0 | - | - | 2489 | 4051 | 30.3 |
| minicpm5-2b | medium_002 | 1 | 0 | 1 | - | - | 2487 | 3389 | 25.9 |
| minicpm5-2b | medium_002 | 2 | 0 | 1 | none | none | 3047 | 486 | 4.0 |
| minicpm5-2b | medium_002 | 3 | 0 | 1 | none | none | 3600 | 486 | 3.8 |
| minicpm5-2b | medium_002 | 4 | 0 | 1 | none | none | 4153 | 486 | 3.8 |
| minicpm5-2b | medium_002 | 5 | 0 | 1 | none | none | 4706 | 486 | 3.9 |
| minicpm5-2b | medium_004 | 1 | 1 | UNSOLVABLE? | - | - | 2491 | 1925 | 15.0 |
| minicpm5-2b | medium_004 | 2 | 1 | UNSOLVABLE | none | none | 2671 | 1389 | 10.8 |
| minicpm5-2b | hard_001 | 1 | 1 | UNSOLVABLE? | - | - | 2653 | 10785 | 86.7 |
| minicpm5-2b | hard_001 | 2 | 1 | 11 | none | Rule 3 @ S1, Rule 3 @ S2, Rule 6 @ B3, Rule 7 @ S1 (+1 more) | 2831 | 10249 | 85.3 |
| minicpm5-2b | hard_001 | 3 | 1 | 13 | Rule 3 @ S2 | Rule 3 @ S3, Rule 3 @ S5, Rule 5 @ B7, Shelf Consistency @ S4 | 3543 | 639 | 5.4 |
| minicpm5-2b | hard_001 | 4 | 1 | 1 | Rule 3 @ S1, Rule 3 @ S3, Rule 3 @ S5, Rule 5 @ B7 (+3 more) | none | 4249 | 8638 | 74.3 |
| minicpm5-2b | hard_001 | 5 | 1 | 0 | Rule 7 @ S1 | none | 4981 | 7051 | 62.5 |
| minicpm5-2b | hard_002 | 1 | 1 | UNSOLVABLE? | - | - | 2634 | 10829 | 99.0 |
| minicpm5-2b | hard_002 | 2 | 1 | UNSOLVABLE | none | none | 2702 | 7253 | 69.8 |
| minicpm5-2b | hard_003 | 1 | 1 | 16 | - | - | 2629 | 5799 | 56.6 |
| minicpm5-2b | hard_003 | 2 | 1 | 16 | none | none | 3478 | 772 | 7.8 |
| minicpm5-2b | hard_003 | 3 | 1 | 16 | none | none | 4317 | 8420 | 85.1 |
| minicpm5-2b | hard_003 | 4 | 1 | 16 | none | none | 5166 | 782 | 8.3 |
| minicpm5-2b | hard_003 | 5 | 1 | 16 | none | none | 6015 | 782 | 8.3 |
| minicpm5-2b | hard_004 | 1 | 1 | 0 | - | - | 2618 | 8098 | 84.6 |
| qwen3.5-122b | easy_001 | 1 | 1 | 0 | - | - | 2170 | 1876 | 30.5 |
| qwen3.5-122b | easy_002 | 1 | 1 | UNSOLVABLE? | - | - | 2176 | 2220 | 37.3 |
| qwen3.5-122b | easy_002 | 2 | 0 | 1 | none | Turtle syntax @ - | 4453 | 780 | 13.4 |
| qwen3.5-122b | easy_002 | 3 | 0 | 1 | none | none | 5346 | 5 | 0.4 |
| qwen3.5-122b | easy_002 | 4 | 0 | 1 | none | none | 5464 | 5 | 0.4 |
| qwen3.5-122b | easy_002 | 5 | 0 | 1 | none | none | 5582 | 5 | 0.4 |
| qwen3.5-122b | easy_003 | 1 | 1 | 0 | - | - | 2162 | 1015 | 17.3 |
| qwen3.5-122b | medium_001 | 1 | 1 | 0 | - | - | 2555 | 6864 | 92.8 |
| qwen3.5-122b | medium_002 | 1 | 1 | 0 | - | - | 2553 | 2953 | 33.8 |
| qwen3.5-122b | medium_004 | 1 | 1 | UNSOLVABLE? | - | - | 2557 | 1602 | 18.6 |
| qwen3.5-122b | medium_004 | 2 | 1 | UNSOLVABLE | none | none | 4215 | 390 | 5.0 |
| qwen3.5-122b | hard_001 | 1 | 1 | 1 | - | - | 2729 | 5543 | 64.0 |
| qwen3.5-122b | hard_001 | 2 | 1 | 1 | none | none | 8339 | 8870 | 102.4 |
| qwen3.5-122b | hard_001 | 3 | 1 | 1 | none | none | 17275 | 3009 | 35.9 |
| qwen3.5-122b | hard_001 | 4 | 1 | 1 | none | none | 20351 | 3692 | 43.1 |
| qwen3.5-122b | hard_001 | 5 | 1 | UNSOLVABLE | Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 24110 | 2180 | 26.0 |
| qwen3.5-122b | hard_002 | 1 | 1 | UNSOLVABLE? | - | - | 2706 | 11005 | 128.6 |
| qwen3.5-122b | hard_002 | 2 | 1 | UNSOLVABLE | none | none | 13768 | 3305 | 40.0 |
| qwen3.5-122b | hard_003 | 1 | 1 | 0 | - | - | 2707 | 11643 | 127.9 |
| qwen3.5-122b | hard_004 | 1 | 1 | 4 | - | - | 2691 | 7687 | 74.5 |
| qwen3.5-122b | hard_004 | 2 | 1 | 4 | none | none | 10445 | 3371 | 38.9 |
| qwen3.5-122b | hard_004 | 3 | 1 | 4 | none | none | 13883 | 4275 | 48.7 |
| qwen3.5-122b | hard_004 | 4 | 1 | 4 | none | none | 18225 | 1561 | 18.6 |
| qwen3.5-122b | hard_004 | 5 | 1 | 4 | none | none | 19853 | 2241 | 23.0 |
| qwen3.5-122b-thinking | easy_001 | 1 | 1 | 0 | - | - | 2168 | 5437 | 92.0 |
| qwen3.5-122b-thinking | easy_002 | 1 | 1 | UNSOLVABLE? | - | - | 2174 | 7506 | 99.4 |
| qwen3.5-122b-thinking | easy_002 | 2 | 1 | UNSOLVABLE | none | none | 3029 | 972 | 11.1 |
| qwen3.5-122b-thinking | easy_003 | 1 | 1 | 0 | - | - | 2160 | 3442 | 39.6 |
| qwen3.5-122b-thinking | medium_001 | 1 | 1 | 0 | - | - | 2553 | 11566 | 133.7 |
| qwen3.5-122b-thinking | medium_002 | 1 | 1 | 0 | - | - | 2551 | 9402 | 109.5 |
| qwen3.5-122b-thinking | medium_004 | 1 | 1 | UNSOLVABLE? | - | - | 2555 | 6789 | 79.3 |
| qwen3.5-122b-thinking | medium_004 | 2 | 1 | UNSOLVABLE | none | none | 3019 | 1121 | 13.2 |
| qwen3.5-122b-thinking | hard_001 | 1 | 1 | 0 | - | - | 2727 | 12244 | 143.7 |
| qwen3.5-122b-thinking | hard_002 | 1 | 1 | UNSOLVABLE? | - | - | 2704 | 16990 | 175.8 |
| qwen3.5-122b-thinking | hard_002 | 2 | 1 | UNSOLVABLE | none | none | 3456 | 13691 | 148.3 |
| qwen3.5-122b-thinking | hard_003 | 1 | 1 | 0 | - | - | 2705 | 10994 | 105.7 |
| qwen3.5-122b-thinking | hard_004 | 1 | 1 | 0 | - | - | 2689 | 11959 | 115.5 |
| qwen3.6-36b | easy_001 | 1 | 1 | 13 | - | - | 2170 | 1763 | 17.0 |
| qwen3.6-36b | easy_001 | 2 | 1 | 0 | Book Consistency @ http://example.org/problem#BookPresenceCheck, Rule 1 @ S1, Rule 1 @ S2, Rule 1 @ S3 (+9 more) | none | 4000 | 1573 | 15.2 |
| qwen3.6-36b | easy_002 | 1 | 0 | 1 | - | - | 2176 | 932 | 609.0 |
| qwen3.6-36b | easy_002 | 2 | 0 | 1 | none | none | 3221 | 2281 | 20.9 |
| qwen3.6-36b | easy_002 | 3 | 0 | 1 | none | none | 5615 | 1698 | 15.6 |
| qwen3.6-36b | easy_002 | 4 | 0 | 1 | none | none | 7426 | 1409 | 13.2 |
| qwen3.6-36b | easy_002 | 5 | 0 | 1 | none | none | 8948 | 1478 | 13.8 |
| qwen3.6-36b | easy_003 | 1 | 1 | 0 | - | - | 2162 | 1169 | 10.8 |
| qwen3.6-36b | medium_001 | 1 | 1 | 0 | - | - | 2555 | 5121 | 47.7 |
| qwen3.6-36b | medium_002 | 1 | 1 | 0 | - | - | 2553 | 4880 | 46.3 |
| qwen3.6-36b | medium_004 | 1 | 0 | 1 | - | - | 2557 | 1719 | 16.3 |
| qwen3.6-36b | medium_004 | 2 | 0 | 1 | none | none | 4389 | 536 | 5.3 |
| qwen3.6-36b | medium_004 | 3 | 0 | 1 | none | none | 5038 | 536 | 5.2 |
| qwen3.6-36b | medium_004 | 4 | 0 | 1 | none | none | 5687 | 395 | 3.9 |
| qwen3.6-36b | medium_004 | 5 | 0 | 1 | none | none | 6195 | 536 | 5.2 |
| qwen3.6-36b | hard_001 | 1 | 1 | 0 | - | - | 2729 | 6072 | 59.4 |
| qwen3.6-36b | hard_002 | 1 | 0 | 1 | - | - | 2706 | 10425 | 104.1 |
| qwen3.6-36b | hard_002 | 2 | 0 | 1 | none | none | 13244 | 4958 | 55.6 |
| qwen3.6-36b | hard_002 | 3 | 0 | 1 | none | none | 18315 | 4134 | 43.0 |
| qwen3.6-36b | hard_002 | 4 | 0 | 1 | none | none | 22562 | 2379 | 26.0 |
| qwen3.6-36b | hard_002 | 5 | 0 | 1 | none | none | 25054 | 2379 | 27.2 |
| qwen3.6-36b | hard_003 | 1 | 1 | 2 | - | - | 2707 | 6954 | 75.6 |
| qwen3.6-36b | hard_003 | 2 | 1 | 2 | none | none | 9728 | 3410 | 37.1 |
| qwen3.6-36b | hard_003 | 3 | 1 | 2 | none | none | 13205 | 2877 | 38.2 |
| qwen3.6-36b | hard_003 | 4 | 1 | 2 | none | none | 16149 | 2873 | 34.5 |
| qwen3.6-36b | hard_003 | 5 | 1 | 2 | none | none | 19089 | 2218 | 41.6 |
| qwen3.6-36b | hard_004 | 1 | 1 | 0 | - | - | 2691 | 4534 | 76.9 |
| qwen3.6-36b-thinking | easy_001 | 1 | 1 | 0 | - | - | 2168 | 3874 | 46.9 |
| qwen3.6-36b-thinking | easy_002 | 1 | 1 | UNSOLVABLE? | - | - | 2174 | 4222 | 50.7 |
| qwen3.6-36b-thinking | easy_002 | 2 | 1 | UNSOLVABLE | none | none | 2677 | 12549 | 119.5 |
| qwen3.6-36b-thinking | easy_003 | 1 | 1 | 0 | - | - | 2160 | 3058 | 23.4 |
| qwen3.6-36b-thinking | medium_001 | 1 | 1 | 0 | - | - | 2553 | 6619 | 51.5 |
| qwen3.6-36b-thinking | medium_002 | 1 | 0 | 1 | - | - | 2551 | 9275 | 78.4 |
| qwen3.6-36b-thinking | medium_002 | 2 | 0 | 1 | none | none | 3168 | 6974 | 60.5 |
| qwen3.6-36b-thinking | medium_002 | 3 | 0 | 1 | none | none | 3785 | 7036 | 62.9 |
| qwen3.6-36b-thinking | medium_002 | 4 | 0 | 1 | none | none | 4402 | 7072 | 64.8 |
| qwen3.6-36b-thinking | medium_002 | 5 | 1 | 0 | Turtle syntax @ - | none | 5019 | 9981 | 93.9 |
| qwen3.6-36b-thinking | medium_004 | 1 | 1 | UNSOLVABLE? | - | - | 2555 | 4285 | 40.8 |
| qwen3.6-36b-thinking | medium_004 | 2 | 1 | UNSOLVABLE | none | none | 2978 | 2749 | 647.3 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| qwen3.8-27b-thinking | easy_001 | 1 | 4.9 | 6.3 |
| qwen3.8-27b-thinking | easy_002 | 2 | 27.3 | 27.9 |
| qwen3.8-27b-thinking | easy_003 | 1 | 4.5 | 5.8 |
| qwen3.8-27b-thinking | medium_001 | 2 | 21.4 | 24.7 |
| qwen3.8-27b-thinking | medium_002 | 1 | 13.1 | 14.9 |
| qwen3.8-27b-thinking | medium_004 | 2 | 7.2 | 8.4 |
| qwen3.8-27b-thinking | hard_001 | 1 | 34.0 | 36.4 |
| qwen3.8-27b-thinking | hard_002 | 2 | 51.8 | 51.8 |
| qwen3.8-27b-thinking | hard_003 | 1 | 15.2 | 17.5 |
| qwen3.8-27b-thinking | hard_004 | 1 | 12.5 | 14.7 |
| qwen3.8-flash-next | easy_001 | 1 | 5.1 | 7.8 |
| qwen3.8-flash-next | easy_002 | 2 | 18.3 | 18.3 |
| qwen3.8-flash-next | easy_003 | 1 | 9.3 | 10.5 |
| qwen3.8-flash-next | medium_001 | 1 | 17.1 | 18.7 |
| qwen3.8-flash-next | medium_002 | 4 | 69.7 | 72.8 |
| qwen3.8-flash-next | medium_004 | 2 | 9.2 | 9.2 |
| qwen3.8-flash-next | hard_001 | 5 | 94.5 | 105.1 |
| qwen3.8-flash-next | hard_002 | 5 | 116.6 | 127.8 |
| qwen3.8-flash-next | hard_003 | 5 | 94.1 | 103.8 |
| qwen3.8-flash-next | hard_004 | 3 | 55.9 | 61.5 |
| maki-chat | easy_001 | 1 | 5.5 | 9.0 |
| maki-chat | easy_002 | 4 | 21.6 | 25.9 |
| maki-chat | easy_003 | 1 | 5.5 | 7.9 |
| maki-chat | medium_001 | 5 | 37.4 | 47.6 |
| maki-chat | medium_002 | 1 | 17.6 | 19.3 |
| maki-chat | medium_004 | 2 | 7.8 | 7.8 |
| maki-chat | hard_001 | 1 | 32.1 | 34.2 |
| maki-chat | hard_002 | 2 | 43.7 | 45.4 |
| maki-chat | hard_003 | 2 | 12.1 | 18.3 |
| maki-chat | hard_004 | 1 | 12.3 | 14.5 |
| qwen3.8-27b-short | easy_001 | 1 | 5.5 | 10.3 |
| qwen3.8-27b-short | easy_002 | 2 | 20.9 | 20.9 |
| qwen3.8-27b-short | easy_003 | 2 | 4.2 | 7.6 |
| qwen3.8-27b-short | medium_001 | 1 | 20.1 | 21.9 |
| qwen3.8-27b-short | medium_002 | 1 | 18.1 | 20.9 |
| qwen3.8-27b-short | medium_004 | 2 | 5.2 | 5.7 |
| qwen3.8-27b-short | hard_001 | 1 | 31.3 | 33.8 |
| qwen3.8-27b-short | hard_002 | 2 | 53.2 | 53.3 |
| qwen3.8-27b-short | hard_003 | 1 | 12.1 | 14.2 |
| qwen3.8-27b-short | hard_004 | 1 | 22.5 | 24.6 |
| qwen3.8-27b | easy_001 | 1 | 6.2 | 11.5 |
| qwen3.8-27b | easy_002 | 2 | 17.4 | 17.5 |
| qwen3.8-27b | easy_003 | 2 | 5.2 | 8.6 |
| qwen3.8-27b | medium_001 | 2 | 11.3 | 15.0 |
| qwen3.8-27b | medium_002 | 1 | 16.1 | 18.1 |
| qwen3.8-27b | medium_004 | 2 | 4.3 | 5.3 |
| qwen3.8-27b | hard_001 | 1 | 25.6 | 28.9 |
| qwen3.8-27b | hard_002 | 2 | 62.3 | 62.3 |
| qwen3.8-27b | hard_003 | 1 | 15.2 | 17.3 |
| qwen3.8-27b | hard_004 | 1 | 22.5 | 25.8 |
| gemma4-12b | easy_001 | 1 | 15.1 | 16.6 |
| gemma4-12b | easy_002 | 2 | 37.2 | 38.6 |
| gemma4-12b | easy_003 | 1 | 16.0 | 17.2 |
| gemma4-12b | medium_001 | 1 | 28.7 | 30.4 |
| gemma4-12b | medium_002 | 1 | 42.6 | 44.3 |
| gemma4-12b | medium_004 | 2 | 19.0 | 20.4 |
| gemma4-12b | hard_001 | 5 | 215.3 | 230.3 |
| gemma4-12b | hard_002 | 2 | 73.9 | 73.9 |
| gemma4-12b | hard_003 | 5 | 216.1 | 228.0 |
| gemma4-12b | hard_004 | 1 | 43.5 | 45.7 |
| llama-3.3-70b | easy_001 | 1 | 27.7 | 29.1 |
| llama-3.3-70b | easy_002 | 5 | 369.1 | 378.9 |
| llama-3.3-70b | easy_003 | 2 | 74.7 | 77.6 |
| llama-3.3-70b | medium_001 | 5 | 321.6 | 330.4 |
| llama-3.3-70b | medium_002 | 5 | 303.3 | 311.9 |
| llama-3.3-70b | medium_004 | 5 | 220.6 | 227.4 |
| llama-3.3-70b | hard_001 | 5 | 145.9 | 158.3 |
| llama-3.3-70b | hard_002 | 5 | 161.6 | 171.6 |
| llama-3.3-70b | hard_003 | 5 | 162.1 | 171.0 |
| llama-3.3-70b | hard_004 | 5 | 154.0 | 164.4 |
| gemma4-26b-thinking | easy_001 | 1 | 79.1 | 83.0 |
| gemma4-26b-thinking | easy_002 | 2 | 131.3 | 132.3 |
| gemma4-26b-thinking | easy_003 | 1 | 51.2 | 52.4 |
| gemma4-26b-thinking | medium_001 | 1 | 105.0 | 106.7 |
| gemma4-26b-thinking | medium_002 | 1 | 90.3 | 92.3 |
| gemma4-26b-thinking | medium_004 | 2 | 104.5 | 105.8 |
| gemma4-26b-thinking | hard_001 | 5 | 1220.0 | 1222.1 |
| gemma4-26b-thinking | hard_002 | 2 | 926.3 | 926.4 |
| gemma4-26b-thinking | hard_003 | 5 | 417.2 | 417.3 |
| gemma4-26b-thinking | hard_004 | 1 | 36.1 | 38.2 |
| ministral-3-14b | easy_001 | 1 | 4.7 | 6.3 |
| ministral-3-14b | easy_002 | 2 | 7.5 | 7.5 |
| ministral-3-14b | easy_003 | 1 | 4.3 | 7.0 |
| ministral-3-14b | medium_001 | 3 | 20.7 | 24.6 |
| ministral-3-14b | medium_002 | 2 | 15.1 | 16.9 |
| ministral-3-14b | medium_004 | 2 | 11.5 | 11.5 |
| ministral-3-14b | hard_001 | 5 | 51.7 | 56.4 |
| ministral-3-14b | hard_002 | 2 | 10.8 | 10.9 |
| ministral-3-14b | hard_003 | 2 | 6.6 | 7.8 |
| ministral-3-14b | hard_004 | 2 | 21.0 | 21.0 |
| minicpm5-2b | easy_001 | 5 | 38.1 | 43.3 |
| minicpm5-2b | easy_002 | 2 | 39.6 | 40.5 |
| minicpm5-2b | easy_003 | 1 | 17.9 | 19.1 |
| minicpm5-2b | medium_001 | 1 | 30.3 | 31.9 |
| minicpm5-2b | medium_002 | 5 | 41.3 | 42.9 |
| minicpm5-2b | medium_004 | 2 | 25.8 | 25.8 |
| minicpm5-2b | hard_001 | 5 | 314.3 | 323.0 |
| minicpm5-2b | hard_002 | 2 | 168.8 | 168.8 |
| minicpm5-2b | hard_003 | 5 | 166.3 | 177.2 |
| minicpm5-2b | hard_004 | 1 | 84.6 | 86.7 |
| qwen3.5-122b | easy_001 | 1 | 30.5 | 34.6 |
| qwen3.5-122b | easy_002 | 5 | 52.1 | 52.1 |
| qwen3.5-122b | easy_003 | 1 | 17.3 | 20.4 |
| qwen3.5-122b | medium_001 | 1 | 92.8 | 95.5 |
| qwen3.5-122b | medium_002 | 1 | 33.8 | 35.7 |
| qwen3.5-122b | medium_004 | 2 | 23.5 | 23.9 |
| qwen3.5-122b | hard_001 | 5 | 271.4 | 280.9 |
| qwen3.5-122b | hard_002 | 2 | 168.7 | 168.7 |
| qwen3.5-122b | hard_003 | 1 | 127.9 | 130.0 |
| qwen3.5-122b | hard_004 | 5 | 203.6 | 214.0 |
| qwen3.5-122b-thinking | easy_001 | 1 | 92.0 | 93.4 |
| qwen3.5-122b-thinking | easy_002 | 2 | 110.5 | 110.9 |
| qwen3.5-122b-thinking | easy_003 | 1 | 39.6 | 41.2 |
| qwen3.5-122b-thinking | medium_001 | 1 | 133.7 | 135.3 |
| qwen3.5-122b-thinking | medium_002 | 1 | 109.5 | 111.4 |
| qwen3.5-122b-thinking | medium_004 | 2 | 92.5 | 93.6 |
| qwen3.5-122b-thinking | hard_001 | 1 | 143.7 | 145.9 |
| qwen3.5-122b-thinking | hard_002 | 2 | 324.1 | 324.1 |
| qwen3.5-122b-thinking | hard_003 | 1 | 105.7 | 107.8 |
| qwen3.5-122b-thinking | hard_004 | 1 | 115.5 | 117.5 |
| qwen3.6-36b | easy_001 | 2 | 32.3 | 37.0 |
| qwen3.6-36b | easy_002 | 5 | 672.4 | 672.4 |
| qwen3.6-36b | easy_003 | 1 | 10.8 | 12.0 |
| qwen3.6-36b | medium_001 | 1 | 47.7 | 49.4 |
| qwen3.6-36b | medium_002 | 1 | 46.3 | 48.0 |
| qwen3.6-36b | medium_004 | 5 | 36.0 | 36.0 |
| qwen3.6-36b | hard_001 | 1 | 59.4 | 61.5 |
| qwen3.6-36b | hard_002 | 5 | 255.9 | 256.0 |
| qwen3.6-36b | hard_003 | 5 | 227.0 | 237.8 |
| qwen3.6-36b | hard_004 | 1 | 76.9 | 79.1 |
| qwen3.6-36b-thinking | easy_001 | 1 | 46.9 | 48.2 |
| qwen3.6-36b-thinking | easy_002 | 2 | 170.3 | 171.0 |
| qwen3.6-36b-thinking | easy_003 | 1 | 23.4 | 24.6 |
| qwen3.6-36b-thinking | medium_001 | 1 | 51.5 | 53.4 |
| qwen3.6-36b-thinking | medium_002 | 5 | 360.5 | 364.2 |
| qwen3.6-36b-thinking | medium_004 | 2 | 688.1 | 688.1 |
