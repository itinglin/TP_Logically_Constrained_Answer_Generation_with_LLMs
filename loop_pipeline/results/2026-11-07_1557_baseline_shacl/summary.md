# Experiment 2026-11-07_1557_baseline_shacl

- **started**: 2026-11-07T15:57:38+03:00
- **wall-clock seconds**: 2921.0
- **finished**: 2026-11-07T16:46:19+03:00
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
| maki-chat | solved (r1) | UNSOLVABLE ok (r5) | solved (r1) | solved (r1) | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | solved (r1) |
| ministral-3-14b | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | UNSOLVABLE wrong (r2) | solved (r2) | UNSOLVABLE ok (r2) | UNSOLVABLE wrong (r2) | UNSOLVABLE ok (r2) | solved (r2) | UNSOLVABLE wrong (r2) |
| minicpm5-2b | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | failed (r5) | solved (r1) | UNSOLVABLE ok (r2) | failed (r5) | UNSOLVABLE ok (r2) | solved (r1) | UNSOLVABLE wrong (r2) |
| gemma4-12b | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | solved (r1) | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | UNSOLVABLE ok (r2) | UNSOLVABLE wrong (r2) | solved (r1) |
| qwen3.5-122b-thinking | solved (r1) | failed (r5) | solved (r1) | solved (r1) | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | solved (r1) |
| llama-3.3-70b | solved (r1) | UNSOLVABLE ok (r5) | solved (r1) | failed (r5) | failed (r5) | failed (r5) | failed (r5) | failed (r5) | failed (r5) | failed (r5) |
| qwen3.5-122b | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | solved (r1) | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | UNSOLVABLE ok (r2) | failed (r5) | solved (r1) |
| gemma4-26b-thinking | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | solved (r1) | solved (r1) | UNSOLVABLE ok (r2) | solved (r5) | UNSOLVABLE ok (r2) | solved (r1) | solved (r1) |
| qwen3.6-36b | failed (r5) | failed (r5) | solved (r2) | failed (r5) | solved (r2) | UNSOLVABLE ok (r3) | failed (r5) | failed (r5) | failed (r5) | failed (r5) |
| qwen3.6-36b-thinking | solved (r1) | incomplete (r1) | - | - | - | - | - | - | - | - |
| qwen3.8-27b | solved (r1) | UNSOLVABLE ok (r2) | solved (r2) | solved (r1) | solved (r1) | UNSOLVABLE ok (r2) | UNSOLVABLE wrong (r2) | UNSOLVABLE ok (r2) | solved (r1) | solved (r1) |
| qwen3.8-27b-short | solved (r1) | UNSOLVABLE ok (r3) | solved (r5) | solved (r1) | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | solved (r1) |
| qwen3.8-27b-thinking | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | solved (r2) | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | UNSOLVABLE ok (r2) | solved (r2) | solved (r1) |
| qwen3.8-flash-next | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | solved (r2) | solved (r2) | UNSOLVABLE ok (r2) | failed (r5) | failed (r5) | failed (r5) | solved (r5) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| maki-chat | 7/7 | 0 | 7 | 1.0 | 3/3 | 0 | 16/16 | 50620 | 7200 | 189 | 169 | 16.9 | 10.6 |
| ministral-3-14b | 4/7 | 3 | 2 | 1.5 | 3/3 | 3 | 18/18 | 25473 | 4572 | 156 | 144 | 14.4 | 8.0 |
| minicpm5-2b | 4/7 | 3 | 4 | 1.0 | 3/3 | 1 | 12/22 | 86332 | 7686 | 1329 | 1319 | 131.9 | 59.9 |
| gemma4-12b | 6/7 | 1 | 6 | 1.0 | 3/3 | 1 | 14/14 | 25653 | 4733 | 602 | 588 | 58.8 | 42.0 |
| qwen3.5-122b-thinking | 7/7 | 0 | 7 | 1.0 | 2/3 | 0 | 12/16 | 97290 | 9017 | 1789 | 1773 | 177.3 | 110.8 |
| llama-3.3-70b | 2/7 | 5 | 2 | 1.0 | 1/3 | 0 | 34/42 | 44291 | 5827 | 2007 | 1936 | 193.6 | 46.1 |
| qwen3.5-122b | 6/7 | 1 | 6 | 1.0 | 3/3 | 0 | 17/17 | 86774 | 11910 | 1179 | 1153 | 115.3 | 67.8 |
| gemma4-26b-thinking | 7/7 | 0 | 6 | 1.6 | 3/3 | 0 | 13/17 | 155551 | 12167 | 2921 | 2908 | 290.8 | 171.1 |
| qwen3.6-36b | 2/7 | 5 | 0 | 2.0 | 1/3 | 0 | 26/42 | 120584 | 11881 | 1380 | 1330 | 133.0 | 31.7 |
| qwen3.6-36b-thinking | 1/1 | 0 | 1 | 1.0 | 0/1 | 0 | 1/2 | 7927 | 6134 | 1976 | 173 | 86.5 | 86.5 |
| qwen3.8-27b | 6/7 | 1 | 5 | 1.2 | 3/3 | 1 | 15/15 | 56529 | 7886 | 195 | 183 | 18.3 | 12.2 |
| qwen3.8-27b-short | 7/7 | 0 | 6 | 1.6 | 3/3 | 0 | 18/18 | 50356 | 6087 | 186 | 162 | 16.2 | 9.0 |
| qwen3.8-27b-thinking | 7/7 | 0 | 5 | 1.3 | 3/3 | 0 | 15/15 | 57464 | 6621 | 203 | 187 | 18.7 | 12.4 |
| qwen3.8-flash-next | 5/7 | 2 | 2 | 2.2 | 2/3 | 0 | 26/30 | 104011 | 6394 | 536 | 493 | 49.3 | 16.4 |

### Answer format and UNSOLVABLE confirmations

