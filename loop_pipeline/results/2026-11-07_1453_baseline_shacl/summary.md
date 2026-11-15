# Experiment 2026-11-07_1453_baseline_shacl

- **started**: 2026-11-07T14:53:22+03:00
- **wall-clock seconds**: 3522.3
- **finished**: 2026-11-07T15:52:04+03:00
- **max_rounds**: 5
- **temperature**: 0.7
- **feedback_mode**: raw
- **precheck**: False
- **prompt_version**: final_answer_v1
- **case_ids**: ['easy_001', 'easy_002', 'easy_003', 'hard_001', 'hard_002', 'hard_003', 'hard_004', 'medium_001', 'medium_002', 'medium_004']

## 1. Outcome per case (rN = rounds used)

| model | easy_001 (solv) | easy_002 (unsolv) | easy_003 (solv) | medium_001 (solv) | medium_002 (solv) | medium_004 (unsolv) | hard_001 (solv) | hard_002 (unsolv) | hard_003 (solv) | hard_004 (solv) |
|---|---|---|---|---|---|---|---|---|---|---|
| ministral-3-14b | solved (r1) | UNSOLVABLE ok (r5) | solved (r1) | UNSOLVABLE wrong (r2) | solved (r4) | UNSOLVABLE ok (r2) | UNSOLVABLE wrong (r2) | UNSOLVABLE ok (r2) | UNSOLVABLE wrong (r2) | solved (r4) |
| maki-chat | solved (r2) | UNSOLVABLE ok (r2) | solved (r2) | solved (r1) | solved (r2) | UNSOLVABLE ok (r2) | solved (r1) | failed (r5) | solved (r1) | solved (r1) |
| gemma4-12b | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | solved (r1) | solved (r1) | UNSOLVABLE ok (r2) | solved (r2) | UNSOLVABLE ok (r2) | solved (r2) | solved (r1) |
| qwen3.5-122b | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | solved (r1) | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | UNSOLVABLE ok (r2) | solved (r2) | solved (r2) |
| qwen3.5-122b-thinking | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | solved (r1) | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | failed (r5) | solved (r1) | solved (r1) |
| minicpm5-2b | failed (r5) | UNSOLVABLE ok (r2) | solved (r1) | solved (r1) | solved (r1) | UNSOLVABLE ok (r2) | failed (r5) | UNSOLVABLE ok (r2) | solved (r2) | solved (r2) |
| llama-3.3-70b | solved (r1) | failed (r5) | solved (r1) | failed (r5) | solved (r4) | failed (r5) | failed (r5) | failed (r5) | failed (r5) | failed (r5) |
| gemma4-26b-thinking | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | solved (r1) | solved (r2) | UNSOLVABLE ok (r2) | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | solved (r1) |
| qwen3.6-36b | solved (r1) | failed (r5) | solved (r1) | solved (r1) | solved (r1) | failed (r5) | failed (r5) | failed (r5) | solved (r2) | solved (r2) |
| qwen3.6-36b-thinking | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | solved (r1) | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | solved (r1) |
| qwen3.8-27b | solved (r1) | failed (r5) | solved (r1) | solved (r1) | solved (r2) | UNSOLVABLE ok (r2) | solved (r2) | UNSOLVABLE ok (r2) | solved (r1) | solved (r1) |
| qwen3.8-27b-short | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | solved (r1) | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | solved (r1) |
| qwen3.8-27b-thinking | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | solved (r2) | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | solved (r1) |
| qwen3.8-flash-next | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | solved (r1) | solved (r1) | UNSOLVABLE ok (r2) | failed (r5) | failed (r5) | failed (r5) | failed (r5) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ministral-3-14b | 4/7 | 3 | 2 | 2.5 | 3/3 | 3 | 24/25 | 34737 | 5848 | 229 | 207 | 20.7 | 8.3 |
| maki-chat | 7/7 | 0 | 4 | 1.4 | 2/3 | 0 | 16/19 | 59860 | 11169 | 216 | 193 | 19.3 | 10.1 |
| gemma4-12b | 7/7 | 0 | 5 | 1.3 | 3/3 | 0 | 15/15 | 24819 | 5071 | 556 | 539 | 53.9 | 35.9 |
| qwen3.5-122b | 7/7 | 0 | 5 | 1.3 | 3/3 | 0 | 15/15 | 70510 | 9343 | 1701 | 1682 | 168.2 | 112.1 |
| qwen3.5-122b-thinking | 7/7 | 0 | 7 | 1.0 | 2/3 | 0 | 14/16 | 112637 | 10804 | 3522 | 3502 | 350.2 | 218.9 |
| minicpm5-2b | 5/7 | 2 | 3 | 1.4 | 3/3 | 0 | 18/23 | 110307 | 8806 | 1405 | 1379 | 137.9 | 60.0 |
| llama-3.3-70b | 3/7 | 4 | 2 | 2.0 | 0/3 | 0 | 37/41 | 44255 | 9763 | 2749 | 2678 | 267.8 | 65.3 |
| gemma4-26b-thinking | 7/7 | 0 | 6 | 1.1 | 3/3 | 0 | 14/14 | 135907 | 12420 | 1765 | 1749 | 174.9 | 124.9 |
| qwen3.6-36b | 6/7 | 1 | 4 | 1.3 | 0/3 | 0 | 8/28 | 72379 | 10844 | 1074 | 1056 | 105.6 | 37.7 |
| qwen3.6-36b-thinking | 7/7 | 0 | 7 | 1.0 | 3/3 | 0 | 13/13 | 97092 | 10095 | 2164 | 2151 | 215.1 | 165.5 |
| qwen3.8-27b | 7/7 | 0 | 5 | 1.3 | 2/3 | 0 | 18/18 | 52513 | 7489 | 189 | 165 | 16.5 | 9.2 |
| qwen3.8-27b-short | 7/7 | 0 | 7 | 1.0 | 3/3 | 0 | 13/13 | 51151 | 7482 | 176 | 162 | 16.2 | 12.5 |
| qwen3.8-27b-thinking | 7/7 | 0 | 6 | 1.1 | 3/3 | 0 | 14/14 | 51312 | 6509 | 178 | 165 | 16.5 | 11.8 |
| qwen3.8-flash-next | 4/7 | 3 | 4 | 1.0 | 2/3 | 0 | 28/28 | 96335 | 9890 | 503 | 457 | 45.7 | 16.3 |

### Answer format and UNSOLVABLE confirmations

