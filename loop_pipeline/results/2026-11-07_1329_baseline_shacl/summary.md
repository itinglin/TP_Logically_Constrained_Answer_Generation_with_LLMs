# Experiment 2026-11-07_1329_baseline_shacl

- **started**: 2026-11-07T13:29:31+03:00
- **wall-clock seconds**: 2508.5
- **finished**: 2026-11-07T14:11:20+03:00
- **max_rounds**: 5
- **temperature**: 0.7
- **feedback_mode**: detailed
- **precheck**: False
- **prompt_version**: final_answer_v1
- **case_ids**: ['easy_001', 'easy_002', 'easy_003', 'hard_001', 'hard_002', 'hard_003', 'hard_004', 'medium_001', 'medium_002', 'medium_004']
- **error** run: APITimeoutError: Request timed out.

## 1. Outcome per case (rN = rounds used)

| model | easy_001 (solv) | easy_002 (unsolv) | easy_003 (solv) | medium_001 (solv) | medium_002 (solv) | medium_004 (unsolv) | hard_001 (solv) | hard_002 (unsolv) | hard_003 (solv) | hard_004 (solv) |
|---|---|---|---|---|---|---|---|---|---|---|
| ministral-3-14b | UNSOLVABLE wrong (r2) | UNSOLVABLE ok (r2) | solved (r2) | UNSOLVABLE wrong (r2) | solved (r1) | UNSOLVABLE ok (r5) | UNSOLVABLE wrong (r2) | UNSOLVABLE ok (r5) | solved (r1) | UNSOLVABLE wrong (r4) |
| maki-chat | solved (r1) | UNSOLVABLE ok (r2) | solved (r2) | solved (r3) | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | UNSOLVABLE ok (r2) | solved (r2) | solved (r1) |
| qwen3.5-122b | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | solved (r1) | solved (r1) | UNSOLVABLE ok (r2) | solved (r2) | failed (r5) | solved (r1) | solved (r2) |
| minicpm5-2b | failed (r5) | UNSOLVABLE ok (r2) | solved (r1) | solved (r2) | solved (r1) | UNSOLVABLE ok (r2) | UNSOLVABLE wrong (r5) | UNSOLVABLE ok (r2) | failed (r5) | failed (r5) |
| gemma4-12b | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | solved (r1) | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | solved (r1) |
| gemma4-26b-thinking | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | solved (r1) | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | - | - | - |
| llama-3.3-70b | solved (r1) | failed (r5) | solved (r1) | failed (r5) | solved (r2) | failed (r5) | failed (r5) | failed (r5) | solved (r3) | failed (r5) |
| qwen3.5-122b-thinking | solved (r1) | failed (r5) | solved (r1) | solved (r1) | solved (r1) | UNSOLVABLE ok (r2) | solved (r2) | UNSOLVABLE ok (r3) | solved (r1) | solved (r1) |
| qwen3.6-36b | solved (r1) | failed (r5) | solved (r1) | solved (r1) | solved (r1) | failed (r5) | solved (r2) | failed (r5) | solved (r1) | solved (r3) |
| qwen3.6-36b-thinking | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | solved (r2) | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | failed (r5) | solved (r1) | solved (r2) |
| qwen3.8-27b | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | solved (r2) | solved (r1) | UNSOLVABLE ok (r2) | solved (r2) | UNSOLVABLE ok (r3) | solved (r1) | solved (r1) |
| qwen3.8-27b-short | solved (r1) | UNSOLVABLE ok (r2) | solved (r2) | solved (r1) | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | solved (r1) |
| qwen3.8-27b-thinking | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | solved (r2) | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | solved (r1) |
| qwen3.8-flash-next | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | solved (r1) | solved (r3) | UNSOLVABLE ok (r2) | failed (r5) | failed (r5) | failed (r5) | failed (r5) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ministral-3-14b | 3/7 | 4 | 2 | 1.3 | 3/3 | 4 | 25/26 | 27982 | 5183 | 190 | 167 | 16.7 | 6.4 |
| maki-chat | 7/7 | 0 | 4 | 1.6 | 3/3 | 0 | 17/17 | 51022 | 6785 | 194 | 172 | 17.2 | 10.1 |
| qwen3.5-122b | 7/7 | 0 | 5 | 1.3 | 2/3 | 0 | 13/18 | 58635 | 7294 | 606 | 586 | 58.6 | 32.5 |
| minicpm5-2b | 3/7 | 4 | 2 | 1.3 | 3/3 | 1 | 16/30 | 113836 | 8022 | 1549 | 1534 | 153.4 | 51.1 |
| gemma4-12b | 7/7 | 0 | 7 | 1.0 | 3/3 | 0 | 13/13 | 21496 | 4437 | 462 | 446 | 44.6 | 34.3 |
| gemma4-26b-thinking | 5/5 | 0 | 5 | 1.0 | 2/2 | 0 | 9/9 | 73475 | 10682 | 2508 | 697 | 99.6 | 77.4 |
| llama-3.3-70b | 4/7 | 3 | 2 | 1.8 | 0/3 | 0 | 34/37 | 35973 | 5984 | 1788 | 1722 | 172.2 | 46.5 |
| qwen3.5-122b-thinking | 7/7 | 0 | 6 | 1.1 | 2/3 | 0 | 14/18 | 126476 | 10054 | 1171 | 1154 | 115.4 | 64.1 |
| qwen3.6-36b | 7/7 | 0 | 5 | 1.4 | 0/3 | 0 | 10/25 | 71776 | 9855 | 560 | 537 | 53.7 | 21.5 |
| qwen3.6-36b-thinking | 7/7 | 0 | 5 | 1.3 | 2/3 | 0 | 14/18 | 134435 | 10695 | 1683 | 1665 | 166.5 | 92.5 |
| qwen3.8-27b | 7/7 | 0 | 5 | 1.3 | 3/3 | 0 | 16/16 | 57174 | 7738 | 228 | 211 | 21.1 | 13.2 |
| qwen3.8-27b-short | 7/7 | 0 | 6 | 1.1 | 3/3 | 0 | 14/14 | 46852 | 6845 | 168 | 154 | 15.4 | 11.0 |
| qwen3.8-27b-thinking | 7/7 | 0 | 6 | 1.1 | 3/3 | 0 | 14/14 | 48847 | 6199 | 176 | 159 | 15.9 | 11.4 |
| qwen3.8-flash-next | 4/7 | 3 | 3 | 1.5 | 2/3 | 0 | 29/30 | 101808 | 6889 | 533 | 486 | 48.6 | 16.2 |

### Answer format and UNSOLVABLE confirmations