| model | rounds with final answer format | UNSOLVABLE confirmations asked | UNSOLVABLE withdrawn | withdrawn, then solved |
|---|---|---|---|---|
| maki-chat | 16/16 | 4 | 1 | 0 |
| ministral-3-14b | 18/18 | 7 | 1 | 1 |
| minicpm5-2b | 22/22 | 4 | 0 | 0 |
| gemma4-12b | 14/14 | 4 | 0 | 0 |
| qwen3.5-122b-thinking | 12/16 | 2 | 0 | 0 |
| llama-3.3-70b | 34/42 | 0 | 0 | 0 |
| qwen3.5-122b | 17/17 | 3 | 0 | 0 |
| gemma4-26b-thinking | 17/17 | 3 | 0 | 0 |
| qwen3.6-36b | 33/42 | 1 | 0 | 0 |
| qwen3.6-36b-thinking | 1/2 | 0 | 0 | 0 |
| qwen3.8-27b | 15/15 | 4 | 0 | 0 |
| qwen3.8-27b-short | 18/18 | 3 | 0 | 0 |
| qwen3.8-27b-thinking | 15/15 | 3 | 0 | 0 |
| qwen3.8-flash-next | 9/30 | 2 | 0 | 0 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| maki-chat | easy_001 | 0 | - |
| maki-chat | easy_002 | 9 -> UNSOLVABLE? (-3/+0) -> 13 (-0/+9) -> UNSOLVABLE? (-9/+0) -> UNSOLVABLE (-0/+0) | Book Consistency x10, Rule 3 x10, Shelf Consistency x2 |
| maki-chat | easy_003 | 0 | - |
| maki-chat | medium_001 | 0 | - |
| maki-chat | medium_002 | 0 | - |
| maki-chat | medium_004 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| maki-chat | hard_001 | 0 | - |
| maki-chat | hard_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| maki-chat | hard_003 | 0 | - |
| maki-chat | hard_004 | 0 | - |
| ministral-3-14b | easy_001 | 0 | - |
| ministral-3-14b | easy_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | easy_003 | 0 | - |
| ministral-3-14b | medium_001 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | medium_002 | 1 -> 0 (-1/+0) | Rule 7 x1 |
| ministral-3-14b | medium_004 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | hard_001 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | hard_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | hard_003 | UNSOLVABLE? -> 0 (-0/+0) | - |
| ministral-3-14b | hard_004 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| minicpm5-2b | easy_001 | 0 | - |
| minicpm5-2b | easy_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| minicpm5-2b | easy_003 | 0 | - |
| minicpm5-2b | medium_001 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x5 |
| minicpm5-2b | medium_002 | 0 | - |
| minicpm5-2b | medium_004 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| minicpm5-2b | hard_001 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x5 |
| minicpm5-2b | hard_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| minicpm5-2b | hard_003 | 0 | - |
| minicpm5-2b | hard_004 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| gemma4-12b | easy_001 | 0 | - |
| gemma4-12b | easy_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| gemma4-12b | easy_003 | 0 | - |
| gemma4-12b | medium_001 | 0 | - |
| gemma4-12b | medium_002 | 0 | - |
| gemma4-12b | medium_004 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| gemma4-12b | hard_001 | 0 | - |
| gemma4-12b | hard_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| gemma4-12b | hard_003 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| gemma4-12b | hard_004 | 0 | - |
| qwen3.5-122b-thinking | easy_001 | 0 | - |
| qwen3.5-122b-thinking | easy_002 | 5 -> 1 (-2/+1) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Rule 3 x4, Turtle syntax x4, Rule 4 x1 |
| qwen3.5-122b-thinking | easy_003 | 0 | - |
| qwen3.5-122b-thinking | medium_001 | 0 | - |
| qwen3.5-122b-thinking | medium_002 | 0 | - |
| qwen3.5-122b-thinking | medium_004 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.5-122b-thinking | hard_001 | 0 | - |
| qwen3.5-122b-thinking | hard_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.5-122b-thinking | hard_003 | 0 | - |
| qwen3.5-122b-thinking | hard_004 | 0 | - |
| llama-3.3-70b | easy_001 | 0 | - |
| llama-3.3-70b | easy_002 | 1 -> 18 (-1/+17) -> 18 (-0/+0) -> 18 (-0/+0) -> UNSOLVABLE (-17/+0) | Rule 4 x24, Rule 1 x9, Rule 2 x9 |
| llama-3.3-70b | easy_003 | 0 | - |
| llama-3.3-70b | medium_001 | 1 -> 14 (-1/+13) -> 16 (-0/+1) -> 16 (-0/+0) -> 1 (-14/+1) | Rule 4 x15, Shelf Consistency x15, Book Consistency x6 |
| llama-3.3-70b | medium_002 | 5 -> 5 (-1/+1) -> 4 (-1/+0) -> 4 (-0/+0) -> 4 (-0/+0) | Book Consistency x10, Shelf Consistency x10, Rule 3 x1 |
| llama-3.3-70b | medium_004 | 1 -> 10 (-1/+6) -> 8 (-3/+1) -> 1 (-4/+1) -> 1 (-0/+0) | Rule 3 x10, Book Consistency x4, Turtle syntax x3 |
| llama-3.3-70b | hard_001 | 25 -> 25 (-0/+0) -> 1 (-20/+1) -> 25 (-1/+20) -> 28 (-3/+3) | Shelf Consistency x31, Rule 3 x16, Rule 4 x16 |
| llama-3.3-70b | hard_002 | 6 -> 7 (-0/+0) -> 7 (-0/+0) -> 10 (-1/+3) -> 1 (-6/+1) | Topic Hierarchy Consistency x12, Rule 3 x9, Rule 4 x8 |
| llama-3.3-70b | hard_003 | 4 -> 4 (-1/+1) -> 3 (-1/+0) -> 3 (-1/+1) -> 3 (-0/+0) | Topic Hierarchy Consistency x10, Rule 4 x5, Shelf Consistency x2 |
| llama-3.3-70b | hard_004 | 10 -> 8 (-4/+2) -> 10 (-1/+3) -> 13 (-1/+1) -> 10 (-1/+0) | Topic Hierarchy Consistency x20, Book Consistency x10, Shelf Consistency x8 |
| qwen3.5-122b | easy_001 | 0 | - |
| qwen3.5-122b | easy_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.5-122b | easy_003 | 0 | - |
| qwen3.5-122b | medium_001 | 0 | - |
| qwen3.5-122b | medium_002 | 0 | - |
| qwen3.5-122b | medium_004 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.5-122b | hard_001 | 0 | - |
| qwen3.5-122b | hard_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.5-122b | hard_003 | 2 -> 2 (-0/+0) -> 2 (-0/+0) -> 2 (-0/+0) -> 2 (-0/+0) | Topic Hierarchy Consistency x10 |
| qwen3.5-122b | hard_004 | 0 | - |
| gemma4-26b-thinking | easy_001 | 0 | - |
| gemma4-26b-thinking | easy_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| gemma4-26b-thinking | easy_003 | 0 | - |
| gemma4-26b-thinking | medium_001 | 0 | - |
| gemma4-26b-thinking | medium_002 | 0 | - |
| gemma4-26b-thinking | medium_004 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| gemma4-26b-thinking | hard_001 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 0 (-1/+0) | Turtle syntax x4 |
| gemma4-26b-thinking | hard_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| gemma4-26b-thinking | hard_003 | 0 | - |
| gemma4-26b-thinking | hard_004 | 0 | - |
| qwen3.6-36b | easy_001 | 8 -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) | Rule 4 x20, Shelf Consistency x20 |
| qwen3.6-36b | easy_002 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x5 |
| qwen3.6-36b | easy_003 | 6 -> 0 (-6/+0) | Book Consistency x6 |
| qwen3.6-36b | medium_001 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x5 |
| qwen3.6-36b | medium_002 | 1 -> 0 (-1/+0) | Shelf Consistency x1 |
| qwen3.6-36b | medium_004 | 1 -> UNSOLVABLE? (-1/+0) -> UNSOLVABLE (-0/+0) | Turtle syntax x1 |
| qwen3.6-36b | hard_001 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Topic Hierarchy Consistency x5 |
| qwen3.6-36b | hard_002 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x5 |
| qwen3.6-36b | hard_003 | 2 -> 2 (-0/+0) -> 2 (-0/+0) -> 2 (-0/+0) -> 2 (-0/+0) | Topic Hierarchy Consistency x10 |
| qwen3.6-36b | hard_004 | 10 -> 10 (-0/+0) -> 10 (-0/+0) -> 10 (-0/+0) -> 10 (-0/+0) | Topic Hierarchy Consistency x30, Rule 3 x20 |
| qwen3.6-36b-thinking | easy_001 | 0 | - |
| qwen3.6-36b-thinking | easy_002 | 1 | Turtle syntax x1 |
| qwen3.8-27b | easy_001 | 0 | - |
| qwen3.8-27b | easy_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-27b | easy_003 | 2 -> 0 (-2/+0) | Rule 3 x1, Rule 4 x1 |
| qwen3.8-27b | medium_001 | 0 | - |
| qwen3.8-27b | medium_002 | 0 | - |
| qwen3.8-27b | medium_004 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-27b | hard_001 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-27b | hard_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-27b | hard_003 | 0 | - |
| qwen3.8-27b | hard_004 | 0 | - |
| qwen3.8-27b-short | easy_001 | 0 | - |
| qwen3.8-27b-short | easy_002 | 12 -> UNSOLVABLE? (-10/+0) -> UNSOLVABLE (-0/+0) | Book Consistency x8, Rule 3 x3, Rule 4 x1 |
| qwen3.8-27b-short | easy_003 | 1 -> 1 (-0/+0) -> 4 (-1/+2) -> 4 (-0/+0) -> 0 (-2/+0) | Rule 3 x8, Rule 4 x2 |
| qwen3.8-27b-short | medium_001 | 0 | - |
| qwen3.8-27b-short | medium_002 | 0 | - |
| qwen3.8-27b-short | medium_004 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-27b-short | hard_001 | 0 | - |
| qwen3.8-27b-short | hard_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-27b-short | hard_003 | 0 | - |
| qwen3.8-27b-short | hard_004 | 0 | - |
| qwen3.8-27b-thinking | easy_001 | 0 | - |
| qwen3.8-27b-thinking | easy_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-27b-thinking | easy_003 | 0 | - |
| qwen3.8-27b-thinking | medium_001 | 2 -> 0 (-1/+0) | Book Consistency x2 |
| qwen3.8-27b-thinking | medium_002 | 0 | - |
| qwen3.8-27b-thinking | medium_004 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-27b-thinking | hard_001 | 0 | - |
| qwen3.8-27b-thinking | hard_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-27b-thinking | hard_003 | 1 -> 0 (-1/+0) | Rule 4 x1 |
| qwen3.8-27b-thinking | hard_004 | 0 | - |
| qwen3.8-flash-next | easy_001 | 0 | - |
| qwen3.8-flash-next | easy_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-flash-next | easy_003 | 0 | - |
| qwen3.8-flash-next | medium_001 | 1 -> 0 (-1/+0) | Turtle syntax x1 |
| qwen3.8-flash-next | medium_002 | 1 -> 0 (-1/+0) | Turtle syntax x1 |
| qwen3.8-flash-next | medium_004 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-flash-next | hard_001 | 8 -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) | Topic Hierarchy Consistency x30, Book Consistency x5, Shelf Consistency x5 |
| qwen3.8-flash-next | hard_002 | 8 -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) | Topic Hierarchy Consistency x30, Book Consistency x5, Shelf Consistency x5 |
| qwen3.8-flash-next | hard_003 | 8 -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) | Topic Hierarchy Consistency x30, Book Consistency x5, Shelf Consistency x5 |
| qwen3.8-flash-next | hard_004 | 1 -> 5 (-1/+3) -> 1 (-3/+1) -> 8 (-1/+3) -> 0 (-3/+0) | Topic Hierarchy Consistency x9, Turtle syntax x2, Book Consistency x2 |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| maki-chat | easy_001 | 1 | 1 | 0 | - | - | 2170 | 1576 | 5.2 |
| maki-chat | easy_002 | 1 | 1 | 9 | - | - | 2176 | 368 | 1.0 |
| maki-chat | easy_002 | 2 | 1 | UNSOLVABLE? | Book Consistency @ http://example.org/problem#BookPresenceCheck, Rule 3 @ Shelf_S1, Shelf Consistency @ http://example.org/problem#ShelfPresenceCheck | none | 2615 | 3180 | 10.9 |
| maki-chat | easy_002 | 3 | 1 | 13 | none | Book Consistency @ B1, Book Consistency @ B2, Book Consistency @ B3, Book Consistency @ B4 (+5 more) | 5856 | 311 | 1.0 |
| maki-chat | easy_002 | 4 | 1 | UNSOLVABLE? | Book Consistency @ B1, Book Consistency @ B2, Book Consistency @ B3, Book Consistency @ B4 (+5 more) | none | 6238 | 1677 | 6.4 |
| maki-chat | easy_002 | 5 | 1 | UNSOLVABLE | none | none | 7976 | 617 | 2.2 |
| maki-chat | easy_003 | 1 | 1 | 0 | - | - | 2162 | 1582 | 4.6 |
| maki-chat | medium_001 | 1 | 1 | 0 | - | - | 2555 | 2822 | 8.9 |
| maki-chat | medium_002 | 1 | 1 | 0 | - | - | 2553 | 6328 | 19.2 |
| maki-chat | medium_004 | 1 | 1 | UNSOLVABLE? | - | - | 2557 | 902 | 3.2 |
| maki-chat | medium_004 | 2 | 1 | UNSOLVABLE | none | none | 3520 | 428 | 1.5 |
| maki-chat | hard_001 | 1 | 1 | 0 | - | - | 2729 | 6049 | 18.2 |
| maki-chat | hard_002 | 1 | 1 | UNSOLVABLE? | - | - | 2706 | 10606 | 35.5 |
| maki-chat | hard_002 | 2 | 1 | UNSOLVABLE | none | none | 13373 | 2612 | 10.7 |
| maki-chat | hard_003 | 1 | 1 | 0 | - | - | 2707 | 4933 | 17.0 |
| maki-chat | hard_004 | 1 | 1 | 0 | - | - | 2691 | 6629 | 23.6 |
| ministral-3-14b | easy_001 | 1 | 1 | 0 | - | - | 2109 | 1314 | 7.7 |
| ministral-3-14b | easy_002 | 1 | 1 | UNSOLVABLE? | - | - | 2115 | 1012 | 5.6 |
| ministral-3-14b | easy_002 | 2 | 1 | UNSOLVABLE | none | none | 3179 | 666 | 3.8 |
| ministral-3-14b | easy_003 | 1 | 1 | 0 | - | - | 2101 | 754 | 4.3 |
| ministral-3-14b | medium_001 | 1 | 1 | UNSOLVABLE? | - | - | 2467 | 1436 | 8.0 |
| ministral-3-14b | medium_001 | 2 | 1 | UNSOLVABLE | none | none | 3955 | 1475 | 8.4 |
| ministral-3-14b | medium_002 | 1 | 1 | 1 | - | - | 2467 | 1492 | 8.4 |
| ministral-3-14b | medium_002 | 2 | 1 | 0 | Rule 7 @ S3 | none | 4020 | 2003 | 11.3 |
| ministral-3-14b | medium_004 | 1 | 1 | UNSOLVABLE? | - | - | 2470 | 413 | 2.4 |
| ministral-3-14b | medium_004 | 2 | 1 | UNSOLVABLE | none | none | 2935 | 553 | 3.2 |
| ministral-3-14b | hard_001 | 1 | 1 | UNSOLVABLE? | - | - | 2644 | 2378 | 13.4 |
| ministral-3-14b | hard_001 | 2 | 1 | UNSOLVABLE | none | none | 5074 | 2593 | 14.6 |
| ministral-3-14b | hard_002 | 1 | 1 | UNSOLVABLE? | - | - | 2619 | 2316 | 12.9 |
| ministral-3-14b | hard_002 | 2 | 1 | UNSOLVABLE | none | none | 4987 | 1646 | 9.3 |
| ministral-3-14b | hard_003 | 1 | 1 | UNSOLVABLE? | - | - | 2620 | 1638 | 9.2 |
| ministral-3-14b | hard_003 | 2 | 1 | 0 | none | none | 4310 | 1293 | 7.3 |
| ministral-3-14b | hard_004 | 1 | 1 | UNSOLVABLE? | - | - | 2604 | 1499 | 8.4 |
| ministral-3-14b | hard_004 | 2 | 1 | UNSOLVABLE | none | none | 4155 | 992 | 5.6 |
| minicpm5-2b | easy_001 | 1 | 1 | 0 | - | - | 2110 | 2090 | 15.0 |
| minicpm5-2b | easy_002 | 1 | 1 | UNSOLVABLE? | - | - | 2116 | 2488 | 17.4 |
| minicpm5-2b | easy_002 | 2 | 1 | UNSOLVABLE | none | none | 2296 | 1573 | 11.1 |
| minicpm5-2b | easy_003 | 1 | 1 | 0 | - | - | 2102 | 2586 | 18.3 |
| minicpm5-2b | medium_001 | 1 | 0 | 1 | - | - | 2489 | 5285 | 37.3 |
| minicpm5-2b | medium_001 | 2 | 0 | 1 | none | none | 2968 | 376 | 2.7 |
| minicpm5-2b | medium_001 | 3 | 0 | 1 | none | none | 3411 | 5511 | 39.0 |
| minicpm5-2b | medium_001 | 4 | 0 | 1 | none | none | 3890 | 376 | 2.9 |
| minicpm5-2b | medium_001 | 5 | 0 | 1 | none | none | 4333 | 376 | 2.6 |
| minicpm5-2b | medium_002 | 1 | 1 | 0 | - | - | 2487 | 3686 | 25.2 |
| minicpm5-2b | medium_004 | 1 | 1 | UNSOLVABLE? | - | - | 2491 | 1156 | 7.9 |
| minicpm5-2b | medium_004 | 2 | 1 | UNSOLVABLE | none | none | 2648 | 1301 | 9.0 |
| minicpm5-2b | hard_001 | 1 | 0 | 1 | - | - | 2653 | 8744 | 60.8 |
| minicpm5-2b | hard_001 | 2 | 0 | 1 | none | none | 4873 | 6912 | 48.6 |
| minicpm5-2b | hard_001 | 3 | 0 | 1 | none | none | 7192 | 2252 | 16.0 |
| minicpm5-2b | hard_001 | 4 | 0 | 1 | none | none | 9511 | 2252 | 16.3 |
| minicpm5-2b | hard_001 | 5 | 0 | 1 | none | none | 11830 | 2252 | 16.5 |
| minicpm5-2b | hard_002 | 1 | 1 | UNSOLVABLE? | - | - | 2634 | 7969 | 677.0 |
| minicpm5-2b | hard_002 | 2 | 1 | UNSOLVABLE | none | none | 2702 | 6838 | 66.7 |
| minicpm5-2b | hard_003 | 1 | 1 | 0 | - | - | 2629 | 8755 | 87.9 |
| minicpm5-2b | hard_004 | 1 | 1 | UNSOLVABLE? | - | - | 2618 | 6610 | 68.3 |
| minicpm5-2b | hard_004 | 2 | 1 | UNSOLVABLE | none | none | 2774 | 6944 | 72.2 |
| gemma4-12b | easy_001 | 1 | 1 | 0 | - | - | 2184 | 841 | 17.2 |
| gemma4-12b | easy_002 | 1 | 1 | UNSOLVABLE? | - | - | 2190 | 881 | 18.1 |
| gemma4-12b | easy_002 | 2 | 1 | UNSOLVABLE | none | none | 3128 | 588 | 12.4 |
| gemma4-12b | easy_003 | 1 | 1 | 0 | - | - | 2176 | 1006 | 20.6 |
| gemma4-12b | medium_001 | 1 | 1 | 0 | - | - | 2548 | 1790 | 37.7 |
| gemma4-12b | medium_002 | 1 | 1 | 0 | - | - | 2546 | 1348 | 28.8 |
| gemma4-12b | medium_004 | 1 | 1 | UNSOLVABLE? | - | - | 2550 | 347 | 7.7 |
| gemma4-12b | medium_004 | 2 | 1 | UNSOLVABLE | none | none | 2954 | 424 | 9.4 |
| gemma4-12b | hard_001 | 1 | 1 | 0 | - | - | 2715 | 8451 | 199.3 |
| gemma4-12b | hard_002 | 1 | 1 | UNSOLVABLE? | - | - | 2693 | 2094 | 48.5 |
| gemma4-12b | hard_002 | 2 | 1 | UNSOLVABLE | none | none | 4844 | 940 | 23.3 |
| gemma4-12b | hard_003 | 1 | 1 | UNSOLVABLE? | - | - | 2688 | 1975 | 49.4 |
| gemma4-12b | hard_003 | 2 | 1 | UNSOLVABLE | none | none | 4720 | 1348 | 34.1 |
| gemma4-12b | hard_004 | 1 | 1 | 0 | - | - | 2678 | 3620 | 81.4 |
| qwen3.5-122b-thinking | easy_001 | 1 | 1 | 0 | - | - | 2168 | 1320 | 24.3 |
| qwen3.5-122b-thinking | easy_002 | 1 | 1 | 5 | - | - | 2174 | 7692 | 133.7 |
| qwen3.5-122b-thinking | easy_002 | 2 | 0 | 1 | Rule 3 @ S1, Rule 4 @ S1 | Turtle syntax @ - | 2996 | 1191 | 18.8 |
| qwen3.5-122b-thinking | easy_002 | 3 | 0 | 1 | none | none | 3587 | 1342 | 21.5 |
| qwen3.5-122b-thinking | easy_002 | 4 | 0 | 1 | none | none | 4223 | 831 | 13.6 |
| qwen3.5-122b-thinking | easy_002 | 5 | 0 | 1 | none | none | 4341 | 482 | 7.8 |
| qwen3.5-122b-thinking | easy_003 | 1 | 1 | 0 | - | - | 2160 | 1657 | 26.3 |
| qwen3.5-122b-thinking | medium_001 | 1 | 1 | 0 | - | - | 2553 | 9199 | 140.2 |
| qwen3.5-122b-thinking | medium_002 | 1 | 1 | 0 | - | - | 2551 | 11112 | 162.4 |
| qwen3.5-122b-thinking | medium_004 | 1 | 1 | UNSOLVABLE? | - | - | 2555 | 4130 | 47.2 |
| qwen3.5-122b-thinking | medium_004 | 2 | 1 | UNSOLVABLE | none | none | 3199 | 4376 | 51.0 |
| qwen3.5-122b-thinking | hard_001 | 1 | 1 | 0 | - | - | 2727 | 12281 | 142.3 |
| qwen3.5-122b-thinking | hard_002 | 1 | 1 | UNSOLVABLE? | - | - | 2704 | 16402 | 759.0 |
| qwen3.5-122b-thinking | hard_002 | 2 | 1 | UNSOLVABLE | none | none | 3655 | 5458 | 52.5 |
| qwen3.5-122b-thinking | hard_003 | 1 | 1 | 0 | - | - | 2705 | 10746 | 95.3 |
| qwen3.5-122b-thinking | hard_004 | 1 | 1 | 0 | - | - | 2689 | 9071 | 76.9 |
| llama-3.3-70b | easy_001 | 1 | 1 | 0 | - | - | 2054 | 688 | 36.2 |
| llama-3.3-70b | easy_002 | 1 | 0 | 1 | - | - | 2060 | 869 | 48.1 |
| llama-3.3-70b | easy_002 | 2 | 1 | 18 | Turtle syntax @ - | Book Consistency @ http://example.org/problem#BookPresenceCheck, Rule 1 @ S1, Rule 1 @ S2, Rule 1 @ S3 (+13 more) | 3040 | 1016 | 55.2 |
| llama-3.3-70b | easy_002 | 3 | 1 | 18 | none | none | 4122 | 1041 | 56.5 |
| llama-3.3-70b | easy_002 | 4 | 1 | 18 | none | none | 5229 | 1155 | 66.0 |
| llama-3.3-70b | easy_002 | 5 | 1 | UNSOLVABLE | Book Consistency @ http://example.org/problem#BookPresenceCheck, Rule 1 @ S1, Rule 1 @ S2, Rule 1 @ S3 (+13 more) | none | 6450 | 1027 | 57.3 |
| llama-3.3-70b | easy_003 | 1 | 1 | 0 | - | - | 2046 | 598 | 33.6 |
| llama-3.3-70b | medium_001 | 1 | 0 | 1 | - | - | 2427 | 1160 | 68.4 |
| llama-3.3-70b | medium_001 | 2 | 1 | 14 | Turtle syntax @ - | Book Consistency @ http://example.org/problem#BookPresenceCheck, Rule 4 @ S1, Rule 4 @ S2, Rule 4 @ S3 (+9 more) | 3698 | 1390 | 80.6 |
| llama-3.3-70b | medium_001 | 3 | 1 | 16 | none | Rule 3 @ S2 | 5154 | 940 | 54.5 |
| llama-3.3-70b | medium_001 | 4 | 1 | 16 | none | none | 6160 | 1074 | 62.1 |
| llama-3.3-70b | medium_001 | 5 | 0 | 1 | Book Consistency @ http://example.org/problem#BookPresenceCheck, Rule 3 @ S2, Rule 4 @ S1, Rule 4 @ S2 (+10 more) | Turtle syntax @ - | 7300 | 801 | 46.8 |
| llama-3.3-70b | medium_002 | 1 | 1 | 5 | - | - | 2425 | 1637 | 93.7 |
| llama-3.3-70b | medium_002 | 2 | 1 | 5 | Rule 3 @ Shelf4 | Rule 4 @ Shelf1 | 4128 | 1521 | 87.9 |
| llama-3.3-70b | medium_002 | 3 | 1 | 4 | Rule 4 @ Shelf1 | none | 5715 | 1135 | 66.1 |
| llama-3.3-70b | medium_002 | 4 | 1 | 4 | none | none | 6916 | 659 | 38.4 |
| llama-3.3-70b | medium_002 | 5 | 1 | 4 | none | none | 7641 | 698 | 40.7 |
| llama-3.3-70b | medium_004 | 1 | 0 | 1 | - | - | 2429 | 549 | 31.4 |
| llama-3.3-70b | medium_004 | 2 | 1 | 10 | Turtle syntax @ - | Book Consistency @ http://example.org/problem#BookPresenceCheck, Rule 3 @ S2, Rule 3 @ S4, Rule 4 @ S2 (+2 more) | 3089 | 1194 | 68.8 |
| llama-3.3-70b | medium_004 | 3 | 1 | 8 | Rule 4 @ S2, Rule 7 @ S2, Rule 7 @ Series2 | Rule 4 @ S4 | 4349 | 943 | 54.9 |
| llama-3.3-70b | medium_004 | 4 | 0 | 1 | Book Consistency @ http://example.org/problem#BookPresenceCheck, Rule 3 @ S2, Rule 3 @ S4, Rule 4 @ S4 | Turtle syntax @ - | 5358 | 581 | 34.0 |
| llama-3.3-70b | medium_004 | 5 | 0 | 1 | none | none | 6050 | 499 | 29.2 |
| llama-3.3-70b | hard_001 | 1 | 1 | 25 | - | - | 2597 | 980 | 56.4 |
| llama-3.3-70b | hard_001 | 2 | 1 | 25 | none | none | 3643 | 1106 | 64.0 |
| llama-3.3-70b | hard_001 | 3 | 0 | 1 | Book Consistency @ http://example.org/problem#BookPresenceCheck, Rule 3 @ S1, Rule 3 @ S3, Rule 4 @ S1 (+16 more) | Turtle syntax @ - | 4815 | 715 | 41.5 |
| llama-3.3-70b | hard_001 | 4 | 1 | 25 | Turtle syntax @ - | Book Consistency @ http://example.org/problem#BookPresenceCheck, Rule 3 @ S1, Rule 3 @ S3, Rule 4 @ S1 (+16 more) | 5641 | 1013 | 59.0 |
| llama-3.3-70b | hard_001 | 5 | 1 | 28 | Rule 3 @ S3, Rule 4 @ S3, Shelf Consistency @ S3 | Rule 3 @ S5, Rule 4 @ S4, Shelf Consistency @ S4 | 6720 | 1206 | 48.8 |
| llama-3.3-70b | hard_002 | 1 | 1 | 6 | - | - | 2575 | 1097 | 27.1 |
| llama-3.3-70b | hard_002 | 2 | 1 | 7 | none | none | 3738 | 1092 | 27.3 |
| llama-3.3-70b | hard_002 | 3 | 1 | 7 | none | none | 4896 | 1152 | 29.3 |
| llama-3.3-70b | hard_002 | 4 | 1 | 10 | Rule 4 @ S2 | Rule 3 @ S4, Rule 4 @ S4, Rule 7 @ S4 | 6114 | 1081 | 27.5 |
| llama-3.3-70b | hard_002 | 5 | 0 | 1 | Rule 3 @ S4, Rule 3 @ S5, Rule 4 @ S1, Rule 4 @ S4 (+2 more) | Turtle syntax @ - | 7261 | 488 | 12.6 |
| llama-3.3-70b | hard_003 | 1 | 1 | 4 | - | - | 2576 | 1333 | 33.0 |
| llama-3.3-70b | hard_003 | 2 | 1 | 4 | Rule 4 @ S1 | Rule 4 @ S6 | 3975 | 1059 | 26.4 |
| llama-3.3-70b | hard_003 | 3 | 1 | 3 | Rule 4 @ S6 | none | 5100 | 1159 | 29.1 |
| llama-3.3-70b | hard_003 | 4 | 1 | 3 | Rule 4 @ S5 | Shelf Consistency @ S5 | 6325 | 1159 | 29.3 |
| llama-3.3-70b | hard_003 | 5 | 1 | 3 | none | none | 7550 | 1059 | 27.0 |
| llama-3.3-70b | hard_004 | 1 | 1 | 10 | - | - | 2560 | 1707 | 42.6 |
| llama-3.3-70b | hard_004 | 2 | 1 | 8 | Rule 1 @ S3, Rule 4 @ Book2, Rule 4 @ S5, Shelf Consistency @ http://example.org/problem#ShelfPresenceCheck | Rule 4 @ S2, Rule 4 @ S3 | 4333 | 1324 | 33.3 |
| llama-3.3-70b | hard_004 | 3 | 1 | 10 | Rule 4 @ S3 | Rule 3 @ S4, Shelf Consistency @ S1, Shelf Consistency @ S3 | 5723 | 1796 | 45.4 |
| llama-3.3-70b | hard_004 | 4 | 1 | 13 | Rule 4 @ S2 | Shelf Consistency @ S4 | 7585 | 1228 | 31.3 |
| llama-3.3-70b | hard_004 | 5 | 1 | 10 | Shelf Consistency @ S4 | none | 8879 | 1362 | 35.1 |
| qwen3.5-122b | easy_001 | 1 | 1 | 0 | - | - | 2170 | 2190 | 40.5 |
| qwen3.5-122b | easy_002 | 1 | 1 | UNSOLVABLE? | - | - | 2176 | 1742 | 31.6 |
| qwen3.5-122b | easy_002 | 2 | 1 | UNSOLVABLE | none | none | 3975 | 972 | 17.3 |
| qwen3.5-122b | easy_003 | 1 | 1 | 0 | - | - | 2162 | 1066 | 18.6 |
| qwen3.5-122b | medium_001 | 1 | 1 | 0 | - | - | 2555 | 9289 | 149.2 |
| qwen3.5-122b | medium_002 | 1 | 1 | 0 | - | - | 2553 | 2817 | 41.8 |
| qwen3.5-122b | medium_004 | 1 | 1 | UNSOLVABLE? | - | - | 2557 | 848 | 13.1 |
| qwen3.5-122b | medium_004 | 2 | 1 | UNSOLVABLE | none | none | 3462 | 540 | 8.4 |
| qwen3.5-122b | hard_001 | 1 | 1 | 0 | - | - | 2729 | 13121 | 202.8 |
| qwen3.5-122b | hard_002 | 1 | 1 | UNSOLVABLE? | - | - | 2706 | 10494 | 119.8 |
| qwen3.5-122b | hard_002 | 2 | 1 | UNSOLVABLE | none | none | 13254 | 7029 | 82.2 |
| qwen3.5-122b | hard_003 | 1 | 1 | 2 | - | - | 2707 | 5246 | 61.3 |
| qwen3.5-122b | hard_003 | 2 | 1 | 2 | none | none | 8020 | 5596 | 65.5 |
| qwen3.5-122b | hard_003 | 3 | 1 | 2 | none | none | 13683 | 8590 | 100.5 |
| qwen3.5-122b | hard_003 | 4 | 1 | 2 | none | none | 22340 | 3547 | 42.2 |
| qwen3.5-122b | hard_003 | 5 | 1 | 2 | none | none | 25954 | 4293 | 52.1 |
| qwen3.5-122b | hard_004 | 1 | 1 | 0 | - | - | 2691 | 9394 | 105.8 |
| gemma4-26b-thinking | easy_001 | 1 | 1 | 0 | - | - | 2183 | 4511 | 45.4 |
| gemma4-26b-thinking | easy_002 | 1 | 1 | UNSOLVABLE? | - | - | 2189 | 9070 | 113.6 |
| gemma4-26b-thinking | easy_002 | 2 | 1 | UNSOLVABLE | none | none | 2973 | 5519 | 67.5 |
| gemma4-26b-thinking | easy_003 | 1 | 1 | 0 | - | - | 2175 | 4553 | 49.9 |
| gemma4-26b-thinking | medium_001 | 1 | 1 | 0 | - | - | 2547 | 7377 | 93.4 |
| gemma4-26b-thinking | medium_002 | 1 | 1 | 0 | - | - | 2545 | 8261 | 100.9 |
| gemma4-26b-thinking | medium_004 | 1 | 1 | UNSOLVABLE? | - | - | 2549 | 2998 | 40.0 |
| gemma4-26b-thinking | medium_004 | 2 | 1 | UNSOLVABLE | none | none | 2891 | 5005 | 59.9 |
| gemma4-26b-thinking | hard_001 | 1 | 0 | 1 | - | - | 2714 | 10330 | 141.4 |
| gemma4-26b-thinking | hard_001 | 2 | 0 | 1 | none | none | 3331 | 7688 | 90.2 |
| gemma4-26b-thinking | hard_001 | 3 | 0 | 1 | none | none | 3948 | 8246 | 105.3 |
| gemma4-26b-thinking | hard_001 | 4 | 0 | 1 | none | none | 4551 | 10207 | 114.0 |
| gemma4-26b-thinking | hard_001 | 5 | 1 | 0 | Turtle syntax @ - | none | 5154 | 11434 | 204.5 |
| gemma4-26b-thinking | hard_002 | 1 | 1 | UNSOLVABLE? | - | - | 2692 | 19944 | 804.8 |
| gemma4-26b-thinking | hard_002 | 2 | 1 | UNSOLVABLE | none | none | 3486 | 15937 | 711.2 |
| gemma4-26b-thinking | hard_003 | 1 | 1 | 0 | - | - | 2687 | 16445 | 111.3 |
| gemma4-26b-thinking | hard_004 | 1 | 1 | 0 | - | - | 2677 | 8026 | 54.5 |
| qwen3.6-36b | easy_001 | 1 | 1 | 8 | - | - | 2170 | 1683 | 32.1 |
| qwen3.6-36b | easy_001 | 2 | 1 | 8 | none | none | 3920 | 1837 | 41.6 |
| qwen3.6-36b | easy_001 | 3 | 1 | 8 | none | none | 5824 | 1620 | 28.6 |
| qwen3.6-36b | easy_001 | 4 | 1 | 8 | none | none | 7511 | 1395 | 31.6 |
| qwen3.6-36b | easy_001 | 5 | 1 | 8 | none | none | 8973 | 1452 | 36.6 |
| qwen3.6-36b | easy_002 | 1 | 0 | 1 | - | - | 2176 | 2229 | 42.0 |
| qwen3.6-36b | easy_002 | 2 | 0 | 1 | none | none | 4518 | 1288 | 28.8 |
| qwen3.6-36b | easy_002 | 3 | 0 | 1 | none | none | 5919 | 1288 | 30.6 |
| qwen3.6-36b | easy_002 | 4 | 0 | 1 | none | none | 7320 | 1288 | 23.9 |
| qwen3.6-36b | easy_002 | 5 | 0 | 1 | none | none | 8721 | 1288 | 29.9 |
| qwen3.6-36b | easy_003 | 1 | 1 | 6 | - | - | 2162 | 1246 | 12.2 |
| qwen3.6-36b | easy_003 | 2 | 1 | 0 | Book Consistency @ B1, Book Consistency @ B2, Book Consistency @ B3, Book Consistency @ B4 (+2 more) | none | 3475 | 1162 | 11.4 |
| qwen3.6-36b | medium_001 | 1 | 0 | 1 | - | - | 2555 | 6258 | 60.7 |
| qwen3.6-36b | medium_001 | 2 | 0 | 1 | none | none | 8880 | 3084 | 29.9 |
| qwen3.6-36b | medium_001 | 3 | 0 | 1 | none | none | 12031 | 2684 | 29.4 |
| qwen3.6-36b | medium_001 | 4 | 0 | 1 | none | none | 14782 | 3083 | 31.8 |
| qwen3.6-36b | medium_001 | 5 | 0 | 1 | none | none | 17932 | 3082 | 36.5 |
| qwen3.6-36b | medium_002 | 1 | 1 | 1 | - | - | 2553 | 4001 | 48.7 |
| qwen3.6-36b | medium_002 | 2 | 1 | 0 | Shelf Consistency @ S1 | none | 6621 | 2709 | 32.1 |
| qwen3.6-36b | medium_004 | 1 | 0 | 1 | - | - | 2557 | 2425 | 29.0 |
| qwen3.6-36b | medium_004 | 2 | 1 | UNSOLVABLE? | Turtle syntax @ - | none | 5049 | 457 | 5.4 |
| qwen3.6-36b | medium_004 | 3 | 1 | UNSOLVABLE | none | none | 5563 | 501 | 7.0 |
| qwen3.6-36b | hard_001 | 1 | 1 | 1 | - | - | 2729 | 5248 | 41.6 |
| qwen3.6-36b | hard_001 | 2 | 1 | 1 | none | none | 8044 | 3249 | 26.9 |
| qwen3.6-36b | hard_001 | 3 | 1 | 1 | none | none | 11360 | 4034 | 31.5 |
| qwen3.6-36b | hard_001 | 4 | 1 | 1 | none | none | 15461 | 3594 | 27.9 |
| qwen3.6-36b | hard_001 | 5 | 1 | 1 | none | none | 19122 | 3597 | 30.5 |
| qwen3.6-36b | hard_002 | 1 | 0 | 1 | - | - | 2706 | 7818 | 66.9 |
| qwen3.6-36b | hard_002 | 2 | 0 | 1 | none | none | 10591 | 3759 | 32.9 |
| qwen3.6-36b | hard_002 | 3 | 0 | 1 | none | none | 14463 | 2414 | 21.6 |
| qwen3.6-36b | hard_002 | 4 | 0 | 1 | none | none | 16990 | 2348 | 21.1 |
| qwen3.6-36b | hard_002 | 5 | 0 | 1 | none | none | 19451 | 2326 | 21.3 |
| qwen3.6-36b | hard_003 | 1 | 1 | 2 | - | - | 2707 | 7734 | 70.6 |
| qwen3.6-36b | hard_003 | 2 | 1 | 2 | none | none | 10508 | 3098 | 28.8 |
| qwen3.6-36b | hard_003 | 3 | 1 | 2 | none | none | 13673 | 2999 | 28.2 |
| qwen3.6-36b | hard_003 | 4 | 1 | 2 | none | none | 16739 | 2751 | 26.0 |
| qwen3.6-36b | hard_003 | 5 | 1 | 2 | none | none | 19557 | 2751 | 26.6 |
| qwen3.6-36b | hard_004 | 1 | 1 | 10 | - | - | 2691 | 5551 | 53.2 |
| qwen3.6-36b | hard_004 | 2 | 1 | 10 | none | none | 8309 | 2541 | 25.6 |
| qwen3.6-36b | hard_004 | 3 | 1 | 10 | none | none | 10917 | 3192 | 32.6 |
| qwen3.6-36b | hard_004 | 4 | 1 | 10 | none | none | 14176 | 2760 | 28.4 |
| qwen3.6-36b | hard_004 | 5 | 1 | 10 | none | none | 17003 | 2760 | 27.7 |
| qwen3.6-36b-thinking | easy_001 | 1 | 1 | 0 | - | - | 2168 | 3395 | 69.5 |
| qwen3.6-36b-thinking | easy_002 | 1 | 0 | 1 | - | - | 2174 | 4532 | 103.6 |
| qwen3.8-27b | easy_001 | 1 | 1 | 0 | - | - | 2170 | 1611 | 5.3 |
| qwen3.8-27b | easy_002 | 1 | 1 | UNSOLVABLE? | - | - | 2176 | 1945 | 7.3 |
| qwen3.8-27b | easy_002 | 2 | 1 | UNSOLVABLE | none | none | 4182 | 2358 | 7.8 |
| qwen3.8-27b | easy_003 | 1 | 1 | 2 | - | - | 2162 | 767 | 2.4 |
| qwen3.8-27b | easy_003 | 2 | 1 | 0 | Rule 3 @ S1, Rule 4 @ S1 | none | 3000 | 1169 | 3.5 |
| qwen3.8-27b | medium_001 | 1 | 1 | 0 | - | - | 2555 | 3957 | 12.3 |
| qwen3.8-27b | medium_002 | 1 | 1 | 0 | - | - | 2553 | 4178 | 12.8 |
| qwen3.8-27b | medium_004 | 1 | 1 | UNSOLVABLE? | - | - | 2557 | 1020 | 3.5 |
| qwen3.8-27b | medium_004 | 2 | 1 | UNSOLVABLE | none | none | 3638 | 343 | 1.3 |
| qwen3.8-27b | hard_001 | 1 | 1 | UNSOLVABLE? | - | - | 2729 | 11621 | 38.5 |
| qwen3.8-27b | hard_001 | 2 | 1 | UNSOLVABLE | none | none | 14411 | 3032 | 10.8 |
| qwen3.8-27b | hard_002 | 1 | 1 | UNSOLVABLE? | - | - | 2706 | 8759 | 28.5 |
| qwen3.8-27b | hard_002 | 2 | 1 | UNSOLVABLE | none | none | 11526 | 4608 | 15.0 |
| qwen3.8-27b | hard_003 | 1 | 1 | 0 | - | - | 2707 | 4522 | 13.6 |
| qwen3.8-27b | hard_004 | 1 | 1 | 0 | - | - | 2691 | 6639 | 20.7 |
| qwen3.8-27b-short | easy_001 | 1 | 1 | 0 | - | - | 2170 | 2073 | 6.6 |
| qwen3.8-27b-short | easy_002 | 1 | 1 | 12 | - | - | 2176 | 311 | 0.9 |
| qwen3.8-27b-short | easy_002 | 2 | 1 | UNSOLVABLE? | Book Consistency @ B1, Book Consistency @ B2, Book Consistency @ B3, Book Consistency @ B4 (+6 more) | none | 2558 | 1853 | 6.6 |
| qwen3.8-27b-short | easy_002 | 3 | 1 | UNSOLVABLE | none | none | 4472 | 1742 | 5.9 |
| qwen3.8-27b-short | easy_003 | 1 | 1 | 1 | - | - | 2162 | 257 | 0.9 |
| qwen3.8-27b-short | easy_003 | 2 | 1 | 1 | none | none | 2490 | 257 | 0.7 |
| qwen3.8-27b-short | easy_003 | 3 | 1 | 4 | Rule 3 @ S2 | Rule 3 @ S3, Rule 4 @ S3 | 2818 | 257 | 0.8 |
| qwen3.8-27b-short | easy_003 | 4 | 1 | 4 | none | none | 3146 | 257 | 1.4 |
| qwen3.8-27b-short | easy_003 | 5 | 1 | 0 | Rule 3 @ S3, Rule 4 @ S3 | none | 3474 | 1382 | 4.4 |
| qwen3.8-27b-short | medium_001 | 1 | 1 | 0 | - | - | 2555 | 4050 | 12.1 |
| qwen3.8-27b-short | medium_002 | 1 | 1 | 0 | - | - | 2553 | 3448 | 10.4 |
| qwen3.8-27b-short | medium_004 | 1 | 1 | UNSOLVABLE? | - | - | 2557 | 1077 | 4.1 |
| qwen3.8-27b-short | medium_004 | 2 | 1 | UNSOLVABLE | none | none | 3695 | 479 | 1.6 |
| qwen3.8-27b-short | hard_001 | 1 | 1 | 0 | - | - | 2729 | 7201 | 23.4 |
| qwen3.8-27b-short | hard_002 | 1 | 1 | UNSOLVABLE? | - | - | 2706 | 8781 | 29.3 |
| qwen3.8-27b-short | hard_002 | 2 | 1 | UNSOLVABLE | none | none | 11548 | 4016 | 13.5 |
| qwen3.8-27b-short | hard_003 | 1 | 1 | 0 | - | - | 2707 | 5761 | 17.3 |
| qwen3.8-27b-short | hard_004 | 1 | 1 | 0 | - | - | 2691 | 7154 | 22.1 |
| qwen3.8-27b-thinking | easy_001 | 1 | 1 | 0 | - | - | 2168 | 1299 | 4.1 |
| qwen3.8-27b-thinking | easy_002 | 1 | 1 | UNSOLVABLE? | - | - | 2174 | 5294 | 18.8 |
| qwen3.8-27b-thinking | easy_002 | 2 | 1 | UNSOLVABLE | none | none | 2944 | 2444 | 9.2 |
| qwen3.8-27b-thinking | easy_003 | 1 | 1 | 0 | - | - | 2160 | 1346 | 3.8 |
| qwen3.8-27b-thinking | medium_001 | 1 | 1 | 2 | - | - | 2553 | 2868 | 8.4 |
| qwen3.8-27b-thinking | medium_001 | 2 | 1 | 0 | Book Consistency @ http://example.org/problem#BookPresenceCheck | none | 3522 | 2191 | 6.8 |
| qwen3.8-27b-thinking | medium_002 | 1 | 1 | 0 | - | - | 2551 | 4450 | 13.4 |
| qwen3.8-27b-thinking | medium_004 | 1 | 1 | UNSOLVABLE? | - | - | 2555 | 1184 | 3.6 |
| qwen3.8-27b-thinking | medium_004 | 2 | 1 | UNSOLVABLE | none | none | 2888 | 551 | 2.0 |
| qwen3.8-27b-thinking | hard_001 | 1 | 1 | 0 | - | - | 2727 | 6533 | 20.3 |
| qwen3.8-27b-thinking | hard_002 | 1 | 1 | UNSOLVABLE? | - | - | 2704 | 12056 | 41.7 |
| qwen3.8-27b-thinking | hard_002 | 2 | 1 | UNSOLVABLE | none | none | 3648 | 3848 | 13.4 |
| qwen3.8-27b-thinking | hard_003 | 1 | 1 | 1 | - | - | 2705 | 4264 | 13.0 |
| qwen3.8-27b-thinking | hard_003 | 2 | 1 | 0 | Rule 4 @ S1 | none | 3861 | 5045 | 16.0 |
| qwen3.8-27b-thinking | hard_004 | 1 | 1 | 0 | - | - | 2689 | 4091 | 12.1 |
| qwen3.8-flash-next | easy_001 | 1 | 1 | 0 | - | - | 2206 | 1610 | 7.8 |
| qwen3.8-flash-next | easy_002 | 1 | 1 | UNSOLVABLE? | - | - | 2212 | 1329 | 6.7 |
| qwen3.8-flash-next | easy_002 | 2 | 1 | UNSOLVABLE | none | none | 2454 | 1123 | 6.0 |
| qwen3.8-flash-next | easy_003 | 1 | 1 | 0 | - | - | 2198 | 1775 | 7.8 |
| qwen3.8-flash-next | medium_001 | 1 | 0 | 1 | - | - | 2591 | 4096 | 18.5 |
| qwen3.8-flash-next | medium_001 | 2 | 1 | 0 | Turtle syntax @ - | none | 3137 | 2444 | 11.1 |
| qwen3.8-flash-next | medium_002 | 1 | 0 | 1 | - | - | 2589 | 4096 | 18.7 |
| qwen3.8-flash-next | medium_002 | 2 | 1 | 0 | Turtle syntax @ - | none | 2758 | 3993 | 17.6 |
| qwen3.8-flash-next | medium_004 | 1 | 1 | UNSOLVABLE? | - | - | 2593 | 1180 | 5.7 |
| qwen3.8-flash-next | medium_004 | 2 | 1 | UNSOLVABLE | none | none | 2824 | 702 | 4.0 |
| qwen3.8-flash-next | hard_001 | 1 | 1 | 8 | - | - | 2765 | 4096 | 19.2 |
| qwen3.8-flash-next | hard_001 | 2 | 1 | 8 | none | none | 2894 | 4096 | 19.9 |
| qwen3.8-flash-next | hard_001 | 3 | 1 | 8 | none | none | 3023 | 4096 | 20.3 |
| qwen3.8-flash-next | hard_001 | 4 | 1 | 8 | none | none | 3152 | 4096 | 19.1 |
| qwen3.8-flash-next | hard_001 | 5 | 1 | 8 | none | none | 3281 | 4096 | 19.1 |
| qwen3.8-flash-next | hard_002 | 1 | 1 | 8 | - | - | 2742 | 4096 | 20.3 |
| qwen3.8-flash-next | hard_002 | 2 | 1 | 8 | none | none | 2871 | 4096 | 19.8 |
| qwen3.8-flash-next | hard_002 | 3 | 1 | 8 | none | none | 3000 | 4096 | 20.3 |
| qwen3.8-flash-next | hard_002 | 4 | 1 | 8 | none | none | 3129 | 4096 | 21.3 |
| qwen3.8-flash-next | hard_002 | 5 | 1 | 8 | none | none | 3258 | 4096 | 20.9 |
| qwen3.8-flash-next | hard_003 | 1 | 1 | 8 | - | - | 2743 | 4096 | 22.1 |
| qwen3.8-flash-next | hard_003 | 2 | 1 | 8 | none | none | 2872 | 4096 | 18.5 |
| qwen3.8-flash-next | hard_003 | 3 | 1 | 8 | none | none | 3001 | 4096 | 19.6 |
| qwen3.8-flash-next | hard_003 | 4 | 1 | 8 | none | none | 3130 | 4096 | 17.9 |
| qwen3.8-flash-next | hard_003 | 5 | 1 | 8 | none | none | 3259 | 4096 | 18.2 |
| qwen3.8-flash-next | hard_004 | 1 | 0 | 1 | - | - | 2727 | 4096 | 17.7 |
| qwen3.8-flash-next | hard_004 | 2 | 1 | 5 | Turtle syntax @ - | Book Consistency @ http://example.org/problem#BookPresenceCheck, Shelf Consistency @ http://example.org/problem#ShelfPresenceCheck, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | 3241 | 4096 | 18.4 |
| qwen3.8-flash-next | hard_004 | 3 | 0 | 1 | Book Consistency @ http://example.org/problem#BookPresenceCheck, Shelf Consistency @ http://example.org/problem#ShelfPresenceCheck, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | Turtle syntax @ - | 3466 | 4096 | 20.4 |
| qwen3.8-flash-next | hard_004 | 4 | 1 | 8 | Turtle syntax @ - | Book Consistency @ http://example.org/problem#BookPresenceCheck, Shelf Consistency @ http://example.org/problem#ShelfPresenceCheck, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | 3780 | 4096 | 20.1 |
| qwen3.8-flash-next | hard_004 | 5 | 1 | 0 | Book Consistency @ http://example.org/problem#BookPresenceCheck, Shelf Consistency @ http://example.org/problem#ShelfPresenceCheck, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 3909 | 3839 | 16.4 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| maki-chat | easy_001 | 1 | 5.2 | 6.7 |
| maki-chat | easy_002 | 5 | 21.6 | 25.0 |
| maki-chat | easy_003 | 1 | 4.6 | 5.8 |
| maki-chat | medium_001 | 1 | 8.9 | 10.9 |
| maki-chat | medium_002 | 1 | 19.2 | 20.9 |
| maki-chat | medium_004 | 2 | 4.7 | 5.0 |
| maki-chat | hard_001 | 1 | 18.2 | 20.5 |
| maki-chat | hard_002 | 2 | 46.2 | 48.7 |
| maki-chat | hard_003 | 1 | 17.0 | 19.7 |
| maki-chat | hard_004 | 1 | 23.6 | 25.8 |
| ministral-3-14b | easy_001 | 1 | 7.7 | 10.8 |
| ministral-3-14b | easy_002 | 2 | 9.5 | 9.5 |
| ministral-3-14b | easy_003 | 1 | 4.3 | 6.7 |
| ministral-3-14b | medium_001 | 2 | 16.4 | 16.4 |
| ministral-3-14b | medium_002 | 2 | 19.7 | 23.3 |
| ministral-3-14b | medium_004 | 2 | 5.6 | 6.2 |
| ministral-3-14b | hard_001 | 2 | 28.0 | 28.0 |
| ministral-3-14b | hard_002 | 2 | 22.2 | 22.2 |
| ministral-3-14b | hard_003 | 2 | 16.5 | 18.8 |
| ministral-3-14b | hard_004 | 2 | 14.0 | 14.0 |
| minicpm5-2b | easy_001 | 1 | 15.0 | 16.4 |
| minicpm5-2b | easy_002 | 2 | 28.4 | 28.4 |
| minicpm5-2b | easy_003 | 1 | 18.3 | 19.5 |
| minicpm5-2b | medium_001 | 5 | 84.6 | 86.5 |
| minicpm5-2b | medium_002 | 1 | 25.2 | 26.9 |
| minicpm5-2b | medium_004 | 2 | 16.9 | 16.9 |
| minicpm5-2b | hard_001 | 5 | 158.1 | 159.7 |
| minicpm5-2b | hard_002 | 2 | 743.6 | 743.6 |
| minicpm5-2b | hard_003 | 1 | 87.9 | 90.0 |
| minicpm5-2b | hard_004 | 2 | 140.5 | 141.1 |
| gemma4-12b | easy_001 | 1 | 17.2 | 18.6 |
| gemma4-12b | easy_002 | 2 | 30.6 | 32.5 |
| gemma4-12b | easy_003 | 1 | 20.6 | 21.8 |
| gemma4-12b | medium_001 | 1 | 37.7 | 39.4 |
| gemma4-12b | medium_002 | 1 | 28.8 | 31.3 |
| gemma4-12b | medium_004 | 2 | 17.1 | 17.4 |
| gemma4-12b | hard_001 | 1 | 199.3 | 201.7 |
| gemma4-12b | hard_002 | 2 | 71.8 | 71.9 |
| gemma4-12b | hard_003 | 2 | 83.5 | 83.5 |
| gemma4-12b | hard_004 | 1 | 81.4 | 83.5 |
| qwen3.5-122b-thinking | easy_001 | 1 | 24.3 | 25.7 |
| qwen3.5-122b-thinking | easy_002 | 5 | 195.4 | 197.1 |
| qwen3.5-122b-thinking | easy_003 | 1 | 26.3 | 27.4 |
| qwen3.5-122b-thinking | medium_001 | 1 | 140.2 | 142.0 |
| qwen3.5-122b-thinking | medium_002 | 1 | 162.4 | 164.2 |
| qwen3.5-122b-thinking | medium_004 | 2 | 98.2 | 98.2 |
| qwen3.5-122b-thinking | hard_001 | 1 | 142.3 | 146.1 |
| qwen3.5-122b-thinking | hard_002 | 2 | 811.5 | 811.5 |
| qwen3.5-122b-thinking | hard_003 | 1 | 95.3 | 97.4 |
| qwen3.5-122b-thinking | hard_004 | 1 | 76.9 | 78.9 |
| llama-3.3-70b | easy_001 | 1 | 36.2 | 38.7 |
| llama-3.3-70b | easy_002 | 5 | 283.1 | 289.7 |
| llama-3.3-70b | easy_003 | 1 | 33.6 | 35.7 |
| llama-3.3-70b | medium_001 | 5 | 312.3 | 317.7 |
| llama-3.3-70b | medium_002 | 5 | 326.7 | 336.7 |
| llama-3.3-70b | medium_004 | 5 | 218.4 | 221.6 |
| llama-3.3-70b | hard_001 | 5 | 269.6 | 278.7 |
| llama-3.3-70b | hard_002 | 5 | 123.9 | 132.8 |
| llama-3.3-70b | hard_003 | 5 | 144.8 | 157.3 |
| llama-3.3-70b | hard_004 | 5 | 187.7 | 198.0 |
| qwen3.5-122b | easy_001 | 1 | 40.5 | 42.0 |
| qwen3.5-122b | easy_002 | 2 | 48.9 | 48.9 |
| qwen3.5-122b | easy_003 | 1 | 18.6 | 19.9 |
| qwen3.5-122b | medium_001 | 1 | 149.2 | 151.3 |
| qwen3.5-122b | medium_002 | 1 | 41.8 | 43.5 |
| qwen3.5-122b | medium_004 | 2 | 21.5 | 21.5 |
| qwen3.5-122b | hard_001 | 1 | 202.8 | 204.8 |
| qwen3.5-122b | hard_002 | 2 | 202.0 | 202.1 |
| qwen3.5-122b | hard_003 | 5 | 321.6 | 335.6 |
| qwen3.5-122b | hard_004 | 1 | 105.8 | 109.1 |
| gemma4-26b-thinking | easy_001 | 1 | 45.4 | 46.8 |
| gemma4-26b-thinking | easy_002 | 2 | 181.1 | 181.8 |
| gemma4-26b-thinking | easy_003 | 1 | 49.9 | 51.0 |
| gemma4-26b-thinking | medium_001 | 1 | 93.4 | 95.0 |
| gemma4-26b-thinking | medium_002 | 1 | 100.9 | 102.6 |
| gemma4-26b-thinking | medium_004 | 2 | 99.8 | 99.8 |
| gemma4-26b-thinking | hard_001 | 5 | 655.5 | 657.7 |
| gemma4-26b-thinking | hard_002 | 2 | 1516.0 | 1516.0 |
| gemma4-26b-thinking | hard_003 | 1 | 111.3 | 113.5 |
| gemma4-26b-thinking | hard_004 | 1 | 54.5 | 56.6 |
| qwen3.6-36b | easy_001 | 5 | 170.5 | 178.6 |
| qwen3.6-36b | easy_002 | 5 | 155.1 | 155.1 |
| qwen3.6-36b | easy_003 | 2 | 23.6 | 26.4 |
| qwen3.6-36b | medium_001 | 5 | 188.2 | 188.2 |
| qwen3.6-36b | medium_002 | 2 | 80.9 | 84.3 |
| qwen3.6-36b | medium_004 | 3 | 41.5 | 41.6 |
| qwen3.6-36b | hard_001 | 5 | 158.5 | 171.2 |
| qwen3.6-36b | hard_002 | 5 | 163.8 | 165.1 |
| qwen3.6-36b | hard_003 | 5 | 180.2 | 191.2 |
| qwen3.6-36b | hard_004 | 5 | 167.4 | 178.6 |
| qwen3.6-36b-thinking | easy_001 | 1 | 69.5 | 70.9 |
| qwen3.6-36b-thinking | easy_002 | 1 | 103.6 | - |
| qwen3.8-27b | easy_001 | 1 | 5.3 | 6.8 |
| qwen3.8-27b | easy_002 | 2 | 15.1 | 15.1 |
| qwen3.8-27b | easy_003 | 2 | 5.9 | 8.3 |
| qwen3.8-27b | medium_001 | 1 | 12.3 | 13.9 |
| qwen3.8-27b | medium_002 | 1 | 12.8 | 14.4 |
| qwen3.8-27b | medium_004 | 2 | 4.8 | 4.8 |
| qwen3.8-27b | hard_001 | 2 | 49.4 | 49.4 |
| qwen3.8-27b | hard_002 | 2 | 43.5 | 43.5 |
| qwen3.8-27b | hard_003 | 1 | 13.6 | 15.7 |
| qwen3.8-27b | hard_004 | 1 | 20.7 | 22.9 |
| qwen3.8-27b-short | easy_001 | 1 | 6.6 | 7.8 |
| qwen3.8-27b-short | easy_002 | 3 | 13.3 | 14.8 |
| qwen3.8-27b-short | easy_003 | 5 | 8.2 | 14.0 |
| qwen3.8-27b-short | medium_001 | 1 | 12.1 | 13.8 |
| qwen3.8-27b-short | medium_002 | 1 | 10.4 | 12.3 |
| qwen3.8-27b-short | medium_004 | 2 | 5.8 | 7.4 |
| qwen3.8-27b-short | hard_001 | 1 | 23.4 | 26.0 |
| qwen3.8-27b-short | hard_002 | 2 | 42.8 | 45.6 |
| qwen3.8-27b-short | hard_003 | 1 | 17.3 | 19.6 |
| qwen3.8-27b-short | hard_004 | 1 | 22.1 | 24.1 |
| qwen3.8-27b-thinking | easy_001 | 1 | 4.1 | 5.4 |
| qwen3.8-27b-thinking | easy_002 | 2 | 27.9 | 27.9 |
| qwen3.8-27b-thinking | easy_003 | 1 | 3.8 | 5.0 |
| qwen3.8-27b-thinking | medium_001 | 2 | 15.2 | 18.6 |
| qwen3.8-27b-thinking | medium_002 | 1 | 13.4 | 15.3 |
| qwen3.8-27b-thinking | medium_004 | 2 | 5.6 | 5.6 |
| qwen3.8-27b-thinking | hard_001 | 1 | 20.3 | 22.6 |
| qwen3.8-27b-thinking | hard_002 | 2 | 55.0 | 55.0 |
| qwen3.8-27b-thinking | hard_003 | 2 | 29.0 | 33.2 |
| qwen3.8-27b-thinking | hard_004 | 1 | 12.1 | 14.1 |
| qwen3.8-flash-next | easy_001 | 1 | 7.8 | 10.5 |
| qwen3.8-flash-next | easy_002 | 2 | 12.7 | 12.7 |
| qwen3.8-flash-next | easy_003 | 1 | 7.8 | 9.1 |
| qwen3.8-flash-next | medium_001 | 2 | 29.6 | 31.2 |
| qwen3.8-flash-next | medium_002 | 2 | 36.3 | 37.9 |
| qwen3.8-flash-next | medium_004 | 2 | 9.6 | 9.7 |
| qwen3.8-flash-next | hard_001 | 5 | 97.6 | 107.1 |
| qwen3.8-flash-next | hard_002 | 5 | 102.6 | 113.5 |
| qwen3.8-flash-next | hard_003 | 5 | 96.4 | 105.8 |
| qwen3.8-flash-next | hard_004 | 5 | 92.9 | 98.5 |