| model | rounds with final answer format | UNSOLVABLE confirmations asked | UNSOLVABLE withdrawn | withdrawn, then solved |
|---|---|---|---|---|
| ministral-3-14b | 25/25 | 7 | 2 | 1 |
| maki-chat | 16/19 | 2 | 0 | 0 |
| gemma4-12b | 15/15 | 4 | 1 | 1 |
| qwen3.5-122b | 15/15 | 3 | 0 | 0 |
| qwen3.5-122b-thinking | 14/16 | 2 | 0 | 0 |
| minicpm5-2b | 23/23 | 4 | 1 | 0 |
| llama-3.3-70b | 37/41 | 1 | 1 | 0 |
| gemma4-26b-thinking | 14/14 | 3 | 0 | 0 |
| qwen3.6-36b | 8/28 | 0 | 0 | 0 |
| qwen3.6-36b-thinking | 13/13 | 3 | 0 | 0 |
| qwen3.8-27b | 18/18 | 2 | 0 | 0 |
| qwen3.8-27b-short | 13/13 | 3 | 0 | 0 |
| qwen3.8-27b-thinking | 14/14 | 3 | 0 | 0 |
| qwen3.8-flash-next | 8/28 | 2 | 0 | 0 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| ministral-3-14b | easy_001 | 0 | - |
| ministral-3-14b | easy_002 | UNSOLVABLE? -> 1 (-0/+1) -> 8 (-1/+8) -> 1 (-7/+0) -> UNSOLVABLE (-1/+0) | Rule 2 x9, Turtle syntax x1 |
| ministral-3-14b | easy_003 | 0 | - |
| ministral-3-14b | medium_001 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | medium_002 | 2 -> 2 (-1/+2) -> 1 (-2/+1) -> 0 (-1/+0) | Rule 7 x3, Book Consistency x1, Shelf Consistency x1 |
| ministral-3-14b | medium_004 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | hard_001 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | hard_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | hard_003 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | hard_004 | UNSOLVABLE? -> 5 (-0/+2) -> 2 (-2/+2) -> 0 (-2/+0) | Topic Hierarchy Consistency x4, Rule 4 x2, Shelf Consistency x1 |
| maki-chat | easy_001 | 4 -> 0 (-2/+0) | Book Consistency x2, Shelf Consistency x2 |
| maki-chat | easy_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| maki-chat | easy_003 | 3 -> 0 (-2/+0) | Rule 3 x3 |
| maki-chat | medium_001 | 0 | - |
| maki-chat | medium_002 | 2 -> 0 (-1/+0) | Rule 7 x2 |
| maki-chat | medium_004 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| maki-chat | hard_001 | 0 | - |
| maki-chat | hard_002 | 14 -> 11 (-1/+0) -> 1 (-5/+1) -> 1 (-0/+0) -> 1 (-0/+0) | Rule 3 x8, Book Consistency x4, Rule 7 x4 |
| maki-chat | hard_003 | 0 | - |
| maki-chat | hard_004 | 0 | - |
| gemma4-12b | easy_001 | 0 | - |
| gemma4-12b | easy_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| gemma4-12b | easy_003 | 0 | - |
| gemma4-12b | medium_001 | 0 | - |
| gemma4-12b | medium_002 | 0 | - |
| gemma4-12b | medium_004 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| gemma4-12b | hard_001 | UNSOLVABLE? -> 0 (-0/+0) | - |
| gemma4-12b | hard_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| gemma4-12b | hard_003 | 4 -> 0 (-1/+0) | Topic Hierarchy Consistency x4 |
| gemma4-12b | hard_004 | 0 | - |
| qwen3.5-122b | easy_001 | 0 | - |
| qwen3.5-122b | easy_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.5-122b | easy_003 | 0 | - |
| qwen3.5-122b | medium_001 | 0 | - |
| qwen3.5-122b | medium_002 | 0 | - |
| qwen3.5-122b | medium_004 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.5-122b | hard_001 | 0 | - |
| qwen3.5-122b | hard_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.5-122b | hard_003 | 5 -> 0 (-2/+0) | Topic Hierarchy Consistency x3, Rule 3 x2 |
| qwen3.5-122b | hard_004 | 4 -> 0 (-1/+0) | Topic Hierarchy Consistency x4 |
| qwen3.5-122b-thinking | easy_001 | 0 | - |
| qwen3.5-122b-thinking | easy_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.5-122b-thinking | easy_003 | 0 | - |
| qwen3.5-122b-thinking | medium_001 | 0 | - |
| qwen3.5-122b-thinking | medium_002 | 0 | - |
| qwen3.5-122b-thinking | medium_004 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.5-122b-thinking | hard_001 | 0 | - |
| qwen3.5-122b-thinking | hard_002 | 2 -> 1 (-2/+1) -> 5 (-1/+2) -> 2 (-1/+0) -> 1 (-1/+1) | Rule 3 x4, Topic Hierarchy Consistency x3, Turtle syntax x2 |
| qwen3.5-122b-thinking | hard_003 | 0 | - |
| qwen3.5-122b-thinking | hard_004 | 0 | - |
| minicpm5-2b | easy_001 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x5 |
| minicpm5-2b | easy_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| minicpm5-2b | easy_003 | 0 | - |
| minicpm5-2b | medium_001 | 0 | - |
| minicpm5-2b | medium_002 | 0 | - |
| minicpm5-2b | medium_004 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| minicpm5-2b | hard_001 | UNSOLVABLE? -> 1 (-0/+1) -> 1 (-0/+0) -> 20 (-1/+16) -> 3 (-15/+2) | Book Consistency x8, Rule 3 x5, Shelf Consistency x4 |
| minicpm5-2b | hard_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| minicpm5-2b | hard_003 | 1 -> 0 (-1/+0) | Topic Hierarchy Consistency x1 |
| minicpm5-2b | hard_004 | 8 -> 0 (-3/+0) | Topic Hierarchy Consistency x4, Book Consistency x2, Shelf Consistency x2 |
| llama-3.3-70b | easy_001 | 0 | - |
| llama-3.3-70b | easy_002 | 5 -> 1 (-3/+1) -> 1 (-0/+0) -> 1 (-1/+1) -> 1 (-1/+1) | Rule 3 x4, Book Consistency x2, Shelf Consistency x2 |
| llama-3.3-70b | easy_003 | 0 | - |
| llama-3.3-70b | medium_001 | 2 -> 9 (-1/+9) -> 2 (-9/+1) -> 1 (-1/+1) -> 4 (-1/+1) | Rule 3 x6, Shelf Consistency x5, Rule 4 x3 |
| llama-3.3-70b | medium_002 | 3 -> 1 (-2/+1) -> 1 (-1/+1) -> 0 (-1/+0) | Rule 7 x2, Shelf Consistency x2, Rule 3 x1 |
| llama-3.3-70b | medium_004 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 5 (-1/+5) -> 9 (-3/+6) | Rule 7 x7, Shelf Consistency x5, Turtle syntax x3 |
| llama-3.3-70b | hard_001 | 36 -> 25 (-5/+2) -> 25 (-0/+0) -> 25 (-0/+0) -> 25 (-0/+0) | Shelf Consistency x40, Rule 4 x24, Rule 7 x22 |
| llama-3.3-70b | hard_002 | 21 -> 19 (-1/+1) -> 20 (-0/+1) -> 19 (-1/+0) -> 19 (-0/+0) | Shelf Consistency x30, Rule 4 x25, Rule 5 x15 |
| llama-3.3-70b | hard_003 | 5 -> 5 (-2/+2) -> 7 (-1/+1) -> UNSOLVABLE? (-3/+0) -> 7 (-0/+3) | Rule 3 x10, Book Consistency x8, Rule 4 x4 |
| llama-3.3-70b | hard_004 | 8 -> 4 (-2/+1) -> 2 (-2/+2) -> 3 (-2/+1) -> 2 (-1/+2) | Rule 3 x11, Rule 4 x4, Topic Hierarchy Consistency x4 |
| gemma4-26b-thinking | easy_001 | 0 | - |
| gemma4-26b-thinking | easy_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| gemma4-26b-thinking | easy_003 | 0 | - |
| gemma4-26b-thinking | medium_001 | 0 | - |
| gemma4-26b-thinking | medium_002 | 1 -> 0 (-1/+0) | Shelf Consistency x1 |
| gemma4-26b-thinking | medium_004 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| gemma4-26b-thinking | hard_001 | 0 | - |
| gemma4-26b-thinking | hard_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| gemma4-26b-thinking | hard_003 | 0 | - |
| gemma4-26b-thinking | hard_004 | 0 | - |
| qwen3.6-36b | easy_001 | 0 | - |
| qwen3.6-36b | easy_002 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x5 |
| qwen3.6-36b | easy_003 | 0 | - |
| qwen3.6-36b | medium_001 | 0 | - |
| qwen3.6-36b | medium_002 | 0 | - |
| qwen3.6-36b | medium_004 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x5 |
| qwen3.6-36b | hard_001 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x5 |
| qwen3.6-36b | hard_002 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x5 |
| qwen3.6-36b | hard_003 | 11 -> 0 (-3/+0) | Topic Hierarchy Consistency x6, Rule 3 x5 |
| qwen3.6-36b | hard_004 | 4 -> 0 (-1/+0) | Topic Hierarchy Consistency x4 |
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
| qwen3.8-27b | easy_002 | 9 -> 1 (-8/+0) -> 1 (-1/+1) -> 5 (-1/+2) -> 6 (-1/+3) | Rule 3 x11, Book Consistency x8, Rule 4 x3 |
| qwen3.8-27b | easy_003 | 0 | - |
| qwen3.8-27b | medium_001 | 0 | - |
| qwen3.8-27b | medium_002 | 4 -> 0 (-3/+0) | Rule 3 x2, Rule 4 x1, Rule 7 x1 |
| qwen3.8-27b | medium_004 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-27b | hard_001 | 4 -> 0 (-2/+0) | Book Consistency x2, Shelf Consistency x2 |
| qwen3.8-27b | hard_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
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
| qwen3.8-flash-next | medium_002 | 0 | - |
| qwen3.8-flash-next | medium_004 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-flash-next | hard_001 | 8 -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) | Topic Hierarchy Consistency x30, Book Consistency x5, Shelf Consistency x5 |
| qwen3.8-flash-next | hard_002 | 8 -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) | Topic Hierarchy Consistency x30, Book Consistency x5, Shelf Consistency x5 |
| qwen3.8-flash-next | hard_003 | 8 -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) | Topic Hierarchy Consistency x30, Book Consistency x5, Shelf Consistency x5 |
| qwen3.8-flash-next | hard_004 | 8 -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) | Topic Hierarchy Consistency x30, Book Consistency x5, Shelf Consistency x5 |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| ministral-3-14b | easy_001 | 1 | 1 | 0 | - | - | 2109 | 758 | 5.2 |
| ministral-3-14b | easy_002 | 1 | 1 | UNSOLVABLE? | - | - | 2115 | 1343 | 7.6 |
| ministral-3-14b | easy_002 | 2 | 0 | 1 | none | Turtle syntax @ - | 3510 | 680 | 3.9 |
| ministral-3-14b | easy_002 | 3 | 1 | 8 | Turtle syntax @ - | Rule 2 @ B1, Rule 2 @ B2, Rule 2 @ B3, Rule 2 @ B4 (+4 more) | 4271 | 887 | 5.0 |
| ministral-3-14b | easy_002 | 4 | 1 | 1 | Rule 2 @ B2, Rule 2 @ B3, Rule 2 @ B4, Rule 2 @ B5 (+3 more) | none | 6111 | 1468 | 8.5 |
| ministral-3-14b | easy_002 | 5 | 1 | UNSOLVABLE | Rule 2 @ B1 | none | 7762 | 1494 | 8.8 |
| ministral-3-14b | easy_003 | 1 | 1 | 0 | - | - | 2101 | 923 | 5.4 |
| ministral-3-14b | medium_001 | 1 | 1 | UNSOLVABLE? | - | - | 2467 | 1816 | 10.2 |
| ministral-3-14b | medium_001 | 2 | 1 | UNSOLVABLE | none | none | 4335 | 998 | 5.7 |
| ministral-3-14b | medium_002 | 1 | 1 | 2 | - | - | 2467 | 1266 | 7.1 |
| ministral-3-14b | medium_002 | 2 | 1 | 2 | Rule 7 @ S3 | Book Consistency @ B5, Shelf Consistency @ S1 | 4400 | 1117 | 6.3 |
| ministral-3-14b | medium_002 | 3 | 1 | 1 | Book Consistency @ B5, Shelf Consistency @ S1 | Rule 7 @ S3 | 6126 | 721 | 4.3 |
| ministral-3-14b | medium_002 | 4 | 1 | 0 | Rule 7 @ S3 | none | 7217 | 1006 | 5.9 |
| ministral-3-14b | medium_004 | 1 | 1 | UNSOLVABLE? | - | - | 2470 | 1116 | 6.3 |
| ministral-3-14b | medium_004 | 2 | 1 | UNSOLVABLE | none | none | 3638 | 891 | 5.7 |
| ministral-3-14b | hard_001 | 1 | 1 | UNSOLVABLE? | - | - | 2644 | 746 | 5.4 |
| ministral-3-14b | hard_001 | 2 | 1 | UNSOLVABLE | none | none | 3442 | 1448 | 8.3 |
| ministral-3-14b | hard_002 | 1 | 1 | UNSOLVABLE? | - | - | 2619 | 2451 | 18.4 |
| ministral-3-14b | hard_002 | 2 | 1 | UNSOLVABLE | none | none | 5121 | 2000 | 11.5 |
| ministral-3-14b | hard_003 | 1 | 1 | UNSOLVABLE? | - | - | 2620 | 2655 | 14.9 |
| ministral-3-14b | hard_003 | 2 | 1 | UNSOLVABLE | none | none | 5327 | 855 | 5.1 |
| ministral-3-14b | hard_004 | 1 | 1 | UNSOLVABLE? | - | - | 2604 | 2100 | 11.8 |
| ministral-3-14b | hard_004 | 2 | 1 | 5 | none | Rule 4 @ S2, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | 4755 | 2952 | 16.8 |
| ministral-3-14b | hard_004 | 3 | 1 | 2 | Rule 4 @ S2, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | Rule 4 @ S3, Shelf Consistency @ S3 | 9356 | 1938 | 11.4 |
| ministral-3-14b | hard_004 | 4 | 1 | 0 | Rule 4 @ S3, Shelf Consistency @ S3 | none | 11887 | 1108 | 7.1 |
| maki-chat | easy_001 | 1 | 1 | 4 | - | - | 2170 | 1439 | 5.8 |
| maki-chat | easy_001 | 2 | 1 | 0 | Book Consistency @ http://example.org/problem#BookPresenceCheck, Shelf Consistency @ http://example.org/problem#ShelfPresenceCheck | none | 4776 | 895 | 2.6 |
| maki-chat | easy_002 | 1 | 1 | UNSOLVABLE? | - | - | 2176 | 1814 | 7.4 |
| maki-chat | easy_002 | 2 | 1 | UNSOLVABLE | none | none | 4051 | 3042 | 10.9 |
| maki-chat | easy_003 | 1 | 1 | 3 | - | - | 2162 | 235 | 0.9 |
| maki-chat | easy_003 | 2 | 1 | 0 | Rule 3 @ S2, Rule 3 @ S3 | none | 3463 | 613 | 1.8 |
| maki-chat | medium_001 | 1 | 1 | 0 | - | - | 2555 | 2606 | 7.6 |
| maki-chat | medium_002 | 1 | 1 | 2 | - | - | 2553 | 488 | 2.0 |
| maki-chat | medium_002 | 2 | 1 | 0 | Rule 7 @ S3 | none | 3695 | 3665 | 11.4 |
| maki-chat | medium_004 | 1 | 1 | UNSOLVABLE? | - | - | 2557 | 1019 | 3.4 |
| maki-chat | medium_004 | 2 | 1 | UNSOLVABLE | none | none | 3637 | 653 | 2.0 |
| maki-chat | hard_001 | 1 | 1 | 0 | - | - | 2729 | 6185 | 18.5 |
| maki-chat | hard_002 | 1 | 1 | 14 | - | - | 2706 | 11393 | 36.2 |
| maki-chat | hard_002 | 2 | 1 | 11 | Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 18415 | 5293 | 17.2 |
| maki-chat | hard_002 | 3 | 0 | 1 | Book Consistency @ http://example.org/problem#BookPresenceCheck, Rule 3 @ Shelf4, Rule 4 @ Shelf4, Rule 7 @ Shelf4 (+1 more) | Turtle syntax @ - | 27049 | 1914 | 7.1 |
| maki-chat | hard_002 | 4 | 0 | 1 | none | none | 29154 | 3752 | 12.5 |
| maki-chat | hard_002 | 5 | 0 | 1 | none | none | 33102 | 3259 | 11.1 |
| maki-chat | hard_003 | 1 | 1 | 0 | - | - | 2707 | 7016 | 20.8 |
| maki-chat | hard_004 | 1 | 1 | 0 | - | - | 2691 | 4579 | 13.4 |
| gemma4-12b | easy_001 | 1 | 1 | 0 | - | - | 2184 | 737 | 15.8 |
| gemma4-12b | easy_002 | 1 | 1 | UNSOLVABLE? | - | - | 2190 | 1046 | 21.6 |
| gemma4-12b | easy_002 | 2 | 1 | UNSOLVABLE | none | none | 3293 | 550 | 11.8 |
| gemma4-12b | easy_003 | 1 | 1 | 0 | - | - | 2176 | 707 | 12.8 |
| gemma4-12b | medium_001 | 1 | 1 | 0 | - | - | 2548 | 1672 | 35.8 |
| gemma4-12b | medium_002 | 1 | 1 | 0 | - | - | 2546 | 1391 | 30.3 |
| gemma4-12b | medium_004 | 1 | 1 | UNSOLVABLE? | - | - | 2550 | 412 | 8.9 |
| gemma4-12b | medium_004 | 2 | 1 | UNSOLVABLE | none | none | 3019 | 494 | 10.4 |
| gemma4-12b | hard_001 | 1 | 1 | UNSOLVABLE? | - | - | 2715 | 6820 | 148.2 |
| gemma4-12b | hard_001 | 2 | 1 | 0 | none | none | 9592 | 2113 | 53.9 |
| gemma4-12b | hard_002 | 1 | 1 | UNSOLVABLE? | - | - | 2693 | 1804 | 37.3 |
| gemma4-12b | hard_002 | 2 | 1 | UNSOLVABLE | none | none | 4554 | 1078 | 24.0 |
| gemma4-12b | hard_003 | 1 | 1 | 4 | - | - | 2688 | 1718 | 36.9 |
| gemma4-12b | hard_003 | 2 | 1 | 0 | Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 5820 | 884 | 20.4 |
| gemma4-12b | hard_004 | 1 | 1 | 0 | - | - | 2678 | 3393 | 71.2 |
| qwen3.5-122b | easy_001 | 1 | 1 | 0 | - | - | 2170 | 1213 | 17.9 |
| qwen3.5-122b | easy_002 | 1 | 1 | UNSOLVABLE? | - | - | 2176 | 13422 | 192.4 |
| qwen3.5-122b | easy_002 | 2 | 1 | UNSOLVABLE | none | none | 2471 | 1555 | 22.8 |
| qwen3.5-122b | easy_003 | 1 | 1 | 0 | - | - | 2162 | 1212 | 18.0 |
| qwen3.5-122b | medium_001 | 1 | 1 | 0 | - | - | 2555 | 2640 | 38.5 |
| qwen3.5-122b | medium_002 | 1 | 1 | 0 | - | - | 2553 | 4813 | 70.5 |
| qwen3.5-122b | medium_004 | 1 | 1 | UNSOLVABLE? | - | - | 2557 | 1089 | 16.2 |
| qwen3.5-122b | medium_004 | 2 | 1 | UNSOLVABLE | none | none | 3702 | 557 | 8.6 |
| qwen3.5-122b | hard_001 | 1 | 1 | 0 | - | - | 2729 | 9790 | 148.7 |
| qwen3.5-122b | hard_002 | 1 | 1 | UNSOLVABLE? | - | - | 2706 | 11135 | 784.5 |
| qwen3.5-122b | hard_002 | 2 | 1 | UNSOLVABLE | none | none | 13894 | 2558 | 42.8 |
| qwen3.5-122b | hard_003 | 1 | 1 | 5 | - | - | 2707 | 8405 | 137.1 |
| qwen3.5-122b | hard_003 | 2 | 1 | 0 | Rule 3 @ S6, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 12822 | 3192 | 49.9 |
| qwen3.5-122b | hard_004 | 1 | 1 | 4 | - | - | 2691 | 7676 | 114.1 |
| qwen3.5-122b | hard_004 | 2 | 1 | 0 | Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 11744 | 1253 | 20.1 |
| qwen3.5-122b-thinking | easy_001 | 1 | 1 | 0 | - | - | 2168 | 1318 | 19.6 |
| qwen3.5-122b-thinking | easy_002 | 1 | 1 | UNSOLVABLE? | - | - | 2174 | 5888 | 84.0 |
| qwen3.5-122b-thinking | easy_002 | 2 | 1 | UNSOLVABLE | none | none | 2780 | 1163 | 16.9 |
| qwen3.5-122b-thinking | easy_003 | 1 | 1 | 0 | - | - | 2160 | 3667 | 53.0 |
| qwen3.5-122b-thinking | medium_001 | 1 | 1 | 0 | - | - | 2553 | 8732 | 127.1 |
| qwen3.5-122b-thinking | medium_002 | 1 | 1 | 0 | - | - | 2551 | 11253 | 794.8 |
| qwen3.5-122b-thinking | medium_004 | 1 | 1 | UNSOLVABLE? | - | - | 2555 | 6815 | 117.5 |
| qwen3.5-122b-thinking | medium_004 | 2 | 1 | UNSOLVABLE | none | none | 3004 | 1282 | 21.1 |
| qwen3.5-122b-thinking | hard_001 | 1 | 1 | 0 | - | - | 2727 | 15024 | 839.2 |
| qwen3.5-122b-thinking | hard_002 | 1 | 1 | 2 | - | - | 2704 | 16281 | 827.6 |
| qwen3.5-122b-thinking | hard_002 | 2 | 0 | 1 | Book Consistency @ B6, Rule 4 @ S5 | Turtle syntax @ - | 5143 | 4793 | 68.8 |
| qwen3.5-122b-thinking | hard_002 | 3 | 1 | 5 | Turtle syntax @ - | Rule 3 @ S1, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | 5905 | 2426 | 34.8 |
| qwen3.5-122b-thinking | hard_002 | 4 | 1 | 2 | Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 8412 | 5704 | 82.0 |
| qwen3.5-122b-thinking | hard_002 | 5 | 0 | 1 | Rule 3 @ S1 | Turtle syntax @ - | 9998 | 5354 | 77.9 |
| qwen3.5-122b-thinking | hard_003 | 1 | 1 | 0 | - | - | 2705 | 12123 | 177.3 |
| qwen3.5-122b-thinking | hard_004 | 1 | 1 | 0 | - | - | 2689 | 10814 | 160.8 |
| minicpm5-2b | easy_001 | 1 | 0 | 1 | - | - | 2110 | 3418 | 23.3 |
| minicpm5-2b | easy_001 | 2 | 0 | 1 | none | none | 3862 | 3139 | 20.7 |
| minicpm5-2b | easy_001 | 3 | 0 | 1 | none | none | 5690 | 1609 | 11.5 |
| minicpm5-2b | easy_001 | 4 | 0 | 1 | none | none | 7442 | 1609 | 11.8 |
| minicpm5-2b | easy_001 | 5 | 0 | 1 | none | none | 9194 | 1609 | 11.9 |
| minicpm5-2b | easy_002 | 1 | 1 | UNSOLVABLE? | - | - | 2116 | 3465 | 24.6 |
| minicpm5-2b | easy_002 | 2 | 1 | UNSOLVABLE | none | none | 2385 | 2163 | 15.1 |
| minicpm5-2b | easy_003 | 1 | 1 | 0 | - | - | 2102 | 2242 | 15.7 |
| minicpm5-2b | medium_001 | 1 | 1 | 0 | - | - | 2489 | 4860 | 34.2 |
| minicpm5-2b | medium_002 | 1 | 1 | 0 | - | - | 2487 | 6383 | 43.4 |
| minicpm5-2b | medium_004 | 1 | 1 | UNSOLVABLE? | - | - | 2491 | 1023 | 7.1 |
| minicpm5-2b | medium_004 | 2 | 1 | UNSOLVABLE | none | none | 2642 | 1418 | 9.8 |
| minicpm5-2b | hard_001 | 1 | 1 | UNSOLVABLE? | - | - | 2653 | 11435 | 77.7 |
| minicpm5-2b | hard_001 | 2 | 1 | 1 | none | Rule 7 @ S1 | 2930 | 6742 | 46.8 |
| minicpm5-2b | hard_001 | 3 | 1 | 1 | none | none | 4125 | 672 | 4.6 |
| minicpm5-2b | hard_001 | 4 | 1 | 20 | Rule 7 @ S1 | Book Consistency @ B11, Book Consistency @ B3, Book Consistency @ B4, Book Consistency @ B5 (+12 more) | 5185 | 561 | 4.0 |
| minicpm5-2b | hard_001 | 5 | 1 | 3 | Book Consistency @ B11, Book Consistency @ B4, Book Consistency @ B5, Book Consistency @ B7 (+11 more) | Rule 7 @ S1, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | 11560 | 6152 | 45.0 |
| minicpm5-2b | hard_002 | 1 | 1 | UNSOLVABLE? | - | - | 2634 | 15992 | 111.5 |
| minicpm5-2b | hard_002 | 2 | 1 | UNSOLVABLE | none | none | 2833 | 7035 | 46.6 |
| minicpm5-2b | hard_003 | 1 | 1 | 1 | - | - | 2629 | 5424 | 35.1 |
| minicpm5-2b | hard_003 | 2 | 1 | 0 | Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 4004 | 3601 | 24.0 |
| minicpm5-2b | hard_004 | 1 | 1 | 8 | - | - | 2618 | 12027 | 82.9 |
| minicpm5-2b | hard_004 | 2 | 1 | 0 | Book Consistency @ http://example.org/problem#BookPresenceCheck, Shelf Consistency @ http://example.org/problem#ShelfPresenceCheck, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 6055 | 7728 | 671.8 |
| llama-3.3-70b | easy_001 | 1 | 1 | 0 | - | - | 2054 | 754 | 42.2 |
| llama-3.3-70b | easy_002 | 1 | 1 | 5 | - | - | 2060 | 2458 | 128.0 |
| llama-3.3-70b | easy_002 | 2 | 1 | 1 | Book Consistency @ http://example.org/problem#BookPresenceCheck, Rule 3 @ Shelf3, Shelf Consistency @ http://example.org/problem#ShelfPresenceCheck | Rule 3 @ S3 | 5926 | 1259 | 67.2 |
| llama-3.3-70b | easy_002 | 3 | 1 | 1 | none | none | 7576 | 1228 | 70.2 |
| llama-3.3-70b | easy_002 | 4 | 1 | 1 | Rule 3 @ S3 | Rule 3 @ S2 | 9195 | 976 | 53.2 |
| llama-3.3-70b | easy_002 | 5 | 0 | 1 | Rule 3 @ S2 | Turtle syntax @ - | 10562 | 768 | 38.8 |
| llama-3.3-70b | easy_003 | 1 | 1 | 0 | - | - | 2046 | 539 | 25.5 |
| llama-3.3-70b | medium_001 | 1 | 1 | 2 | - | - | 2427 | 842 | 45.9 |
| llama-3.3-70b | medium_001 | 2 | 1 | 9 | Rule 3 @ S2 | Book Consistency @ B3, Book Consistency @ http://example.org/problem#BookPresenceCheck, Rule 1 @ B3, Rule 1 @ B5 (+5 more) | 3971 | 1768 | 96.8 |
| llama-3.3-70b | medium_001 | 3 | 1 | 2 | Book Consistency @ B3, Book Consistency @ http://example.org/problem#BookPresenceCheck, Rule 1 @ B3, Rule 1 @ B5 (+5 more) | Shelf Consistency @ S5 | 7413 | 529 | 30.6 |
| llama-3.3-70b | medium_001 | 4 | 1 | 1 | Shelf Consistency @ S5 | Rule 4 @ S5 | 8512 | 561 | 29.9 |
| llama-3.3-70b | medium_001 | 5 | 1 | 4 | Rule 4 @ S5 | Rule 3 @ S2 | 9369 | 585 | 31.8 |
| llama-3.3-70b | medium_002 | 1 | 1 | 3 | - | - | 2425 | 1334 | 69.7 |
| llama-3.3-70b | medium_002 | 2 | 1 | 1 | Rule 7 @ S3, Shelf Consistency @ S2 | Shelf Consistency @ S1 | 4616 | 816 | 45.5 |
| llama-3.3-70b | medium_002 | 3 | 1 | 1 | Shelf Consistency @ S1 | Rule 3 @ S4 | 5741 | 673 | 37.9 |
| llama-3.3-70b | medium_002 | 4 | 1 | 0 | Rule 3 @ S4 | none | 6804 | 715 | 40.5 |
| llama-3.3-70b | medium_004 | 1 | 0 | 1 | - | - | 2429 | 843 | 45.9 |
| llama-3.3-70b | medium_004 | 2 | 0 | 1 | none | none | 3458 | 647 | 37.0 |
| llama-3.3-70b | medium_004 | 3 | 0 | 1 | none | none | 4291 | 245 | 13.7 |
| llama-3.3-70b | medium_004 | 4 | 1 | 5 | Turtle syntax @ - | Rule 4 @ S4, Rule 7 @ S2, Rule 7 @ S4, Rule 7 @ Series1 (+1 more) | 4725 | 487 | 27.6 |
| llama-3.3-70b | medium_004 | 5 | 1 | 9 | Rule 4 @ S4, Rule 7 @ S2, Rule 7 @ S4 | Rule 3 @ S3, Rule 7 @ S1, Shelf Consistency @ S1, Shelf Consistency @ S2 (+2 more) | 6576 | 492 | 28.6 |
| llama-3.3-70b | hard_001 | 1 | 1 | 36 | - | - | 2597 | 1449 | 78.9 |
| llama-3.3-70b | hard_001 | 2 | 1 | 25 | Rule 3 @ S1, Rule 3 @ S2, Rule 3 @ S3, Rule 3 @ S5 (+1 more) | Rule 4 @ S4, Shelf Consistency @ S4 | 12995 | 874 | 55.8 |
| llama-3.3-70b | hard_001 | 3 | 1 | 25 | none | none | 19223 | 880 | 55.0 |
| llama-3.3-70b | hard_001 | 4 | 1 | 25 | none | none | 25460 | 874 | 55.8 |
| llama-3.3-70b | hard_001 | 5 | 1 | 25 | none | none | 31688 | 1031 | 68.1 |
| llama-3.3-70b | hard_002 | 1 | 1 | 21 | - | - | 2575 | 2067 | 112.9 |
| llama-3.3-70b | hard_002 | 2 | 1 | 19 | Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | Rule 3 @ S5 | 9129 | 1049 | 63.1 |
| llama-3.3-70b | hard_002 | 3 | 1 | 20 | none | Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | 14058 | 1064 | 64.2 |
| llama-3.3-70b | hard_002 | 4 | 1 | 19 | Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 19291 | 1066 | 65.2 |
| llama-3.3-70b | hard_002 | 5 | 1 | 19 | none | none | 24237 | 1039 | 64.1 |
| llama-3.3-70b | hard_003 | 1 | 1 | 5 | - | - | 2576 | 1318 | 62.0 |
| llama-3.3-70b | hard_003 | 2 | 1 | 5 | Rule 4 @ S5, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | Rule 3 @ S6, Rule 4 @ S4 | 5322 | 1460 | 36.2 |
| llama-3.3-70b | hard_003 | 3 | 1 | 7 | Rule 4 @ S4 | Rule 4 @ S6 | 8229 | 2460 | 61.4 |
| llama-3.3-70b | hard_003 | 4 | 1 | UNSOLVABLE? | Book Consistency @ http://example.org/problem#BookPresenceCheck, Rule 3 @ S6, Rule 4 @ S6 | none | 12764 | 2470 | 662.5 |
| llama-3.3-70b | hard_003 | 5 | 1 | 7 | none | Book Consistency @ http://example.org/problem#BookPresenceCheck, Rule 3 @ S6, Rule 4 @ S6 | 15290 | 1431 | 36.3 |
| llama-3.3-70b | hard_004 | 1 | 1 | 8 | - | - | 2560 | 868 | 20.9 |
| llama-3.3-70b | hard_004 | 2 | 1 | 4 | Rule 4 @ S4, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | Rule 3 @ S3 | 5894 | 952 | 24.0 |
| llama-3.3-70b | hard_004 | 3 | 1 | 2 | Rule 3 @ S1, Rule 3 @ S3 | Rule 4 @ S4, Rule 4 @ S5 | 8178 | 892 | 22.5 |
| llama-3.3-70b | hard_004 | 4 | 1 | 3 | Rule 4 @ S4, Rule 4 @ S5 | Rule 3 @ S1 | 9584 | 1616 | 40.2 |
| llama-3.3-70b | hard_004 | 5 | 1 | 2 | Rule 3 @ S1 | Rule 3 @ S2, Rule 4 @ S2 | 12214 | 876 | 22.6 |
| gemma4-26b-thinking | easy_001 | 1 | 1 | 0 | - | - | 2183 | 5414 | 54.2 |
| gemma4-26b-thinking | easy_002 | 1 | 1 | UNSOLVABLE? | - | - | 2189 | 6489 | 66.2 |
| gemma4-26b-thinking | easy_002 | 2 | 1 | UNSOLVABLE | none | none | 2849 | 5364 | 60.4 |
| gemma4-26b-thinking | easy_003 | 1 | 1 | 0 | - | - | 2175 | 2451 | 22.8 |
| gemma4-26b-thinking | medium_001 | 1 | 1 | 0 | - | - | 2547 | 11719 | 148.6 |
| gemma4-26b-thinking | medium_002 | 1 | 1 | 1 | - | - | 2545 | 12361 | 152.7 |
| gemma4-26b-thinking | medium_002 | 2 | 1 | 0 | Shelf Consistency @ S1 | none | 3502 | 9502 | 83.9 |
| gemma4-26b-thinking | medium_004 | 1 | 1 | UNSOLVABLE? | - | - | 2549 | 3370 | 14.5 |
| gemma4-26b-thinking | medium_004 | 2 | 1 | UNSOLVABLE | none | none | 2826 | 2678 | 11.3 |
| gemma4-26b-thinking | hard_001 | 1 | 1 | 0 | - | - | 2714 | 9360 | 62.2 |
| gemma4-26b-thinking | hard_002 | 1 | 1 | UNSOLVABLE? | - | - | 2692 | 21764 | 166.5 |
| gemma4-26b-thinking | hard_002 | 2 | 1 | UNSOLVABLE | none | none | 3831 | 14465 | 697.8 |
| gemma4-26b-thinking | hard_003 | 1 | 1 | 0 | - | - | 2687 | 15471 | 110.2 |
| gemma4-26b-thinking | hard_004 | 1 | 1 | 0 | - | - | 2677 | 15499 | 97.9 |
| qwen3.6-36b | easy_001 | 1 | 1 | 0 | - | - | 2170 | 1351 | 25.0 |
| qwen3.6-36b | easy_002 | 1 | 0 | 1 | - | - | 2176 | 1862 | 29.6 |
| qwen3.6-36b | easy_002 | 2 | 0 | 1 | none | none | 4230 | 762 | 14.1 |
| qwen3.6-36b | easy_002 | 3 | 0 | 1 | none | none | 5181 | 669 | 10.4 |
| qwen3.6-36b | easy_002 | 4 | 0 | 1 | none | none | 6039 | 747 | 15.2 |
| qwen3.6-36b | easy_002 | 5 | 0 | 1 | none | none | 6975 | 600 | 9.6 |
| qwen3.6-36b | easy_003 | 1 | 1 | 0 | - | - | 2162 | 975 | 15.4 |
| qwen3.6-36b | medium_001 | 1 | 1 | 0 | - | - | 2555 | 4066 | 82.8 |
| qwen3.6-36b | medium_002 | 1 | 1 | 0 | - | - | 2553 | 4026 | 68.7 |
| qwen3.6-36b | medium_004 | 1 | 0 | 1 | - | - | 2557 | 1300 | 20.0 |
| qwen3.6-36b | medium_004 | 2 | 0 | 1 | none | none | 4052 | 482 | 7.8 |
| qwen3.6-36b | medium_004 | 3 | 0 | 1 | none | none | 4723 | 482 | 7.8 |
| qwen3.6-36b | medium_004 | 4 | 0 | 1 | none | none | 5394 | 331 | 5.5 |
| qwen3.6-36b | medium_004 | 5 | 0 | 1 | none | none | 5914 | 6 | 0.4 |
| qwen3.6-36b | hard_001 | 1 | 0 | 1 | - | - | 2729 | 9461 | 199.6 |
| qwen3.6-36b | hard_001 | 2 | 0 | 1 | none | none | 12379 | 3402 | 66.0 |
| qwen3.6-36b | hard_001 | 3 | 0 | 1 | none | none | 15971 | 3429 | 86.9 |
| qwen3.6-36b | hard_001 | 4 | 0 | 1 | none | none | 19590 | 2319 | 45.5 |
| qwen3.6-36b | hard_001 | 5 | 0 | 1 | none | none | 22099 | 2319 | 31.6 |
| qwen3.6-36b | hard_002 | 1 | 0 | 1 | - | - | 2706 | 10559 | 111.4 |
| qwen3.6-36b | hard_002 | 2 | 0 | 1 | none | none | 13460 | 2926 | 24.7 |
| qwen3.6-36b | hard_002 | 3 | 0 | 1 | none | none | 16575 | 2926 | 24.6 |
| qwen3.6-36b | hard_002 | 4 | 0 | 1 | none | none | 19690 | 5 | 0.4 |
| qwen3.6-36b | hard_002 | 5 | 0 | 1 | none | none | 19875 | 5 | 0.4 |
| qwen3.6-36b | hard_003 | 1 | 1 | 11 | - | - | 2707 | 8949 | 76.2 |
| qwen3.6-36b | hard_003 | 2 | 1 | 0 | Rule 3 @ S5, Rule 3 @ S6, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 15333 | 1942 | 17.9 |
| qwen3.6-36b | hard_004 | 1 | 1 | 4 | - | - | 2691 | 4686 | 41.9 |
| qwen3.6-36b | hard_004 | 2 | 1 | 0 | Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 8754 | 1792 | 16.6 |
| qwen3.6-36b-thinking | easy_001 | 1 | 1 | 0 | - | - | 2168 | 4174 | 69.2 |
| qwen3.6-36b-thinking | easy_002 | 1 | 1 | UNSOLVABLE? | - | - | 2174 | 3576 | 66.5 |
| qwen3.6-36b-thinking | easy_002 | 2 | 1 | UNSOLVABLE | none | none | 2593 | 5078 | 98.5 |
| qwen3.6-36b-thinking | easy_003 | 1 | 1 | 0 | - | - | 2160 | 3860 | 60.9 |
| qwen3.6-36b-thinking | medium_001 | 1 | 1 | 0 | - | - | 2553 | 7952 | 167.2 |
| qwen3.6-36b-thinking | medium_002 | 1 | 1 | 0 | - | - | 2551 | 6766 | 141.3 |
| qwen3.6-36b-thinking | medium_004 | 1 | 1 | UNSOLVABLE? | - | - | 2555 | 4610 | 101.2 |
| qwen3.6-36b-thinking | medium_004 | 2 | 1 | UNSOLVABLE | none | none | 3105 | 8753 | 107.5 |
| qwen3.6-36b-thinking | hard_001 | 1 | 1 | 0 | - | - | 2727 | 10799 | 90.1 |
| qwen3.6-36b-thinking | hard_002 | 1 | 1 | UNSOLVABLE? | - | - | 2704 | 15219 | 810.8 |
| qwen3.6-36b-thinking | hard_002 | 2 | 1 | UNSOLVABLE | none | none | 3462 | 6915 | 107.4 |
| qwen3.6-36b-thinking | hard_003 | 1 | 1 | 0 | - | - | 2705 | 7941 | 127.0 |
| qwen3.6-36b-thinking | hard_004 | 1 | 1 | 0 | - | - | 2689 | 11449 | 203.8 |
| qwen3.8-27b | easy_001 | 1 | 1 | 0 | - | - | 2170 | 2200 | 7.3 |
| qwen3.8-27b | easy_002 | 1 | 1 | 9 | - | - | 2176 | 294 | 1.8 |
| qwen3.8-27b | easy_002 | 2 | 1 | 1 | Book Consistency @ B1, Book Consistency @ B2, Book Consistency @ B3, Book Consistency @ B4 (+4 more) | none | 5088 | 282 | 1.2 |
| qwen3.8-27b | easy_002 | 3 | 1 | 1 | Rule 3 @ S2 | Rule 4 @ S3 | 5782 | 282 | 0.9 |
| qwen3.8-27b | easy_002 | 4 | 1 | 5 | Rule 4 @ S3 | Rule 3 @ S1, Rule 4 @ S1 | 6380 | 282 | 0.9 |
| qwen3.8-27b | easy_002 | 5 | 1 | 6 | Rule 4 @ S1 | Rule 3 @ S2, Rule 3 @ S3, Rule 4 @ S2 | 8286 | 282 | 1.0 |
| qwen3.8-27b | easy_003 | 1 | 1 | 0 | - | - | 2162 | 1422 | 4.3 |
| qwen3.8-27b | medium_001 | 1 | 1 | 0 | - | - | 2555 | 4867 | 14.8 |
| qwen3.8-27b | medium_002 | 1 | 1 | 4 | - | - | 2553 | 523 | 1.4 |
| qwen3.8-27b | medium_002 | 2 | 1 | 0 | Rule 3 @ S4, Rule 4 @ S4, Rule 7 @ S3 | none | 4331 | 3288 | 10.1 |
| qwen3.8-27b | medium_004 | 1 | 1 | UNSOLVABLE? | - | - | 2557 | 1347 | 4.2 |
| qwen3.8-27b | medium_004 | 2 | 1 | UNSOLVABLE | none | none | 3965 | 616 | 1.7 |
| qwen3.8-27b | hard_001 | 1 | 1 | 4 | - | - | 2729 | 8346 | 25.6 |
| qwen3.8-27b | hard_001 | 2 | 1 | 0 | Book Consistency @ http://example.org/problem#BookPresenceCheck, Shelf Consistency @ http://example.org/problem#ShelfPresenceCheck | none | 12280 | 1039 | 2.9 |
| qwen3.8-27b | hard_002 | 1 | 1 | UNSOLVABLE? | - | - | 2706 | 8401 | 29.8 |
| qwen3.8-27b | hard_002 | 2 | 1 | UNSOLVABLE | none | none | 11168 | 5186 | 16.1 |
| qwen3.8-27b | hard_003 | 1 | 1 | 0 | - | - | 2707 | 6850 | 19.5 |
| qwen3.8-27b | hard_004 | 1 | 1 | 0 | - | - | 2691 | 7006 | 21.2 |
| qwen3.8-27b-short | easy_001 | 1 | 1 | 0 | - | - | 2170 | 1682 | 5.1 |
| qwen3.8-27b-short | easy_002 | 1 | 1 | UNSOLVABLE? | - | - | 2176 | 2516 | 9.3 |
| qwen3.8-27b-short | easy_002 | 2 | 1 | UNSOLVABLE | none | none | 4753 | 850 | 2.8 |
| qwen3.8-27b-short | easy_003 | 1 | 1 | 0 | - | - | 2162 | 1339 | 3.8 |
| qwen3.8-27b-short | medium_001 | 1 | 1 | 0 | - | - | 2555 | 4740 | 13.5 |
| qwen3.8-27b-short | medium_002 | 1 | 1 | 0 | - | - | 2553 | 3860 | 10.7 |
| qwen3.8-27b-short | medium_004 | 1 | 1 | UNSOLVABLE? | - | - | 2557 | 997 | 3.7 |
| qwen3.8-27b-short | medium_004 | 2 | 1 | UNSOLVABLE | none | none | 3615 | 451 | 1.9 |
| qwen3.8-27b-short | hard_001 | 1 | 1 | 0 | - | - | 2729 | 6780 | 20.1 |
| qwen3.8-27b-short | hard_002 | 1 | 1 | UNSOLVABLE? | - | - | 2706 | 9980 | 34.3 |
| qwen3.8-27b-short | hard_002 | 2 | 1 | UNSOLVABLE | none | none | 12747 | 6674 | 22.2 |
| qwen3.8-27b-short | hard_003 | 1 | 1 | 0 | - | - | 2707 | 5430 | 16.6 |
| qwen3.8-27b-short | hard_004 | 1 | 1 | 0 | - | - | 2691 | 5852 | 18.1 |
| qwen3.8-27b-thinking | easy_001 | 1 | 1 | 0 | - | - | 2168 | 1430 | 4.9 |
| qwen3.8-27b-thinking | easy_002 | 1 | 1 | UNSOLVABLE? | - | - | 2174 | 2224 | 7.6 |
| qwen3.8-27b-thinking | easy_002 | 2 | 1 | UNSOLVABLE | none | none | 2702 | 3573 | 12.5 |
| qwen3.8-27b-thinking | easy_003 | 1 | 1 | 0 | - | - | 2160 | 1395 | 3.8 |
| qwen3.8-27b-thinking | medium_001 | 1 | 1 | 8 | - | - | 2553 | 2828 | 8.8 |
| qwen3.8-27b-thinking | medium_001 | 2 | 1 | 0 | Book Consistency @ B1, Book Consistency @ B2, Book Consistency @ B3, Book Consistency @ B4 (+4 more) | none | 5757 | 1400 | 4.0 |
| qwen3.8-27b-thinking | medium_002 | 1 | 1 | 0 | - | - | 2551 | 2896 | 8.9 |
| qwen3.8-27b-thinking | medium_004 | 1 | 1 | UNSOLVABLE? | - | - | 2555 | 1127 | 3.7 |
| qwen3.8-27b-thinking | medium_004 | 2 | 1 | UNSOLVABLE | none | none | 2943 | 779 | 2.6 |
| qwen3.8-27b-thinking | hard_001 | 1 | 1 | 0 | - | - | 2727 | 9493 | 29.3 |
| qwen3.8-27b-thinking | hard_002 | 1 | 1 | UNSOLVABLE? | - | - | 2704 | 8939 | 30.3 |
| qwen3.8-27b-thinking | hard_002 | 2 | 1 | UNSOLVABLE | none | none | 3425 | 4662 | 16.2 |
| qwen3.8-27b-thinking | hard_003 | 1 | 1 | 0 | - | - | 2705 | 6977 | 21.2 |
| qwen3.8-27b-thinking | hard_004 | 1 | 1 | 0 | - | - | 2689 | 3589 | 10.7 |
| qwen3.8-flash-next | easy_001 | 1 | 1 | 0 | - | - | 2206 | 1525 | 7.7 |
| qwen3.8-flash-next | easy_002 | 1 | 1 | UNSOLVABLE? | - | - | 2212 | 1246 | 6.4 |
| qwen3.8-flash-next | easy_002 | 2 | 1 | UNSOLVABLE | none | none | 2557 | 778 | 4.4 |
| qwen3.8-flash-next | easy_003 | 1 | 1 | 0 | - | - | 2198 | 1189 | 5.4 |
| qwen3.8-flash-next | medium_001 | 1 | 1 | 0 | - | - | 2591 | 3846 | 17.9 |
| qwen3.8-flash-next | medium_002 | 1 | 1 | 0 | - | - | 2589 | 4053 | 19.3 |
| qwen3.8-flash-next | medium_004 | 1 | 1 | UNSOLVABLE? | - | - | 2593 | 877 | 4.1 |
| qwen3.8-flash-next | medium_004 | 2 | 1 | UNSOLVABLE | none | none | 2800 | 901 | 4.5 |
| qwen3.8-flash-next | hard_001 | 1 | 1 | 8 | - | - | 2765 | 4096 | 20.6 |
| qwen3.8-flash-next | hard_001 | 2 | 1 | 8 | none | none | 5416 | 4096 | 18.9 |
| qwen3.8-flash-next | hard_001 | 3 | 1 | 8 | none | none | 8067 | 4096 | 20.0 |
| qwen3.8-flash-next | hard_001 | 4 | 1 | 8 | none | none | 10718 | 4096 | 19.7 |
| qwen3.8-flash-next | hard_001 | 5 | 1 | 8 | none | none | 13369 | 4096 | 20.4 |
| qwen3.8-flash-next | hard_002 | 1 | 1 | 8 | - | - | 2742 | 4096 | 18.5 |
| qwen3.8-flash-next | hard_002 | 2 | 1 | 8 | none | none | 5389 | 4096 | 20.0 |
| qwen3.8-flash-next | hard_002 | 3 | 1 | 8 | none | none | 8036 | 4096 | 20.0 |
| qwen3.8-flash-next | hard_002 | 4 | 1 | 8 | none | none | 10683 | 4096 | 20.6 |
| qwen3.8-flash-next | hard_002 | 5 | 1 | 8 | none | none | 13330 | 4096 | 19.9 |
| qwen3.8-flash-next | hard_003 | 1 | 1 | 8 | - | - | 2743 | 4096 | 18.1 |
| qwen3.8-flash-next | hard_003 | 2 | 1 | 8 | none | none | 5393 | 4096 | 20.0 |
| qwen3.8-flash-next | hard_003 | 3 | 1 | 8 | none | none | 8043 | 4096 | 18.5 |
| qwen3.8-flash-next | hard_003 | 4 | 1 | 8 | none | none | 10693 | 4096 | 18.1 |
| qwen3.8-flash-next | hard_003 | 5 | 1 | 8 | none | none | 13343 | 4096 | 19.4 |
| qwen3.8-flash-next | hard_004 | 1 | 1 | 8 | - | - | 2727 | 4096 | 18.0 |
| qwen3.8-flash-next | hard_004 | 2 | 1 | 8 | none | none | 5374 | 4096 | 19.4 |
| qwen3.8-flash-next | hard_004 | 3 | 1 | 8 | none | none | 8021 | 4096 | 19.5 |
| qwen3.8-flash-next | hard_004 | 4 | 1 | 8 | none | none | 10668 | 4096 | 18.7 |
| qwen3.8-flash-next | hard_004 | 5 | 1 | 8 | none | none | 13315 | 4096 | 19.1 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| ministral-3-14b | easy_001 | 1 | 5.2 | 7.0 |
| ministral-3-14b | easy_002 | 5 | 33.8 | 37.6 |
| ministral-3-14b | easy_003 | 1 | 5.4 | 6.5 |
| ministral-3-14b | medium_001 | 2 | 15.9 | 15.9 |
| ministral-3-14b | medium_002 | 4 | 23.6 | 31.6 |
| ministral-3-14b | medium_004 | 2 | 12.1 | 12.1 |
| ministral-3-14b | hard_001 | 2 | 13.7 | 13.7 |
| ministral-3-14b | hard_002 | 2 | 29.9 | 29.9 |
| ministral-3-14b | hard_003 | 2 | 20.0 | 20.0 |
| ministral-3-14b | hard_004 | 4 | 47.1 | 54.7 |
| maki-chat | easy_001 | 2 | 8.4 | 12.5 |
| maki-chat | easy_002 | 2 | 18.2 | 19.5 |
| maki-chat | easy_003 | 2 | 2.8 | 5.1 |
| maki-chat | medium_001 | 1 | 7.6 | 9.2 |
| maki-chat | medium_002 | 2 | 13.3 | 17.0 |
| maki-chat | medium_004 | 2 | 5.4 | 5.5 |
| maki-chat | hard_001 | 1 | 18.5 | 20.6 |
| maki-chat | hard_002 | 5 | 84.1 | 88.1 |
| maki-chat | hard_003 | 1 | 20.8 | 23.2 |
| maki-chat | hard_004 | 1 | 13.4 | 15.4 |
| gemma4-12b | easy_001 | 1 | 15.8 | 17.4 |
| gemma4-12b | easy_002 | 2 | 33.3 | 33.7 |
| gemma4-12b | easy_003 | 1 | 12.8 | 13.9 |
| gemma4-12b | medium_001 | 1 | 35.8 | 37.4 |
| gemma4-12b | medium_002 | 1 | 30.3 | 31.9 |
| gemma4-12b | medium_004 | 2 | 19.4 | 19.4 |
| gemma4-12b | hard_001 | 2 | 202.1 | 205.4 |
| gemma4-12b | hard_002 | 2 | 61.3 | 61.3 |
| gemma4-12b | hard_003 | 2 | 57.3 | 62.8 |
| gemma4-12b | hard_004 | 1 | 71.2 | 73.3 |
| qwen3.5-122b | easy_001 | 1 | 17.9 | 19.3 |
| qwen3.5-122b | easy_002 | 2 | 215.2 | 215.2 |
| qwen3.5-122b | easy_003 | 1 | 18.0 | 19.1 |
| qwen3.5-122b | medium_001 | 1 | 38.5 | 40.1 |
| qwen3.5-122b | medium_002 | 1 | 70.5 | 72.1 |
| qwen3.5-122b | medium_004 | 2 | 24.9 | 24.9 |
| qwen3.5-122b | hard_001 | 1 | 148.7 | 150.9 |
| qwen3.5-122b | hard_002 | 2 | 827.3 | 829.5 |
| qwen3.5-122b | hard_003 | 2 | 187.0 | 191.8 |
| qwen3.5-122b | hard_004 | 2 | 134.1 | 138.1 |
| qwen3.5-122b-thinking | easy_001 | 1 | 19.6 | 21.1 |
| qwen3.5-122b-thinking | easy_002 | 2 | 100.9 | 100.9 |
| qwen3.5-122b-thinking | easy_003 | 1 | 53.0 | 54.1 |
| qwen3.5-122b-thinking | medium_001 | 1 | 127.1 | 128.7 |
| qwen3.5-122b-thinking | medium_002 | 1 | 794.8 | 796.4 |
| qwen3.5-122b-thinking | medium_004 | 2 | 138.6 | 139.4 |
| qwen3.5-122b-thinking | hard_001 | 1 | 839.2 | 841.4 |
| qwen3.5-122b-thinking | hard_002 | 5 | 1091.1 | 1097.8 |
| qwen3.5-122b-thinking | hard_003 | 1 | 177.3 | 179.5 |
| qwen3.5-122b-thinking | hard_004 | 1 | 160.8 | 162.8 |
| minicpm5-2b | easy_001 | 5 | 79.2 | 79.6 |
| minicpm5-2b | easy_002 | 2 | 39.7 | 39.7 |
| minicpm5-2b | easy_003 | 1 | 15.7 | 16.9 |
| minicpm5-2b | medium_001 | 1 | 34.2 | 35.8 |
| minicpm5-2b | medium_002 | 1 | 43.4 | 45.9 |
| minicpm5-2b | medium_004 | 2 | 16.9 | 16.9 |
| minicpm5-2b | hard_001 | 5 | 178.1 | 189.3 |
| minicpm5-2b | hard_002 | 2 | 158.1 | 158.1 |
| minicpm5-2b | hard_003 | 2 | 59.1 | 64.0 |
| minicpm5-2b | hard_004 | 2 | 754.6 | 758.8 |
| llama-3.3-70b | easy_001 | 1 | 42.2 | 43.6 |
| llama-3.3-70b | easy_002 | 5 | 357.4 | 363.5 |
| llama-3.3-70b | easy_003 | 1 | 25.5 | 26.6 |
| llama-3.3-70b | medium_001 | 5 | 235.0 | 244.1 |
| llama-3.3-70b | medium_002 | 4 | 193.6 | 200.5 |
| llama-3.3-70b | medium_004 | 5 | 152.7 | 156.0 |
| llama-3.3-70b | hard_001 | 5 | 313.6 | 325.7 |
| llama-3.3-70b | hard_002 | 5 | 369.6 | 381.4 |
| llama-3.3-70b | hard_003 | 5 | 858.4 | 867.1 |
| llama-3.3-70b | hard_004 | 5 | 130.2 | 140.7 |
| gemma4-26b-thinking | easy_001 | 1 | 54.2 | 55.8 |
| gemma4-26b-thinking | easy_002 | 2 | 126.6 | 126.6 |
| gemma4-26b-thinking | easy_003 | 1 | 22.8 | 24.4 |
| gemma4-26b-thinking | medium_001 | 1 | 148.6 | 150.3 |
| gemma4-26b-thinking | medium_002 | 2 | 236.6 | 239.9 |
| gemma4-26b-thinking | medium_004 | 2 | 25.8 | 26.8 |
| gemma4-26b-thinking | hard_001 | 1 | 62.2 | 64.5 |
| gemma4-26b-thinking | hard_002 | 2 | 864.3 | 864.3 |
| gemma4-26b-thinking | hard_003 | 1 | 110.2 | 112.3 |
| gemma4-26b-thinking | hard_004 | 1 | 97.9 | 99.9 |
| qwen3.6-36b | easy_001 | 1 | 25.0 | 26.8 |
| qwen3.6-36b | easy_002 | 5 | 78.9 | 80.0 |
| qwen3.6-36b | easy_003 | 1 | 15.4 | 16.6 |
| qwen3.6-36b | medium_001 | 1 | 82.8 | 86.1 |
| qwen3.6-36b | medium_002 | 1 | 68.7 | 70.4 |
| qwen3.6-36b | medium_004 | 5 | 41.6 | 41.6 |
| qwen3.6-36b | hard_001 | 5 | 429.6 | 430.7 |
| qwen3.6-36b | hard_002 | 5 | 161.5 | 161.5 |
| qwen3.6-36b | hard_003 | 2 | 94.0 | 98.2 |
| qwen3.6-36b | hard_004 | 2 | 58.4 | 62.6 |
| qwen3.6-36b-thinking | easy_001 | 1 | 69.2 | 70.7 |
| qwen3.6-36b-thinking | easy_002 | 2 | 165.0 | 165.0 |
| qwen3.6-36b-thinking | easy_003 | 1 | 60.9 | 62.1 |
| qwen3.6-36b-thinking | medium_001 | 1 | 167.2 | 168.8 |
| qwen3.6-36b-thinking | medium_002 | 1 | 141.3 | 143.2 |
| qwen3.6-36b-thinking | medium_004 | 2 | 208.7 | 208.7 |
| qwen3.6-36b-thinking | hard_001 | 1 | 90.1 | 92.2 |
| qwen3.6-36b-thinking | hard_002 | 2 | 918.2 | 918.2 |
| qwen3.6-36b-thinking | hard_003 | 1 | 127.0 | 129.3 |
| qwen3.6-36b-thinking | hard_004 | 1 | 203.8 | 205.9 |
| qwen3.8-27b | easy_001 | 1 | 7.3 | 8.6 |
| qwen3.8-27b | easy_002 | 5 | 5.9 | 13.7 |
| qwen3.8-27b | easy_003 | 1 | 4.3 | 5.5 |
| qwen3.8-27b | medium_001 | 1 | 14.8 | 16.4 |
| qwen3.8-27b | medium_002 | 2 | 11.5 | 14.7 |
| qwen3.8-27b | medium_004 | 2 | 5.9 | 5.9 |
| qwen3.8-27b | hard_001 | 2 | 28.5 | 32.9 |
| qwen3.8-27b | hard_002 | 2 | 45.9 | 45.9 |
| qwen3.8-27b | hard_003 | 1 | 19.5 | 21.7 |
| qwen3.8-27b | hard_004 | 1 | 21.2 | 23.2 |
| qwen3.8-27b-short | easy_001 | 1 | 5.1 | 6.6 |
| qwen3.8-27b-short | easy_002 | 2 | 12.0 | 12.1 |
| qwen3.8-27b-short | easy_003 | 1 | 3.8 | 5.0 |
| qwen3.8-27b-short | medium_001 | 1 | 13.5 | 15.2 |
| qwen3.8-27b-short | medium_002 | 1 | 10.7 | 14.0 |
| qwen3.8-27b-short | medium_004 | 2 | 5.6 | 5.6 |
| qwen3.8-27b-short | hard_001 | 1 | 20.1 | 22.3 |
| qwen3.8-27b-short | hard_002 | 2 | 56.5 | 56.5 |
| qwen3.8-27b-short | hard_003 | 1 | 16.6 | 18.7 |
| qwen3.8-27b-short | hard_004 | 1 | 18.1 | 20.1 |
| qwen3.8-27b-thinking | easy_001 | 1 | 4.9 | 6.1 |
| qwen3.8-27b-thinking | easy_002 | 2 | 20.1 | 20.1 |
| qwen3.8-27b-thinking | easy_003 | 1 | 3.8 | 5.0 |
| qwen3.8-27b-thinking | medium_001 | 2 | 12.9 | 16.2 |
| qwen3.8-27b-thinking | medium_002 | 1 | 8.9 | 10.6 |
| qwen3.8-27b-thinking | medium_004 | 2 | 6.3 | 6.3 |
| qwen3.8-27b-thinking | hard_001 | 1 | 29.3 | 31.5 |
| qwen3.8-27b-thinking | hard_002 | 2 | 46.5 | 46.5 |
| qwen3.8-27b-thinking | hard_003 | 1 | 21.2 | 23.4 |
| qwen3.8-27b-thinking | hard_004 | 1 | 10.7 | 12.7 |
| qwen3.8-flash-next | easy_001 | 1 | 7.7 | 8.9 |
| qwen3.8-flash-next | easy_002 | 2 | 10.7 | 11.3 |
| qwen3.8-flash-next | easy_003 | 1 | 5.4 | 6.6 |
| qwen3.8-flash-next | medium_001 | 1 | 17.9 | 19.5 |
| qwen3.8-flash-next | medium_002 | 1 | 19.3 | 21.0 |
| qwen3.8-flash-next | medium_004 | 2 | 8.6 | 8.6 |
| qwen3.8-flash-next | hard_001 | 5 | 99.6 | 109.4 |
| qwen3.8-flash-next | hard_002 | 5 | 99.0 | 108.0 |
| qwen3.8-flash-next | hard_003 | 5 | 94.1 | 105.3 |
| qwen3.8-flash-next | hard_004 | 5 | 94.6 | 104.5 |
