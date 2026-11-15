# Experiment 2026-11-07_1210_baseline_shacl

- **started**: 2026-11-07T12:10:10+03:00
- **wall-clock seconds**: 3197.5
- **finished**: 2026-11-07T13:03:27+03:00
- **max_rounds**: 5
- **temperature**: 0.7
- **feedback_mode**: detailed
- **precheck**: False
- **prompt_version**: final_answer_v1
- **case_ids**: ['easy_001', 'easy_002', 'easy_003', 'hard_001', 'hard_002', 'hard_003', 'hard_004', 'medium_001', 'medium_002', 'medium_004']

## 1. Outcome per case (rN = rounds used)

| model | easy_001 (solv) | easy_002 (unsolv) | easy_003 (solv) | medium_001 (solv) | medium_002 (solv) | medium_004 (unsolv) | hard_001 (solv) | hard_002 (unsolv) | hard_003 (solv) | hard_004 (solv) |
|---|---|---|---|---|---|---|---|---|---|---|
| maki-chat | solved (r1) | UNSOLVABLE ok (r5) | solved (r1) | solved (r1) | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | UNSOLVABLE ok (r2) | solved (r2) | solved (r1) |
| llama-3.3-70b | solved (r1) | UNSOLVABLE ok (r5) | solved (r1) | failed (r5) | solved (r2) | failed (r5) | failed (r5) | failed (r5) | solved (r4) | failed (r5) |
| gemma4-12b | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | solved (r1) | solved (r2) | UNSOLVABLE ok (r2) | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | solved (r1) |
| gemma4-26b-thinking | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | solved (r1) | solved (r1) | UNSOLVABLE ok (r2) | failed (r5) | UNSOLVABLE ok (r2) | failed (r5) | solved (r1) |
| minicpm5-2b | solved (r1) | UNSOLVABLE ok (r2) | failed (r5) | solved (r1) | solved (r2) | UNSOLVABLE ok (r2) | failed (r5) | UNSOLVABLE ok (r2) | solved (r1) | solved (r4) |
| ministral-3-14b | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | UNSOLVABLE wrong (r2) | solved (r2) | UNSOLVABLE ok (r2) | UNSOLVABLE wrong (r2) | UNSOLVABLE ok (r4) | solved (r2) | UNSOLVABLE wrong (r2) |
| qwen3.5-122b | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | solved (r1) | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | solved (r2) |
| qwen3.5-122b-thinking | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | solved (r1) | solved (r1) | UNSOLVABLE ok (r2) | UNSOLVABLE wrong (r2) | UNSOLVABLE ok (r2) | solved (r1) | solved (r1) |
| qwen3.6-36b | solved (r1) | failed (r5) | solved (r1) | solved (r1) | solved (r1) | failed (r5) | failed (r5) | UNSOLVABLE ok (r2) | solved (r2) | solved (r2) |
| qwen3.6-36b-thinking | solved (r1) | UNSOLVABLE ok (r4) | solved (r1) | solved (r1) | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | solved (r1) |
| qwen3.8-27b | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | solved (r1) | solved (r1) | UNSOLVABLE ok (r2) | UNSOLVABLE wrong (r2) | UNSOLVABLE ok (r3) | solved (r1) | solved (r1) |
| qwen3.8-27b-short | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | solved (r1) | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | solved (r1) |
| qwen3.8-27b-thinking | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | solved (r2) | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | solved (r1) |
| qwen3.8-flash-next | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | solved (r1) | solved (r3) | UNSOLVABLE ok (r2) | failed (r5) | failed (r5) | failed (r5) | failed (r5) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| maki-chat | 7/7 | 0 | 6 | 1.1 | 3/3 | 0 | 17/17 | 44892 | 6430 | 168 | 147 | 14.7 | 8.6 |
| llama-3.3-70b | 4/7 | 3 | 2 | 2.0 | 1/3 | 0 | 37/38 | 51694 | 7260 | 1813 | 1747 | 174.7 | 46.0 |
| gemma4-12b | 7/7 | 0 | 6 | 1.1 | 3/3 | 0 | 14/14 | 26334 | 4782 | 570 | 555 | 55.5 | 39.6 |
| gemma4-26b-thinking | 5/7 | 2 | 5 | 1.0 | 3/3 | 0 | 11/21 | 216240 | 13683 | 1884 | 1876 | 187.6 | 89.3 |
| minicpm5-2b | 5/7 | 2 | 3 | 1.8 | 3/3 | 0 | 20/25 | 124309 | 9134 | 893 | 865 | 86.5 | 34.6 |
| ministral-3-14b | 4/7 | 3 | 2 | 1.5 | 3/3 | 3 | 20/20 | 25200 | 4734 | 159 | 146 | 14.6 | 7.3 |
| qwen3.5-122b | 7/7 | 0 | 6 | 1.1 | 3/3 | 0 | 14/14 | 58464 | 8398 | 1234 | 1219 | 121.9 | 87.0 |
| qwen3.5-122b-thinking | 6/7 | 1 | 6 | 1.0 | 3/3 | 1 | 14/14 | 125269 | 11678 | 1420 | 1408 | 140.8 | 100.6 |
| qwen3.6-36b | 6/7 | 1 | 4 | 1.3 | 1/3 | 0 | 10/25 | 72897 | 9704 | 453 | 436 | 43.6 | 17.4 |
| qwen3.6-36b-thinking | 7/7 | 0 | 7 | 1.0 | 3/3 | 0 | 14/15 | 98565 | 9352 | 1313 | 1298 | 129.8 | 86.6 |
| qwen3.8-27b | 6/7 | 1 | 6 | 1.0 | 3/3 | 1 | 15/15 | 69934 | 10193 | 240 | 228 | 22.8 | 15.2 |
| qwen3.8-27b-short | 7/7 | 0 | 7 | 1.0 | 3/3 | 0 | 13/13 | 54277 | 7906 | 190 | 177 | 17.7 | 13.6 |
| qwen3.8-27b-thinking | 7/7 | 0 | 6 | 1.1 | 3/3 | 0 | 14/14 | 54330 | 6613 | 194 | 180 | 18.0 | 12.9 |
| qwen3.8-flash-next | 4/7 | 3 | 3 | 1.5 | 2/3 | 0 | 28/30 | 104183 | 6936 | 542 | 497 | 49.7 | 16.6 |

### Answer format and UNSOLVABLE confirmations