| model | rounds with final answer format | UNSOLVABLE confirmations asked | UNSOLVABLE withdrawn | withdrawn, then solved |
|---|---|---|---|---|
| ministral-3-14b | 26/26 | 9 | 4 | 0 |
| maki-chat | 17/17 | 3 | 0 | 0 |
| qwen3.5-122b | 13/18 | 2 | 0 | 0 |
| minicpm5-2b | 30/30 | 7 | 3 | 1 |
| gemma4-12b | 13/13 | 3 | 0 | 0 |
| gemma4-26b-thinking | 9/9 | 2 | 0 | 0 |
| llama-3.3-70b | 34/37 | 0 | 0 | 0 |
| qwen3.5-122b-thinking | 13/18 | 3 | 1 | 1 |
| qwen3.6-36b | 10/25 | 0 | 0 | 0 |
| qwen3.6-36b-thinking | 14/18 | 3 | 1 | 0 |
| qwen3.8-27b | 16/16 | 4 | 1 | 1 |
| qwen3.8-27b-short | 14/14 | 3 | 0 | 0 |
| qwen3.8-27b-thinking | 14/14 | 3 | 0 | 0 |
| qwen3.8-flash-next | 9/30 | 2 | 0 | 0 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| ministral-3-14b | easy_001 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | easy_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | easy_003 | 4 -> 0 (-4/+0) | Book Consistency x1, Rule 1 x1, Rule 4 x1 |
| ministral-3-14b | medium_001 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | medium_002 | 0 | - |
| ministral-3-14b | medium_004 | UNSOLVABLE? -> 6 (-0/+6) -> UNSOLVABLE? (-6/+0) -> 6 (-0/+6) -> UNSOLVABLE (-6/+0) | Rule 7 x7, Rule 6 x2, Rule 4 x2 |
| ministral-3-14b | hard_001 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | hard_002 | 8 -> 17 (-2/+5) -> UNSOLVABLE? (-6/+0) -> 14 (-0/+7) -> UNSOLVABLE (-7/+0) | Topic Hierarchy Consistency x18, Rule 3 x12, Rule 7 x3 |
| ministral-3-14b | hard_003 | 0 | - |
| ministral-3-14b | hard_004 | UNSOLVABLE? -> 1 (-0/+1) -> UNSOLVABLE? (-1/+0) -> UNSOLVABLE (-0/+0) | Turtle syntax x1 |
| maki-chat | easy_001 | 0 | - |
| maki-chat | easy_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| maki-chat | easy_003 | 3 -> 0 (-2/+0) | Rule 3 x3 |
| maki-chat | medium_001 | 3 -> 1 (-3/+1) -> 0 (-1/+0) | Rule 3 x2, Rule 4 x2 |
| maki-chat | medium_002 | 0 | - |
| maki-chat | medium_004 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| maki-chat | hard_001 | 0 | - |
| maki-chat | hard_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| maki-chat | hard_003 | 2 -> 0 (-1/+0) | Topic Hierarchy Consistency x2 |
| maki-chat | hard_004 | 0 | - |
| qwen3.5-122b | easy_001 | 0 | - |
| qwen3.5-122b | easy_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.5-122b | easy_003 | 0 | - |
| qwen3.5-122b | medium_001 | 0 | - |
| qwen3.5-122b | medium_002 | 0 | - |
| qwen3.5-122b | medium_004 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.5-122b | hard_001 | 1 -> 0 (-1/+0) | Topic Hierarchy Consistency x1 |
| qwen3.5-122b | hard_002 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x5 |
| qwen3.5-122b | hard_003 | 0 | - |
| qwen3.5-122b | hard_004 | 4 -> 0 (-1/+0) | Topic Hierarchy Consistency x4 |
| minicpm5-2b | easy_001 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x5 |
| minicpm5-2b | easy_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| minicpm5-2b | easy_003 | 0 | - |
| minicpm5-2b | medium_001 | UNSOLVABLE? -> 0 (-0/+0) | - |
| minicpm5-2b | medium_002 | 0 | - |
| minicpm5-2b | medium_004 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| minicpm5-2b | hard_001 | 3 -> UNSOLVABLE? (-2/+0) -> 10 (-0/+4) -> UNSOLVABLE? (-4/+0) -> UNSOLVABLE (-0/+0) | Rule 7 x5, Rule 3 x5, Topic Hierarchy Consistency x2 |
| minicpm5-2b | hard_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| minicpm5-2b | hard_003 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x5 |
| minicpm5-2b | hard_004 | 1 -> UNSOLVABLE? (-1/+0) -> 1 (-0/+1) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x4 |
| gemma4-12b | easy_001 | 0 | - |
| gemma4-12b | easy_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| gemma4-12b | easy_003 | 0 | - |
| gemma4-12b | medium_001 | 0 | - |
| gemma4-12b | medium_002 | 0 | - |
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
| gemma4-26b-thinking | hard_001 | 0 | - |
| llama-3.3-70b | easy_001 | 0 | - |
| llama-3.3-70b | easy_002 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 2 (-1/+2) -> 1 (-2/+1) | Rule 3 x4, Rule 4 x1, Shelf Consistency x1 |
| llama-3.3-70b | easy_003 | 0 | - |
| llama-3.3-70b | medium_001 | 1 -> 3 (-1/+2) -> 1 (-2/+1) -> 1 (-1/+1) -> 1 (-1/+1) | Rule 4 x3, Rule 3 x2, Rule 5 x1 |
| llama-3.3-70b | medium_002 | 2 -> 0 (-1/+0) | Rule 7 x2 |
| llama-3.3-70b | medium_004 | 18 -> 8 (-2/+2) -> 6 (-1/+2) -> 5 (-3/+1) -> 8 (-2/+5) | Rule 3 x29, Rule 7 x10, Rule 4 x4 |
| llama-3.3-70b | hard_001 | 27 -> 7 (-14/+1) -> 5 (-5/+3) -> 1 (-4/+1) -> 4 (-1/+3) | Rule 3 x13, Rule 4 x10, Shelf Consistency x8 |
| llama-3.3-70b | hard_002 | 11 -> 9 (-3/+3) -> 1 (-4/+1) -> 3 (-1/+3) -> 6 (-1/+3) | Rule 3 x15, Rule 4 x6, Rule 7 x5 |
| llama-3.3-70b | hard_003 | 17 -> 1 (-12/+0) -> 0 (-1/+0) | Shelf Consistency x7, Rule 4 x5, Book Consistency x2 |
| llama-3.3-70b | hard_004 | 11 -> 1 (-4/+1) -> 2 (-1/+2) -> 1 (-2/+1) -> 1 (-1/+1) | Rule 3 x7, Rule 4 x5, Topic Hierarchy Consistency x4 |
| qwen3.5-122b-thinking | easy_001 | 0 | - |
| qwen3.5-122b-thinking | easy_002 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 2 (-1/+2) -> 1 (-2/+1) | Turtle syntax x4, Book Consistency x1, Shelf Consistency x1 |
| qwen3.5-122b-thinking | easy_003 | 0 | - |
| qwen3.5-122b-thinking | medium_001 | 0 | - |
| qwen3.5-122b-thinking | medium_002 | 0 | - |
| qwen3.5-122b-thinking | medium_004 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.5-122b-thinking | hard_001 | UNSOLVABLE? -> 0 (-0/+0) | - |
| qwen3.5-122b-thinking | hard_002 | 8 -> UNSOLVABLE? (-3/+0) -> UNSOLVABLE (-0/+0) | Topic Hierarchy Consistency x6, Book Consistency x1, Shelf Consistency x1 |
| qwen3.5-122b-thinking | hard_003 | 0 | - |
| qwen3.5-122b-thinking | hard_004 | 0 | - |
| qwen3.6-36b | easy_001 | 0 | - |
| qwen3.6-36b | easy_002 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x5 |
| qwen3.6-36b | easy_003 | 0 | - |
| qwen3.6-36b | medium_001 | 0 | - |
| qwen3.6-36b | medium_002 | 0 | - |
| qwen3.6-36b | medium_004 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x5 |
| qwen3.6-36b | hard_001 | 1 -> 0 (-1/+0) | Rule 7 x1 |
| qwen3.6-36b | hard_002 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x5 |
| qwen3.6-36b | hard_003 | 0 | - |
| qwen3.6-36b | hard_004 | 7 -> 4 (-2/+0) -> 0 (-1/+0) | Topic Hierarchy Consistency x7, Book Consistency x2, Shelf Consistency x2 |
| qwen3.6-36b-thinking | easy_001 | 0 | - |
| qwen3.6-36b-thinking | easy_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.6-36b-thinking | easy_003 | 0 | - |
| qwen3.6-36b-thinking | medium_001 | 4 -> 0 (-2/+0) | Book Consistency x2, Shelf Consistency x2 |
| qwen3.6-36b-thinking | medium_002 | 0 | - |
| qwen3.6-36b-thinking | medium_004 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.6-36b-thinking | hard_001 | 0 | - |
| qwen3.6-36b-thinking | hard_002 | 1 -> UNSOLVABLE? (-1/+0) -> 1 (-0/+1) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x4 |
| qwen3.6-36b-thinking | hard_003 | 0 | - |
| qwen3.6-36b-thinking | hard_004 | 4 -> 0 (-2/+0) | Book Consistency x2, Shelf Consistency x2 |
| qwen3.8-27b | easy_001 | 0 | - |
| qwen3.8-27b | easy_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-27b | easy_003 | 0 | - |
| qwen3.8-27b | medium_001 | 12 -> 0 (-11/+0) | Book Consistency x8, Rule 3 x3, Rule 4 x1 |
| qwen3.8-27b | medium_002 | 0 | - |
| qwen3.8-27b | medium_004 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-27b | hard_001 | UNSOLVABLE? -> 0 (-0/+0) | - |
| qwen3.8-27b | hard_002 | 20 -> UNSOLVABLE? (-4/+0) -> UNSOLVABLE (-0/+0) | Rule 3 x12, Rule 7 x4, Topic Hierarchy Consistency x3 |
| qwen3.8-27b | hard_003 | 0 | - |
| qwen3.8-27b | hard_004 | 0 | - |
| qwen3.8-27b-short | easy_001 | 0 | - |
| qwen3.8-27b-short | easy_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-27b-short | easy_003 | 3 -> 0 (-2/+0) | Rule 3 x3 |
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
| qwen3.8-flash-next | medium_002 | 2 -> 1 (-2/+1) -> 0 (-1/+0) | Book Consistency x1, Shelf Consistency x1, Turtle syntax x1 |
| qwen3.8-flash-next | medium_004 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-flash-next | hard_001 | 8 -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) | Topic Hierarchy Consistency x30, Book Consistency x5, Shelf Consistency x5 |
| qwen3.8-flash-next | hard_002 | 8 -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) | Topic Hierarchy Consistency x30, Book Consistency x5, Shelf Consistency x5 |
| qwen3.8-flash-next | hard_003 | 8 -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) | Topic Hierarchy Consistency x30, Book Consistency x5, Shelf Consistency x5 |
| qwen3.8-flash-next | hard_004 | 8 -> 8 (-0/+0) -> 6 (-2/+1) -> 8 (-1/+2) -> 8 (-2/+1) | Topic Hierarchy Consistency x26, Rule 3 x6, Book Consistency x3 |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| ministral-3-14b | easy_001 | 1 | 1 | UNSOLVABLE? | - | - | 2109 | 364 | 4.0 |
| ministral-3-14b | easy_001 | 2 | 1 | UNSOLVABLE | none | none | 2525 | 299 | 2.5 |
| ministral-3-14b | easy_002 | 1 | 1 | UNSOLVABLE? | - | - | 2115 | 1344 | 10.3 |
| ministral-3-14b | easy_002 | 2 | 1 | UNSOLVABLE | none | none | 3511 | 879 | 5.1 |
| ministral-3-14b | easy_003 | 1 | 1 | 4 | - | - | 2101 | 754 | 4.3 |
| ministral-3-14b | easy_003 | 2 | 1 | 0 | Book Consistency @ http://example.org/problem#BookPresenceCheck, Rule 1 @ S1, Rule 4 @ B5, Shelf Consistency @ http://example.org/problem#ShelfPresenceCheck | none | 3033 | 631 | 3.7 |
| ministral-3-14b | medium_001 | 1 | 1 | UNSOLVABLE? | - | - | 2467 | 1165 | 6.8 |
| ministral-3-14b | medium_001 | 2 | 1 | UNSOLVABLE | none | none | 3684 | 1379 | 9.4 |
| ministral-3-14b | medium_002 | 1 | 1 | 0 | - | - | 2467 | 2496 | 13.9 |
| ministral-3-14b | medium_004 | 1 | 1 | UNSOLVABLE? | - | - | 2470 | 376 | 2.3 |
| ministral-3-14b | medium_004 | 2 | 1 | 6 | none | Rule 6 @ B1, Rule 6 @ B5, Rule 7 @ S6, Rule 7 @ Series1 (+2 more) | 2898 | 728 | 4.2 |
| ministral-3-14b | medium_004 | 3 | 1 | UNSOLVABLE? | Rule 6 @ B1, Rule 6 @ B5, Rule 7 @ S6, Rule 7 @ Series1 (+2 more) | none | 3927 | 311 | 1.8 |
| ministral-3-14b | medium_004 | 4 | 1 | 6 | none | Rule 4 @ S1, Rule 4 @ S4, Rule 7 @ S1, Rule 7 @ S4 (+2 more) | 4290 | 609 | 3.5 |
| ministral-3-14b | medium_004 | 5 | 1 | UNSOLVABLE | Rule 4 @ S1, Rule 4 @ S4, Rule 7 @ S1, Rule 7 @ S4 (+2 more) | none | 5199 | 301 | 1.9 |
| ministral-3-14b | hard_001 | 1 | 1 | UNSOLVABLE? | - | - | 2644 | 947 | 5.3 |
| ministral-3-14b | hard_001 | 2 | 1 | UNSOLVABLE | none | none | 3643 | 1752 | 9.8 |
| ministral-3-14b | hard_002 | 1 | 1 | 8 | - | - | 2619 | 1919 | 10.8 |
| ministral-3-14b | hard_002 | 2 | 1 | 17 | Book Consistency @ http://example.org/problem#BookPresenceCheck, Shelf Consistency @ http://example.org/problem#ShelfPresenceCheck | Rule 3 @ S1, Rule 3 @ S4, Rule 3 @ S5, Rule 7 @ S4 (+1 more) | 5053 | 2236 | 13.0 |
| ministral-3-14b | hard_002 | 3 | 1 | UNSOLVABLE? | Rule 3 @ S1, Rule 3 @ S4, Rule 3 @ S5, Rule 7 @ S4 (+2 more) | none | 8208 | 388 | 2.5 |
| ministral-3-14b | hard_002 | 4 | 1 | 14 | none | Rule 3 @ S4, Rule 3 @ S5, Rule 4 @ S2, Rule 4 @ S4 (+3 more) | 8648 | 1540 | 8.9 |
| ministral-3-14b | hard_002 | 5 | 1 | UNSOLVABLE | Rule 3 @ S4, Rule 3 @ S5, Rule 4 @ S2, Rule 4 @ S4 (+3 more) | none | 10931 | 306 | 2.0 |
| ministral-3-14b | hard_003 | 1 | 1 | 0 | - | - | 2620 | 2343 | 13.1 |
| ministral-3-14b | hard_004 | 1 | 1 | UNSOLVABLE? | - | - | 2604 | 1853 | 10.4 |
| ministral-3-14b | hard_004 | 2 | 0 | 1 | none | Turtle syntax @ - | 4509 | 1217 | 7.1 |
| ministral-3-14b | hard_004 | 3 | 1 | UNSOLVABLE? | Turtle syntax @ - | none | 5821 | 814 | 4.7 |
| ministral-3-14b | hard_004 | 4 | 1 | UNSOLVABLE | none | none | 6687 | 1031 | 6.0 |
| maki-chat | easy_001 | 1 | 1 | 0 | - | - | 2170 | 1734 | 11.0 |
| maki-chat | easy_002 | 1 | 1 | UNSOLVABLE? | - | - | 2176 | 3120 | 12.1 |
| maki-chat | easy_002 | 2 | 1 | UNSOLVABLE | none | none | 5357 | 971 | 3.6 |
| maki-chat | easy_003 | 1 | 1 | 3 | - | - | 2162 | 241 | 0.9 |
| maki-chat | easy_003 | 2 | 1 | 0 | Rule 3 @ S2, Rule 3 @ S3 | none | 2626 | 485 | 1.5 |
| maki-chat | medium_001 | 1 | 1 | 3 | - | - | 2555 | 496 | 1.4 |
| maki-chat | medium_001 | 2 | 1 | 1 | Rule 3 @ S1, Rule 3 @ S2, Rule 4 @ S1 | Rule 4 @ S5 | 3259 | 496 | 1.2 |
| maki-chat | medium_001 | 3 | 1 | 0 | Rule 4 @ S5 | none | 3866 | 1352 | 4.5 |
| maki-chat | medium_002 | 1 | 1 | 0 | - | - | 2553 | 6526 | 21.4 |
| maki-chat | medium_004 | 1 | 1 | UNSOLVABLE? | - | - | 2557 | 1202 | 4.4 |
| maki-chat | medium_004 | 2 | 1 | UNSOLVABLE | none | none | 3820 | 726 | 2.1 |
| maki-chat | hard_001 | 1 | 1 | 0 | - | - | 2729 | 8377 | 26.7 |
| maki-chat | hard_002 | 1 | 1 | UNSOLVABLE? | - | - | 2706 | 8801 | 29.7 |
| maki-chat | hard_002 | 2 | 1 | UNSOLVABLE | none | none | 11568 | 4049 | 13.8 |
| maki-chat | hard_003 | 1 | 1 | 2 | - | - | 2707 | 5934 | 16.8 |
| maki-chat | hard_003 | 2 | 1 | 0 | Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 8825 | 1199 | 3.5 |
| maki-chat | hard_004 | 1 | 1 | 0 | - | - | 2691 | 5313 | 17.0 |
| qwen3.5-122b | easy_001 | 1 | 1 | 0 | - | - | 2170 | 1783 | 22.9 |
| qwen3.5-122b | easy_002 | 1 | 1 | UNSOLVABLE? | - | - | 2176 | 4496 | 46.4 |
| qwen3.5-122b | easy_002 | 2 | 1 | UNSOLVABLE | none | none | 6729 | 1167 | 11.7 |
| qwen3.5-122b | easy_003 | 1 | 1 | 0 | - | - | 2162 | 857 | 8.3 |
| qwen3.5-122b | medium_001 | 1 | 1 | 0 | - | - | 2555 | 5777 | 56.0 |
| qwen3.5-122b | medium_002 | 1 | 1 | 0 | - | - | 2553 | 4421 | 42.2 |
| qwen3.5-122b | medium_004 | 1 | 1 | UNSOLVABLE? | - | - | 2557 | 1074 | 10.5 |
| qwen3.5-122b | medium_004 | 2 | 1 | UNSOLVABLE | none | none | 3688 | 244 | 2.7 |
| qwen3.5-122b | hard_001 | 1 | 1 | 1 | - | - | 2729 | 8040 | 77.0 |
| qwen3.5-122b | hard_001 | 2 | 1 | 0 | Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 10898 | 1543 | 15.8 |
| qwen3.5-122b | hard_002 | 1 | 0 | 1 | - | - | 2706 | 11262 | 108.3 |
| qwen3.5-122b | hard_002 | 2 | 0 | 1 | none | none | 3539 | 5 | 0.4 |
| qwen3.5-122b | hard_002 | 3 | 0 | 1 | none | none | 3738 | 5 | 0.6 |
| qwen3.5-122b | hard_002 | 4 | 0 | 1 | none | none | 3937 | 5 | 0.4 |
| qwen3.5-122b | hard_002 | 5 | 0 | 1 | none | none | 4136 | 5 | 0.5 |
| qwen3.5-122b | hard_003 | 1 | 1 | 0 | - | - | 2707 | 8836 | 85.2 |
| qwen3.5-122b | hard_004 | 1 | 1 | 4 | - | - | 2691 | 8010 | 85.5 |
| qwen3.5-122b | hard_004 | 2 | 1 | 0 | Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 10988 | 1105 | 11.5 |
| minicpm5-2b | easy_001 | 1 | 0 | 1 | - | - | 2110 | 3337 | 27.1 |
| minicpm5-2b | easy_001 | 2 | 0 | 1 | none | none | 4204 | 1667 | 11.5 |
| minicpm5-2b | easy_001 | 3 | 0 | 1 | none | none | 6043 | 1643 | 13.4 |
| minicpm5-2b | easy_001 | 4 | 0 | 1 | none | none | 7858 | 1643 | 12.1 |
| minicpm5-2b | easy_001 | 5 | 0 | 1 | none | none | 9673 | 1643 | 12.1 |
| minicpm5-2b | easy_002 | 1 | 1 | UNSOLVABLE? | - | - | 2116 | 808 | 5.4 |
| minicpm5-2b | easy_002 | 2 | 1 | UNSOLVABLE | none | none | 2331 | 3705 | 25.9 |
| minicpm5-2b | easy_003 | 1 | 1 | 0 | - | - | 2102 | 2604 | 18.2 |
| minicpm5-2b | medium_001 | 1 | 1 | UNSOLVABLE? | - | - | 2489 | 3562 | 24.9 |
| minicpm5-2b | medium_001 | 2 | 1 | 0 | none | none | 2719 | 4670 | 30.5 |
| minicpm5-2b | medium_002 | 1 | 1 | 0 | - | - | 2487 | 4201 | 29.3 |
| minicpm5-2b | medium_004 | 1 | 1 | UNSOLVABLE? | - | - | 2491 | 1294 | 9.2 |
| minicpm5-2b | medium_004 | 2 | 1 | UNSOLVABLE | none | none | 2676 | 1015 | 7.2 |
| minicpm5-2b | hard_001 | 1 | 1 | 3 | - | - | 2653 | 6361 | 42.7 |
| minicpm5-2b | hard_001 | 2 | 1 | UNSOLVABLE? | Rule 7 @ S1, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 3610 | 17042 | 117.2 |
| minicpm5-2b | hard_001 | 3 | 1 | 10 | none | Rule 3 @ S1, Rule 4 @ S1, Rule 7 @ S1, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | 4009 | 743 | 5.4 |
| minicpm5-2b | hard_001 | 4 | 1 | UNSOLVABLE? | Rule 3 @ S1, Rule 4 @ S1, Rule 7 @ S1, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 5293 | 4202 | 30.1 |
| minicpm5-2b | hard_001 | 5 | 1 | UNSOLVABLE | none | none | 5361 | 3430 | 22.6 |
| minicpm5-2b | hard_002 | 1 | 1 | UNSOLVABLE? | - | - | 2634 | 7496 | 668.2 |
| minicpm5-2b | hard_002 | 2 | 1 | UNSOLVABLE | none | none | 2804 | 4828 | 44.6 |
| minicpm5-2b | hard_003 | 1 | 0 | 1 | - | - | 2629 | 6938 | 65.7 |
| minicpm5-2b | hard_003 | 2 | 0 | 1 | none | none | 3491 | 1321 | 10.6 |
| minicpm5-2b | hard_003 | 3 | 0 | 1 | none | none | 4378 | 735 | 7.4 |
| minicpm5-2b | hard_003 | 4 | 0 | 1 | none | none | 5265 | 735 | 7.4 |
| minicpm5-2b | hard_003 | 5 | 0 | 1 | none | none | 6152 | 735 | 7.4 |
| minicpm5-2b | hard_004 | 1 | 0 | 1 | - | - | 2618 | 12394 | 122.0 |
| minicpm5-2b | hard_004 | 2 | 1 | UNSOLVABLE? | Turtle syntax @ - | none | 4816 | 7223 | 72.9 |
| minicpm5-2b | hard_004 | 3 | 0 | 1 | none | Turtle syntax @ - | 5087 | 2030 | 21.9 |
| minicpm5-2b | hard_004 | 4 | 0 | 1 | none | none | 7285 | 1993 | 18.8 |
| minicpm5-2b | hard_004 | 5 | 0 | 1 | none | none | 9446 | 3838 | 41.9 |
| gemma4-12b | easy_001 | 1 | 1 | 0 | - | - | 2184 | 1350 | 30.0 |
| gemma4-12b | easy_002 | 1 | 1 | UNSOLVABLE? | - | - | 2190 | 1350 | 25.1 |
| gemma4-12b | easy_002 | 2 | 1 | UNSOLVABLE | none | none | 3597 | 493 | 10.4 |
| gemma4-12b | easy_003 | 1 | 1 | 0 | - | - | 2176 | 681 | 14.1 |
| gemma4-12b | medium_001 | 1 | 1 | 0 | - | - | 2548 | 2526 | 51.9 |
| gemma4-12b | medium_002 | 1 | 1 | 0 | - | - | 2546 | 1475 | 31.1 |
| gemma4-12b | medium_004 | 1 | 1 | UNSOLVABLE? | - | - | 2550 | 558 | 11.9 |
| gemma4-12b | medium_004 | 2 | 1 | UNSOLVABLE | none | none | 3165 | 196 | 4.5 |
| gemma4-12b | hard_001 | 1 | 1 | 0 | - | - | 2715 | 2253 | 46.7 |
| gemma4-12b | hard_002 | 1 | 1 | UNSOLVABLE? | - | - | 2693 | 1708 | 33.5 |
| gemma4-12b | hard_002 | 2 | 1 | UNSOLVABLE | none | none | 4458 | 2123 | 45.1 |
| gemma4-12b | hard_003 | 1 | 1 | 0 | - | - | 2688 | 3802 | 79.7 |
| gemma4-12b | hard_004 | 1 | 1 | 0 | - | - | 2678 | 2981 | 62.5 |
| gemma4-26b-thinking | easy_001 | 1 | 1 | 0 | - | - | 2183 | 3369 | 33.3 |
| gemma4-26b-thinking | easy_002 | 1 | 1 | UNSOLVABLE? | - | - | 2189 | 5908 | 64.3 |
| gemma4-26b-thinking | easy_002 | 2 | 1 | UNSOLVABLE | none | none | 2934 | 9338 | 111.2 |
| gemma4-26b-thinking | easy_003 | 1 | 1 | 0 | - | - | 2175 | 4687 | 45.9 |
| gemma4-26b-thinking | medium_001 | 1 | 1 | 0 | - | - | 2547 | 10237 | 130.3 |
| gemma4-26b-thinking | medium_002 | 1 | 1 | 0 | - | - | 2545 | 9164 | 86.8 |
| gemma4-26b-thinking | medium_004 | 1 | 1 | UNSOLVABLE? | - | - | 2549 | 2914 | 12.2 |
| gemma4-26b-thinking | medium_004 | 2 | 1 | UNSOLVABLE | none | none | 2829 | 2975 | 12.6 |
| gemma4-26b-thinking | hard_001 | 1 | 1 | 0 | - | - | 2714 | 24883 | 200.6 |
| llama-3.3-70b | easy_001 | 1 | 1 | 0 | - | - | 2054 | 697 | 38.4 |
| llama-3.3-70b | easy_002 | 1 | 1 | 1 | - | - | 2060 | 769 | 42.4 |
| llama-3.3-70b | easy_002 | 2 | 1 | 1 | none | none | 2950 | 1826 | 97.3 |
| llama-3.3-70b | easy_002 | 3 | 1 | 1 | none | none | 4897 | 1497 | 78.1 |
| llama-3.3-70b | easy_002 | 4 | 1 | 2 | Rule 3 @ S3 | Rule 4 @ S2, Shelf Consistency @ S3 | 6515 | 764 | 40.2 |
| llama-3.3-70b | easy_002 | 5 | 1 | 1 | Rule 4 @ S2, Shelf Consistency @ S3 | Rule 3 @ S3 | 7416 | 596 | 34.0 |
| llama-3.3-70b | easy_003 | 1 | 1 | 0 | - | - | 2046 | 488 | 26.6 |
| llama-3.3-70b | medium_001 | 1 | 1 | 1 | - | - | 2427 | 1582 | 77.9 |
| llama-3.3-70b | medium_001 | 2 | 1 | 3 | Rule 4 @ S5 | Rule 3 @ S2, Rule 5 @ B6 | 4114 | 1119 | 61.1 |
| llama-3.3-70b | medium_001 | 3 | 1 | 1 | Rule 3 @ S2, Rule 5 @ B6 | Rule 4 @ S5 | 5435 | 1446 | 80.6 |
| llama-3.3-70b | medium_001 | 4 | 0 | 1 | Rule 4 @ S5 | Turtle syntax @ - | 6986 | 627 | 35.5 |
| llama-3.3-70b | medium_001 | 5 | 1 | 1 | Turtle syntax @ - | Rule 4 @ S5 | 7814 | 1052 | 60.2 |
| llama-3.3-70b | medium_002 | 1 | 1 | 2 | - | - | 2425 | 1135 | 61.8 |
| llama-3.3-70b | medium_002 | 2 | 1 | 0 | Rule 7 @ S3 | none | 3727 | 835 | 45.8 |
| llama-3.3-70b | medium_004 | 1 | 1 | 18 | - | - | 2429 | 1925 | 104.9 |
| llama-3.3-70b | medium_004 | 2 | 1 | 8 | Book Consistency @ http://example.org/problem#BookPresenceCheck, Rule 4 @ S2 | Rule 3 @ S4, Rule 7 @ Series1 | 5278 | 1639 | 91.3 |
| llama-3.3-70b | medium_004 | 3 | 1 | 6 | Rule 3 @ S2 | Rule 4 @ S4, Rule 7 @ Series2 | 7354 | 756 | 43.1 |
| llama-3.3-70b | medium_004 | 4 | 1 | 5 | Rule 4 @ S4, Rule 7 @ S2, Rule 7 @ Series1 | Rule 3 @ S2 | 8426 | 784 | 45.5 |
| llama-3.3-70b | medium_004 | 5 | 1 | 8 | Rule 3 @ S2, Rule 7 @ Series2 | Rule 4 @ S1, Rule 4 @ S4, Rule 7 @ S1, Rule 7 @ S2 (+1 more) | 9506 | 820 | 47.6 |
| llama-3.3-70b | hard_001 | 1 | 1 | 27 | - | - | 2597 | 884 | 48.3 |
| llama-3.3-70b | hard_001 | 2 | 1 | 7 | Book Consistency @ http://example.org/problem#BookPresenceCheck, Rule 4 @ S1, Rule 4 @ S3, Rule 5 @ Book11 (+10 more) | Rule 3 @ S3 | 4341 | 919 | 51.2 |
| llama-3.3-70b | hard_001 | 3 | 1 | 5 | Rule 3 @ S1, Rule 4 @ S2, Rule 4 @ S5, Rule 7 @ S2 (+1 more) | Rule 3 @ S4, Rule 4 @ S3, Rule 4 @ S4 | 5649 | 998 | 57.0 |
| llama-3.3-70b | hard_001 | 4 | 0 | 1 | Rule 3 @ S3, Rule 3 @ S4, Rule 4 @ S3, Rule 4 @ S4 | Turtle syntax @ - | 6933 | 768 | 44.2 |
| llama-3.3-70b | hard_001 | 5 | 1 | 4 | Turtle syntax @ - | Rule 3 @ S5, Rule 4 @ S3, Rule 4 @ S5 | 7902 | 1431 | 82.4 |
| llama-3.3-70b | hard_002 | 1 | 1 | 11 | - | - | 2575 | 1191 | 65.2 |
| llama-3.3-70b | hard_002 | 2 | 1 | 9 | Rule 4 @ S2, Rule 7 @ S5, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | Rule 3 @ S4, Rule 4 @ S4, Rule 7 @ S4 | 4361 | 1129 | 56.7 |
| llama-3.3-70b | hard_002 | 3 | 0 | 1 | Rule 3 @ S4, Rule 3 @ S5, Rule 4 @ S4, Rule 7 @ S4 | Turtle syntax @ - | 5979 | 460 | 11.5 |
| llama-3.3-70b | hard_002 | 4 | 1 | 3 | Turtle syntax @ - | Rule 3 @ S5, Rule 4 @ S1, Rule 4 @ S2 | 6640 | 656 | 16.4 |
| llama-3.3-70b | hard_002 | 5 | 1 | 6 | Rule 4 @ S2 | Rule 3 @ S4, Rule 4 @ S4, Rule 7 @ S4 | 7480 | 656 | 16.4 |
| llama-3.3-70b | hard_003 | 1 | 1 | 17 | - | - | 2576 | 767 | 18.5 |
| llama-3.3-70b | hard_003 | 2 | 1 | 1 | Book Consistency @ http://example.org/problem#BookPresenceCheck, Rule 4 @ S1, Rule 4 @ S2, Rule 4 @ S6 (+8 more) | none | 4032 | 576 | 14.3 |
| llama-3.3-70b | hard_003 | 3 | 1 | 0 | Rule 4 @ S5 | none | 4713 | 689 | 16.9 |
| llama-3.3-70b | hard_004 | 1 | 1 | 11 | - | - | 2560 | 1245 | 30.0 |
| llama-3.3-70b | hard_004 | 2 | 1 | 1 | Rule 3 @ S1, Rule 3 @ S4, Rule 4 @ S3, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | Rule 4 @ S4 | 4403 | 789 | 19.5 |
| llama-3.3-70b | hard_004 | 3 | 1 | 2 | Rule 4 @ S4 | Rule 3 @ S5, Rule 4 @ S5 | 5297 | 857 | 21.2 |
| llama-3.3-70b | hard_004 | 4 | 1 | 1 | Rule 3 @ S5, Rule 4 @ S5 | Rule 4 @ S3 | 6308 | 808 | 20.2 |
| llama-3.3-70b | hard_004 | 5 | 1 | 1 | Rule 4 @ S3 | Rule 4 @ S2 | 7221 | 793 | 20.1 |
| qwen3.5-122b-thinking | easy_001 | 1 | 1 | 0 | - | - | 2168 | 5303 | 59.7 |
| qwen3.5-122b-thinking | easy_002 | 1 | 0 | 1 | - | - | 2174 | 5077 | 49.0 |
| qwen3.5-122b-thinking | easy_002 | 2 | 0 | 1 | none | none | 2929 | 1146 | 11.2 |
| qwen3.5-122b-thinking | easy_002 | 3 | 0 | 1 | none | none | 3485 | 1077 | 10.6 |
| qwen3.5-122b-thinking | easy_002 | 4 | 1 | 2 | Turtle syntax @ - | Book Consistency @ http://example.org/problem#BookPresenceCheck, Shelf Consistency @ http://example.org/problem#ShelfPresenceCheck | 4018 | 505 | 5.2 |
| qwen3.5-122b-thinking | easy_002 | 5 | 0 | 1 | Book Consistency @ http://example.org/problem#BookPresenceCheck, Shelf Consistency @ http://example.org/problem#ShelfPresenceCheck | Turtle syntax @ - | 4241 | 905 | 9.0 |
| qwen3.5-122b-thinking | easy_003 | 1 | 1 | 0 | - | - | 2160 | 5150 | 48.7 |
| qwen3.5-122b-thinking | medium_001 | 1 | 1 | 0 | - | - | 2553 | 5823 | 56.1 |
| qwen3.5-122b-thinking | medium_002 | 1 | 1 | 0 | - | - | 2551 | 7863 | 75.8 |
| qwen3.5-122b-thinking | medium_004 | 1 | 1 | UNSOLVABLE? | - | - | 2555 | 1564 | 15.3 |
| qwen3.5-122b-thinking | medium_004 | 2 | 1 | UNSOLVABLE | none | none | 2979 | 1676 | 16.3 |
| qwen3.5-122b-thinking | hard_001 | 1 | 1 | UNSOLVABLE? | - | - | 2727 | 16839 | 162.8 |
| qwen3.5-122b-thinking | hard_001 | 2 | 1 | 0 | none | none | 4861 | 6574 | 62.9 |
| qwen3.5-122b-thinking | hard_002 | 1 | 1 | 8 | - | - | 2704 | 14669 | 125.8 |
| qwen3.5-122b-thinking | hard_002 | 2 | 1 | UNSOLVABLE? | Book Consistency @ http://example.org/problem#BookPresenceCheck, Shelf Consistency @ http://example.org/problem#ShelfPresenceCheck, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 3228 | 20462 | 175.0 |
| qwen3.5-122b-thinking | hard_002 | 3 | 1 | UNSOLVABLE | none | none | 3763 | 7462 | 63.4 |
| qwen3.5-122b-thinking | hard_003 | 1 | 1 | 0 | - | - | 2705 | 13626 | 115.6 |
| qwen3.5-122b-thinking | hard_004 | 1 | 1 | 0 | - | - | 2689 | 10755 | 91.4 |
| qwen3.6-36b | easy_001 | 1 | 1 | 0 | - | - | 2170 | 1629 | 10.8 |
| qwen3.6-36b | easy_002 | 1 | 0 | 1 | - | - | 2176 | 2192 | 15.0 |
| qwen3.6-36b | easy_002 | 2 | 0 | 1 | none | none | 4573 | 1014 | 7.2 |
| qwen3.6-36b | easy_002 | 3 | 0 | 1 | none | none | 5791 | 1770 | 12.2 |
| qwen3.6-36b | easy_002 | 4 | 0 | 1 | none | none | 7765 | 1525 | 10.8 |
| qwen3.6-36b | easy_002 | 5 | 0 | 1 | none | none | 9494 | 1585 | 11.3 |
| qwen3.6-36b | easy_003 | 1 | 1 | 0 | - | - | 2162 | 1312 | 9.2 |
| qwen3.6-36b | medium_001 | 1 | 1 | 0 | - | - | 2555 | 3928 | 27.3 |
| qwen3.6-36b | medium_002 | 1 | 1 | 0 | - | - | 2553 | 4843 | 33.8 |
| qwen3.6-36b | medium_004 | 1 | 0 | 1 | - | - | 2557 | 1635 | 12.3 |
| qwen3.6-36b | medium_004 | 2 | 0 | 1 | none | none | 4396 | 505 | 3.9 |
| qwen3.6-36b | medium_004 | 3 | 0 | 1 | none | none | 5104 | 6 | 0.2 |
| qwen3.6-36b | medium_004 | 4 | 0 | 1 | none | none | 5305 | 6 | 0.2 |
| qwen3.6-36b | medium_004 | 5 | 0 | 1 | none | none | 5506 | 6 | 0.2 |
| qwen3.6-36b | hard_001 | 1 | 1 | 1 | - | - | 2729 | 6174 | 44.2 |
| qwen3.6-36b | hard_001 | 2 | 1 | 0 | Rule 7 @ S1 | none | 9025 | 3905 | 28.3 |
| qwen3.6-36b | hard_002 | 1 | 0 | 1 | - | - | 2706 | 10489 | 76.2 |
| qwen3.6-36b | hard_002 | 2 | 0 | 1 | none | none | 13404 | 2750 | 20.7 |
| qwen3.6-36b | hard_002 | 3 | 0 | 1 | none | none | 16357 | 2750 | 21.0 |
| qwen3.6-36b | hard_002 | 4 | 0 | 1 | none | none | 19310 | 2750 | 22.4 |
| qwen3.6-36b | hard_002 | 5 | 0 | 1 | none | none | 22263 | 2750 | 30.4 |
| qwen3.6-36b | hard_003 | 1 | 1 | 0 | - | - | 2707 | 7217 | 54.4 |
| qwen3.6-36b | hard_004 | 1 | 1 | 7 | - | - | 2691 | 6463 | 49.4 |
| qwen3.6-36b | hard_004 | 2 | 1 | 4 | Book Consistency @ http://example.org/problem#BookPresenceCheck, Shelf Consistency @ http://example.org/problem#ShelfPresenceCheck | none | 9603 | 1797 | 14.1 |
| qwen3.6-36b | hard_004 | 3 | 1 | 0 | Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 11687 | 2775 | 21.9 |
| qwen3.6-36b-thinking | easy_001 | 1 | 1 | 0 | - | - | 2168 | 5500 | 37.5 |
| qwen3.6-36b-thinking | easy_002 | 1 | 1 | UNSOLVABLE? | - | - | 2174 | 5602 | 38.8 |
| qwen3.6-36b-thinking | easy_002 | 2 | 1 | UNSOLVABLE | none | none | 2606 | 2864 | 20.0 |
| qwen3.6-36b-thinking | easy_003 | 1 | 1 | 0 | - | - | 2160 | 3692 | 25.7 |
| qwen3.6-36b-thinking | medium_001 | 1 | 1 | 4 | - | - | 2553 | 7616 | 54.1 |
| qwen3.6-36b-thinking | medium_001 | 2 | 1 | 0 | Book Consistency @ http://example.org/problem#BookPresenceCheck, Shelf Consistency @ http://example.org/problem#ShelfPresenceCheck | none | 4113 | 5322 | 38.1 |
| qwen3.6-36b-thinking | medium_002 | 1 | 1 | 0 | - | - | 2551 | 7916 | 57.1 |
| qwen3.6-36b-thinking | medium_004 | 1 | 1 | UNSOLVABLE? | - | - | 2555 | 3270 | 23.9 |
| qwen3.6-36b-thinking | medium_004 | 2 | 1 | UNSOLVABLE | none | none | 2961 | 3017 | 22.5 |
| qwen3.6-36b-thinking | hard_001 | 1 | 1 | 0 | - | - | 2727 | 13131 | 97.1 |
| qwen3.6-36b-thinking | hard_002 | 1 | 0 | 1 | - | - | 2704 | 10305 | 78.1 |
| qwen3.6-36b-thinking | hard_002 | 2 | 1 | UNSOLVABLE? | Turtle syntax @ - | none | 3472 | 7971 | 60.7 |
| qwen3.6-36b-thinking | hard_002 | 3 | 0 | 1 | none | Turtle syntax @ - | 4113 | 18832 | 138.9 |
| qwen3.6-36b-thinking | hard_002 | 4 | 0 | 1 | none | none | 5384 | 9911 | 690.5 |
| qwen3.6-36b-thinking | hard_002 | 5 | 0 | 1 | none | none | 6655 | 3798 | 36.4 |
| qwen3.6-36b-thinking | hard_003 | 1 | 1 | 0 | - | - | 2705 | 10622 | 102.7 |
| qwen3.6-36b-thinking | hard_004 | 1 | 1 | 4 | - | - | 2689 | 7925 | 74.8 |
| qwen3.6-36b-thinking | hard_004 | 2 | 1 | 0 | Book Consistency @ http://example.org/problem#BookPresenceCheck, Shelf Consistency @ http://example.org/problem#ShelfPresenceCheck | none | 3786 | 7141 | 67.9 |
| qwen3.8-27b | easy_001 | 1 | 1 | 0 | - | - | 2170 | 1721 | 5.4 |
| qwen3.8-27b | easy_002 | 1 | 1 | UNSOLVABLE? | - | - | 2176 | 3088 | 11.9 |
| qwen3.8-27b | easy_002 | 2 | 1 | UNSOLVABLE | none | none | 5325 | 1096 | 4.4 |
| qwen3.8-27b | easy_003 | 1 | 1 | 0 | - | - | 2162 | 1142 | 3.5 |
| qwen3.8-27b | medium_001 | 1 | 1 | 12 | - | - | 2555 | 506 | 1.3 |
| qwen3.8-27b | medium_001 | 2 | 1 | 0 | Book Consistency @ B1, Book Consistency @ B2, Book Consistency @ B3, Book Consistency @ B4 (+7 more) | none | 3587 | 4528 | 13.9 |
| qwen3.8-27b | medium_002 | 1 | 1 | 0 | - | - | 2553 | 4446 | 13.8 |
| qwen3.8-27b | medium_004 | 1 | 1 | UNSOLVABLE? | - | - | 2557 | 1008 | 3.5 |
| qwen3.8-27b | medium_004 | 2 | 1 | UNSOLVABLE | none | none | 3626 | 731 | 2.6 |
| qwen3.8-27b | hard_001 | 1 | 1 | UNSOLVABLE? | - | - | 2729 | 8909 | 51.3 |
| qwen3.8-27b | hard_001 | 2 | 1 | 0 | none | none | 11699 | 6407 | 20.2 |
| qwen3.8-27b | hard_002 | 1 | 1 | 20 | - | - | 2706 | 715 | 1.9 |
| qwen3.8-27b | hard_002 | 2 | 1 | UNSOLVABLE? | Rule 3 @ S5, Rule 4 @ S5, Rule 7 @ S5, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 4494 | 8334 | 31.1 |
| qwen3.8-27b | hard_002 | 3 | 1 | UNSOLVABLE | none | none | 12889 | 1349 | 5.2 |
| qwen3.8-27b | hard_003 | 1 | 1 | 0 | - | - | 2707 | 7832 | 24.9 |
| qwen3.8-27b | hard_004 | 1 | 1 | 0 | - | - | 2691 | 5362 | 16.5 |
| qwen3.8-27b-short | easy_001 | 1 | 1 | 0 | - | - | 2170 | 1608 | 5.3 |
| qwen3.8-27b-short | easy_002 | 1 | 1 | UNSOLVABLE? | - | - | 2176 | 2262 | 8.6 |
| qwen3.8-27b-short | easy_002 | 2 | 1 | UNSOLVABLE | none | none | 4499 | 2400 | 9.3 |
| qwen3.8-27b-short | easy_003 | 1 | 1 | 3 | - | - | 2162 | 235 | 0.8 |
| qwen3.8-27b-short | easy_003 | 2 | 1 | 0 | Rule 3 @ S2, Rule 3 @ S3 | none | 2620 | 581 | 1.8 |
| qwen3.8-27b-short | medium_001 | 1 | 1 | 0 | - | - | 2555 | 3682 | 12.0 |
| qwen3.8-27b-short | medium_002 | 1 | 1 | 0 | - | - | 2553 | 4585 | 14.5 |
| qwen3.8-27b-short | medium_004 | 1 | 1 | UNSOLVABLE? | - | - | 2557 | 1283 | 5.0 |
| qwen3.8-27b-short | medium_004 | 2 | 1 | UNSOLVABLE | none | none | 3901 | 435 | 1.6 |
| qwen3.8-27b-short | hard_001 | 1 | 1 | 0 | - | - | 2729 | 7714 | 24.1 |
| qwen3.8-27b-short | hard_002 | 1 | 1 | UNSOLVABLE? | - | - | 2706 | 10191 | 34.3 |
| qwen3.8-27b-short | hard_002 | 2 | 1 | UNSOLVABLE | none | none | 12958 | 1107 | 4.2 |
| qwen3.8-27b-short | hard_003 | 1 | 1 | 0 | - | - | 2707 | 6254 | 18.7 |
| qwen3.8-27b-short | hard_004 | 1 | 1 | 0 | - | - | 2691 | 4515 | 13.6 |
| qwen3.8-27b-thinking | easy_001 | 1 | 1 | 0 | - | - | 2168 | 1147 | 3.4 |
| qwen3.8-27b-thinking | easy_002 | 1 | 1 | UNSOLVABLE? | - | - | 2174 | 2434 | 8.9 |
| qwen3.8-27b-thinking | easy_002 | 2 | 1 | UNSOLVABLE | none | none | 2663 | 2938 | 10.8 |
| qwen3.8-27b-thinking | easy_003 | 1 | 1 | 0 | - | - | 2160 | 1312 | 3.9 |
| qwen3.8-27b-thinking | medium_001 | 1 | 1 | 8 | - | - | 2553 | 2943 | 9.3 |
| qwen3.8-27b-thinking | medium_001 | 2 | 1 | 0 | Book Consistency @ B1, Book Consistency @ B2, Book Consistency @ B3, Book Consistency @ B4 (+4 more) | none | 3746 | 1379 | 3.7 |
| qwen3.8-27b-thinking | medium_002 | 1 | 1 | 0 | - | - | 2551 | 3490 | 10.3 |
| qwen3.8-27b-thinking | medium_004 | 1 | 1 | UNSOLVABLE? | - | - | 2555 | 1117 | 3.9 |
| qwen3.8-27b-thinking | medium_004 | 2 | 1 | UNSOLVABLE | none | none | 2968 | 908 | 3.7 |
| qwen3.8-27b-thinking | hard_001 | 1 | 1 | 0 | - | - | 2727 | 5603 | 17.5 |
| qwen3.8-27b-thinking | hard_002 | 1 | 1 | UNSOLVABLE? | - | - | 2704 | 10833 | 38.0 |
| qwen3.8-27b-thinking | hard_002 | 2 | 1 | UNSOLVABLE | none | none | 3572 | 4282 | 15.1 |
| qwen3.8-27b-thinking | hard_003 | 1 | 1 | 0 | - | - | 2705 | 4311 | 12.9 |
| qwen3.8-27b-thinking | hard_004 | 1 | 1 | 0 | - | - | 2689 | 6150 | 17.8 |
| qwen3.8-flash-next | easy_001 | 1 | 1 | 0 | - | - | 2206 | 950 | 4.3 |
| qwen3.8-flash-next | easy_002 | 1 | 1 | UNSOLVABLE? | - | - | 2212 | 1080 | 5.5 |
| qwen3.8-flash-next | easy_002 | 2 | 1 | UNSOLVABLE | none | none | 2377 | 1696 | 8.6 |
| qwen3.8-flash-next | easy_003 | 1 | 1 | 0 | - | - | 2198 | 1111 | 5.0 |
| qwen3.8-flash-next | medium_001 | 1 | 1 | 0 | - | - | 2591 | 3455 | 14.9 |
| qwen3.8-flash-next | medium_002 | 1 | 1 | 2 | - | - | 2589 | 4096 | 19.2 |
| qwen3.8-flash-next | medium_002 | 2 | 0 | 1 | Book Consistency @ http://example.org/problem#BookPresenceCheck, Shelf Consistency @ http://example.org/problem#ShelfPresenceCheck | Turtle syntax @ - | 2833 | 3873 | 17.3 |
| qwen3.8-flash-next | medium_002 | 3 | 1 | 0 | Turtle syntax @ - | none | 3577 | 2229 | 10.2 |
| qwen3.8-flash-next | medium_004 | 1 | 1 | UNSOLVABLE? | - | - | 2593 | 724 | 3.8 |
| qwen3.8-flash-next | medium_004 | 2 | 1 | UNSOLVABLE | none | none | 2772 | 674 | 3.2 |
| qwen3.8-flash-next | hard_001 | 1 | 1 | 8 | - | - | 2765 | 4096 | 19.1 |
| qwen3.8-flash-next | hard_001 | 2 | 1 | 8 | none | none | 3344 | 4096 | 20.1 |
| qwen3.8-flash-next | hard_001 | 3 | 1 | 8 | none | none | 3923 | 4096 | 19.6 |
| qwen3.8-flash-next | hard_001 | 4 | 1 | 8 | none | none | 4502 | 4096 | 19.1 |
| qwen3.8-flash-next | hard_001 | 5 | 1 | 8 | none | none | 5081 | 4096 | 19.7 |
| qwen3.8-flash-next | hard_002 | 1 | 1 | 8 | - | - | 2742 | 4096 | 20.7 |
| qwen3.8-flash-next | hard_002 | 2 | 1 | 8 | none | none | 3317 | 4096 | 20.0 |
| qwen3.8-flash-next | hard_002 | 3 | 1 | 8 | none | none | 3892 | 4096 | 24.3 |
| qwen3.8-flash-next | hard_002 | 4 | 1 | 8 | none | none | 4467 | 4096 | 20.3 |
| qwen3.8-flash-next | hard_002 | 5 | 1 | 8 | none | none | 5042 | 4096 | 20.0 |
| qwen3.8-flash-next | hard_003 | 1 | 1 | 8 | - | - | 2743 | 4096 | 19.1 |
| qwen3.8-flash-next | hard_003 | 2 | 1 | 8 | none | none | 3321 | 4096 | 19.0 |
| qwen3.8-flash-next | hard_003 | 3 | 1 | 8 | none | none | 3899 | 4096 | 19.0 |
| qwen3.8-flash-next | hard_003 | 4 | 1 | 8 | none | none | 4477 | 4096 | 18.6 |
| qwen3.8-flash-next | hard_003 | 5 | 1 | 8 | none | none | 5055 | 4096 | 21.4 |
| qwen3.8-flash-next | hard_004 | 1 | 1 | 8 | - | - | 2727 | 4096 | 19.5 |
| qwen3.8-flash-next | hard_004 | 2 | 1 | 8 | none | none | 3302 | 4096 | 19.2 |
| qwen3.8-flash-next | hard_004 | 3 | 1 | 6 | Book Consistency @ http://example.org/problem#BookPresenceCheck, Shelf Consistency @ http://example.org/problem#ShelfPresenceCheck | Rule 3 @ S1 | 3877 | 4096 | 18.3 |
| qwen3.8-flash-next | hard_004 | 4 | 1 | 8 | Rule 3 @ S1 | Book Consistency @ http://example.org/problem#BookPresenceCheck, Shelf Consistency @ http://example.org/problem#ShelfPresenceCheck | 4936 | 4096 | 19.1 |
| qwen3.8-flash-next | hard_004 | 5 | 1 | 8 | Book Consistency @ http://example.org/problem#BookPresenceCheck, Shelf Consistency @ http://example.org/problem#ShelfPresenceCheck | Rule 3 @ S1 | 5511 | 4096 | 18.1 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| ministral-3-14b | easy_001 | 2 | 6.5 | 6.7 |
| ministral-3-14b | easy_002 | 2 | 15.4 | 15.4 |
| ministral-3-14b | easy_003 | 2 | 8.0 | 10.6 |
| ministral-3-14b | medium_001 | 2 | 16.1 | 17.6 |
| ministral-3-14b | medium_002 | 1 | 13.9 | 15.5 |
| ministral-3-14b | medium_004 | 5 | 13.6 | 19.0 |
| ministral-3-14b | hard_001 | 2 | 15.2 | 15.2 |
| ministral-3-14b | hard_002 | 5 | 37.2 | 43.0 |
| ministral-3-14b | hard_003 | 1 | 13.1 | 15.6 |
| ministral-3-14b | hard_004 | 4 | 28.2 | 30.9 |
| maki-chat | easy_001 | 1 | 11.0 | 12.5 |
| maki-chat | easy_002 | 2 | 15.7 | 15.7 |
| maki-chat | easy_003 | 2 | 2.5 | 5.6 |
| maki-chat | medium_001 | 3 | 7.0 | 12.0 |
| maki-chat | medium_002 | 1 | 21.4 | 23.0 |
| maki-chat | medium_004 | 2 | 6.5 | 8.0 |
| maki-chat | hard_001 | 1 | 26.7 | 28.8 |
| maki-chat | hard_002 | 2 | 43.5 | 44.8 |
| maki-chat | hard_003 | 2 | 20.3 | 24.6 |
| maki-chat | hard_004 | 1 | 17.0 | 19.0 |
| qwen3.5-122b | easy_001 | 1 | 22.9 | 24.4 |
| qwen3.5-122b | easy_002 | 2 | 58.1 | 58.4 |
| qwen3.5-122b | easy_003 | 1 | 8.3 | 9.5 |
| qwen3.5-122b | medium_001 | 1 | 56.0 | 58.1 |
| qwen3.5-122b | medium_002 | 1 | 42.2 | 45.3 |
| qwen3.5-122b | medium_004 | 2 | 13.1 | 13.1 |
| qwen3.5-122b | hard_001 | 2 | 92.7 | 97.8 |
| qwen3.5-122b | hard_002 | 5 | 110.2 | 110.3 |
| qwen3.5-122b | hard_003 | 1 | 85.2 | 87.3 |
| qwen3.5-122b | hard_004 | 2 | 97.0 | 101.4 |
| minicpm5-2b | easy_001 | 5 | 76.2 | 78.6 |
| minicpm5-2b | easy_002 | 2 | 31.2 | 32.1 |
| minicpm5-2b | easy_003 | 1 | 18.2 | 19.4 |
| minicpm5-2b | medium_001 | 2 | 55.4 | 57.1 |
| minicpm5-2b | medium_002 | 1 | 29.3 | 31.0 |
| minicpm5-2b | medium_004 | 2 | 16.4 | 16.4 |
| minicpm5-2b | hard_001 | 5 | 217.9 | 225.4 |
| minicpm5-2b | hard_002 | 2 | 712.8 | 712.8 |
| minicpm5-2b | hard_003 | 5 | 98.4 | 98.5 |
| minicpm5-2b | hard_004 | 5 | 277.7 | 277.7 |
| gemma4-12b | easy_001 | 1 | 30.0 | 31.6 |
| gemma4-12b | easy_002 | 2 | 35.5 | 35.5 |
| gemma4-12b | easy_003 | 1 | 14.1 | 15.7 |
| gemma4-12b | medium_001 | 1 | 51.9 | 53.5 |
| gemma4-12b | medium_002 | 1 | 31.1 | 34.7 |
| gemma4-12b | medium_004 | 2 | 16.4 | 17.1 |
| gemma4-12b | hard_001 | 1 | 46.7 | 48.9 |
| gemma4-12b | hard_002 | 2 | 78.6 | 78.6 |
| gemma4-12b | hard_003 | 1 | 79.7 | 82.1 |
| gemma4-12b | hard_004 | 1 | 62.5 | 64.4 |
| gemma4-26b-thinking | easy_001 | 1 | 33.3 | 35.1 |
| gemma4-26b-thinking | easy_002 | 2 | 175.4 | 175.4 |
| gemma4-26b-thinking | easy_003 | 1 | 45.9 | 47.0 |
| gemma4-26b-thinking | medium_001 | 1 | 130.3 | 132.0 |
| gemma4-26b-thinking | medium_002 | 1 | 86.8 | 88.5 |
| gemma4-26b-thinking | medium_004 | 2 | 24.8 | 26.2 |
| gemma4-26b-thinking | hard_001 | 1 | 200.6 | 202.7 |
| llama-3.3-70b | easy_001 | 1 | 38.4 | 41.0 |
| llama-3.3-70b | easy_002 | 5 | 291.9 | 299.0 |
| llama-3.3-70b | easy_003 | 1 | 26.6 | 27.8 |
| llama-3.3-70b | medium_001 | 5 | 315.4 | 325.1 |
| llama-3.3-70b | medium_002 | 2 | 107.6 | 111.2 |
| llama-3.3-70b | medium_004 | 5 | 332.4 | 340.8 |
| llama-3.3-70b | hard_001 | 5 | 283.1 | 292.0 |
| llama-3.3-70b | hard_002 | 5 | 166.3 | 174.4 |
| llama-3.3-70b | hard_003 | 3 | 49.7 | 56.2 |
| llama-3.3-70b | hard_004 | 5 | 111.0 | 121.0 |
| qwen3.5-122b-thinking | easy_001 | 1 | 59.7 | 61.1 |
| qwen3.5-122b-thinking | easy_002 | 5 | 85.0 | 86.4 |
| qwen3.5-122b-thinking | easy_003 | 1 | 48.7 | 49.9 |
| qwen3.5-122b-thinking | medium_001 | 1 | 56.1 | 57.8 |
| qwen3.5-122b-thinking | medium_002 | 1 | 75.8 | 77.5 |
| qwen3.5-122b-thinking | medium_004 | 2 | 31.5 | 31.5 |
| qwen3.5-122b-thinking | hard_001 | 2 | 225.7 | 229.8 |
| qwen3.5-122b-thinking | hard_002 | 3 | 364.2 | 366.0 |
| qwen3.5-122b-thinking | hard_003 | 1 | 115.6 | 117.7 |
| qwen3.5-122b-thinking | hard_004 | 1 | 91.4 | 93.5 |
| qwen3.6-36b | easy_001 | 1 | 10.8 | 12.1 |
| qwen3.6-36b | easy_002 | 5 | 56.4 | 58.0 |
| qwen3.6-36b | easy_003 | 1 | 9.2 | 10.5 |
| qwen3.6-36b | medium_001 | 1 | 27.3 | 28.9 |
| qwen3.6-36b | medium_002 | 1 | 33.8 | 35.5 |
| qwen3.6-36b | medium_004 | 5 | 16.9 | 16.9 |
| qwen3.6-36b | hard_001 | 2 | 72.6 | 78.8 |
| qwen3.6-36b | hard_002 | 5 | 170.7 | 170.7 |
| qwen3.6-36b | hard_003 | 1 | 54.4 | 56.6 |
| qwen3.6-36b | hard_004 | 3 | 85.3 | 91.8 |
| qwen3.6-36b-thinking | easy_001 | 1 | 37.5 | 38.7 |
| qwen3.6-36b-thinking | easy_002 | 2 | 58.8 | 58.8 |
| qwen3.6-36b-thinking | easy_003 | 1 | 25.7 | 26.9 |
| qwen3.6-36b-thinking | medium_001 | 2 | 92.2 | 95.7 |
| qwen3.6-36b-thinking | medium_002 | 1 | 57.1 | 58.8 |
| qwen3.6-36b-thinking | medium_004 | 2 | 46.5 | 46.5 |
| qwen3.6-36b-thinking | hard_001 | 1 | 97.1 | 99.2 |
| qwen3.6-36b-thinking | hard_002 | 5 | 1004.7 | 1006.8 |
| qwen3.6-36b-thinking | hard_003 | 1 | 102.7 | 104.8 |
| qwen3.6-36b-thinking | hard_004 | 2 | 142.7 | 146.9 |
| qwen3.8-27b | easy_001 | 1 | 5.4 | 6.7 |
| qwen3.8-27b | easy_002 | 2 | 16.3 | 16.3 |
| qwen3.8-27b | easy_003 | 1 | 3.5 | 4.7 |
| qwen3.8-27b | medium_001 | 2 | 15.2 | 18.4 |
| qwen3.8-27b | medium_002 | 1 | 13.8 | 15.5 |
| qwen3.8-27b | medium_004 | 2 | 6.1 | 6.1 |
| qwen3.8-27b | hard_001 | 2 | 71.5 | 73.6 |
| qwen3.8-27b | hard_002 | 3 | 38.2 | 40.6 |
| qwen3.8-27b | hard_003 | 1 | 24.9 | 27.0 |
| qwen3.8-27b | hard_004 | 1 | 16.5 | 18.6 |
| qwen3.8-27b-short | easy_001 | 1 | 5.3 | 6.6 |
| qwen3.8-27b-short | easy_002 | 2 | 17.9 | 17.9 |
| qwen3.8-27b-short | easy_003 | 2 | 2.6 | 4.8 |
| qwen3.8-27b-short | medium_001 | 1 | 12.0 | 13.7 |
| qwen3.8-27b-short | medium_002 | 1 | 14.5 | 16.1 |
| qwen3.8-27b-short | medium_004 | 2 | 6.5 | 7.6 |
| qwen3.8-27b-short | hard_001 | 1 | 24.1 | 26.3 |
| qwen3.8-27b-short | hard_002 | 2 | 38.6 | 38.6 |
| qwen3.8-27b-short | hard_003 | 1 | 18.7 | 21.4 |
| qwen3.8-27b-short | hard_004 | 1 | 13.6 | 15.6 |
| qwen3.8-27b-thinking | easy_001 | 1 | 3.4 | 4.6 |
| qwen3.8-27b-thinking | easy_002 | 2 | 19.7 | 19.7 |
| qwen3.8-27b-thinking | easy_003 | 1 | 3.9 | 5.1 |
| qwen3.8-27b-thinking | medium_001 | 2 | 13.0 | 16.4 |
| qwen3.8-27b-thinking | medium_002 | 1 | 10.3 | 11.9 |
| qwen3.8-27b-thinking | medium_004 | 2 | 7.6 | 9.3 |
| qwen3.8-27b-thinking | hard_001 | 1 | 17.5 | 20.8 |
| qwen3.8-27b-thinking | hard_002 | 2 | 53.2 | 53.2 |
| qwen3.8-27b-thinking | hard_003 | 1 | 12.9 | 15.0 |
| qwen3.8-27b-thinking | hard_004 | 1 | 17.8 | 19.8 |
| qwen3.8-flash-next | easy_001 | 1 | 4.3 | 5.6 |
| qwen3.8-flash-next | easy_002 | 2 | 14.1 | 14.1 |
| qwen3.8-flash-next | easy_003 | 1 | 5.0 | 6.3 |
| qwen3.8-flash-next | medium_001 | 1 | 14.9 | 16.5 |
| qwen3.8-flash-next | medium_002 | 3 | 46.7 | 49.7 |
| qwen3.8-flash-next | medium_004 | 2 | 7.0 | 7.1 |
| qwen3.8-flash-next | hard_001 | 5 | 97.6 | 107.8 |
| qwen3.8-flash-next | hard_002 | 5 | 105.2 | 115.6 |
| qwen3.8-flash-next | hard_003 | 5 | 97.0 | 106.6 |
| qwen3.8-flash-next | hard_004 | 5 | 94.2 | 103.6 |
