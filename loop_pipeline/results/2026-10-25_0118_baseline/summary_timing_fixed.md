# Experiment 2026-10-25_0118_baseline

- **started**: 2026-10-25T01:18:44
- **wall-clock seconds**: 6888.3
- **finished**: 2026-10-25T02:13:32
- **max_rounds**: 5
- **temperature**: 0.7
- **feedback_mode**: detailed
- **precheck**: False
- **case_ids**: ['easy_001', 'easy_002', 'easy_003', 'hard_001', 'hard_002', 'hard_003', 'hard_004', 'medium_001', 'medium_002', 'medium_004']

## 1. Outcome per case (rN = rounds used)

| model | easy_001 (solv) | easy_002 (unsolv) | easy_003 (solv) | medium_001 (solv) | medium_002 (solv) | medium_004 (unsolv) | hard_001 (solv) | hard_002 (unsolv) | hard_003 (solv) | hard_004 (solv) |
|---|---|---|---|---|---|---|---|---|---|---|
| gemma4-12b | UNSOLVABLE wrong (r2) | UNSOLVABLE ok (r2) | UNSOLVABLE wrong (r2) | UNSOLVABLE wrong (r3) | UNSOLVABLE wrong (r2) | UNSOLVABLE ok (r1) | UNSOLVABLE wrong (r2) | UNSOLVABLE ok (r2) | failed (r5) | UNSOLVABLE wrong (r4) |
| gemma4-26b-thinking | solved (r1) | UNSOLVABLE ok (r1) | solved (r1) | solved (r1) | solved (r4) | UNSOLVABLE ok (r1) | solved (r3) | UNSOLVABLE ok (r1) | solved (r2) | solved (r3) |
| llama-3.3-70b | failed (r5) | failed (r5) | failed (r5) | failed (r5) | solved (r2) | UNSOLVABLE ok (r1) | failed (r5) | failed (r5) | failed (r5) | failed (r5) |
| maki-chat | solved (r5) | UNSOLVABLE ok (r3) | UNSOLVABLE wrong (r3) | UNSOLVABLE wrong (r2) | UNSOLVABLE wrong (r2) | UNSOLVABLE ok (r1) | UNSOLVABLE wrong (r1) | UNSOLVABLE ok (r2) | UNSOLVABLE wrong (r1) | UNSOLVABLE wrong (r1) |
| minicpm5-2b | UNSOLVABLE wrong (r1) | UNSOLVABLE ok (r1) | solved (r1) | UNSOLVABLE wrong (r1) | UNSOLVABLE wrong (r1) | UNSOLVABLE ok (r1) | UNSOLVABLE wrong (r1) | UNSOLVABLE ok (r1) | UNSOLVABLE wrong (r1) | UNSOLVABLE wrong (r1) |
| ministral-3-14b | UNSOLVABLE wrong (r2) | failed (r5) | UNSOLVABLE wrong (r5) | failed (r5) | UNSOLVABLE wrong (r5) | UNSOLVABLE ok (r2) | UNSOLVABLE wrong (r3) | UNSOLVABLE ok (r2) | failed (r5) | UNSOLVABLE wrong (r1) |
| qwen3.5-122b | solved (r1) | UNSOLVABLE ok (r5) | failed (r5) | failed (r5) | UNSOLVABLE wrong (r1) | UNSOLVABLE ok (r1) | UNSOLVABLE wrong (r1) | UNSOLVABLE ok (r1) | UNSOLVABLE wrong (r1) | UNSOLVABLE wrong (r1) |
| qwen3.5-122b-thinking | solved (r1) | UNSOLVABLE ok (r1) | solved (r1) | solved (r1) | solved (r2) | UNSOLVABLE ok (r1) | UNSOLVABLE wrong (r1) | UNSOLVABLE ok (r1) | solved (r1) | solved (r1) |
| qwen3.6-36b | solved (r1) | failed (r5) | solved (r2) | failed (r5) | failed (r5) | UNSOLVABLE ok (r1) | failed (r5) | failed (r5) | solved (r1) | failed (r5) |
| qwen3.6-36b-thinking | solved (r1) | UNSOLVABLE ok (r1) | solved (r1) | solved (r1) | solved (r1) | UNSOLVABLE ok (r1) | solved (r2) | UNSOLVABLE ok (r1) | solved (r1) | solved (r1) |
| qwen3.8-27b | solved (r1) | UNSOLVABLE ok (r5) | UNSOLVABLE wrong (r2) | solved (r1) | solved (r1) | UNSOLVABLE ok (r2) | UNSOLVABLE wrong (r2) | UNSOLVABLE ok (r1) | UNSOLVABLE wrong (r1) | solved (r1) |
| qwen3.8-27b-short | solved (r1) | failed (r5) | failed (r5) | solved (r1) | UNSOLVABLE wrong (r1) | UNSOLVABLE ok (r2) | UNSOLVABLE wrong (r1) | UNSOLVABLE ok (r1) | UNSOLVABLE wrong (r1) | solved (r1) |
| qwen3.8-27b-thinking | solved (r1) | UNSOLVABLE ok (r1) | solved (r2) | solved (r1) | solved (r1) | UNSOLVABLE ok (r1) | solved (r1) | UNSOLVABLE ok (r1) | solved (r1) | solved (r2) |
| qwen3.8-flash-next | solved (r2) | UNSOLVABLE ok (r1) | solved (r1) | solved (r2) | solved (r4) | UNSOLVABLE ok (r1) | failed (r5) | failed (r5) | failed (r5) | solved (r4) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| gemma4-12b | 0/7 | 7 | 0 | - | 3/3 | 6 | 24/25 | 16479 | 3954 | 177 | 173 | 17.3 | 6.9 |
| gemma4-26b-thinking | 7/7 | 0 | 3 | 2.1 | 3/3 | 0 | 10/18 | 143209 | 10817 | 836 | 835 | 83.5 | 46.4 |
| llama-3.3-70b | 1/7 | 6 | 0 | 2.0 | 1/3 | 0 | 43/43 | 18682 | 4006 | 468 | 459 | 45.9 | 10.7 |
| maki-chat | 1/7 | 6 | 0 | 5.0 | 3/3 | 6 | 20/21 | 50654 | 5586 | 1689 | 1687 | 168.7 | 80.3 |
| minicpm5-2b | 1/7 | 6 | 1 | 1.0 | 3/3 | 6 | 10/10 | 41611 | 6485 | 133 | 133 | 13.3 | 13.3 |
| ministral-3-14b | 0/7 | 7 | 0 | - | 2/3 | 5 | 30/35 | 17278 | 4022 | 104 | 99 | 9.9 | 2.8 |
| qwen3.5-122b | 1/7 | 6 | 1 | 1.0 | 3/3 | 4 | 22/22 | 48709 | 5314 | 691 | 688 | 68.8 | 31.3 |
| qwen3.5-122b-thinking | 6/7 | 1 | 5 | 1.2 | 3/3 | 1 | 11/11 | 98223 | 11378 | 1358 | 1356 | 135.6 | 123.3 |
| qwen3.6-36b | 3/7 | 4 | 2 | 1.3 | 1/3 | 0 | 34/35 | 27129 | 4921 | 154 | 147 | 14.7 | 4.2 |
| qwen3.6-36b-thinking | 7/7 | 0 | 6 | 1.1 | 3/3 | 0 | 11/11 | 82045 | 9947 | 441 | 439 | 43.9 | 39.9 |
| qwen3.8-27b | 4/7 | 3 | 4 | 1.0 | 3/3 | 3 | 15/17 | 37816 | 5373 | 122 | 121 | 12.1 | 7.1 |
| qwen3.8-27b-short | 3/7 | 4 | 3 | 1.0 | 2/3 | 3 | 18/19 | 33240 | 4616 | 105 | 103 | 10.3 | 5.4 |
| qwen3.8-27b-thinking | 7/7 | 0 | 5 | 1.3 | 3/3 | 0 | 12/12 | 41092 | 5901 | 133 | 131 | 13.1 | 10.9 |
| qwen3.8-flash-next | 5/7 | 2 | 1 | 2.6 | 2/3 | 0 | 27/30 | 102111 | 6143 | 477 | 475 | 47.5 | 15.8 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| gemma4-12b | easy_001 | 2 -> UNSOLVABLE (-1/+0) | Rule 3 x2 |
| gemma4-12b | easy_002 | 5 -> UNSOLVABLE (-1/+0) | Rule 3 x5 |
| gemma4-12b | easy_003 | 3 -> UNSOLVABLE (-2/+0) | Rule 3 x3 |
| gemma4-12b | medium_001 | 2 -> 1 (-1/+1) -> UNSOLVABLE (-1/+0) | Rule 3 x2, Turtle syntax x1 |
| gemma4-12b | medium_002 | 8 -> UNSOLVABLE (-7/+0) | Given facts x4, Rule 3 x2, Rule 4 x1 |
| gemma4-12b | medium_004 | UNSOLVABLE | - |
| gemma4-12b | hard_001 | 9 -> UNSOLVABLE (-6/+0) | Rule 3 x4, Rule 7 x4, Rule 4 x1 |
| gemma4-12b | hard_002 | 12 -> UNSOLVABLE (-3/+0) | Rule 3 x8, Rule 7 x3, Rule 4 x1 |
| gemma4-12b | hard_003 | 2 -> 1 (-1/+1) -> 2 (-1/+1) -> 1 (-1/+1) -> 1 (-0/+0) | Rule 3 x4, Rule 4 x3 |
| gemma4-12b | hard_004 | 3 -> 1 (-1/+1) -> 1 (-0/+0) -> UNSOLVABLE (-1/+0) | Rule 3 x3, Rule 4 x2 |
| gemma4-26b-thinking | easy_001 | 0 | - |
| gemma4-26b-thinking | easy_002 | UNSOLVABLE | - |
| gemma4-26b-thinking | easy_003 | 0 | - |
| gemma4-26b-thinking | medium_001 | 0 | - |
| gemma4-26b-thinking | medium_002 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 0 (-1/+0) | Turtle syntax x3 |
| gemma4-26b-thinking | medium_004 | UNSOLVABLE | - |
| gemma4-26b-thinking | hard_001 | 1 -> 1 (-0/+0) -> 0 (-1/+0) | Turtle syntax x2 |
| gemma4-26b-thinking | hard_002 | UNSOLVABLE | - |
| gemma4-26b-thinking | hard_003 | 1 -> 0 (-1/+0) | Turtle syntax x1 |
| gemma4-26b-thinking | hard_004 | 1 -> 1 (-0/+0) -> 0 (-1/+0) | Turtle syntax x2 |
| llama-3.3-70b | easy_001 | 3 -> 3 (-1/+3) -> 2 (-3/+1) -> 2 (-0/+0) -> 2 (-1/+2) | Rule 3 x8, Rule 4 x3, Given facts x1 |
| llama-3.3-70b | easy_002 | 4 -> 2 (-2/+2) -> 5 (-2/+1) -> 2 (-1/+2) -> 5 (-2/+1) | Rule 3 x14, Given facts x2, Rule 4 x2 |
| llama-3.3-70b | easy_003 | 3 -> 3 (-2/+3) -> 3 (-3/+2) -> 2 (-2/+2) -> 3 (-2/+1) | Rule 3 x9, Given facts x3, Rule 4 x2 |
| llama-3.3-70b | medium_001 | 8 -> 1 (-6/+1) -> 2 (-1/+2) -> 2 (-2/+1) -> 1 (-1/+1) | Rule 3 x6, Rule 4 x4, Given facts x2 |
| llama-3.3-70b | medium_002 | 5 -> 0 (-5/+0) | Rule 7 x3, Rule 3 x2 |
| llama-3.3-70b | medium_004 | UNSOLVABLE | - |
| llama-3.3-70b | hard_001 | 20 -> 7 (-7/+4) -> 9 (-5/+6) -> 4 (-5/+1) -> 8 (-2/+4) | Rule 3 x23, Rule 7 x12, Rule 4 x8 |
| llama-3.3-70b | hard_002 | 9 -> 9 (-6/+2) -> 3 (-1/+0) -> 3 (-1/+0) -> 3 (-1/+1) | Rule 3 x13, Rule 4 x8, Rule 9 x3 |
| llama-3.3-70b | hard_003 | 5 -> 6 (-4/+4) -> 3 (-4/+3) -> 1 (-3/+1) -> 1 (-1/+1) | Given facts x7, Rule 4 x4, Rule 3 x3 |
| llama-3.3-70b | hard_004 | 13 -> 2 (-10/+2) -> 3 (-1/+1) -> 1 (-1/+0) -> 5 (-1/+2) | Rule 3 x11, Rule 4 x5, Given facts x4 |
| maki-chat | easy_001 | 2 -> 2 (-0/+0) -> 2 (-0/+0) -> 1 (-1/+1) -> 0 (-1/+0) | Rule 3 x6, Rule 4 x1 |
| maki-chat | easy_002 | 9 -> 9 (-0/+0) -> UNSOLVABLE (-2/+0) | Rule 3 x16, Rule 4 x2 |
| maki-chat | easy_003 | 4 -> 1 (-2/+1) -> UNSOLVABLE (-1/+0) | Rule 3 x4, Rule 4 x1 |
| maki-chat | medium_001 | 9 -> UNSOLVABLE (-2/+0) | Rule 3 x8, Rule 4 x1 |
| maki-chat | medium_002 | 21 -> UNSOLVABLE (-9/+0) | Given facts x8, Rule 3 x8, Rule 7 x4 |
| maki-chat | medium_004 | UNSOLVABLE | - |
| maki-chat | hard_001 | UNSOLVABLE | - |
| maki-chat | hard_002 | 1 -> UNSOLVABLE (-1/+0) | Turtle syntax x1 |
| maki-chat | hard_003 | UNSOLVABLE | - |
| maki-chat | hard_004 | UNSOLVABLE | - |
| minicpm5-2b | easy_001 | UNSOLVABLE | - |
| minicpm5-2b | easy_002 | UNSOLVABLE | - |
| minicpm5-2b | easy_003 | 0 | - |
| minicpm5-2b | medium_001 | UNSOLVABLE | - |
| minicpm5-2b | medium_002 | UNSOLVABLE | - |
| minicpm5-2b | medium_004 | UNSOLVABLE | - |
| minicpm5-2b | hard_001 | UNSOLVABLE | - |
| minicpm5-2b | hard_002 | UNSOLVABLE | - |
| minicpm5-2b | hard_003 | UNSOLVABLE | - |
| minicpm5-2b | hard_004 | UNSOLVABLE | - |
| ministral-3-14b | easy_001 | 2 -> UNSOLVABLE (-1/+0) | Rule 3 x2 |
| ministral-3-14b | easy_002 | 8 -> 5 (-1/+0) -> 3 (-0/+1) -> 6 (-1/+1) -> 6 (-0/+1) | Rule 3 x25, Rule 4 x2, Rule 2 x1 |
| ministral-3-14b | easy_003 | 3 -> 4 (-1/+3) -> 1 (-4/+1) -> 1 (-0/+0) -> UNSOLVABLE (-1/+0) | Rule 3 x5, Turtle syntax x2, Rule 2 x1 |
| ministral-3-14b | medium_001 | 2 -> 2 (-1/+2) -> 2 (-1/+1) -> 2 (-2/+2) -> 2 (-2/+1) | Rule 3 x4, Given facts x4, Rule 4 x2 |
| ministral-3-14b | medium_002 | 23 -> 2 (-11/+0) -> 1 (-1/+1) -> 1 (-0/+0) -> UNSOLVABLE (-1/+0) | Given facts x9, Rule 3 x9, Rule 7 x6 |
| ministral-3-14b | medium_004 | 5 -> UNSOLVABLE (-5/+0) | Rule 7 x4, Rule 4 x1 |
| ministral-3-14b | hard_001 | 1 -> 11 (-1/+9) -> UNSOLVABLE (-9/+0) | Rule 3 x3, Rule 4 x3, Rule 7 x3 |
| ministral-3-14b | hard_002 | 20 -> UNSOLVABLE (-13/+0) | Given facts x12, Rule 3 x4, Rule 9 x2 |
| ministral-3-14b | hard_003 | 3 -> 3 (-3/+2) -> 2 (-2/+2) -> 8 (-2/+6) -> 4 (-6/+3) | Rule 4 x7, Given facts x6, Rule 3 x5 |
| ministral-3-14b | hard_004 | UNSOLVABLE | - |
| qwen3.5-122b | easy_001 | 0 | - |
| qwen3.5-122b | easy_002 | 4 -> 5 (-1/+2) -> 4 (-2/+1) -> 4 (-1/+1) -> UNSOLVABLE (-2/+0) | Rule 3 x14, Rule 4 x3 |
| qwen3.5-122b | easy_003 | 19 -> 3 (-18/+2) -> 1 (-1/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Rule 2 x8, Rule 4 x6, Rule 3 x6 |
| qwen3.5-122b | medium_001 | 9 -> 10 (-1/+1) -> 2 (-8/+0) -> 1 (-1/+1) -> 2 (-1/+1) | Given facts x16, Rule 3 x6, Rule 4 x2 |
| qwen3.5-122b | medium_002 | UNSOLVABLE | - |
| qwen3.5-122b | medium_004 | UNSOLVABLE | - |
| qwen3.5-122b | hard_001 | UNSOLVABLE | - |
| qwen3.5-122b | hard_002 | UNSOLVABLE | - |
| qwen3.5-122b | hard_003 | UNSOLVABLE | - |
| qwen3.5-122b | hard_004 | UNSOLVABLE | - |
| qwen3.5-122b-thinking | easy_001 | 0 | - |
| qwen3.5-122b-thinking | easy_002 | UNSOLVABLE | - |
| qwen3.5-122b-thinking | easy_003 | 0 | - |
| qwen3.5-122b-thinking | medium_001 | 0 | - |
| qwen3.5-122b-thinking | medium_002 | 2 -> 0 (-1/+0) | Rule 7 x2 |
| qwen3.5-122b-thinking | medium_004 | UNSOLVABLE | - |
| qwen3.5-122b-thinking | hard_001 | UNSOLVABLE | - |
| qwen3.5-122b-thinking | hard_002 | UNSOLVABLE | - |
| qwen3.5-122b-thinking | hard_003 | 0 | - |
| qwen3.5-122b-thinking | hard_004 | 0 | - |
| qwen3.6-36b | easy_001 | 0 | - |
| qwen3.6-36b | easy_002 | 9 -> 2 (-2/+2) -> 8 (-0/+2) -> 5 (-2/+1) -> 5 (-0/+0) | Rule 3 x22, Rule 4 x7 |
| qwen3.6-36b | easy_003 | 2 -> 0 (-2/+0) | Rule 3 x1, Rule 4 x1 |
| qwen3.6-36b | medium_001 | 35 -> 29 (-6/+0) -> 29 (-0/+0) -> 9 (-10/+2) -> 1 (-2/+1) | Rule 3 x59, Given facts x24, Rule 4 x14 |
| qwen3.6-36b | medium_002 | 3 -> 2 (-2/+1) -> 2 (-0/+0) -> 3 (-0/+2) -> 2 (-2/+0) | Rule 3 x7, Rule 7 x3, Rule 4 x2 |
| qwen3.6-36b | medium_004 | UNSOLVABLE | - |
| qwen3.6-36b | hard_001 | 13 -> 3 (-5/+2) -> 4 (-0/+2) -> 2 (-4/+2) -> 3 (-2/+2) | Rule 3 x10, Rule 7 x8, Rule 4 x7 |
| qwen3.6-36b | hard_002 | 15 -> 11 (-6/+2) -> 10 (-1/+0) -> 10 (-0/+0) -> 1 (-5/+1) | Rule 3 x24, Rule 4 x9, Rule 7 x8 |
| qwen3.6-36b | hard_003 | 0 | - |
| qwen3.6-36b | hard_004 | 13 -> 2 (-6/+2) -> 2 (-0/+0) -> 3 (-1/+1) -> 2 (-1/+1) | Rule 3 x13, Rule 4 x5, Rule 9 x4 |
| qwen3.6-36b-thinking | easy_001 | 0 | - |
| qwen3.6-36b-thinking | easy_002 | UNSOLVABLE | - |
| qwen3.6-36b-thinking | easy_003 | 0 | - |
| qwen3.6-36b-thinking | medium_001 | 0 | - |
| qwen3.6-36b-thinking | medium_002 | 0 | - |
| qwen3.6-36b-thinking | medium_004 | UNSOLVABLE | - |
| qwen3.6-36b-thinking | hard_001 | 1 -> 0 (-1/+0) | Given facts x1 |
| qwen3.6-36b-thinking | hard_002 | UNSOLVABLE | - |
| qwen3.6-36b-thinking | hard_003 | 0 | - |
| qwen3.6-36b-thinking | hard_004 | 0 | - |
| qwen3.8-27b | easy_001 | 0 | - |
| qwen3.8-27b | easy_002 | 4 -> 4 (-0/+0) -> 1 (-1/+0) -> 1 (-0/+0) -> UNSOLVABLE (-1/+0) | Rule 3 x10 |
| qwen3.8-27b | easy_003 | 3 -> UNSOLVABLE (-2/+0) | Rule 3 x3 |
| qwen3.8-27b | medium_001 | 0 | - |
| qwen3.8-27b | medium_002 | 0 | - |
| qwen3.8-27b | medium_004 | 1 -> UNSOLVABLE (-1/+0) | Turtle syntax x1 |
| qwen3.8-27b | hard_001 | 1 -> UNSOLVABLE (-1/+0) | Turtle syntax x1 |
| qwen3.8-27b | hard_002 | UNSOLVABLE | - |
| qwen3.8-27b | hard_003 | UNSOLVABLE | - |
| qwen3.8-27b | hard_004 | 0 | - |
| qwen3.8-27b-short | easy_001 | 0 | - |
| qwen3.8-27b-short | easy_002 | 12 -> 4 (-8/+0) -> 4 (-1/+1) -> 4 (-1/+1) -> 4 (-0/+0) | Rule 3 x19, Given facts x8, Rule 4 x1 |
| qwen3.8-27b-short | easy_003 | 3 -> 4 (-1/+1) -> 3 (-1/+1) -> 3 (-0/+0) -> 3 (-0/+0) | Rule 3 x15, Rule 4 x1 |
| qwen3.8-27b-short | medium_001 | 0 | - |
| qwen3.8-27b-short | medium_002 | UNSOLVABLE | - |
| qwen3.8-27b-short | medium_004 | 1 -> UNSOLVABLE (-1/+0) | Turtle syntax x1 |
| qwen3.8-27b-short | hard_001 | UNSOLVABLE | - |
| qwen3.8-27b-short | hard_002 | UNSOLVABLE | - |
| qwen3.8-27b-short | hard_003 | UNSOLVABLE | - |
| qwen3.8-27b-short | hard_004 | 0 | - |
| qwen3.8-27b-thinking | easy_001 | 0 | - |
| qwen3.8-27b-thinking | easy_002 | UNSOLVABLE | - |
| qwen3.8-27b-thinking | easy_003 | 2 -> 0 (-2/+0) | Rule 3 x1, Rule 4 x1 |
| qwen3.8-27b-thinking | medium_001 | 0 | - |
| qwen3.8-27b-thinking | medium_002 | 0 | - |
| qwen3.8-27b-thinking | medium_004 | UNSOLVABLE | - |
| qwen3.8-27b-thinking | hard_001 | 0 | - |
| qwen3.8-27b-thinking | hard_002 | UNSOLVABLE | - |
| qwen3.8-27b-thinking | hard_003 | 0 | - |
| qwen3.8-27b-thinking | hard_004 | 5 -> 0 (-2/+0) | Rule 3 x4, Rule 4 x1 |
| qwen3.8-flash-next | easy_001 | 1 -> 0 (-1/+0) | Turtle syntax x1 |
| qwen3.8-flash-next | easy_002 | UNSOLVABLE | - |
| qwen3.8-flash-next | easy_003 | 0 | - |
| qwen3.8-flash-next | medium_001 | 1 -> 0 (-1/+0) | Turtle syntax x1 |
| qwen3.8-flash-next | medium_002 | 1 -> 1 (-0/+0) -> 1 (-1/+1) -> 0 (-1/+0) | Given facts x3 |
| qwen3.8-flash-next | medium_004 | UNSOLVABLE | - |
| qwen3.8-flash-next | hard_001 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Given facts x5 |
| qwen3.8-flash-next | hard_002 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Given facts x5 |
| qwen3.8-flash-next | hard_003 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Given facts x5 |
| qwen3.8-flash-next | hard_004 | 1 -> 1 (-1/+1) -> 5 (-1/+2) -> 0 (-2/+0) | Rule 3 x4, Given facts x1, Turtle syntax x1 |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| gemma4-12b | easy_001 | 1 | 1 | 2 | - | - | 2070 | 325 | 3.5 |
| gemma4-12b | easy_001 | 2 | 1 | UNSOLVABLE | Rule 3 @ S3 | none | 2527 | 314 | 3.3 |
| gemma4-12b | easy_002 | 1 | 1 | 5 | - | - | 2076 | 360 | 3.7 |
| gemma4-12b | easy_002 | 2 | 1 | UNSOLVABLE | Rule 3 @ S1 | none | 2712 | 381 | 3.9 |
| gemma4-12b | easy_003 | 1 | 1 | 3 | - | - | 2062 | 310 | 3.2 |
| gemma4-12b | easy_003 | 2 | 1 | UNSOLVABLE | Rule 3 @ S2, Rule 3 @ S3 | none | 2552 | 617 | 6.3 |
| gemma4-12b | medium_001 | 1 | 1 | 2 | - | - | 2434 | 565 | 6.1 |
| gemma4-12b | medium_001 | 2 | 0 | 1 | Rule 3 @ S2 | Turtle syntax @ - | 3131 | 2156 | 22.5 |
| gemma4-12b | medium_001 | 3 | 1 | UNSOLVABLE | Turtle syntax @ - | none | 5421 | 100 | 1.3 |
| gemma4-12b | medium_002 | 1 | 1 | 8 | - | - | 2432 | 532 | 5.5 |
| gemma4-12b | medium_002 | 2 | 1 | UNSOLVABLE | Given facts @ B2, Given facts @ B3, Given facts @ B5, Given facts @ B8 (+3 more) | none | 3293 | 1558 | 16.1 |
| gemma4-12b | medium_004 | 1 | 1 | UNSOLVABLE | - | - | 2436 | 162 | 1.7 |
| gemma4-12b | hard_001 | 1 | 1 | 9 | - | - | 2601 | 863 | 8.9 |
| gemma4-12b | hard_001 | 2 | 1 | UNSOLVABLE | Rule 3 @ S1, Rule 3 @ S2, Rule 4 @ S5, Rule 7 @ S1 (+2 more) | none | 3916 | 533 | 5.8 |
| gemma4-12b | hard_002 | 1 | 1 | 12 | - | - | 2579 | 806 | 8.3 |
| gemma4-12b | hard_002 | 2 | 1 | UNSOLVABLE | Rule 3 @ S5, Rule 4 @ S5, Rule 7 @ S5 | none | 4003 | 606 | 6.4 |
| gemma4-12b | hard_003 | 1 | 1 | 2 | - | - | 2574 | 662 | 6.8 |
| gemma4-12b | hard_003 | 2 | 1 | 1 | Rule 3 @ S5 | Rule 4 @ S6 | 3372 | 662 | 6.9 |
| gemma4-12b | hard_003 | 3 | 1 | 2 | Rule 4 @ S6 | Rule 3 @ S5 | 4103 | 662 | 7.0 |
| gemma4-12b | hard_003 | 4 | 1 | 1 | Rule 3 @ S5 | Rule 4 @ S6 | 4901 | 662 | 7.1 |
| gemma4-12b | hard_003 | 5 | 1 | 1 | none | none | 5632 | 662 | 7.1 |
| gemma4-12b | hard_004 | 1 | 1 | 3 | - | - | 2564 | 757 | 7.7 |
| gemma4-12b | hard_004 | 2 | 1 | 1 | Rule 3 @ S1 | Rule 4 @ S4 | 3504 | 757 | 7.9 |
| gemma4-12b | hard_004 | 3 | 1 | 1 | none | none | 4330 | 757 | 8.0 |
| gemma4-12b | hard_004 | 4 | 1 | UNSOLVABLE | Rule 4 @ S4 | none | 5156 | 710 | 7.7 |
| gemma4-26b-thinking | easy_001 | 1 | 1 | 0 | - | - | 2069 | 2960 | 11.2 |
| gemma4-26b-thinking | easy_002 | 1 | 1 | UNSOLVABLE | - | - | 2075 | 4532 | 20.1 |
| gemma4-26b-thinking | easy_003 | 1 | 1 | 0 | - | - | 2061 | 2678 | 10.2 |
| gemma4-26b-thinking | medium_001 | 1 | 1 | 0 | - | - | 2433 | 8446 | 41.7 |
| gemma4-26b-thinking | medium_002 | 1 | 0 | 1 | - | - | 2431 | 7647 | 37.6 |
| gemma4-26b-thinking | medium_002 | 2 | 0 | 1 | none | none | 2891 | 5903 | 27.6 |
| gemma4-26b-thinking | medium_002 | 3 | 0 | 1 | none | none | 3355 | 7254 | 37.5 |
| gemma4-26b-thinking | medium_002 | 4 | 1 | 0 | Turtle syntax @ - | none | 3819 | 10609 | 64.6 |
| gemma4-26b-thinking | medium_004 | 1 | 1 | UNSOLVABLE | - | - | 2435 | 2416 | 9.7 |
| gemma4-26b-thinking | hard_001 | 1 | 0 | 1 | - | - | 2600 | 8248 | 41.5 |
| gemma4-26b-thinking | hard_001 | 2 | 0 | 1 | none | none | 3323 | 7761 | 40.1 |
| gemma4-26b-thinking | hard_001 | 3 | 1 | 0 | Turtle syntax @ - | none | 4035 | 5575 | 28.7 |
| gemma4-26b-thinking | hard_002 | 1 | 1 | UNSOLVABLE | - | - | 2578 | 28525 | 253.3 |
| gemma4-26b-thinking | hard_003 | 1 | 0 | 1 | - | - | 2573 | 9043 | 45.4 |
| gemma4-26b-thinking | hard_003 | 2 | 1 | 0 | Turtle syntax @ - | none | 3260 | 8158 | 42.8 |
| gemma4-26b-thinking | hard_004 | 1 | 0 | 1 | - | - | 2563 | 9635 | 50.9 |
| gemma4-26b-thinking | hard_004 | 2 | 0 | 1 | none | none | 3191 | 6556 | 32.5 |
| gemma4-26b-thinking | hard_004 | 3 | 1 | 0 | Turtle syntax @ - | none | 3806 | 7263 | 39.1 |
| llama-3.3-70b | easy_001 | 1 | 1 | 3 | - | - | 1947 | 219 | 5.4 |
| llama-3.3-70b | easy_001 | 2 | 1 | 3 | Rule 3 @ S3 | Given facts @ S3, Rule 4 @ S1, Rule 4 @ S2 | 2342 | 219 | 5.4 |
| llama-3.3-70b | easy_001 | 3 | 1 | 2 | Given facts @ S3, Rule 4 @ S1, Rule 4 @ S2 | Rule 3 @ S3 | 2688 | 219 | 5.4 |
| llama-3.3-70b | easy_001 | 4 | 1 | 2 | none | none | 3037 | 219 | 5.5 |
| llama-3.3-70b | easy_001 | 5 | 1 | 2 | Rule 3 @ S3 | Rule 3 @ S4, Rule 4 @ S4 | 3384 | 219 | 5.4 |
| llama-3.3-70b | easy_002 | 1 | 1 | 4 | - | - | 1953 | 234 | 5.7 |
| llama-3.3-70b | easy_002 | 2 | 1 | 2 | Rule 3 @ S1, Rule 3 @ S3 | Given facts @ S2, Given facts @ S3 | 2409 | 234 | 5.8 |
| llama-3.3-70b | easy_002 | 3 | 1 | 5 | Given facts @ S2, Given facts @ S3 | Rule 3 @ S1 | 2735 | 234 | 5.8 |
| llama-3.3-70b | easy_002 | 4 | 1 | 2 | Rule 3 @ S1 | Rule 4 @ S2, Rule 4 @ S3 | 3239 | 234 | 5.9 |
| llama-3.3-70b | easy_002 | 5 | 1 | 5 | Rule 4 @ S2, Rule 4 @ S3 | Rule 3 @ S1 | 3571 | 234 | 5.8 |
| llama-3.3-70b | easy_003 | 1 | 1 | 3 | - | - | 1939 | 206 | 5.1 |
| llama-3.3-70b | easy_003 | 2 | 1 | 3 | Rule 3 @ S2, Rule 3 @ S3 | Given facts @ S1, Given facts @ S2, Given facts @ S3 | 2321 | 206 | 5.1 |
| llama-3.3-70b | easy_003 | 3 | 1 | 3 | Given facts @ S1, Given facts @ S2, Given facts @ S3 | Rule 3 @ S2, Rule 3 @ S3 | 2648 | 206 | 5.1 |
| llama-3.3-70b | easy_003 | 4 | 1 | 2 | Rule 3 @ S2, Rule 3 @ S3 | Rule 4 @ S1, Rule 4 @ S2 | 3030 | 206 | 5.1 |
| llama-3.3-70b | easy_003 | 5 | 1 | 3 | Rule 4 @ S1, Rule 4 @ S2 | Rule 3 @ S3 | 3334 | 206 | 5.0 |
| llama-3.3-70b | medium_001 | 1 | 1 | 8 | - | - | 2320 | 411 | 10.0 |
| llama-3.3-70b | medium_001 | 2 | 1 | 1 | Given facts @ S2, Rule 1 @ S2, Rule 2 @ S2, Rule 3 @ S1 (+2 more) | Rule 4 @ S4 | 3050 | 411 | 10.2 |
| llama-3.3-70b | medium_001 | 3 | 1 | 2 | Rule 4 @ S4 | Given facts @ S5, Rule 4 @ S5 | 3527 | 411 | 10.0 |
| llama-3.3-70b | medium_001 | 4 | 1 | 2 | Given facts @ S5, Rule 4 @ S5 | Rule 3 @ S2 | 4031 | 411 | 10.1 |
| llama-3.3-70b | medium_001 | 5 | 1 | 1 | Rule 3 @ S2 | Rule 4 @ S5 | 4570 | 411 | 10.1 |
| llama-3.3-70b | medium_002 | 1 | 1 | 5 | - | - | 2318 | 414 | 10.0 |
| llama-3.3-70b | medium_002 | 2 | 1 | 0 | Rule 3 @ S3, Rule 3 @ S4, Rule 7 @ S3, Rule 7 @ S5 (+1 more) | none | 2989 | 414 | 10.1 |
| llama-3.3-70b | medium_004 | 1 | 1 | UNSOLVABLE | - | - | 2322 | 59 | 1.5 |
| llama-3.3-70b | hard_001 | 1 | 1 | 20 | - | - | 2490 | 665 | 16.2 |
| llama-3.3-70b | hard_001 | 2 | 1 | 7 | Rule 3 @ S2, Rule 4 @ S2, Rule 4 @ S5, Rule 7 @ S2 (+3 more) | Given facts @ S1, Given facts @ S5, Rule 4 @ S3, Rule 6 @ B2 | 4105 | 676 | 16.7 |
| llama-3.3-70b | hard_001 | 3 | 1 | 9 | Given facts @ S1, Given facts @ S5, Rule 3 @ S1, Rule 4 @ S3 (+1 more) | Given facts @ S3, Rule 3 @ S2, Rule 4 @ S2, Rule 4 @ S4 (+2 more) | 5091 | 676 | 16.8 |
| llama-3.3-70b | hard_001 | 4 | 1 | 4 | Given facts @ S3, Rule 3 @ S2, Rule 4 @ S2, Rule 4 @ S4 (+1 more) | Rule 3 @ S1 | 6169 | 682 | 17.1 |
| llama-3.3-70b | hard_001 | 5 | 1 | 8 | Rule 3 @ S1, Rule 4 @ S5 | Rule 3 @ S2, Rule 4 @ S2, Rule 7 @ S1, Rule 7 @ Series1 | 7069 | 682 | 16.9 |
| llama-3.3-70b | hard_002 | 1 | 1 | 9 | - | - | 2468 | 581 | 14.1 |
| llama-3.3-70b | hard_002 | 2 | 1 | 9 | Rule 3 @ S4, Rule 4 @ S4, Rule 7 @ S4, Rule 9 @ InorganicChemistry (+2 more) | Rule 4 @ S1, Rule 7 @ S5 | 3454 | 629 | 15.4 |
| llama-3.3-70b | hard_002 | 3 | 1 | 3 | Rule 7 @ S5 | none | 4512 | 629 | 15.4 |
| llama-3.3-70b | hard_002 | 4 | 1 | 3 | Rule 4 @ S2 | none | 5286 | 629 | 15.4 |
| llama-3.3-70b | hard_002 | 5 | 1 | 3 | Rule 4 @ S1 | Rule 4 @ S3 | 6077 | 629 | 15.5 |
| llama-3.3-70b | hard_003 | 1 | 1 | 5 | - | - | 2469 | 587 | 14.3 |
| llama-3.3-70b | hard_003 | 2 | 1 | 6 | Rule 3 @ S6, Rule 4 @ S1, Rule 9 @ Genetics, Rule 9 @ MolecularBiology | Given facts @ S1, Given facts @ S2, Given facts @ S5, Given facts @ S6 | 3300 | 622 | 15.2 |
| llama-3.3-70b | hard_003 | 3 | 1 | 3 | Given facts @ S1, Given facts @ S2, Given facts @ S5, Given facts @ S6 | Rule 3 @ S5, Rule 4 @ S2, Rule 4 @ S6 | 4127 | 624 | 15.2 |
| llama-3.3-70b | hard_003 | 4 | 1 | 1 | Rule 3 @ S5, Rule 4 @ S2, Rule 4 @ S6 | Rule 4 @ S1 | 4897 | 624 | 15.3 |
| llama-3.3-70b | hard_003 | 5 | 1 | 1 | Rule 4 @ S1 | Given facts @ S4 | 5587 | 624 | 15.4 |
| llama-3.3-70b | hard_004 | 1 | 1 | 13 | - | - | 2453 | 526 | 12.7 |
| llama-3.3-70b | hard_004 | 2 | 1 | 2 | Given facts @ S1, Given facts @ S3, Given facts @ S4, Given facts @ S5 (+6 more) | Rule 4 @ S3, Rule 4 @ S5 | 3521 | 590 | 14.5 |
| llama-3.3-70b | hard_004 | 3 | 1 | 3 | Rule 4 @ S3 | Rule 3 @ S4 | 4209 | 590 | 14.5 |
| llama-3.3-70b | hard_004 | 4 | 1 | 1 | Rule 3 @ S4 | none | 4963 | 590 | 14.4 |
| llama-3.3-70b | hard_004 | 5 | 1 | 5 | Rule 4 @ S5 | Rule 3 @ S4, Rule 4 @ S4 | 5619 | 590 | 14.5 |
| maki-chat | easy_001 | 1 | 1 | 2 | - | - | 2056 | 305 | 2.7 |
| maki-chat | easy_001 | 2 | 1 | 2 | none | none | 2492 | 231 | 2.2 |
| maki-chat | easy_001 | 3 | 1 | 2 | none | none | 2854 | 231 | 2.2 |
| maki-chat | easy_001 | 4 | 1 | 1 | Rule 3 @ S3 | Rule 4 @ S3 | 3216 | 231 | 2.2 |
| maki-chat | easy_001 | 5 | 1 | 0 | Rule 4 @ S3 | none | 3515 | 231 | 2.3 |
| maki-chat | easy_002 | 1 | 1 | 9 | - | - | 2062 | 276 | 2.5 |
| maki-chat | easy_002 | 2 | 1 | 9 | none | none | 2792 | 276 | 2.5 |
| maki-chat | easy_002 | 3 | 1 | UNSOLVABLE | Rule 3 @ S1, Rule 4 @ S1 | none | 3522 | 2044 | 17.5 |
| maki-chat | easy_003 | 1 | 1 | 4 | - | - | 2048 | 634 | 5.5 |
| maki-chat | easy_003 | 2 | 1 | 1 | Rule 3 @ S3, Rule 4 @ S3 | Rule 3 @ S2 | 2894 | 634 | 5.5 |
| maki-chat | easy_003 | 3 | 1 | UNSOLVABLE | Rule 3 @ S2 | none | 3611 | 1517 | 13.0 |
| maki-chat | medium_001 | 1 | 1 | 9 | - | - | 2441 | 490 | 4.3 |
| maki-chat | medium_001 | 2 | 1 | UNSOLVABLE | Rule 3 @ S2, Rule 4 @ S2 | none | 3383 | 3182 | 26.9 |
| maki-chat | medium_002 | 1 | 1 | 21 | - | - | 2439 | 507 | 4.5 |
| maki-chat | medium_002 | 2 | 1 | UNSOLVABLE | Given facts @ -, Given facts @ S1, Given facts @ S2, Given facts @ S3 (+5 more) | none | 3889 | 6814 | 57.8 |
| maki-chat | medium_004 | 1 | 1 | UNSOLVABLE | - | - | 2443 | 91 | 1.0 |
| maki-chat | hard_001 | 1 | 1 | UNSOLVABLE | - | - | 2615 | 9244 | 78.1 |
| maki-chat | hard_002 | 1 | 0 | 1 | - | - | 2592 | 7898 | 66.7 |
| maki-chat | hard_002 | 2 | 1 | UNSOLVABLE | Turtle syntax @ - | none | 10613 | 148 | 2.1 |
| maki-chat | hard_003 | 1 | 1 | UNSOLVABLE | - | - | 2593 | 7826 | 683.5 |
| maki-chat | hard_004 | 1 | 1 | UNSOLVABLE | - | - | 2577 | 7844 | 703.8 |
| minicpm5-2b | easy_001 | 1 | 1 | UNSOLVABLE | - | - | 2001 | 1961 | 6.2 |
| minicpm5-2b | easy_002 | 1 | 1 | UNSOLVABLE | - | - | 2007 | 2327 | 7.4 |
| minicpm5-2b | easy_003 | 1 | 1 | 0 | - | - | 1993 | 1590 | 5.1 |
| minicpm5-2b | medium_001 | 1 | 1 | UNSOLVABLE | - | - | 2380 | 4283 | 13.6 |
| minicpm5-2b | medium_002 | 1 | 1 | UNSOLVABLE | - | - | 2378 | 3158 | 10.0 |
| minicpm5-2b | medium_004 | 1 | 1 | UNSOLVABLE | - | - | 2382 | 774 | 2.5 |
| minicpm5-2b | hard_001 | 1 | 1 | UNSOLVABLE | - | - | 2544 | 6692 | 21.3 |
| minicpm5-2b | hard_002 | 1 | 1 | UNSOLVABLE | - | - | 2525 | 3375 | 10.7 |
| minicpm5-2b | hard_003 | 1 | 1 | UNSOLVABLE | - | - | 2520 | 5861 | 18.7 |
| minicpm5-2b | hard_004 | 1 | 1 | UNSOLVABLE | - | - | 2509 | 11590 | 37.3 |
| ministral-3-14b | easy_001 | 1 | 1 | 2 | - | - | 2002 | 250 | 1.5 |
| ministral-3-14b | easy_001 | 2 | 1 | UNSOLVABLE | Rule 3 @ S3 | none | 2376 | 100 | 0.6 |
| ministral-3-14b | easy_002 | 1 | 1 | 8 | - | - | 2008 | 305 | 1.7 |
| ministral-3-14b | easy_002 | 2 | 1 | 5 | Rule 4 @ S1 | none | 2703 | 1144 | 6.5 |
| ministral-3-14b | easy_002 | 3 | 1 | 3 | none | Rule 2 @ B8 | 4111 | 476 | 2.8 |
| ministral-3-14b | easy_002 | 4 | 1 | 6 | Rule 2 @ B8 | Rule 3 @ S3 | 4728 | 521 | 3.0 |
| ministral-3-14b | easy_002 | 5 | 1 | 6 | none | Rule 4 @ S3 | 5561 | 563 | 3.3 |
| ministral-3-14b | easy_003 | 1 | 1 | 3 | - | - | 1994 | 254 | 1.4 |
| ministral-3-14b | easy_003 | 2 | 1 | 4 | Rule 3 @ S3 | Rule 2 @ B6, Rule 3 @ S1, Rule 4 @ S1 | 2418 | 243 | 1.4 |
| ministral-3-14b | easy_003 | 3 | 0 | 1 | Rule 2 @ B6, Rule 3 @ S1, Rule 3 @ S2, Rule 4 @ S1 | Turtle syntax @ - | 2835 | 748 | 4.2 |
| ministral-3-14b | easy_003 | 4 | 0 | 1 | none | none | 3709 | 302 | 1.8 |
| ministral-3-14b | easy_003 | 5 | 1 | UNSOLVABLE | Turtle syntax @ - | none | 4116 | 147 | 0.9 |
| ministral-3-14b | medium_001 | 1 | 1 | 2 | - | - | 2360 | 450 | 2.6 |
| ministral-3-14b | medium_001 | 2 | 1 | 2 | Rule 3 @ S2 | Given facts @ -, Given facts @ S5 | 2932 | 479 | 2.7 |
| ministral-3-14b | medium_001 | 3 | 1 | 2 | Given facts @ S5 | Rule 4 @ S4 | 3512 | 420 | 2.4 |
| ministral-3-14b | medium_001 | 4 | 1 | 2 | Given facts @ -, Rule 4 @ S4 | Given facts @ B2, Rule 4 @ S5 | 4016 | 443 | 2.5 |
| ministral-3-14b | medium_001 | 5 | 1 | 2 | Given facts @ B2, Rule 4 @ S5 | Rule 3 @ S2 | 4547 | 450 | 2.6 |
| ministral-3-14b | medium_002 | 1 | 1 | 23 | - | - | 2360 | 396 | 2.2 |
| ministral-3-14b | medium_002 | 2 | 1 | 2 | Given facts @ B2, Given facts @ B3, Given facts @ B5, Given facts @ B6 (+7 more) | none | 3562 | 487 | 2.9 |
| ministral-3-14b | medium_002 | 3 | 0 | 1 | Rule 3 @ S3 | Turtle syntax @ - | 4171 | 660 | 3.7 |
| ministral-3-14b | medium_002 | 4 | 0 | 1 | none | none | 4955 | 571 | 3.2 |
| ministral-3-14b | medium_002 | 5 | 1 | UNSOLVABLE | Turtle syntax @ - | none | 5636 | 537 | 3.1 |
| ministral-3-14b | medium_004 | 1 | 1 | 5 | - | - | 2363 | 512 | 2.9 |
| ministral-3-14b | medium_004 | 2 | 1 | UNSOLVABLE | Rule 4 @ S1, Rule 7 @ S1, Rule 7 @ S2, Rule 7 @ Series1 (+1 more) | none | 3103 | 64 | 0.4 |
| ministral-3-14b | hard_001 | 1 | 0 | 1 | - | - | 2537 | 838 | 4.8 |
| ministral-3-14b | hard_001 | 2 | 1 | 11 | Turtle syntax @ - | Given facts @ B1, Rule 3 @ S2, Rule 4 @ S2, Rule 4 @ S3 (+5 more) | 3505 | 797 | 4.5 |
| ministral-3-14b | hard_001 | 3 | 1 | UNSOLVABLE | Given facts @ B1, Rule 3 @ S2, Rule 4 @ S2, Rule 4 @ S3 (+5 more) | none | 4780 | 103 | 0.7 |
| ministral-3-14b | hard_002 | 1 | 1 | 20 | - | - | 2512 | 574 | 3.2 |
| ministral-3-14b | hard_002 | 2 | 1 | UNSOLVABLE | Given facts @ B1, Given facts @ B10, Given facts @ B3, Given facts @ B4 (+9 more) | none | 3819 | 84 | 0.7 |
| ministral-3-14b | hard_003 | 1 | 1 | 3 | - | - | 2513 | 705 | 3.9 |
| ministral-3-14b | hard_003 | 2 | 1 | 3 | Given facts @ B1, Rule 4 @ S5, Rule 4 @ S6 | Rule 3 @ S6, Rule 4 @ S4 | 3338 | 719 | 4.1 |
| ministral-3-14b | hard_003 | 3 | 1 | 2 | Rule 3 @ S6, Rule 4 @ S4 | Rule 4 @ S2, Rule 4 @ S5 | 4217 | 719 | 4.1 |
| ministral-3-14b | hard_003 | 4 | 1 | 8 | Rule 4 @ S2, Rule 4 @ S5 | Given facts @ -, Given facts @ S4, Rule 1 @ S5, Rule 2 @ S5 (+2 more) | 5028 | 1340 | 7.5 |
| ministral-3-14b | hard_003 | 5 | 1 | 4 | Given facts @ -, Given facts @ S4, Rule 1 @ S5, Rule 2 @ S5 (+2 more) | Given facts @ S2, Given facts @ S6, Rule 4 @ S6 | 6671 | 761 | 4.4 |
| ministral-3-14b | hard_004 | 1 | 1 | UNSOLVABLE | - | - | 2497 | 116 | 0.7 |
| qwen3.5-122b | easy_001 | 1 | 1 | 0 | - | - | 2056 | 256 | 3.9 |
| qwen3.5-122b | easy_002 | 1 | 1 | 4 | - | - | 2062 | 282 | 4.1 |
| qwen3.5-122b | easy_002 | 2 | 1 | 5 | Rule 3 @ S1 | Rule 4 @ S2, Rule 4 @ S3 | 2571 | 274 | 4.1 |
| qwen3.5-122b | easy_002 | 3 | 1 | 4 | Rule 4 @ S2, Rule 4 @ S3 | Rule 3 @ S1 | 3090 | 274 | 4.1 |
| qwen3.5-122b | easy_002 | 4 | 1 | 4 | Rule 3 @ S3 | Rule 4 @ S3 | 3591 | 274 | 4.1 |
| qwen3.5-122b | easy_002 | 5 | 1 | UNSOLVABLE | Rule 3 @ S1, Rule 4 @ S3 | none | 4078 | 392 | 5.8 |
| qwen3.5-122b | easy_003 | 1 | 1 | 19 | - | - | 2048 | 226 | 3.4 |
| qwen3.5-122b | easy_003 | 2 | 1 | 3 | Given facts @ -, Rule 1 @ S1, Rule 1 @ S2, Rule 1 @ S3 (+14 more) | Rule 3 @ S2, Rule 3 @ S3 | 2737 | 241 | 3.6 |
| qwen3.5-122b | easy_003 | 3 | 1 | 1 | Rule 3 @ S3 | none | 3158 | 241 | 3.7 |
| qwen3.5-122b | easy_003 | 4 | 1 | 1 | none | none | 3482 | 241 | 3.6 |
| qwen3.5-122b | easy_003 | 5 | 1 | 1 | none | none | 3806 | 241 | 3.6 |
| qwen3.5-122b | medium_001 | 1 | 1 | 9 | - | - | 2441 | 542 | 7.7 |
| qwen3.5-122b | medium_001 | 2 | 1 | 10 | Rule 4 @ S5 | Rule 3 @ S2 | 3292 | 542 | 7.7 |
| qwen3.5-122b | medium_001 | 3 | 1 | 2 | Given facts @ B1, Given facts @ B2, Given facts @ B3, Given facts @ B4 (+4 more) | none | 4214 | 522 | 7.5 |
| qwen3.5-122b | medium_001 | 4 | 1 | 1 | Rule 3 @ S2 | Rule 4 @ S5 | 4867 | 522 | 7.3 |
| qwen3.5-122b | medium_001 | 5 | 1 | 2 | Rule 4 @ S5 | Rule 3 @ S2 | 5457 | 522 | 7.4 |
| qwen3.5-122b | medium_002 | 1 | 1 | UNSOLVABLE | - | - | 2439 | 7817 | 107.4 |
| qwen3.5-122b | medium_004 | 1 | 1 | UNSOLVABLE | - | - | 2443 | 145 | 2.3 |
| qwen3.5-122b | hard_001 | 1 | 1 | UNSOLVABLE | - | - | 2615 | 7851 | 109.2 |
| qwen3.5-122b | hard_002 | 1 | 1 | UNSOLVABLE | - | - | 2592 | 9085 | 127.5 |
| qwen3.5-122b | hard_003 | 1 | 1 | UNSOLVABLE | - | - | 2593 | 9361 | 132.6 |
| qwen3.5-122b | hard_004 | 1 | 1 | UNSOLVABLE | - | - | 2577 | 8858 | 127.0 |
| qwen3.5-122b-thinking | easy_001 | 1 | 1 | 0 | - | - | 2054 | 1773 | 25.9 |
| qwen3.5-122b-thinking | easy_002 | 1 | 1 | UNSOLVABLE | - | - | 2060 | 6315 | 91.7 |
| qwen3.5-122b-thinking | easy_003 | 1 | 1 | 0 | - | - | 2046 | 779 | 11.6 |
| qwen3.5-122b-thinking | medium_001 | 1 | 1 | 0 | - | - | 2439 | 16833 | 246.9 |
| qwen3.5-122b-thinking | medium_002 | 1 | 1 | 2 | - | - | 2437 | 4361 | 64.8 |
| qwen3.5-122b-thinking | medium_002 | 2 | 1 | 0 | Rule 7 @ S3 | none | 3093 | 2249 | 33.8 |
| qwen3.5-122b-thinking | medium_004 | 1 | 1 | UNSOLVABLE | - | - | 2441 | 5480 | 82.1 |
| qwen3.5-122b-thinking | hard_001 | 1 | 1 | UNSOLVABLE | - | - | 2613 | 11553 | 174.3 |
| qwen3.5-122b-thinking | hard_002 | 1 | 1 | UNSOLVABLE | - | - | 2590 | 13821 | 179.9 |
| qwen3.5-122b-thinking | hard_003 | 1 | 1 | 0 | - | - | 2591 | 21314 | 268.1 |
| qwen3.5-122b-thinking | hard_004 | 1 | 1 | 0 | - | - | 2575 | 13745 | 176.9 |
| qwen3.6-36b | easy_001 | 1 | 1 | 0 | - | - | 2056 | 252 | 1.4 |
| qwen3.6-36b | easy_002 | 1 | 1 | 9 | - | - | 2062 | 278 | 1.6 |
| qwen3.6-36b | easy_002 | 2 | 1 | 2 | Rule 3 @ S1, Rule 4 @ S1 | Rule 4 @ S2, Rule 4 @ S3 | 2794 | 278 | 1.6 |
| qwen3.6-36b | easy_002 | 3 | 1 | 8 | none | Rule 3 @ S2, Rule 3 @ S3 | 3173 | 278 | 1.6 |
| qwen3.6-36b | easy_002 | 4 | 1 | 5 | Rule 3 @ S2, Rule 4 @ S2 | Rule 3 @ S1 | 3840 | 278 | 1.6 |
| qwen3.6-36b | easy_002 | 5 | 1 | 5 | none | none | 4380 | 278 | 1.6 |
| qwen3.6-36b | easy_003 | 1 | 1 | 2 | - | - | 2048 | 181 | 1.1 |
| qwen3.6-36b | easy_003 | 2 | 1 | 0 | Rule 3 @ S3, Rule 4 @ S1 | none | 2344 | 180 | 1.1 |
| qwen3.6-36b | medium_001 | 1 | 1 | 35 | - | - | 2441 | 445 | 2.4 |
| qwen3.6-36b | medium_001 | 2 | 1 | 29 | Given facts @ B2, Given facts @ B3, Given facts @ B4, Given facts @ B5 (+2 more) | none | 3700 | 472 | 2.7 |
| qwen3.6-36b | medium_001 | 3 | 1 | 29 | none | none | 5094 | 472 | 2.7 |
| qwen3.6-36b | medium_001 | 4 | 1 | 9 | Given facts @ -, Given facts @ S1, Given facts @ S2, Given facts @ S3 (+6 more) | Rule 3 @ S2, Rule 4 @ S2 | 6488 | 467 | 2.6 |
| qwen3.6-36b | medium_001 | 5 | 1 | 1 | Rule 3 @ S2, Rule 4 @ S2 | Rule 4 @ S4 | 7407 | 467 | 2.6 |
| qwen3.6-36b | medium_002 | 1 | 1 | 3 | - | - | 2439 | 469 | 2.5 |
| qwen3.6-36b | medium_002 | 2 | 1 | 2 | Rule 4 @ S5, Rule 7 @ S5 | Rule 3 @ S3 | 3072 | 469 | 2.5 |
| qwen3.6-36b | medium_002 | 3 | 1 | 2 | none | none | 3674 | 469 | 2.5 |
| qwen3.6-36b | medium_002 | 4 | 1 | 3 | none | Rule 4 @ S5, Rule 7 @ S5 | 4276 | 469 | 2.6 |
| qwen3.6-36b | medium_002 | 5 | 1 | 2 | Rule 4 @ S5, Rule 7 @ S5 | none | 4910 | 469 | 2.6 |
| qwen3.6-36b | medium_004 | 1 | 1 | UNSOLVABLE | - | - | 2443 | 1342 | 7.0 |
| qwen3.6-36b | hard_001 | 1 | 1 | 13 | - | - | 2615 | 870 | 4.7 |
| qwen3.6-36b | hard_001 | 2 | 1 | 3 | Rule 3 @ S1, Rule 3 @ S5, Rule 4 @ S1, Rule 4 @ S5 (+1 more) | Rule 4 @ S2, Rule 7 @ S2 | 4156 | 870 | 4.7 |
| qwen3.6-36b | hard_001 | 3 | 1 | 4 | none | Rule 3 @ S4, Rule 4 @ S4 | 5190 | 870 | 4.8 |
| qwen3.6-36b | hard_001 | 4 | 1 | 2 | Rule 3 @ S4, Rule 4 @ S2, Rule 4 @ S4, Rule 7 @ S2 | Rule 4 @ S5, Rule 7 @ S5 | 6261 | 870 | 4.8 |
| qwen3.6-36b | hard_001 | 5 | 1 | 3 | Rule 4 @ S5, Rule 7 @ S5 | Rule 4 @ S2, Rule 7 @ S2 | 7248 | 870 | 4.9 |
| qwen3.6-36b | hard_002 | 1 | 1 | 15 | - | - | 2592 | 654 | 3.5 |
| qwen3.6-36b | hard_002 | 2 | 1 | 11 | Rule 3 @ S4, Rule 4 @ S4, Rule 7 @ S4, Rule 9 @ InorganicChemistry (+2 more) | Rule 3 @ S5, Rule 7 @ S5 | 3928 | 708 | 3.8 |
| qwen3.6-36b | hard_002 | 3 | 1 | 10 | Given facts @ B4 | none | 5171 | 715 | 3.9 |
| qwen3.6-36b | hard_002 | 4 | 1 | 10 | none | none | 6391 | 715 | 4.0 |
| qwen3.6-36b | hard_002 | 5 | 0 | 1 | Rule 3 @ S3, Rule 3 @ S5, Rule 4 @ S2, Rule 4 @ S3 (+1 more) | Turtle syntax @ - | 7611 | 1330 | 7.2 |
| qwen3.6-36b | hard_003 | 1 | 1 | 0 | - | - | 2593 | 7284 | 38.1 |
| qwen3.6-36b | hard_004 | 1 | 1 | 13 | - | - | 2577 | 604 | 3.2 |
| qwen3.6-36b | hard_004 | 2 | 1 | 2 | Rule 3 @ S4, Rule 4 @ S4, Rule 9 @ Genetics, Rule 9 @ InorganicChemistry (+2 more) | Rule 3 @ S3, Rule 4 @ S5 | 3809 | 689 | 3.8 |
| qwen3.6-36b | hard_004 | 3 | 1 | 2 | none | none | 4617 | 689 | 3.8 |
| qwen3.6-36b | hard_004 | 4 | 1 | 3 | Rule 3 @ S3 | Rule 3 @ S4 | 5425 | 689 | 3.7 |
| qwen3.6-36b | hard_004 | 5 | 1 | 2 | Rule 3 @ S4 | Rule 3 @ S3 | 6282 | 689 | 3.7 |
| qwen3.6-36b-thinking | easy_001 | 1 | 1 | 0 | - | - | 2054 | 2992 | 15.6 |
| qwen3.6-36b-thinking | easy_002 | 1 | 1 | UNSOLVABLE | - | - | 2060 | 3618 | 18.9 |
| qwen3.6-36b-thinking | easy_003 | 1 | 1 | 0 | - | - | 2046 | 2172 | 11.4 |
| qwen3.6-36b-thinking | medium_001 | 1 | 1 | 0 | - | - | 2439 | 8565 | 44.9 |
| qwen3.6-36b-thinking | medium_002 | 1 | 1 | 0 | - | - | 2437 | 7753 | 40.7 |
| qwen3.6-36b-thinking | medium_004 | 1 | 1 | UNSOLVABLE | - | - | 2441 | 2355 | 12.3 |
| qwen3.6-36b-thinking | hard_001 | 1 | 1 | 1 | - | - | 2613 | 12606 | 66.5 |
| qwen3.6-36b-thinking | hard_001 | 2 | 1 | 0 | Given facts @ B6 | none | 3528 | 5482 | 28.8 |
| qwen3.6-36b-thinking | hard_002 | 1 | 1 | UNSOLVABLE | - | - | 2590 | 15483 | 88.1 |
| qwen3.6-36b-thinking | hard_003 | 1 | 1 | 0 | - | - | 2591 | 12484 | 67.3 |
| qwen3.6-36b-thinking | hard_004 | 1 | 1 | 0 | - | - | 2575 | 8535 | 44.8 |
| qwen3.8-27b | easy_001 | 1 | 1 | 0 | - | - | 2056 | 250 | 0.8 |
| qwen3.8-27b | easy_002 | 1 | 1 | 4 | - | - | 2062 | 304 | 0.9 |
| qwen3.8-27b | easy_002 | 2 | 1 | 4 | none | none | 2597 | 304 | 0.8 |
| qwen3.8-27b | easy_002 | 3 | 1 | 1 | Rule 3 @ S1 | none | 3132 | 304 | 0.8 |
| qwen3.8-27b | easy_002 | 4 | 1 | 1 | none | none | 3524 | 304 | 0.8 |
| qwen3.8-27b | easy_002 | 5 | 1 | UNSOLVABLE | Rule 3 @ S3 | none | 3916 | 399 | 2.0 |
| qwen3.8-27b | easy_003 | 1 | 1 | 3 | - | - | 2048 | 235 | 0.7 |
| qwen3.8-27b | easy_003 | 2 | 1 | UNSOLVABLE | Rule 3 @ S2, Rule 3 @ S3 | none | 2467 | 1060 | 3.4 |
| qwen3.8-27b | medium_001 | 1 | 1 | 0 | - | - | 2441 | 4491 | 13.0 |
| qwen3.8-27b | medium_002 | 1 | 1 | 0 | - | - | 2439 | 5770 | 17.8 |
| qwen3.8-27b | medium_004 | 1 | 0 | 1 | - | - | 2443 | 437 | 1.6 |
| qwen3.8-27b | medium_004 | 2 | 1 | UNSOLVABLE | Turtle syntax @ - | none | 3004 | 100 | 0.4 |
| qwen3.8-27b | hard_001 | 1 | 0 | 1 | - | - | 2615 | 8280 | 26.3 |
| qwen3.8-27b | hard_001 | 2 | 1 | UNSOLVABLE | Turtle syntax @ - | none | 11019 | 415 | 1.3 |
| qwen3.8-27b | hard_002 | 1 | 1 | UNSOLVABLE | - | - | 2592 | 3698 | 13.1 |
| qwen3.8-27b | hard_003 | 1 | 1 | UNSOLVABLE | - | - | 2593 | 6951 | 23.2 |
| qwen3.8-27b | hard_004 | 1 | 1 | 0 | - | - | 2577 | 4514 | 13.7 |
| qwen3.8-27b-short | easy_001 | 1 | 1 | 0 | - | - | 2056 | 1486 | 4.6 |
| qwen3.8-27b-short | easy_002 | 1 | 1 | 12 | - | - | 2062 | 311 | 0.9 |
| qwen3.8-27b-short | easy_002 | 2 | 1 | 4 | Given facts @ B1, Given facts @ B2, Given facts @ B3, Given facts @ B4 (+4 more) | none | 2864 | 282 | 0.8 |
| qwen3.8-27b-short | easy_002 | 3 | 1 | 4 | Rule 3 @ S3 | Rule 4 @ S2 | 3377 | 282 | 0.7 |
| qwen3.8-27b-short | easy_002 | 4 | 1 | 4 | Rule 4 @ S2 | Rule 3 @ S3 | 3875 | 282 | 0.7 |
| qwen3.8-27b-short | easy_002 | 5 | 1 | 4 | none | none | 4388 | 282 | 0.7 |
| qwen3.8-27b-short | easy_003 | 1 | 1 | 3 | - | - | 2048 | 245 | 0.7 |
| qwen3.8-27b-short | easy_003 | 2 | 1 | 4 | Rule 3 @ S2 | Rule 4 @ S3 | 2477 | 245 | 0.6 |
| qwen3.8-27b-short | easy_003 | 3 | 1 | 3 | Rule 4 @ S3 | Rule 3 @ S2 | 2938 | 245 | 0.6 |
| qwen3.8-27b-short | easy_003 | 4 | 1 | 3 | none | none | 3367 | 245 | 0.6 |
| qwen3.8-27b-short | easy_003 | 5 | 1 | 3 | none | none | 3796 | 245 | 0.6 |
| qwen3.8-27b-short | medium_001 | 1 | 1 | 0 | - | - | 2441 | 6192 | 18.7 |
| qwen3.8-27b-short | medium_002 | 1 | 1 | UNSOLVABLE | - | - | 2439 | 4568 | 14.4 |
| qwen3.8-27b-short | medium_004 | 1 | 0 | 1 | - | - | 2443 | 946 | 2.8 |
| qwen3.8-27b-short | medium_004 | 2 | 1 | UNSOLVABLE | Turtle syntax @ - | none | 3513 | 80 | 0.3 |
| qwen3.8-27b-short | hard_001 | 1 | 1 | UNSOLVABLE | - | - | 2615 | 4100 | 13.7 |
| qwen3.8-27b-short | hard_002 | 1 | 1 | UNSOLVABLE | - | - | 2592 | 3873 | 13.2 |
| qwen3.8-27b-short | hard_003 | 1 | 1 | UNSOLVABLE | - | - | 2593 | 5253 | 16.2 |
| qwen3.8-27b-short | hard_004 | 1 | 1 | 0 | - | - | 2577 | 4078 | 12.2 |
| qwen3.8-27b-thinking | easy_001 | 1 | 1 | 0 | - | - | 2054 | 933 | 2.8 |
| qwen3.8-27b-thinking | easy_002 | 1 | 1 | UNSOLVABLE | - | - | 2060 | 2531 | 8.4 |
| qwen3.8-27b-thinking | easy_003 | 1 | 1 | 2 | - | - | 2046 | 640 | 1.8 |
| qwen3.8-27b-thinking | easy_003 | 2 | 1 | 0 | Rule 3 @ S1, Rule 4 @ S1 | none | 2428 | 624 | 1.7 |
| qwen3.8-27b-thinking | medium_001 | 1 | 1 | 0 | - | - | 2439 | 2267 | 6.7 |
| qwen3.8-27b-thinking | medium_002 | 1 | 1 | 0 | - | - | 2437 | 3022 | 9.5 |
| qwen3.8-27b-thinking | medium_004 | 1 | 1 | UNSOLVABLE | - | - | 2441 | 771 | 2.3 |
| qwen3.8-27b-thinking | hard_001 | 1 | 1 | 0 | - | - | 2613 | 10280 | 32.5 |
| qwen3.8-27b-thinking | hard_002 | 1 | 1 | UNSOLVABLE | - | - | 2590 | 9618 | 33.2 |
| qwen3.8-27b-thinking | hard_003 | 1 | 1 | 0 | - | - | 2591 | 2872 | 8.3 |
| qwen3.8-27b-thinking | hard_004 | 1 | 1 | 5 | - | - | 2575 | 4236 | 13.3 |
| qwen3.8-27b-thinking | hard_004 | 2 | 1 | 0 | Rule 3 @ S1, Rule 4 @ S1 | none | 3443 | 3298 | 10.4 |
| qwen3.8-flash-next | easy_001 | 1 | 0 | 1 | - | - | 2092 | 946 | 4.1 |
| qwen3.8-flash-next | easy_001 | 2 | 1 | 0 | Turtle syntax @ - | none | 2558 | 2227 | 10.4 |
| qwen3.8-flash-next | easy_002 | 1 | 1 | UNSOLVABLE | - | - | 2098 | 1852 | 9.6 |
| qwen3.8-flash-next | easy_003 | 1 | 1 | 0 | - | - | 2084 | 866 | 3.6 |
| qwen3.8-flash-next | medium_001 | 1 | 0 | 1 | - | - | 2477 | 4096 | 17.7 |
| qwen3.8-flash-next | medium_001 | 2 | 1 | 0 | Turtle syntax @ - | none | 3050 | 1674 | 7.3 |
| qwen3.8-flash-next | medium_002 | 1 | 1 | 1 | - | - | 2475 | 4096 | 18.9 |
| qwen3.8-flash-next | medium_002 | 2 | 1 | 1 | none | none | 2550 | 4096 | 20.5 |
| qwen3.8-flash-next | medium_002 | 3 | 1 | 1 | Given facts @ - | Given facts @ B5 | 2625 | 3572 | 15.9 |
| qwen3.8-flash-next | medium_002 | 4 | 1 | 0 | Given facts @ B5 | none | 3168 | 1084 | 4.1 |
| qwen3.8-flash-next | medium_004 | 1 | 1 | UNSOLVABLE | - | - | 2479 | 987 | 4.7 |
| qwen3.8-flash-next | hard_001 | 1 | 1 | 1 | - | - | 2651 | 4096 | 19.4 |
| qwen3.8-flash-next | hard_001 | 2 | 1 | 1 | none | none | 2726 | 4096 | 19.5 |
| qwen3.8-flash-next | hard_001 | 3 | 1 | 1 | none | none | 2801 | 4096 | 19.2 |
| qwen3.8-flash-next | hard_001 | 4 | 1 | 1 | none | none | 2876 | 4096 | 19.1 |
| qwen3.8-flash-next | hard_001 | 5 | 1 | 1 | none | none | 2951 | 4096 | 20.0 |
| qwen3.8-flash-next | hard_002 | 1 | 1 | 1 | - | - | 2628 | 4096 | 19.7 |
| qwen3.8-flash-next | hard_002 | 2 | 1 | 1 | none | none | 2703 | 4096 | 20.7 |
| qwen3.8-flash-next | hard_002 | 3 | 1 | 1 | none | none | 2778 | 4096 | 20.1 |
| qwen3.8-flash-next | hard_002 | 4 | 1 | 1 | none | none | 2853 | 4096 | 19.6 |
| qwen3.8-flash-next | hard_002 | 5 | 1 | 1 | none | none | 2928 | 4096 | 19.8 |
| qwen3.8-flash-next | hard_003 | 1 | 1 | 1 | - | - | 2629 | 4096 | 18.0 |
| qwen3.8-flash-next | hard_003 | 2 | 1 | 1 | none | none | 2704 | 4096 | 18.6 |
| qwen3.8-flash-next | hard_003 | 3 | 1 | 1 | none | none | 2779 | 4096 | 18.0 |
| qwen3.8-flash-next | hard_003 | 4 | 1 | 1 | none | none | 2854 | 4096 | 19.5 |
| qwen3.8-flash-next | hard_003 | 5 | 1 | 1 | none | none | 2929 | 4096 | 19.3 |
| qwen3.8-flash-next | hard_004 | 1 | 1 | 1 | - | - | 2613 | 4096 | 18.8 |
| qwen3.8-flash-next | hard_004 | 2 | 0 | 1 | Given facts @ - | Turtle syntax @ - | 2688 | 4096 | 18.7 |
| qwen3.8-flash-next | hard_004 | 3 | 1 | 5 | Turtle syntax @ - | Rule 3 @ S1, Rule 4 @ S1 | 3244 | 3419 | 14.3 |
| qwen3.8-flash-next | hard_004 | 4 | 1 | 0 | Rule 3 @ S1, Rule 4 @ S1 | none | 4196 | 3564 | 15.9 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| gemma4-12b | easy_001 | 2 | 6.9 | - |
| gemma4-12b | easy_002 | 2 | 7.6 | - |
| gemma4-12b | easy_003 | 2 | 9.5 | - |
| gemma4-12b | medium_001 | 3 | 29.9 | - |
| gemma4-12b | medium_002 | 2 | 21.6 | - |
| gemma4-12b | medium_004 | 1 | 1.7 | - |
| gemma4-12b | hard_001 | 2 | 14.6 | - |
| gemma4-12b | hard_002 | 2 | 14.7 | - |
| gemma4-12b | hard_003 | 5 | 35.0 | - |
| gemma4-12b | hard_004 | 4 | 31.3 | - |
| gemma4-26b-thinking | easy_001 | 1 | 11.2 | - |
| gemma4-26b-thinking | easy_002 | 1 | 20.1 | - |
| gemma4-26b-thinking | easy_003 | 1 | 10.2 | - |
| gemma4-26b-thinking | medium_001 | 1 | 41.7 | - |
| gemma4-26b-thinking | medium_002 | 4 | 167.4 | - |
| gemma4-26b-thinking | medium_004 | 1 | 9.7 | - |
| gemma4-26b-thinking | hard_001 | 3 | 110.3 | - |
| gemma4-26b-thinking | hard_002 | 1 | 253.3 | - |
| gemma4-26b-thinking | hard_003 | 2 | 88.1 | - |
| gemma4-26b-thinking | hard_004 | 3 | 122.5 | - |
| llama-3.3-70b | easy_001 | 5 | 27.1 | - |
| llama-3.3-70b | easy_002 | 5 | 28.9 | - |
| llama-3.3-70b | easy_003 | 5 | 25.3 | - |
| llama-3.3-70b | medium_001 | 5 | 50.4 | - |
| llama-3.3-70b | medium_002 | 2 | 20.1 | - |
| llama-3.3-70b | medium_004 | 1 | 1.5 | - |
| llama-3.3-70b | hard_001 | 5 | 83.6 | - |
| llama-3.3-70b | hard_002 | 5 | 75.9 | - |
| llama-3.3-70b | hard_003 | 5 | 75.3 | - |
| llama-3.3-70b | hard_004 | 5 | 70.6 | - |
| maki-chat | easy_001 | 5 | 11.7 | - |
| maki-chat | easy_002 | 3 | 22.6 | - |
| maki-chat | easy_003 | 3 | 24.0 | - |
| maki-chat | medium_001 | 2 | 31.2 | - |
| maki-chat | medium_002 | 2 | 62.3 | - |
| maki-chat | medium_004 | 1 | 1.0 | - |
| maki-chat | hard_001 | 1 | 78.1 | - |
| maki-chat | hard_002 | 2 | 68.8 | - |
| maki-chat | hard_003 | 1 | 683.5 | - |
| maki-chat | hard_004 | 1 | 703.8 | - |
| minicpm5-2b | easy_001 | 1 | 6.2 | - |
| minicpm5-2b | easy_002 | 1 | 7.4 | - |
| minicpm5-2b | easy_003 | 1 | 5.1 | - |
| minicpm5-2b | medium_001 | 1 | 13.6 | - |
| minicpm5-2b | medium_002 | 1 | 10.0 | - |
| minicpm5-2b | medium_004 | 1 | 2.5 | - |
| minicpm5-2b | hard_001 | 1 | 21.3 | - |
| minicpm5-2b | hard_002 | 1 | 10.7 | - |
| minicpm5-2b | hard_003 | 1 | 18.7 | - |
| minicpm5-2b | hard_004 | 1 | 37.3 | - |
| ministral-3-14b | easy_001 | 2 | 2.1 | - |
| ministral-3-14b | easy_002 | 5 | 17.3 | - |
| ministral-3-14b | easy_003 | 5 | 9.7 | - |
| ministral-3-14b | medium_001 | 5 | 12.7 | - |
| ministral-3-14b | medium_002 | 5 | 15.1 | - |
| ministral-3-14b | medium_004 | 2 | 3.3 | - |
| ministral-3-14b | hard_001 | 3 | 9.9 | - |
| ministral-3-14b | hard_002 | 2 | 3.9 | - |
| ministral-3-14b | hard_003 | 5 | 24.1 | - |
| ministral-3-14b | hard_004 | 1 | 0.7 | - |
| qwen3.5-122b | easy_001 | 1 | 3.9 | - |
| qwen3.5-122b | easy_002 | 5 | 22.2 | - |
| qwen3.5-122b | easy_003 | 5 | 17.9 | - |
| qwen3.5-122b | medium_001 | 5 | 37.6 | - |
| qwen3.5-122b | medium_002 | 1 | 107.4 | - |
| qwen3.5-122b | medium_004 | 1 | 2.3 | - |
| qwen3.5-122b | hard_001 | 1 | 109.2 | - |
| qwen3.5-122b | hard_002 | 1 | 127.5 | - |
| qwen3.5-122b | hard_003 | 1 | 132.6 | - |
| qwen3.5-122b | hard_004 | 1 | 127.0 | - |
| qwen3.5-122b-thinking | easy_001 | 1 | 25.9 | - |
| qwen3.5-122b-thinking | easy_002 | 1 | 91.7 | - |
| qwen3.5-122b-thinking | easy_003 | 1 | 11.6 | - |
| qwen3.5-122b-thinking | medium_001 | 1 | 246.9 | - |
| qwen3.5-122b-thinking | medium_002 | 2 | 98.7 | - |
| qwen3.5-122b-thinking | medium_004 | 1 | 82.1 | - |
| qwen3.5-122b-thinking | hard_001 | 1 | 174.3 | - |
| qwen3.5-122b-thinking | hard_002 | 1 | 179.9 | - |
| qwen3.5-122b-thinking | hard_003 | 1 | 268.1 | - |
| qwen3.5-122b-thinking | hard_004 | 1 | 176.9 | - |
| qwen3.6-36b | easy_001 | 1 | 1.4 | - |
| qwen3.6-36b | easy_002 | 5 | 7.9 | - |
| qwen3.6-36b | easy_003 | 2 | 2.1 | - |
| qwen3.6-36b | medium_001 | 5 | 12.9 | - |
| qwen3.6-36b | medium_002 | 5 | 12.7 | - |
| qwen3.6-36b | medium_004 | 1 | 7.0 | - |
| qwen3.6-36b | hard_001 | 5 | 23.7 | - |
| qwen3.6-36b | hard_002 | 5 | 22.4 | - |
| qwen3.6-36b | hard_003 | 1 | 38.1 | - |
| qwen3.6-36b | hard_004 | 5 | 18.3 | - |
| qwen3.6-36b-thinking | easy_001 | 1 | 15.6 | - |
| qwen3.6-36b-thinking | easy_002 | 1 | 18.9 | - |
| qwen3.6-36b-thinking | easy_003 | 1 | 11.4 | - |
| qwen3.6-36b-thinking | medium_001 | 1 | 44.9 | - |
| qwen3.6-36b-thinking | medium_002 | 1 | 40.7 | - |
| qwen3.6-36b-thinking | medium_004 | 1 | 12.3 | - |
| qwen3.6-36b-thinking | hard_001 | 2 | 95.3 | - |
| qwen3.6-36b-thinking | hard_002 | 1 | 88.1 | - |
| qwen3.6-36b-thinking | hard_003 | 1 | 67.3 | - |
| qwen3.6-36b-thinking | hard_004 | 1 | 44.8 | - |
| qwen3.8-27b | easy_001 | 1 | 0.8 | - |
| qwen3.8-27b | easy_002 | 5 | 5.3 | - |
| qwen3.8-27b | easy_003 | 2 | 4.0 | - |
| qwen3.8-27b | medium_001 | 1 | 13.0 | - |
| qwen3.8-27b | medium_002 | 1 | 17.8 | - |
| qwen3.8-27b | medium_004 | 2 | 2.1 | - |
| qwen3.8-27b | hard_001 | 2 | 27.6 | - |
| qwen3.8-27b | hard_002 | 1 | 13.1 | - |
| qwen3.8-27b | hard_003 | 1 | 23.2 | - |
| qwen3.8-27b | hard_004 | 1 | 13.7 | - |
| qwen3.8-27b-short | easy_001 | 1 | 4.6 | - |
| qwen3.8-27b-short | easy_002 | 5 | 3.8 | - |
| qwen3.8-27b-short | easy_003 | 5 | 3.3 | - |
| qwen3.8-27b-short | medium_001 | 1 | 18.7 | - |
| qwen3.8-27b-short | medium_002 | 1 | 14.4 | - |
| qwen3.8-27b-short | medium_004 | 2 | 3.2 | - |
| qwen3.8-27b-short | hard_001 | 1 | 13.7 | - |
| qwen3.8-27b-short | hard_002 | 1 | 13.2 | - |
| qwen3.8-27b-short | hard_003 | 1 | 16.2 | - |
| qwen3.8-27b-short | hard_004 | 1 | 12.2 | - |
| qwen3.8-27b-thinking | easy_001 | 1 | 2.8 | - |
| qwen3.8-27b-thinking | easy_002 | 1 | 8.4 | - |
| qwen3.8-27b-thinking | easy_003 | 2 | 3.5 | - |
| qwen3.8-27b-thinking | medium_001 | 1 | 6.7 | - |
| qwen3.8-27b-thinking | medium_002 | 1 | 9.5 | - |
| qwen3.8-27b-thinking | medium_004 | 1 | 2.3 | - |
| qwen3.8-27b-thinking | hard_001 | 1 | 32.5 | - |
| qwen3.8-27b-thinking | hard_002 | 1 | 33.2 | - |
| qwen3.8-27b-thinking | hard_003 | 1 | 8.3 | - |
| qwen3.8-27b-thinking | hard_004 | 2 | 23.8 | - |
| qwen3.8-flash-next | easy_001 | 2 | 14.5 | - |
| qwen3.8-flash-next | easy_002 | 1 | 9.6 | - |
| qwen3.8-flash-next | easy_003 | 1 | 3.6 | - |
| qwen3.8-flash-next | medium_001 | 2 | 25.0 | - |
| qwen3.8-flash-next | medium_002 | 4 | 59.3 | - |
| qwen3.8-flash-next | medium_004 | 1 | 4.7 | - |
| qwen3.8-flash-next | hard_001 | 5 | 97.2 | - |
| qwen3.8-flash-next | hard_002 | 5 | 99.9 | - |
| qwen3.8-flash-next | hard_003 | 5 | 93.4 | - |
| qwen3.8-flash-next | hard_004 | 4 | 67.8 | - |