| model | rounds with final answer format | UNSOLVABLE confirmations asked | UNSOLVABLE withdrawn | withdrawn, then solved |
|---|---|---|---|---|
| maki-chat | 17/17 | 2 | 0 | 0 |
| llama-3.3-70b | 37/38 | 3 | 3 | 0 |
| gemma4-12b | 14/14 | 3 | 0 | 0 |
| gemma4-26b-thinking | 21/21 | 3 | 0 | 0 |
| minicpm5-2b | 25/25 | 3 | 0 | 0 |
| ministral-3-14b | 20/20 | 7 | 1 | 0 |
| qwen3.5-122b | 14/14 | 3 | 0 | 0 |
| qwen3.5-122b-thinking | 14/14 | 4 | 0 | 0 |
| qwen3.6-36b | 11/25 | 1 | 0 | 0 |
| qwen3.6-36b-thinking | 14/15 | 4 | 1 | 0 |
| qwen3.8-27b | 15/15 | 4 | 0 | 0 |
| qwen3.8-27b-short | 13/13 | 3 | 0 | 0 |
| qwen3.8-27b-thinking | 14/14 | 3 | 0 | 0 |
| qwen3.8-flash-next | 8/30 | 2 | 0 | 0 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| maki-chat | easy_001 | 0 | - |
| maki-chat | easy_002 | 13 -> 5 (-8/+0) -> 5 (-0/+0) -> 5 (-0/+0) -> UNSOLVABLE (-1/+0) | Rule 3 x20, Book Consistency x8 |
| maki-chat | easy_003 | 0 | - |
| maki-chat | medium_001 | 0 | - |
| maki-chat | medium_002 | 0 | - |
| maki-chat | medium_004 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| maki-chat | hard_001 | 0 | - |
| maki-chat | hard_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| maki-chat | hard_003 | 1 -> 0 (-1/+0) | Topic Hierarchy Consistency x1 |
| maki-chat | hard_004 | 0 | - |
| llama-3.3-70b | easy_001 | 0 | - |
| llama-3.3-70b | easy_002 | UNSOLVABLE? -> 18 (-0/+17) -> UNSOLVABLE? (-17/+0) -> 17 (-0/+17) -> UNSOLVABLE (-17/+0) | Rule 4 x16, Rule 1 x6, Rule 2 x6 |
| llama-3.3-70b | easy_003 | 0 | - |
| llama-3.3-70b | medium_001 | 1 -> 2 (-1/+1) -> 1 (-1/+1) -> 2 (-1/+1) -> 1 (-1/+1) | Rule 3 x4, Rule 4 x3 |
| llama-3.3-70b | medium_002 | 3 -> 0 (-2/+0) | Rule 3 x2, Rule 4 x1 |
| llama-3.3-70b | medium_004 | 8 -> 7 (-3/+3) -> 6 (-4/+2) -> 6 (-0/+0) -> 1 (-4/+1) | Rule 3 x13, Rule 7 x11, Rule 4 x3 |
| llama-3.3-70b | hard_001 | UNSOLVABLE? -> 12 (-0/+7) -> 10 (-3/+2) -> 3 (-5/+1) -> 3 (-0/+0) | Rule 3 x16, Rule 4 x6, Rule 7 x3 |
| llama-3.3-70b | hard_002 | 7 -> 2 (-3/+2) -> 8 (-2/+3) -> 2 (-3/+2) -> 4 (-2/+3) | Rule 3 x7, Rule 4 x6, Topic Hierarchy Consistency x3 |
| llama-3.3-70b | hard_003 | 4 -> 1 (-3/+1) -> 1 (-1/+1) -> 0 (-1/+0) | Rule 4 x3, Topic Hierarchy Consistency x2, Shelf Consistency x1 |
| llama-3.3-70b | hard_004 | 11 -> 2 (-5/+1) -> 3 (-1/+2) -> 1 (-2/+1) -> 7 (-1/+2) | Rule 3 x12, Rule 4 x4, Topic Hierarchy Consistency x4 |
| gemma4-12b | easy_001 | 0 | - |
| gemma4-12b | easy_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| gemma4-12b | easy_003 | 0 | - |
| gemma4-12b | medium_001 | 0 | - |
| gemma4-12b | medium_002 | 2 -> 0 (-1/+0) | Rule 7 x2 |
| gemma4-12b | medium_004 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| gemma4-12b | hard_001 | 0 | - |
| gemma4-12b | hard_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| gemma4-12b | hard_003 | 0 | - |
| gemma4-12b | hard_004 | 0 | - |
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
| minicpm5-2b | easy_001 | 0 | - |
| minicpm5-2b | easy_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| minicpm5-2b | easy_003 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x5 |
| minicpm5-2b | medium_001 | 0 | - |
| minicpm5-2b | medium_002 | 1 -> 0 (-1/+0) | Rule 2 x1 |
| minicpm5-2b | medium_004 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| minicpm5-2b | hard_001 | 5 -> 1 (-2/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Topic Hierarchy Consistency x5, Book Consistency x2, Shelf Consistency x2 |
| minicpm5-2b | hard_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| minicpm5-2b | hard_003 | 0 | - |
| minicpm5-2b | hard_004 | 9 -> 7 (-3/+2) -> 4 (-3/+1) -> 0 (-1/+0) | Rule 3 x8, Book Consistency x4, Topic Hierarchy Consistency x4 |
| ministral-3-14b | easy_001 | 0 | - |
| ministral-3-14b | easy_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | easy_003 | 0 | - |
| ministral-3-14b | medium_001 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | medium_002 | 1 -> 0 (-1/+0) | Book Consistency x1 |
| ministral-3-14b | medium_004 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | hard_001 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | hard_002 | UNSOLVABLE? -> 5 (-0/+2) -> UNSOLVABLE? (-2/+0) -> UNSOLVABLE (-0/+0) | Rule 3 x3, Topic Hierarchy Consistency x2 |
| ministral-3-14b | hard_003 | 3 -> 0 (-2/+0) | Rule 3 x2, Rule 4 x1 |
| ministral-3-14b | hard_004 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.5-122b | easy_001 | 0 | - |
| qwen3.5-122b | easy_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.5-122b | easy_003 | 0 | - |
| qwen3.5-122b | medium_001 | 0 | - |
| qwen3.5-122b | medium_002 | 0 | - |
| qwen3.5-122b | medium_004 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.5-122b | hard_001 | 0 | - |
| qwen3.5-122b | hard_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.5-122b | hard_003 | 0 | - |
| qwen3.5-122b | hard_004 | 4 -> 0 (-1/+0) | Topic Hierarchy Consistency x4 |
| qwen3.5-122b-thinking | easy_001 | 0 | - |
| qwen3.5-122b-thinking | easy_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.5-122b-thinking | easy_003 | 0 | - |
| qwen3.5-122b-thinking | medium_001 | 0 | - |
| qwen3.5-122b-thinking | medium_002 | 0 | - |
| qwen3.5-122b-thinking | medium_004 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.5-122b-thinking | hard_001 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.5-122b-thinking | hard_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.5-122b-thinking | hard_003 | 0 | - |
| qwen3.5-122b-thinking | hard_004 | 0 | - |
| qwen3.6-36b | easy_001 | 0 | - |
| qwen3.6-36b | easy_002 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x5 |
| qwen3.6-36b | easy_003 | 0 | - |
| qwen3.6-36b | medium_001 | 0 | - |
| qwen3.6-36b | medium_002 | 0 | - |
| qwen3.6-36b | medium_004 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x5 |
| qwen3.6-36b | hard_001 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x5 |
| qwen3.6-36b | hard_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.6-36b | hard_003 | 2 -> 0 (-1/+0) | Topic Hierarchy Consistency x2 |
| qwen3.6-36b | hard_004 | 4 -> 0 (-1/+0) | Topic Hierarchy Consistency x4 |
| qwen3.6-36b-thinking | easy_001 | 0 | - |
| qwen3.6-36b-thinking | easy_002 | UNSOLVABLE? -> 1 (-0/+1) -> UNSOLVABLE? (-1/+0) -> UNSOLVABLE (-0/+0) | Turtle syntax x1 |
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
| qwen3.8-27b | easy_003 | 0 | - |
| qwen3.8-27b | medium_001 | 0 | - |
| qwen3.8-27b | medium_002 | 0 | - |
| qwen3.8-27b | medium_004 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-27b | hard_001 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-27b | hard_002 | 11 -> UNSOLVABLE? (-5/+0) -> UNSOLVABLE (-0/+0) | Topic Hierarchy Consistency x6, Book Consistency x2, Rule 1 x1 |
| qwen3.8-27b | hard_003 | 0 | - |
| qwen3.8-27b | hard_004 | 0 | - |
| qwen3.8-27b-short | easy_001 | 0 | - |
| qwen3.8-27b-short | easy_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-27b-short | easy_003 | 0 | - |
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
| qwen3.8-flash-next | medium_002 | 1 -> 1 (-0/+0) -> 0 (-1/+0) | Turtle syntax x2 |
| qwen3.8-flash-next | medium_004 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-flash-next | hard_001 | 8 -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) | Topic Hierarchy Consistency x30, Book Consistency x5, Shelf Consistency x5 |
| qwen3.8-flash-next | hard_002 | 8 -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) | Topic Hierarchy Consistency x30, Book Consistency x5, Shelf Consistency x5 |
| qwen3.8-flash-next | hard_003 | 8 -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) | Topic Hierarchy Consistency x30, Book Consistency x5, Shelf Consistency x5 |
| qwen3.8-flash-next | hard_004 | 8 -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) -> 1 (-2/+0) | Topic Hierarchy Consistency x24, Book Consistency x5, Shelf Consistency x4 |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| maki-chat | easy_001 | 1 | 1 | 0 | - | - | 2170 | 1437 | 4.6 |
| maki-chat | easy_002 | 1 | 1 | 13 | - | - | 2176 | 325 | 1.0 |
| maki-chat | easy_002 | 2 | 1 | 5 | Book Consistency @ B1, Book Consistency @ B2, Book Consistency @ B3, Book Consistency @ B4 (+4 more) | none | 3101 | 282 | 0.8 |
| maki-chat | easy_002 | 3 | 1 | 5 | none | none | 3702 | 282 | 0.8 |
| maki-chat | easy_002 | 4 | 1 | 5 | none | none | 4303 | 282 | 0.9 |
| maki-chat | easy_002 | 5 | 1 | UNSOLVABLE | Rule 3 @ S1 | none | 4904 | 384 | 2.1 |
| maki-chat | easy_003 | 1 | 1 | 0 | - | - | 2162 | 797 | 2.4 |
| maki-chat | medium_001 | 1 | 1 | 0 | - | - | 2555 | 5182 | 16.4 |
| maki-chat | medium_002 | 1 | 1 | 0 | - | - | 2553 | 3428 | 9.5 |
| maki-chat | medium_004 | 1 | 1 | UNSOLVABLE? | - | - | 2557 | 654 | 2.5 |
| maki-chat | medium_004 | 2 | 1 | UNSOLVABLE | none | none | 3272 | 551 | 2.4 |
| maki-chat | hard_001 | 1 | 1 | 0 | - | - | 2729 | 5290 | 16.2 |
| maki-chat | hard_002 | 1 | 1 | UNSOLVABLE? | - | - | 2706 | 9821 | 33.8 |
| maki-chat | hard_002 | 2 | 1 | UNSOLVABLE | none | none | 12588 | 3885 | 16.5 |
| maki-chat | hard_003 | 1 | 1 | 1 | - | - | 2707 | 4705 | 14.0 |
| maki-chat | hard_003 | 2 | 1 | 0 | Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 7536 | 1601 | 4.6 |
| maki-chat | hard_004 | 1 | 1 | 0 | - | - | 2691 | 5986 | 18.4 |
| llama-3.3-70b | easy_001 | 1 | 1 | 0 | - | - | 2054 | 565 | 14.2 |
| llama-3.3-70b | easy_002 | 1 | 1 | UNSOLVABLE? | - | - | 2060 | 2853 | 69.0 |
| llama-3.3-70b | easy_002 | 2 | 1 | 18 | none | Book Consistency @ http://example.org/problem#BookPresenceCheck, Rule 1 @ Shelf1, Rule 1 @ Shelf2, Rule 1 @ Shelf3 (+13 more) | 4970 | 1965 | 48.3 |
| llama-3.3-70b | easy_002 | 3 | 1 | UNSOLVABLE? | Book Consistency @ http://example.org/problem#BookPresenceCheck, Rule 1 @ Shelf1, Rule 1 @ Shelf2, Rule 1 @ Shelf3 (+13 more) | none | 7482 | 3110 | 133.5 |
| llama-3.3-70b | easy_002 | 4 | 1 | 17 | none | Book Consistency @ http://example.org/problem#BookPresenceCheck, Rule 1 @ S1, Rule 1 @ S2, Rule 1 @ S3 (+13 more) | 10649 | 472 | 26.6 |
| llama-3.3-70b | easy_002 | 5 | 1 | UNSOLVABLE | Book Consistency @ http://example.org/problem#BookPresenceCheck, Rule 1 @ S1, Rule 1 @ S2, Rule 1 @ S3 (+13 more) | none | 11615 | 2237 | 120.9 |
| llama-3.3-70b | easy_003 | 1 | 1 | 0 | - | - | 2046 | 579 | 31.5 |
| llama-3.3-70b | medium_001 | 1 | 1 | 1 | - | - | 2427 | 1921 | 101.6 |
| llama-3.3-70b | medium_001 | 2 | 1 | 2 | Rule 4 @ S4 | Rule 3 @ S2 | 4453 | 2217 | 107.7 |
| llama-3.3-70b | medium_001 | 3 | 1 | 1 | Rule 3 @ S2 | Rule 4 @ S4 | 6837 | 1248 | 70.6 |
| llama-3.3-70b | medium_001 | 4 | 1 | 2 | Rule 4 @ S4 | Rule 3 @ S2 | 8190 | 770 | 43.7 |
| llama-3.3-70b | medium_001 | 5 | 1 | 1 | Rule 3 @ S2 | Rule 4 @ S4 | 9127 | 680 | 39.0 |
| llama-3.3-70b | medium_002 | 1 | 1 | 3 | - | - | 2425 | 989 | 52.1 |
| llama-3.3-70b | medium_002 | 2 | 1 | 0 | Rule 3 @ S4, Rule 4 @ S4 | none | 3613 | 1025 | 56.2 |
| llama-3.3-70b | medium_004 | 1 | 1 | 8 | - | - | 2429 | 1237 | 64.7 |
| llama-3.3-70b | medium_004 | 2 | 1 | 7 | Rule 7 @ S2, Rule 7 @ S4, Rule 7 @ Series1 | Rule 3 @ S2, Rule 3 @ S3, Rule 4 @ S3 | 4077 | 1256 | 60.7 |
| llama-3.3-70b | medium_004 | 3 | 1 | 6 | Rule 3 @ S3, Rule 3 @ S4, Rule 4 @ S3, Rule 4 @ S4 | Rule 7 @ S2, Rule 7 @ Series1 | 5693 | 1129 | 28.0 |
| llama-3.3-70b | medium_004 | 4 | 1 | 6 | none | none | 7151 | 1311 | 32.8 |
| llama-3.3-70b | medium_004 | 5 | 0 | 1 | Rule 3 @ S2, Rule 7 @ S2, Rule 7 @ Series1, Rule 7 @ Series2 | Turtle syntax @ - | 8791 | 575 | 15.1 |
| llama-3.3-70b | hard_001 | 1 | 1 | UNSOLVABLE? | - | - | 2597 | 2144 | 52.4 |
| llama-3.3-70b | hard_001 | 2 | 1 | 12 | none | Book Consistency @ B3, Rule 3 @ S1, Rule 3 @ S5, Rule 4 @ S2 (+3 more) | 4798 | 2915 | 72.4 |
| llama-3.3-70b | hard_001 | 3 | 1 | 10 | Book Consistency @ B3, Rule 3 @ S5, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | Rule 3 @ S2, Shelf Consistency @ S4 | 8331 | 2166 | 53.8 |
| llama-3.3-70b | hard_001 | 4 | 1 | 3 | Rule 3 @ S2, Rule 4 @ S2, Rule 4 @ S5, Rule 7 @ S2 (+1 more) | Rule 4 @ S3 | 11008 | 1738 | 43.6 |
| llama-3.3-70b | hard_001 | 5 | 1 | 3 | none | none | 12953 | 1731 | 43.7 |
| llama-3.3-70b | hard_002 | 1 | 1 | 7 | - | - | 2575 | 2570 | 62.6 |
| llama-3.3-70b | hard_002 | 2 | 1 | 2 | Book Consistency @ http://example.org/problem#BookPresenceCheck, Shelf Consistency @ http://example.org/problem#ShelfPresenceCheck, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | Rule 4 @ S1, Rule 4 @ S2 | 5606 | 978 | 24.1 |
| llama-3.3-70b | hard_002 | 3 | 1 | 8 | Rule 4 @ S1, Rule 4 @ S2 | Rule 3 @ S4, Rule 4 @ S4, Rule 7 @ S4 | 6721 | 933 | 23.0 |
| llama-3.3-70b | hard_002 | 4 | 1 | 2 | Rule 3 @ S4, Rule 4 @ S4, Rule 7 @ S4 | Rule 4 @ S1, Rule 4 @ S2 | 8102 | 938 | 23.3 |
| llama-3.3-70b | hard_002 | 5 | 1 | 4 | Rule 4 @ S1, Rule 4 @ S2 | Rule 3 @ S4, Rule 4 @ S4, Rule 7 @ S4 | 9177 | 933 | 23.2 |
| llama-3.3-70b | hard_003 | 1 | 1 | 4 | - | - | 2576 | 1499 | 36.2 |
| llama-3.3-70b | hard_003 | 2 | 1 | 1 | Rule 4 @ S3, Shelf Consistency @ S3, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | Rule 4 @ S5 | 4316 | 898 | 22.0 |
| llama-3.3-70b | hard_003 | 3 | 1 | 1 | Rule 4 @ S5 | Rule 4 @ S4 | 5319 | 784 | 19.2 |
| llama-3.3-70b | hard_003 | 4 | 1 | 0 | Rule 4 @ S4 | none | 6208 | 722 | 17.8 |
| llama-3.3-70b | hard_004 | 1 | 1 | 11 | - | - | 2560 | 1772 | 43.0 |
| llama-3.3-70b | hard_004 | 2 | 1 | 2 | Book Consistency @ http://example.org/problem#BookPresenceCheck, Rule 3 @ S3, Rule 3 @ S4, Rule 4 @ S3 (+1 more) | Shelf Consistency @ S5 | 4970 | 806 | 20.1 |
| llama-3.3-70b | hard_004 | 3 | 1 | 3 | Shelf Consistency @ S5 | Rule 3 @ S4, Rule 4 @ S2 | 5912 | 664 | 16.4 |
| llama-3.3-70b | hard_004 | 4 | 1 | 1 | Rule 3 @ S4, Rule 4 @ S2 | Rule 4 @ S5 | 6779 | 697 | 17.3 |
| llama-3.3-70b | hard_004 | 5 | 1 | 7 | Rule 4 @ S5 | Rule 3 @ S1, Rule 4 @ S1 | 7581 | 667 | 16.6 |
| gemma4-12b | easy_001 | 1 | 1 | 0 | - | - | 2184 | 868 | 18.0 |
| gemma4-12b | easy_002 | 1 | 1 | UNSOLVABLE? | - | - | 2190 | 920 | 18.1 |
| gemma4-12b | easy_002 | 2 | 1 | UNSOLVABLE | none | none | 3167 | 317 | 6.7 |
| gemma4-12b | easy_003 | 1 | 1 | 0 | - | - | 2176 | 730 | 15.7 |
| gemma4-12b | medium_001 | 1 | 1 | 0 | - | - | 2548 | 2157 | 45.2 |
| gemma4-12b | medium_002 | 1 | 1 | 2 | - | - | 2546 | 1536 | 31.8 |
| gemma4-12b | medium_002 | 2 | 1 | 0 | Rule 7 @ S3 | none | 4253 | 1195 | 25.2 |
| gemma4-12b | medium_004 | 1 | 1 | UNSOLVABLE? | - | - | 2550 | 337 | 6.9 |
| gemma4-12b | medium_004 | 2 | 1 | UNSOLVABLE | none | none | 2944 | 317 | 6.6 |
| gemma4-12b | hard_001 | 1 | 1 | 0 | - | - | 2715 | 5988 | 129.0 |
| gemma4-12b | hard_002 | 1 | 1 | UNSOLVABLE? | - | - | 2693 | 2536 | 50.6 |
| gemma4-12b | hard_002 | 2 | 1 | UNSOLVABLE | none | none | 5286 | 1496 | 33.0 |
| gemma4-12b | hard_003 | 1 | 1 | 0 | - | - | 2688 | 5413 | 116.9 |
| gemma4-12b | hard_004 | 1 | 1 | 0 | - | - | 2678 | 2524 | 51.2 |
| gemma4-26b-thinking | easy_001 | 1 | 1 | 0 | - | - | 2183 | 3062 | 29.8 |
| gemma4-26b-thinking | easy_002 | 1 | 1 | UNSOLVABLE? | - | - | 2189 | 8029 | 93.9 |
| gemma4-26b-thinking | easy_002 | 2 | 1 | UNSOLVABLE | none | none | 2871 | 3325 | 35.1 |
| gemma4-26b-thinking | easy_003 | 1 | 1 | 0 | - | - | 2175 | 4118 | 39.3 |
| gemma4-26b-thinking | medium_001 | 1 | 1 | 0 | - | - | 2547 | 9743 | 117.7 |
| gemma4-26b-thinking | medium_002 | 1 | 1 | 0 | - | - | 2545 | 12364 | 167.1 |
| gemma4-26b-thinking | medium_004 | 1 | 1 | UNSOLVABLE? | - | - | 2549 | 2656 | 25.6 |
| gemma4-26b-thinking | medium_004 | 2 | 1 | UNSOLVABLE | none | none | 2912 | 4030 | 40.6 |
| gemma4-26b-thinking | hard_001 | 1 | 0 | 1 | - | - | 2714 | 18627 | 197.3 |
| gemma4-26b-thinking | hard_001 | 2 | 0 | 1 | none | none | 3489 | 10319 | 58.0 |
| gemma4-26b-thinking | hard_001 | 3 | 0 | 1 | none | none | 4229 | 6899 | 36.6 |
| gemma4-26b-thinking | hard_001 | 4 | 0 | 1 | none | none | 4969 | 9326 | 56.1 |
| gemma4-26b-thinking | hard_001 | 5 | 0 | 1 | none | none | 5711 | 12988 | 124.6 |
| gemma4-26b-thinking | hard_002 | 1 | 1 | UNSOLVABLE? | - | - | 2692 | 25951 | 230.3 |
| gemma4-26b-thinking | hard_002 | 2 | 1 | UNSOLVABLE | none | none | 3415 | 17463 | 144.9 |
| gemma4-26b-thinking | hard_003 | 1 | 0 | 1 | - | - | 2687 | 10860 | 82.5 |
| gemma4-26b-thinking | hard_003 | 2 | 0 | 1 | none | none | 3477 | 7978 | 40.8 |
| gemma4-26b-thinking | hard_003 | 3 | 0 | 1 | none | none | 4252 | 13828 | 109.2 |
| gemma4-26b-thinking | hard_003 | 4 | 0 | 1 | none | none | 5027 | 9708 | 58.3 |
| gemma4-26b-thinking | hard_003 | 5 | 0 | 1 | none | none | 5802 | 14243 | 129.9 |
| gemma4-26b-thinking | hard_004 | 1 | 1 | 0 | - | - | 2677 | 10723 | 58.4 |
| minicpm5-2b | easy_001 | 1 | 1 | 0 | - | - | 2110 | 2521 | 17.2 |
| minicpm5-2b | easy_002 | 1 | 1 | UNSOLVABLE? | - | - | 2116 | 2462 | 16.7 |
| minicpm5-2b | easy_002 | 2 | 1 | UNSOLVABLE | none | none | 2300 | 1142 | 7.8 |
| minicpm5-2b | easy_003 | 1 | 0 | 1 | - | - | 2102 | 4089 | 28.1 |
| minicpm5-2b | easy_003 | 2 | 0 | 1 | none | none | 3768 | 4807 | 33.1 |
| minicpm5-2b | easy_003 | 3 | 0 | 1 | none | none | 5397 | 1482 | 10.3 |
| minicpm5-2b | easy_003 | 4 | 0 | 1 | none | none | 7026 | 1482 | 10.4 |
| minicpm5-2b | easy_003 | 5 | 0 | 1 | none | none | 8655 | 1436 | 8.1 |
| minicpm5-2b | medium_001 | 1 | 1 | 0 | - | - | 2489 | 5960 | 41.0 |
| minicpm5-2b | medium_002 | 1 | 1 | 1 | - | - | 2487 | 4174 | 29.0 |
| minicpm5-2b | medium_002 | 2 | 1 | 0 | Rule 2 @ B3 | none | 3047 | 477 | 3.5 |
| minicpm5-2b | medium_004 | 1 | 1 | UNSOLVABLE? | - | - | 2491 | 1817 | 12.7 |
| minicpm5-2b | medium_004 | 2 | 1 | UNSOLVABLE | none | none | 2658 | 819 | 5.9 |
| minicpm5-2b | hard_001 | 1 | 1 | 5 | - | - | 2653 | 11706 | 81.4 |
| minicpm5-2b | hard_001 | 2 | 1 | 1 | Book Consistency @ http://example.org/problem#BookPresenceCheck, Shelf Consistency @ http://example.org/problem#ShelfPresenceCheck | none | 4373 | 14432 | 102.1 |
| minicpm5-2b | hard_001 | 3 | 1 | 1 | none | none | 5820 | 1320 | 9.9 |
| minicpm5-2b | hard_001 | 4 | 1 | 1 | none | none | 7267 | 1320 | 11.8 |
| minicpm5-2b | hard_001 | 5 | 1 | 1 | none | none | 8714 | 1320 | 9.7 |
| minicpm5-2b | hard_002 | 1 | 1 | UNSOLVABLE? | - | - | 2634 | 16733 | 114.7 |
| minicpm5-2b | hard_002 | 2 | 1 | UNSOLVABLE | none | none | 2839 | 11173 | 75.6 |
| minicpm5-2b | hard_003 | 1 | 1 | 0 | - | - | 2629 | 8627 | 59.0 |
| minicpm5-2b | hard_004 | 1 | 1 | 9 | - | - | 2618 | 8769 | 59.0 |
| minicpm5-2b | hard_004 | 2 | 1 | 7 | Rule 3 @ Shelf1, Rule 4 @ Shelf1, Shelf Consistency @ http://example.org/problem#ShelfPresenceCheck | Rule 3 @ S1, Rule 4 @ S1 | 4474 | 8750 | 63.9 |
| minicpm5-2b | hard_004 | 3 | 1 | 4 | Book Consistency @ http://example.org/problem#BookPresenceCheck, Rule 3 @ S1, Rule 4 @ S1 | Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | 6208 | 6191 | 44.6 |
| minicpm5-2b | hard_004 | 4 | 1 | 0 | Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 7168 | 1300 | 9.5 |
| ministral-3-14b | easy_001 | 1 | 1 | 0 | - | - | 2109 | 1219 | 6.8 |
| ministral-3-14b | easy_002 | 1 | 1 | UNSOLVABLE? | - | - | 2115 | 481 | 2.7 |
| ministral-3-14b | easy_002 | 2 | 1 | UNSOLVABLE | none | none | 2648 | 702 | 4.0 |
| ministral-3-14b | easy_003 | 1 | 1 | 0 | - | - | 2101 | 697 | 3.9 |
| ministral-3-14b | medium_001 | 1 | 1 | UNSOLVABLE? | - | - | 2467 | 921 | 8.5 |
| ministral-3-14b | medium_001 | 2 | 1 | UNSOLVABLE | none | none | 3440 | 1022 | 5.8 |
| ministral-3-14b | medium_002 | 1 | 1 | 1 | - | - | 2467 | 1874 | 10.5 |
| ministral-3-14b | medium_002 | 2 | 1 | 0 | Book Consistency @ B5 | none | 4442 | 1484 | 8.5 |
| ministral-3-14b | medium_004 | 1 | 1 | UNSOLVABLE? | - | - | 2470 | 661 | 3.9 |
| ministral-3-14b | medium_004 | 2 | 1 | UNSOLVABLE | none | none | 3183 | 303 | 1.9 |
| ministral-3-14b | hard_001 | 1 | 1 | UNSOLVABLE? | - | - | 2644 | 1246 | 7.0 |
| ministral-3-14b | hard_001 | 2 | 1 | UNSOLVABLE | none | none | 3942 | 1315 | 7.4 |
| ministral-3-14b | hard_002 | 1 | 1 | UNSOLVABLE? | - | - | 2619 | 1552 | 8.8 |
| ministral-3-14b | hard_002 | 2 | 1 | 5 | none | Rule 3 @ S5, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | 4223 | 1792 | 10.2 |
| ministral-3-14b | hard_002 | 3 | 1 | UNSOLVABLE? | Rule 3 @ S5, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 6338 | 1121 | 6.4 |
| ministral-3-14b | hard_002 | 4 | 1 | UNSOLVABLE | none | none | 7511 | 1716 | 9.9 |
| ministral-3-14b | hard_003 | 1 | 1 | 3 | - | - | 2620 | 2285 | 12.7 |
| ministral-3-14b | hard_003 | 2 | 1 | 0 | Rule 3 @ S5, Rule 4 @ S1 | none | 5105 | 1863 | 10.5 |
| ministral-3-14b | hard_004 | 1 | 1 | UNSOLVABLE? | - | - | 2604 | 1770 | 9.9 |
| ministral-3-14b | hard_004 | 2 | 1 | UNSOLVABLE | none | none | 4426 | 1176 | 6.6 |
| qwen3.5-122b | easy_001 | 1 | 1 | 0 | - | - | 2170 | 1196 | 10.2 |
| qwen3.5-122b | easy_002 | 1 | 1 | UNSOLVABLE? | - | - | 2176 | 1658 | 14.1 |
| qwen3.5-122b | easy_002 | 2 | 1 | UNSOLVABLE | none | none | 3891 | 920 | 8.1 |
| qwen3.5-122b | easy_003 | 1 | 1 | 0 | - | - | 2162 | 1524 | 13.0 |
| qwen3.5-122b | medium_001 | 1 | 1 | 0 | - | - | 2555 | 2734 | 23.1 |
| qwen3.5-122b | medium_002 | 1 | 1 | 0 | - | - | 2553 | 7914 | 67.0 |
| qwen3.5-122b | medium_004 | 1 | 1 | UNSOLVABLE? | - | - | 2557 | 555 | 4.9 |
| qwen3.5-122b | medium_004 | 2 | 1 | UNSOLVABLE | none | none | 3168 | 269 | 2.6 |
| qwen3.5-122b | hard_001 | 1 | 1 | 0 | - | - | 2729 | 10634 | 90.0 |
| qwen3.5-122b | hard_002 | 1 | 1 | UNSOLVABLE? | - | - | 2706 | 14600 | 778.7 |
| qwen3.5-122b | hard_002 | 2 | 1 | UNSOLVABLE | none | none | 17363 | 2184 | 28.2 |
| qwen3.5-122b | hard_003 | 1 | 1 | 0 | - | - | 2707 | 6183 | 76.5 |
| qwen3.5-122b | hard_004 | 1 | 1 | 4 | - | - | 2691 | 6702 | 83.9 |
| qwen3.5-122b | hard_004 | 2 | 1 | 0 | Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 9680 | 1391 | 18.4 |
| qwen3.5-122b-thinking | easy_001 | 1 | 1 | 0 | - | - | 2168 | 2058 | 23.6 |
| qwen3.5-122b-thinking | easy_002 | 1 | 1 | UNSOLVABLE? | - | - | 2174 | 8960 | 92.0 |
| qwen3.5-122b-thinking | easy_002 | 2 | 1 | UNSOLVABLE | none | none | 2936 | 4252 | 42.5 |
| qwen3.5-122b-thinking | easy_003 | 1 | 1 | 0 | - | - | 2160 | 5721 | 57.1 |
| qwen3.5-122b-thinking | medium_001 | 1 | 1 | 0 | - | - | 2553 | 10096 | 101.6 |
| qwen3.5-122b-thinking | medium_002 | 1 | 1 | 0 | - | - | 2551 | 13702 | 148.8 |
| qwen3.5-122b-thinking | medium_004 | 1 | 1 | UNSOLVABLE? | - | - | 2555 | 1054 | 13.0 |
| qwen3.5-122b-thinking | medium_004 | 2 | 1 | UNSOLVABLE | none | none | 2996 | 1469 | 16.3 |
| qwen3.5-122b-thinking | hard_001 | 1 | 1 | UNSOLVABLE? | - | - | 2727 | 17310 | 211.1 |
| qwen3.5-122b-thinking | hard_001 | 2 | 1 | UNSOLVABLE | none | none | 3638 | 8937 | 111.1 |
| qwen3.5-122b-thinking | hard_002 | 1 | 1 | UNSOLVABLE? | - | - | 2704 | 19959 | 231.3 |
| qwen3.5-122b-thinking | hard_002 | 2 | 1 | UNSOLVABLE | none | none | 3660 | 10318 | 115.3 |
| qwen3.5-122b-thinking | hard_003 | 1 | 1 | 0 | - | - | 2705 | 12576 | 142.6 |
| qwen3.5-122b-thinking | hard_004 | 1 | 1 | 0 | - | - | 2689 | 8857 | 101.8 |
| qwen3.6-36b | easy_001 | 1 | 1 | 0 | - | - | 2170 | 1840 | 9.8 |
| qwen3.6-36b | easy_002 | 1 | 0 | 1 | - | - | 2176 | 3558 | 18.6 |
| qwen3.6-36b | easy_002 | 2 | 0 | 1 | none | none | 5883 | 1165 | 6.5 |
| qwen3.6-36b | easy_002 | 3 | 0 | 1 | none | none | 7251 | 1072 | 6.0 |
| qwen3.6-36b | easy_002 | 4 | 0 | 1 | none | none | 8526 | 676 | 3.9 |
| qwen3.6-36b | easy_002 | 5 | 0 | 1 | none | none | 9405 | 877 | 4.9 |
| qwen3.6-36b | easy_003 | 1 | 1 | 0 | - | - | 2162 | 1595 | 8.3 |
| qwen3.6-36b | medium_001 | 1 | 1 | 0 | - | - | 2555 | 5950 | 34.8 |
| qwen3.6-36b | medium_002 | 1 | 1 | 0 | - | - | 2553 | 5677 | 33.8 |
| qwen3.6-36b | medium_004 | 1 | 0 | 1 | - | - | 2557 | 1729 | 10.5 |
| qwen3.6-36b | medium_004 | 2 | 0 | 1 | none | none | 4491 | 464 | 3.1 |
| qwen3.6-36b | medium_004 | 3 | 0 | 1 | none | none | 5158 | 459 | 2.9 |
| qwen3.6-36b | medium_004 | 4 | 0 | 1 | none | none | 5820 | 459 | 3.0 |
| qwen3.6-36b | medium_004 | 5 | 0 | 1 | none | none | 6482 | 589 | 3.6 |
| qwen3.6-36b | hard_001 | 1 | 0 | 1 | - | - | 2729 | 8635 | 53.1 |
| qwen3.6-36b | hard_001 | 2 | 0 | 1 | none | none | 11573 | 2506 | 15.4 |
| qwen3.6-36b | hard_001 | 3 | 0 | 1 | none | none | 14283 | 2506 | 15.6 |
| qwen3.6-36b | hard_001 | 4 | 0 | 1 | none | none | 16993 | 2448 | 15.2 |
| qwen3.6-36b | hard_001 | 5 | 0 | 1 | none | none | 19645 | 2448 | 15.3 |
| qwen3.6-36b | hard_002 | 1 | 1 | UNSOLVABLE? | - | - | 2706 | 9868 | 58.7 |
| qwen3.6-36b | hard_002 | 2 | 1 | UNSOLVABLE | none | none | 12630 | 3529 | 21.8 |
| qwen3.6-36b | hard_003 | 1 | 1 | 2 | - | - | 2707 | 5578 | 33.7 |
| qwen3.6-36b | hard_003 | 2 | 1 | 0 | Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 8465 | 2652 | 16.4 |
| qwen3.6-36b | hard_004 | 1 | 1 | 4 | - | - | 2691 | 5102 | 31.5 |
| qwen3.6-36b | hard_004 | 2 | 1 | 0 | Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 8080 | 1515 | 9.6 |
| qwen3.6-36b-thinking | easy_001 | 1 | 1 | 0 | - | - | 2168 | 4460 | 26.7 |
| qwen3.6-36b-thinking | easy_002 | 1 | 1 | UNSOLVABLE? | - | - | 2174 | 5763 | 34.4 |
| qwen3.6-36b-thinking | easy_002 | 2 | 0 | 1 | none | Turtle syntax @ - | 2739 | 3522 | 21.4 |
| qwen3.6-36b-thinking | easy_002 | 3 | 1 | UNSOLVABLE? | Turtle syntax @ - | none | 3542 | 3248 | 19.6 |
| qwen3.6-36b-thinking | easy_002 | 4 | 1 | UNSOLVABLE | none | none | 4012 | 4110 | 26.1 |
| qwen3.6-36b-thinking | easy_003 | 1 | 1 | 0 | - | - | 2160 | 3272 | 20.0 |
| qwen3.6-36b-thinking | medium_001 | 1 | 1 | 0 | - | - | 2553 | 7436 | 45.9 |
| qwen3.6-36b-thinking | medium_002 | 1 | 1 | 0 | - | - | 2551 | 7638 | 45.8 |
| qwen3.6-36b-thinking | medium_004 | 1 | 1 | UNSOLVABLE? | - | - | 2555 | 2652 | 620.7 |
| qwen3.6-36b-thinking | medium_004 | 2 | 1 | UNSOLVABLE | none | none | 3028 | 2222 | 17.3 |
| qwen3.6-36b-thinking | hard_001 | 1 | 1 | 0 | - | - | 2727 | 10751 | 78.8 |
| qwen3.6-36b-thinking | hard_002 | 1 | 1 | UNSOLVABLE? | - | - | 2704 | 15920 | 118.3 |
| qwen3.6-36b-thinking | hard_002 | 2 | 1 | UNSOLVABLE | none | none | 3402 | 8535 | 69.2 |
| qwen3.6-36b-thinking | hard_003 | 1 | 1 | 0 | - | - | 2705 | 10165 | 84.3 |
| qwen3.6-36b-thinking | hard_004 | 1 | 1 | 0 | - | - | 2689 | 8871 | 69.8 |
| qwen3.8-27b | easy_001 | 1 | 1 | 0 | - | - | 2170 | 1750 | 5.2 |
| qwen3.8-27b | easy_002 | 1 | 1 | UNSOLVABLE? | - | - | 2176 | 4551 | 16.3 |
| qwen3.8-27b | easy_002 | 2 | 1 | UNSOLVABLE | none | none | 6788 | 884 | 3.8 |
| qwen3.8-27b | easy_003 | 1 | 1 | 0 | - | - | 2162 | 656 | 2.1 |
| qwen3.8-27b | medium_001 | 1 | 1 | 0 | - | - | 2555 | 2956 | 8.8 |
| qwen3.8-27b | medium_002 | 1 | 1 | 0 | - | - | 2553 | 4095 | 12.2 |
| qwen3.8-27b | medium_004 | 1 | 1 | UNSOLVABLE? | - | - | 2557 | 2077 | 6.3 |
| qwen3.8-27b | medium_004 | 2 | 1 | UNSOLVABLE | none | none | 4695 | 595 | 2.0 |
| qwen3.8-27b | hard_001 | 1 | 1 | UNSOLVABLE? | - | - | 2729 | 8782 | 28.2 |
| qwen3.8-27b | hard_001 | 2 | 1 | UNSOLVABLE | none | none | 11572 | 5461 | 18.5 |
| qwen3.8-27b | hard_002 | 1 | 1 | 11 | - | - | 2706 | 11360 | 35.3 |
| qwen3.8-27b | hard_002 | 2 | 1 | UNSOLVABLE? | Book Consistency @ http://example.org/problem#BookPresenceCheck, Rule 1 @ UNSOLVABLE, Rule 2 @ UNSOLVABLE, Shelf Consistency @ http://example.org/problem#ShelfPresenceCheck (+1 more) | none | 14666 | 5509 | 18.2 |
| qwen3.8-27b | hard_002 | 3 | 1 | UNSOLVABLE | none | none | 20236 | 6880 | 26.9 |
| qwen3.8-27b | hard_003 | 1 | 1 | 0 | - | - | 2707 | 6561 | 19.1 |
| qwen3.8-27b | hard_004 | 1 | 1 | 0 | - | - | 2691 | 7817 | 24.5 |
| qwen3.8-27b-short | easy_001 | 1 | 1 | 0 | - | - | 2170 | 1621 | 5.6 |
| qwen3.8-27b-short | easy_002 | 1 | 1 | UNSOLVABLE? | - | - | 2176 | 4179 | 14.9 |
| qwen3.8-27b-short | easy_002 | 2 | 1 | UNSOLVABLE | none | none | 6416 | 408 | 1.5 |
| qwen3.8-27b-short | easy_003 | 1 | 1 | 0 | - | - | 2162 | 1146 | 3.5 |
| qwen3.8-27b-short | medium_001 | 1 | 1 | 0 | - | - | 2555 | 3804 | 11.8 |
| qwen3.8-27b-short | medium_002 | 1 | 1 | 0 | - | - | 2553 | 3518 | 9.8 |
| qwen3.8-27b-short | medium_004 | 1 | 1 | UNSOLVABLE? | - | - | 2557 | 2003 | 6.1 |
| qwen3.8-27b-short | medium_004 | 2 | 1 | UNSOLVABLE | none | none | 4621 | 787 | 2.6 |
| qwen3.8-27b-short | hard_001 | 1 | 1 | 0 | - | - | 2729 | 8045 | 25.2 |
| qwen3.8-27b-short | hard_002 | 1 | 1 | UNSOLVABLE? | - | - | 2706 | 9696 | 33.0 |
| qwen3.8-27b-short | hard_002 | 2 | 1 | UNSOLVABLE | none | none | 12463 | 4505 | 17.2 |
| qwen3.8-27b-short | hard_003 | 1 | 1 | 0 | - | - | 2707 | 8037 | 25.9 |
| qwen3.8-27b-short | hard_004 | 1 | 1 | 0 | - | - | 2691 | 6528 | 19.8 |
| qwen3.8-27b-thinking | easy_001 | 1 | 1 | 0 | - | - | 2168 | 1474 | 5.3 |
| qwen3.8-27b-thinking | easy_002 | 1 | 1 | UNSOLVABLE? | - | - | 2174 | 4230 | 15.0 |
| qwen3.8-27b-thinking | easy_002 | 2 | 1 | UNSOLVABLE | none | none | 2947 | 3328 | 11.4 |
| qwen3.8-27b-thinking | easy_003 | 1 | 1 | 0 | - | - | 2160 | 1334 | 4.0 |
| qwen3.8-27b-thinking | medium_001 | 1 | 1 | 8 | - | - | 2553 | 2386 | 7.3 |
| qwen3.8-27b-thinking | medium_001 | 2 | 1 | 0 | Book Consistency @ B1, Book Consistency @ B2, Book Consistency @ B3, Book Consistency @ B4 (+4 more) | none | 3799 | 1402 | 3.8 |
| qwen3.8-27b-thinking | medium_002 | 1 | 1 | 0 | - | - | 2551 | 3027 | 9.8 |
| qwen3.8-27b-thinking | medium_004 | 1 | 1 | UNSOLVABLE? | - | - | 2555 | 1197 | 4.1 |
| qwen3.8-27b-thinking | medium_004 | 2 | 1 | UNSOLVABLE | none | none | 2889 | 987 | 3.5 |
| qwen3.8-27b-thinking | hard_001 | 1 | 1 | 0 | - | - | 2727 | 6807 | 22.7 |
| qwen3.8-27b-thinking | hard_002 | 1 | 1 | UNSOLVABLE? | - | - | 2704 | 14067 | 49.8 |
| qwen3.8-27b-thinking | hard_002 | 2 | 1 | UNSOLVABLE | none | none | 3634 | 4983 | 17.3 |
| qwen3.8-27b-thinking | hard_003 | 1 | 1 | 0 | - | - | 2705 | 5031 | 13.6 |
| qwen3.8-27b-thinking | hard_004 | 1 | 1 | 0 | - | - | 2689 | 4077 | 12.5 |
| qwen3.8-flash-next | easy_001 | 1 | 1 | 0 | - | - | 2206 | 1514 | 6.5 |
| qwen3.8-flash-next | easy_002 | 1 | 1 | UNSOLVABLE? | - | - | 2212 | 1427 | 7.5 |
| qwen3.8-flash-next | easy_002 | 2 | 1 | UNSOLVABLE | none | none | 2435 | 1319 | 6.9 |
| qwen3.8-flash-next | easy_003 | 1 | 1 | 0 | - | - | 2198 | 923 | 4.5 |
| qwen3.8-flash-next | medium_001 | 1 | 1 | 0 | - | - | 2591 | 3633 | 16.2 |
| qwen3.8-flash-next | medium_002 | 1 | 0 | 1 | - | - | 2589 | 4096 | 18.1 |
| qwen3.8-flash-next | medium_002 | 2 | 0 | 1 | none | none | 3036 | 4096 | 18.6 |
| qwen3.8-flash-next | medium_002 | 3 | 1 | 0 | Turtle syntax @ - | none | 3281 | 3476 | 17.9 |
| qwen3.8-flash-next | medium_004 | 1 | 1 | UNSOLVABLE? | - | - | 2593 | 746 | 4.2 |
| qwen3.8-flash-next | medium_004 | 2 | 1 | UNSOLVABLE | none | none | 2807 | 1033 | 5.9 |
| qwen3.8-flash-next | hard_001 | 1 | 1 | 8 | - | - | 2765 | 4096 | 21.9 |
| qwen3.8-flash-next | hard_001 | 2 | 1 | 8 | none | none | 3344 | 4096 | 21.0 |
| qwen3.8-flash-next | hard_001 | 3 | 1 | 8 | none | none | 3923 | 4096 | 18.1 |
| qwen3.8-flash-next | hard_001 | 4 | 1 | 8 | none | none | 4502 | 4096 | 19.2 |
| qwen3.8-flash-next | hard_001 | 5 | 1 | 8 | none | none | 5081 | 4096 | 19.2 |
| qwen3.8-flash-next | hard_002 | 1 | 1 | 8 | - | - | 2742 | 4096 | 20.3 |
| qwen3.8-flash-next | hard_002 | 2 | 1 | 8 | none | none | 3317 | 4096 | 22.6 |
| qwen3.8-flash-next | hard_002 | 3 | 1 | 8 | none | none | 3892 | 4096 | 23.3 |
| qwen3.8-flash-next | hard_002 | 4 | 1 | 8 | none | none | 4467 | 4096 | 19.8 |
| qwen3.8-flash-next | hard_002 | 5 | 1 | 8 | none | none | 5042 | 4096 | 19.9 |
| qwen3.8-flash-next | hard_003 | 1 | 1 | 8 | - | - | 2743 | 4096 | 18.9 |
| qwen3.8-flash-next | hard_003 | 2 | 1 | 8 | none | none | 3321 | 4096 | 18.3 |
| qwen3.8-flash-next | hard_003 | 3 | 1 | 8 | none | none | 3899 | 4096 | 18.5 |
| qwen3.8-flash-next | hard_003 | 4 | 1 | 8 | none | none | 4477 | 4096 | 19.3 |
| qwen3.8-flash-next | hard_003 | 5 | 1 | 8 | none | none | 5055 | 4096 | 17.9 |
| qwen3.8-flash-next | hard_004 | 1 | 1 | 8 | - | - | 2727 | 4096 | 19.0 |
| qwen3.8-flash-next | hard_004 | 2 | 1 | 8 | none | none | 3302 | 4096 | 18.3 |
| qwen3.8-flash-next | hard_004 | 3 | 1 | 8 | none | none | 3877 | 4096 | 18.9 |
| qwen3.8-flash-next | hard_004 | 4 | 1 | 8 | none | none | 4452 | 4096 | 18.3 |
| qwen3.8-flash-next | hard_004 | 5 | 1 | 1 | Shelf Consistency @ http://example.org/problem#ShelfPresenceCheck, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 5027 | 4096 | 17.8 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| maki-chat | easy_001 | 1 | 4.6 | 6.0 |
| maki-chat | easy_002 | 5 | 5.5 | 11.6 |
| maki-chat | easy_003 | 1 | 2.4 | 3.5 |
| maki-chat | medium_001 | 1 | 16.4 | 18.0 |
| maki-chat | medium_002 | 1 | 9.5 | 11.4 |
| maki-chat | medium_004 | 2 | 4.9 | 4.9 |
| maki-chat | hard_001 | 1 | 16.2 | 18.3 |
| maki-chat | hard_002 | 2 | 50.3 | 50.8 |
| maki-chat | hard_003 | 2 | 18.6 | 22.8 |
| maki-chat | hard_004 | 1 | 18.4 | 20.4 |
| llama-3.3-70b | easy_001 | 1 | 14.2 | 16.7 |
| llama-3.3-70b | easy_002 | 5 | 398.4 | 401.7 |
| llama-3.3-70b | easy_003 | 1 | 31.5 | 32.7 |
| llama-3.3-70b | medium_001 | 5 | 362.6 | 370.9 |
| llama-3.3-70b | medium_002 | 2 | 108.2 | 112.5 |
| llama-3.3-70b | medium_004 | 5 | 201.2 | 207.6 |
| llama-3.3-70b | hard_001 | 5 | 265.8 | 274.6 |
| llama-3.3-70b | hard_002 | 5 | 156.2 | 169.1 |
| llama-3.3-70b | hard_003 | 4 | 95.2 | 103.6 |
| llama-3.3-70b | hard_004 | 5 | 113.4 | 123.5 |
| gemma4-12b | easy_001 | 1 | 18.0 | 19.4 |
| gemma4-12b | easy_002 | 2 | 24.8 | 24.8 |
| gemma4-12b | easy_003 | 1 | 15.7 | 16.9 |
| gemma4-12b | medium_001 | 1 | 45.2 | 46.9 |
| gemma4-12b | medium_002 | 2 | 57.0 | 61.4 |
| gemma4-12b | medium_004 | 2 | 13.5 | 13.5 |
| gemma4-12b | hard_001 | 1 | 129.0 | 131.1 |
| gemma4-12b | hard_002 | 2 | 83.5 | 83.5 |
| gemma4-12b | hard_003 | 1 | 116.9 | 119.2 |
| gemma4-12b | hard_004 | 1 | 51.2 | 53.3 |
| gemma4-26b-thinking | easy_001 | 1 | 29.8 | 31.1 |
| gemma4-26b-thinking | easy_002 | 2 | 129.1 | 129.1 |
| gemma4-26b-thinking | easy_003 | 1 | 39.3 | 40.4 |
| gemma4-26b-thinking | medium_001 | 1 | 117.7 | 119.4 |
| gemma4-26b-thinking | medium_002 | 1 | 167.1 | 168.7 |
| gemma4-26b-thinking | medium_004 | 2 | 66.2 | 66.2 |
| gemma4-26b-thinking | hard_001 | 5 | 472.6 | 472.6 |
| gemma4-26b-thinking | hard_002 | 2 | 375.2 | 375.2 |
| gemma4-26b-thinking | hard_003 | 5 | 420.8 | 421.4 |
| gemma4-26b-thinking | hard_004 | 1 | 58.4 | 60.4 |
| minicpm5-2b | easy_001 | 1 | 17.2 | 18.5 |
| minicpm5-2b | easy_002 | 2 | 24.5 | 24.5 |
| minicpm5-2b | easy_003 | 5 | 90.1 | 90.2 |
| minicpm5-2b | medium_001 | 1 | 41.0 | 42.7 |
| minicpm5-2b | medium_002 | 2 | 32.6 | 35.9 |
| minicpm5-2b | medium_004 | 2 | 18.5 | 18.5 |
| minicpm5-2b | hard_001 | 5 | 214.8 | 225.3 |
| minicpm5-2b | hard_002 | 2 | 190.3 | 190.3 |
| minicpm5-2b | hard_003 | 1 | 59.0 | 61.2 |
| minicpm5-2b | hard_004 | 4 | 177.1 | 186.2 |
| ministral-3-14b | easy_001 | 1 | 6.8 | 8.1 |
| ministral-3-14b | easy_002 | 2 | 6.8 | 7.6 |
| ministral-3-14b | easy_003 | 1 | 3.9 | 5.1 |
| ministral-3-14b | medium_001 | 2 | 14.3 | 14.3 |
| ministral-3-14b | medium_002 | 2 | 19.0 | 22.3 |
| ministral-3-14b | medium_004 | 2 | 5.8 | 5.8 |
| ministral-3-14b | hard_001 | 2 | 14.4 | 14.4 |
| ministral-3-14b | hard_002 | 4 | 35.3 | 37.3 |
| ministral-3-14b | hard_003 | 2 | 23.2 | 27.6 |
| ministral-3-14b | hard_004 | 2 | 16.5 | 16.5 |
| qwen3.5-122b | easy_001 | 1 | 10.2 | 11.4 |
| qwen3.5-122b | easy_002 | 2 | 22.1 | 22.1 |
| qwen3.5-122b | easy_003 | 1 | 13.0 | 14.1 |
| qwen3.5-122b | medium_001 | 1 | 23.1 | 24.8 |
| qwen3.5-122b | medium_002 | 1 | 67.0 | 68.8 |
| qwen3.5-122b | medium_004 | 2 | 7.5 | 8.9 |
| qwen3.5-122b | hard_001 | 1 | 90.0 | 92.2 |
| qwen3.5-122b | hard_002 | 2 | 806.8 | 806.9 |
| qwen3.5-122b | hard_003 | 1 | 76.5 | 78.7 |
| qwen3.5-122b | hard_004 | 2 | 102.4 | 106.3 |
| qwen3.5-122b-thinking | easy_001 | 1 | 23.6 | 24.9 |
| qwen3.5-122b-thinking | easy_002 | 2 | 134.6 | 134.6 |
| qwen3.5-122b-thinking | easy_003 | 1 | 57.1 | 58.2 |
| qwen3.5-122b-thinking | medium_001 | 1 | 101.6 | 103.3 |
| qwen3.5-122b-thinking | medium_002 | 1 | 148.8 | 150.5 |
| qwen3.5-122b-thinking | medium_004 | 2 | 29.3 | 29.3 |
| qwen3.5-122b-thinking | hard_001 | 2 | 322.2 | 324.2 |
| qwen3.5-122b-thinking | hard_002 | 2 | 346.6 | 346.6 |
| qwen3.5-122b-thinking | hard_003 | 1 | 142.6 | 144.8 |
| qwen3.5-122b-thinking | hard_004 | 1 | 101.8 | 103.9 |
| qwen3.6-36b | easy_001 | 1 | 9.8 | 11.1 |
| qwen3.6-36b | easy_002 | 5 | 39.9 | 41.9 |
| qwen3.6-36b | easy_003 | 1 | 8.3 | 9.5 |
| qwen3.6-36b | medium_001 | 1 | 34.8 | 36.8 |
| qwen3.6-36b | medium_002 | 1 | 33.8 | 35.5 |
| qwen3.6-36b | medium_004 | 5 | 23.1 | 23.1 |
| qwen3.6-36b | hard_001 | 5 | 114.6 | 114.6 |
| qwen3.6-36b | hard_002 | 2 | 80.5 | 80.5 |
| qwen3.6-36b | hard_003 | 2 | 50.1 | 54.5 |
| qwen3.6-36b | hard_004 | 2 | 41.1 | 45.3 |
| qwen3.6-36b-thinking | easy_001 | 1 | 26.7 | 29.0 |
| qwen3.6-36b-thinking | easy_002 | 4 | 101.6 | 102.2 |
| qwen3.6-36b-thinking | easy_003 | 1 | 20.0 | 21.1 |
| qwen3.6-36b-thinking | medium_001 | 1 | 45.9 | 47.5 |
| qwen3.6-36b-thinking | medium_002 | 1 | 45.8 | 47.4 |
| qwen3.6-36b-thinking | medium_004 | 2 | 638.0 | 638.7 |
| qwen3.6-36b-thinking | hard_001 | 1 | 78.8 | 81.1 |
| qwen3.6-36b-thinking | hard_002 | 2 | 187.6 | 187.6 |
| qwen3.6-36b-thinking | hard_003 | 1 | 84.3 | 86.5 |
| qwen3.6-36b-thinking | hard_004 | 1 | 69.8 | 71.8 |
| qwen3.8-27b | easy_001 | 1 | 5.2 | 6.5 |
| qwen3.8-27b | easy_002 | 2 | 20.1 | 20.1 |
| qwen3.8-27b | easy_003 | 1 | 2.1 | 3.3 |
| qwen3.8-27b | medium_001 | 1 | 8.8 | 10.4 |
| qwen3.8-27b | medium_002 | 1 | 12.2 | 13.9 |
| qwen3.8-27b | medium_004 | 2 | 8.4 | 8.4 |
| qwen3.8-27b | hard_001 | 2 | 46.7 | 46.7 |
| qwen3.8-27b | hard_002 | 3 | 80.4 | 82.2 |
| qwen3.8-27b | hard_003 | 1 | 19.1 | 21.2 |
| qwen3.8-27b | hard_004 | 1 | 24.5 | 27.7 |
| qwen3.8-27b-short | easy_001 | 1 | 5.6 | 6.8 |
| qwen3.8-27b-short | easy_002 | 2 | 16.5 | 16.5 |
| qwen3.8-27b-short | easy_003 | 1 | 3.5 | 4.6 |
| qwen3.8-27b-short | medium_001 | 1 | 11.8 | 13.4 |
| qwen3.8-27b-short | medium_002 | 1 | 9.8 | 11.5 |
| qwen3.8-27b-short | medium_004 | 2 | 8.7 | 9.0 |
| qwen3.8-27b-short | hard_001 | 1 | 25.2 | 28.0 |
| qwen3.8-27b-short | hard_002 | 2 | 50.2 | 50.2 |
| qwen3.8-27b-short | hard_003 | 1 | 25.9 | 28.0 |
| qwen3.8-27b-short | hard_004 | 1 | 19.8 | 21.8 |
| qwen3.8-27b-thinking | easy_001 | 1 | 5.3 | 6.6 |
| qwen3.8-27b-thinking | easy_002 | 2 | 26.4 | 26.4 |
| qwen3.8-27b-thinking | easy_003 | 1 | 4.0 | 5.2 |
| qwen3.8-27b-thinking | medium_001 | 2 | 11.1 | 14.4 |
| qwen3.8-27b-thinking | medium_002 | 1 | 9.8 | 11.4 |
| qwen3.8-27b-thinking | medium_004 | 2 | 7.7 | 7.7 |
| qwen3.8-27b-thinking | hard_001 | 1 | 22.7 | 24.8 |
| qwen3.8-27b-thinking | hard_002 | 2 | 67.0 | 67.0 |
| qwen3.8-27b-thinking | hard_003 | 1 | 13.6 | 15.7 |
| qwen3.8-27b-thinking | hard_004 | 1 | 12.5 | 14.6 |
| qwen3.8-flash-next | easy_001 | 1 | 6.5 | 7.8 |
| qwen3.8-flash-next | easy_002 | 2 | 14.4 | 14.4 |
| qwen3.8-flash-next | easy_003 | 1 | 4.5 | 5.6 |
| qwen3.8-flash-next | medium_001 | 1 | 16.2 | 18.0 |
| qwen3.8-flash-next | medium_002 | 3 | 54.5 | 58.3 |
| qwen3.8-flash-next | medium_004 | 2 | 10.1 | 10.1 |
| qwen3.8-flash-next | hard_001 | 5 | 99.4 | 109.0 |
| qwen3.8-flash-next | hard_002 | 5 | 105.8 | 115.3 |
| qwen3.8-flash-next | hard_003 | 5 | 92.9 | 102.2 |
| qwen3.8-flash-next | hard_004 | 5 | 92.4 | 101.6 |
