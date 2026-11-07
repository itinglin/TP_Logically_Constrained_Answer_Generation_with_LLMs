# Experiment 2026-11-07_0236_baseline_rep2

- **note**: baseline repetition 2 of 3
- **wall-clock seconds**: 6376.2
- **started**: 2026-11-07T02:36:31+03:00
- **finished**: 2026-11-07T04:22:47+03:00
- **max_rounds**: 5
- **temperature**: 0.7
- **feedback_mode**: detailed
- **precheck**: False
- **case_ids**: ['easy_001', 'easy_002', 'easy_003', 'hard_001', 'hard_002', 'hard_003', 'hard_004', 'medium_001', 'medium_002', 'medium_004']

## 1. Outcome per case (rN = rounds used)

| model | easy_001 (solv) | easy_002 (unsolv) | easy_003 (solv) | medium_001 (solv) | medium_002 (solv) | medium_004 (unsolv) | hard_001 (solv) | hard_002 (unsolv) | hard_003 (solv) | hard_004 (solv) |
|---|---|---|---|---|---|---|---|---|---|---|
| gemma4-12b | UNSOLVABLE wrong (r2) | UNSOLVABLE ok (r2) | UNSOLVABLE wrong (r3) | UNSOLVABLE wrong (r5) | UNSOLVABLE wrong (r2) | UNSOLVABLE ok (r1) | UNSOLVABLE wrong (r2) | UNSOLVABLE ok (r2) | UNSOLVABLE wrong (r3) | UNSOLVABLE wrong (r4) |
| gemma4-26b-thinking | solved (r1) | UNSOLVABLE ok (r1) | solved (r1) | solved (r2) | solved (r1) | UNSOLVABLE ok (r1) | solved (r5) | UNSOLVABLE ok (r1) | solved (r3) | solved (r5) |
| llama-3.3-70b | failed (r5) | UNSOLVABLE ok (r5) | failed (r5) | failed (r5) | solved (r2) | UNSOLVABLE ok (r1) | failed (r5) | failed (r5) | solved (r2) | failed (r5) |
| maki-chat | solved (r3) | UNSOLVABLE ok (r4) | UNSOLVABLE wrong (r2) | UNSOLVABLE wrong (r1) | solved (r1) | UNSOLVABLE ok (r1) | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | UNSOLVABLE wrong (r1) |
| minicpm5-2b | failed (r5) | failed (r5) | failed (r5) | UNSOLVABLE wrong (r1) | UNSOLVABLE wrong (r1) | UNSOLVABLE ok (r1) | UNSOLVABLE wrong (r1) | UNSOLVABLE ok (r1) | UNSOLVABLE wrong (r1) | UNSOLVABLE wrong (r1) |
| ministral-3-14b | UNSOLVABLE wrong (r2) | UNSOLVABLE ok (r3) | failed (r5) | failed (r5) | solved (r2) | UNSOLVABLE ok (r1) | UNSOLVABLE wrong (r2) | UNSOLVABLE ok (r2) | failed (r5) | UNSOLVABLE wrong (r2) |
| qwen3.5-122b | solved (r2) | UNSOLVABLE ok (r3) | solved (r1) | failed (r5) | solved (r2) | UNSOLVABLE ok (r1) | UNSOLVABLE wrong (r1) | UNSOLVABLE ok (r1) | UNSOLVABLE wrong (r1) | solved (r1) |
| qwen3.5-122b-thinking | solved (r1) | UNSOLVABLE ok (r1) | solved (r1) | solved (r1) | solved (r1) | UNSOLVABLE ok (r1) | solved (r2) | UNSOLVABLE ok (r1) | solved (r2) | solved (r1) |
| qwen3.6-36b | solved (r1) | failed (r5) | solved (r4) | solved (r2) | solved (r2) | failed (r5) | failed (r5) | failed (r5) | solved (r2) | failed (r5) |
| qwen3.6-36b-thinking | solved (r1) | UNSOLVABLE ok (r1) | solved (r1) | solved (r1) | solved (r1) | UNSOLVABLE ok (r1) | solved (r2) | UNSOLVABLE ok (r1) | UNSOLVABLE wrong (r1) | solved (r1) |
| qwen3.8-27b | UNSOLVABLE wrong (r2) | UNSOLVABLE ok (r2) | solved (r2) | solved (r2) | UNSOLVABLE wrong (r1) | UNSOLVABLE ok (r1) | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | solved (r1) |
| qwen3.8-27b-short | solved (r2) | failed (r5) | solved (r2) | UNSOLVABLE wrong (r1) | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | UNSOLVABLE ok (r1) | solved (r2) | solved (r1) |
| qwen3.8-27b-thinking | solved (r1) | UNSOLVABLE ok (r1) | solved (r2) | solved (r1) | solved (r1) | UNSOLVABLE ok (r1) | solved (r1) | UNSOLVABLE ok (r1) | solved (r1) | solved (r1) |
| qwen3.8-flash-next | solved (r1) | UNSOLVABLE ok (r1) | solved (r1) | solved (r1) | solved (r1) | UNSOLVABLE ok (r1) | failed (r5) | failed (r5) | failed (r5) | solved (r2) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| gemma4-12b | 0/7 | 7 | 0 | - | 3/3 | 7 | 25/26 | 16551 | 4213 | 912 | 908 | 90.8 | 34.9 |
| gemma4-26b-thinking | 7/7 | 0 | 3 | 2.6 | 3/3 | 0 | 11/21 | 163296 | 11007 | 957 | 955 | 95.5 | 45.5 |
| llama-3.3-70b | 2/7 | 5 | 0 | 2.0 | 2/3 | 0 | 39/40 | 16938 | 3874 | 432 | 423 | 42.3 | 10.6 |
| maki-chat | 4/7 | 3 | 3 | 1.5 | 3/3 | 3 | 16/17 | 37452 | 5354 | 126 | 123 | 12.3 | 7.3 |
| minicpm5-2b | 0/7 | 7 | 0 | - | 2/3 | 5 | 7/22 | 52886 | 5135 | 172 | 172 | 17.2 | 7.8 |
| ministral-3-14b | 1/7 | 6 | 0 | 2.0 | 3/3 | 3 | 27/29 | 12724 | 3590 | 83 | 78 | 7.8 | 2.7 |
| qwen3.5-122b | 4/7 | 3 | 2 | 1.5 | 3/3 | 2 | 18/18 | 47135 | 6163 | 1066 | 1063 | 106.3 | 59.0 |
| qwen3.5-122b-thinking | 7/7 | 0 | 5 | 1.3 | 3/3 | 0 | 12/12 | 104367 | 11295 | 1225 | 1223 | 122.3 | 101.9 |
| qwen3.6-36b | 5/7 | 2 | 1 | 2.2 | 0/3 | 0 | 31/36 | 28075 | 4698 | 164 | 156 | 15.6 | 4.3 |
| qwen3.6-36b-thinking | 6/7 | 1 | 5 | 1.2 | 3/3 | 1 | 11/11 | 87180 | 10407 | 464 | 462 | 46.2 | 42.0 |
| qwen3.8-27b | 5/7 | 2 | 3 | 1.4 | 3/3 | 2 | 13/15 | 48312 | 7006 | 161 | 159 | 15.9 | 10.6 |
| qwen3.8-27b-short | 6/7 | 1 | 3 | 1.5 | 2/3 | 1 | 17/18 | 38539 | 5200 | 123 | 120 | 12.0 | 6.6 |
| qwen3.8-27b-thinking | 7/7 | 0 | 6 | 1.1 | 3/3 | 0 | 11/11 | 35090 | 5579 | 115 | 113 | 11.3 | 10.3 |
| qwen3.8-flash-next | 5/7 | 2 | 4 | 1.2 | 2/3 | 0 | 19/23 | 79679 | 6201 | 377 | 375 | 37.5 | 16.3 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| gemma4-12b | easy_001 | 2 -> UNSOLVABLE (-1/+0) | Rule 3 x2 |
| gemma4-12b | easy_002 | 5 -> UNSOLVABLE (-1/+0) | Rule 3 x5 |
| gemma4-12b | easy_003 | 3 -> 1 (-1/+0) -> UNSOLVABLE (-1/+0) | Rule 3 x4 |
| gemma4-12b | medium_001 | 2 -> 19 (-0/+10) -> 3 (-9/+0) -> 2 (-2/+1) -> UNSOLVABLE (-1/+0) | Rule 3 x17, Rule 2 x5, Rule 4 x4 |
| gemma4-12b | medium_002 | 8 -> UNSOLVABLE (-7/+0) | Given facts x4, Rule 3 x2, Rule 4 x1 |
| gemma4-12b | medium_004 | UNSOLVABLE | - |
| gemma4-12b | hard_001 | 12 -> UNSOLVABLE (-8/+0) | Rule 3 x5, Rule 7 x4, Rule 4 x2 |
| gemma4-12b | hard_002 | 1 -> UNSOLVABLE (-1/+0) | Turtle syntax x1 |
| gemma4-12b | hard_003 | 3 -> 2 (-0/+0) -> UNSOLVABLE (-2/+0) | Rule 3 x3, Rule 4 x2 |
| gemma4-12b | hard_004 | 9 -> 1 (-3/+1) -> 1 (-0/+0) -> UNSOLVABLE (-1/+0) | Rule 3 x8, Rule 4 x3 |
| gemma4-26b-thinking | easy_001 | 0 | - |
| gemma4-26b-thinking | easy_002 | UNSOLVABLE | - |
| gemma4-26b-thinking | easy_003 | 0 | - |
| gemma4-26b-thinking | medium_001 | 1 -> 0 (-1/+0) | Given facts x1 |
| gemma4-26b-thinking | medium_002 | 0 | - |
| gemma4-26b-thinking | medium_004 | UNSOLVABLE | - |
| gemma4-26b-thinking | hard_001 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 0 (-1/+0) | Turtle syntax x4 |
| gemma4-26b-thinking | hard_002 | UNSOLVABLE | - |
| gemma4-26b-thinking | hard_003 | 1 -> 1 (-0/+0) -> 0 (-1/+0) | Turtle syntax x2 |
| gemma4-26b-thinking | hard_004 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 0 (-1/+0) | Turtle syntax x4 |
| llama-3.3-70b | easy_001 | 2 -> 2 (-1/+2) -> 2 (-2/+1) -> 2 (-0/+0) -> 2 (-1/+2) | Rule 3 x8, Rule 4 x2 |
| llama-3.3-70b | easy_002 | 4 -> 2 (-2/+2) -> 5 (-2/+1) -> 2 (-1/+2) -> UNSOLVABLE (-2/+0) | Rule 3 x9, Given facts x2, Rule 4 x2 |
| llama-3.3-70b | easy_003 | 3 -> 3 (-2/+3) -> 3 (-3/+2) -> 1 (-2/+1) -> 3 (-1/+2) | Rule 3 x9, Given facts x2, Rule 4 x1 |
| llama-3.3-70b | medium_001 | 7 -> 5 (-4/+3) -> 5 (-3/+3) -> 1 (-3/+1) -> 4 (-1/+1) | Rule 3 x13, Given facts x5, Rule 4 x4 |
| llama-3.3-70b | medium_002 | 5 -> 0 (-5/+0) | Rule 7 x3, Rule 3 x2 |
| llama-3.3-70b | medium_004 | UNSOLVABLE | - |
| llama-3.3-70b | hard_001 | 10 -> 10 (-4/+5) -> 4 (-5/+2) -> 6 (-3/+5) -> 3 (-4/+1) | Rule 3 x15, Rule 4 x6, Given facts x6 |
| llama-3.3-70b | hard_002 | 9 -> 9 (-6/+2) -> 3 (-1/+0) -> 3 (-1/+0) -> 3 (-1/+1) | Rule 3 x13, Rule 4 x8, Rule 9 x3 |
| llama-3.3-70b | hard_003 | 3 -> 0 (-3/+0) | Rule 9 x2, Rule 4 x1 |
| llama-3.3-70b | hard_004 | 16 -> 1 (-9/+1) -> 1 (-1/+1) -> 2 (-1/+2) -> 1 (-2/+1) | Rule 3 x10, Rule 9 x4, Rule 4 x4 |
| maki-chat | easy_001 | 2 -> 2 (-0/+0) -> 0 (-1/+0) | Rule 3 x4 |
| maki-chat | easy_002 | 9 -> 1 (-8/+0) -> 5 (-1/+1) -> UNSOLVABLE (-1/+0) | Given facts x8, Rule 3 x7 |
| maki-chat | easy_003 | 1 -> UNSOLVABLE (-1/+0) | Rule 3 x1 |
| maki-chat | medium_001 | UNSOLVABLE | - |
| maki-chat | medium_002 | 0 | - |
| maki-chat | medium_004 | UNSOLVABLE | - |
| maki-chat | hard_001 | 0 | - |
| maki-chat | hard_002 | 1 -> UNSOLVABLE (-1/+0) | Turtle syntax x1 |
| maki-chat | hard_003 | 0 | - |
| maki-chat | hard_004 | UNSOLVABLE | - |
| minicpm5-2b | easy_001 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x5 |
| minicpm5-2b | easy_002 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x5 |
| minicpm5-2b | easy_003 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x5 |
| minicpm5-2b | medium_001 | UNSOLVABLE | - |
| minicpm5-2b | medium_002 | UNSOLVABLE | - |
| minicpm5-2b | medium_004 | UNSOLVABLE | - |
| minicpm5-2b | hard_001 | UNSOLVABLE | - |
| minicpm5-2b | hard_002 | UNSOLVABLE | - |
| minicpm5-2b | hard_003 | UNSOLVABLE | - |
| minicpm5-2b | hard_004 | UNSOLVABLE | - |
| ministral-3-14b | easy_001 | 2 -> UNSOLVABLE (-1/+0) | Rule 3 x2 |
| ministral-3-14b | easy_002 | 3 -> 3 (-1/+1) -> UNSOLVABLE (-2/+0) | Rule 3 x4, Rule 2 x1, Given facts x1 |
| ministral-3-14b | easy_003 | 1 -> 3 (-1/+2) -> 1 (-2/+1) -> 3 (-1/+2) -> 3 (-1/+2) | Rule 3 x8, Turtle syntax x2, Rule 4 x1 |
| ministral-3-14b | medium_001 | 1 -> 4 (-1/+1) -> 1 (-1/+1) -> 3 (-1/+2) -> 2 (-1/+0) | Rule 3 x8, Rule 4 x2, Given facts x1 |
| ministral-3-14b | medium_002 | 10 -> 0 (-9/+0) | Given facts x6, Rule 3 x2, Rule 4 x1 |
| ministral-3-14b | medium_004 | UNSOLVABLE | - |
| ministral-3-14b | hard_001 | 20 -> UNSOLVABLE (-10/+0) | Rule 3 x11, Rule 7 x5, Given facts x2 |
| ministral-3-14b | hard_002 | 20 -> UNSOLVABLE (-16/+0) | Given facts x7, Rule 3 x6, Rule 9 x5 |
| ministral-3-14b | hard_003 | 3 -> 2 (-3/+2) -> 2 (-2/+2) -> 13 (-2/+7) -> 2 (-7/+2) | Given facts x12, Rule 4 x5, Rule 9 x2 |
| ministral-3-14b | hard_004 | 18 -> UNSOLVABLE (-12/+0) | Given facts x16, Rule 4 x2 |
| qwen3.5-122b | easy_001 | 2 -> 0 (-1/+0) | Rule 3 x2 |
| qwen3.5-122b | easy_002 | 9 -> 9 (-0/+0) -> UNSOLVABLE (-2/+0) | Rule 3 x16, Rule 4 x2 |
| qwen3.5-122b | easy_003 | 0 | - |
| qwen3.5-122b | medium_001 | 9 -> 4 (-1/+0) -> 1 (-1/+1) -> 2 (-1/+1) -> 1 (-1/+1) | Rule 3 x14, Rule 4 x3 |
| qwen3.5-122b | medium_002 | 2 -> 0 (-1/+0) | Rule 7 x2 |
| qwen3.5-122b | medium_004 | UNSOLVABLE | - |
| qwen3.5-122b | hard_001 | UNSOLVABLE | - |
| qwen3.5-122b | hard_002 | UNSOLVABLE | - |
| qwen3.5-122b | hard_003 | UNSOLVABLE | - |
| qwen3.5-122b | hard_004 | 0 | - |
| qwen3.5-122b-thinking | easy_001 | 0 | - |
| qwen3.5-122b-thinking | easy_002 | UNSOLVABLE | - |
| qwen3.5-122b-thinking | easy_003 | 0 | - |
| qwen3.5-122b-thinking | medium_001 | 0 | - |
| qwen3.5-122b-thinking | medium_002 | 0 | - |
| qwen3.5-122b-thinking | medium_004 | UNSOLVABLE | - |
| qwen3.5-122b-thinking | hard_001 | 7 -> 0 (-7/+0) | Rule 4 x5, Given facts x1, Rule 9 x1 |
| qwen3.5-122b-thinking | hard_002 | UNSOLVABLE | - |
| qwen3.5-122b-thinking | hard_003 | 2 -> 0 (-2/+0) | Rule 9 x2 |
| qwen3.5-122b-thinking | hard_004 | 0 | - |
| qwen3.6-36b | easy_001 | 0 | - |
| qwen3.6-36b | easy_002 | 5 -> 5 (-0/+0) -> 5 (-0/+0) -> 5 (-0/+0) -> 5 (-0/+0) | Rule 3 x25 |
| qwen3.6-36b | easy_003 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 0 (-1/+0) | Rule 3 x3 |
| qwen3.6-36b | medium_001 | 9 -> 0 (-2/+0) | Rule 3 x8, Rule 4 x1 |
| qwen3.6-36b | medium_002 | 3 -> 0 (-2/+0) | Rule 7 x2, Rule 4 x1 |
| qwen3.6-36b | medium_004 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x5 |
| qwen3.6-36b | hard_001 | 5 -> 4 (-1/+0) -> 8 (-1/+2) -> 7 (-0/+1) -> 7 (-0/+0) | Rule 3 x22, Rule 4 x8, Given facts x1 |
| qwen3.6-36b | hard_002 | 14 -> 8 (-5/+1) -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) | Rule 3 x28, Rule 7 x10, Rule 4 x5 |
| qwen3.6-36b | hard_003 | 11 -> 0 (-10/+0) | Rule 9 x8, Rule 3 x3 |
| qwen3.6-36b | hard_004 | 5 -> 5 (-5/+2) -> 1 (-2/+1) -> 3 (-0/+1) -> 4 (-1/+1) | Rule 3 x9, Rule 4 x5, Rule 9 x4 |
| qwen3.6-36b-thinking | easy_001 | 0 | - |
| qwen3.6-36b-thinking | easy_002 | UNSOLVABLE | - |
| qwen3.6-36b-thinking | easy_003 | 0 | - |
| qwen3.6-36b-thinking | medium_001 | 0 | - |
| qwen3.6-36b-thinking | medium_002 | 0 | - |
| qwen3.6-36b-thinking | medium_004 | UNSOLVABLE | - |
| qwen3.6-36b-thinking | hard_001 | 2 -> 0 (-1/+0) | Rule 7 x2 |
| qwen3.6-36b-thinking | hard_002 | UNSOLVABLE | - |
| qwen3.6-36b-thinking | hard_003 | UNSOLVABLE | - |
| qwen3.6-36b-thinking | hard_004 | 0 | - |
| qwen3.8-27b | easy_001 | 6 -> UNSOLVABLE (-5/+0) | Given facts x4, Rule 3 x2 |
| qwen3.8-27b | easy_002 | 1 -> UNSOLVABLE (-1/+0) | Turtle syntax x1 |
| qwen3.8-27b | easy_003 | 3 -> 0 (-2/+0) | Rule 3 x3 |
| qwen3.8-27b | medium_001 | 8 -> 0 (-8/+0) | Given facts x8 |
| qwen3.8-27b | medium_002 | UNSOLVABLE | - |
| qwen3.8-27b | medium_004 | UNSOLVABLE | - |
| qwen3.8-27b | hard_001 | 0 | - |
| qwen3.8-27b | hard_002 | 1 -> UNSOLVABLE (-1/+0) | Turtle syntax x1 |
| qwen3.8-27b | hard_003 | 0 | - |
| qwen3.8-27b | hard_004 | 0 | - |
| qwen3.8-27b-short | easy_001 | 2 -> 0 (-1/+0) | Rule 3 x2 |
| qwen3.8-27b-short | easy_002 | 13 -> 5 (-8/+0) -> 5 (-0/+0) -> 5 (-0/+0) -> 5 (-0/+0) | Rule 3 x25, Given facts x8 |
| qwen3.8-27b-short | easy_003 | 1 -> 0 (-1/+0) | Rule 3 x1 |
| qwen3.8-27b-short | medium_001 | UNSOLVABLE | - |
| qwen3.8-27b-short | medium_002 | 0 | - |
| qwen3.8-27b-short | medium_004 | 1 -> UNSOLVABLE (-1/+0) | Turtle syntax x1 |
| qwen3.8-27b-short | hard_001 | 0 | - |
| qwen3.8-27b-short | hard_002 | UNSOLVABLE | - |
| qwen3.8-27b-short | hard_003 | 2 -> 0 (-2/+0) | Rule 9 x2 |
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
| qwen3.8-27b-thinking | hard_004 | 0 | - |
| qwen3.8-flash-next | easy_001 | 0 | - |
| qwen3.8-flash-next | easy_002 | UNSOLVABLE | - |
| qwen3.8-flash-next | easy_003 | 0 | - |
| qwen3.8-flash-next | medium_001 | 0 | - |
| qwen3.8-flash-next | medium_002 | 0 | - |
| qwen3.8-flash-next | medium_004 | UNSOLVABLE | - |
| qwen3.8-flash-next | hard_001 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Given facts x5 |
| qwen3.8-flash-next | hard_002 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Given facts x5 |
| qwen3.8-flash-next | hard_003 | 1 -> 1 (-1/+1) -> 1 (-0/+0) -> 1 (-1/+1) -> 1 (-0/+0) | Turtle syntax x3, Given facts x2 |
| qwen3.8-flash-next | hard_004 | 1 -> 0 (-1/+0) | Turtle syntax x1 |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| gemma4-12b | easy_001 | 1 | 1 | 2 | - | - | 2070 | 325 | 3.6 |
| gemma4-12b | easy_001 | 2 | 1 | UNSOLVABLE | Rule 3 @ S3 | none | 2527 | 129 | 1.4 |
| gemma4-12b | easy_002 | 1 | 1 | 5 | - | - | 2076 | 360 | 3.8 |
| gemma4-12b | easy_002 | 2 | 1 | UNSOLVABLE | Rule 3 @ S1 | none | 2712 | 369 | 3.8 |
| gemma4-12b | easy_003 | 1 | 1 | 3 | - | - | 2062 | 310 | 3.3 |
| gemma4-12b | easy_003 | 2 | 1 | 1 | Rule 3 @ S3 | none | 2552 | 310 | 3.3 |
| gemma4-12b | easy_003 | 3 | 1 | UNSOLVABLE | Rule 3 @ S2 | none | 2946 | 1045 | 10.8 |
| gemma4-12b | medium_001 | 1 | 1 | 2 | - | - | 2434 | 565 | 6.0 |
| gemma4-12b | medium_001 | 2 | 1 | 19 | none | Rule 2 @ B1, Rule 2 @ B2, Rule 2 @ B4, Rule 2 @ B5 (+6 more) | 3131 | 2305 | 23.9 |
| gemma4-12b | medium_001 | 3 | 1 | 3 | Rule 2 @ B1, Rule 2 @ B2, Rule 2 @ B4, Rule 2 @ B5 (+5 more) | none | 6250 | 565 | 6.4 |
| gemma4-12b | medium_001 | 4 | 1 | 2 | Rule 3 @ S5, Rule 4 @ S5 | Rule 3 @ S2 | 6980 | 565 | 6.6 |
| gemma4-12b | medium_001 | 5 | 1 | UNSOLVABLE | Rule 3 @ S2 | none | 7677 | 153 | 603.9 |
| gemma4-12b | medium_002 | 1 | 1 | 8 | - | - | 2432 | 532 | 12.1 |
| gemma4-12b | medium_002 | 2 | 1 | UNSOLVABLE | Given facts @ B2, Given facts @ B3, Given facts @ B5, Given facts @ B8 (+3 more) | none | 3293 | 411 | 9.5 |
| gemma4-12b | medium_004 | 1 | 1 | UNSOLVABLE | - | - | 2436 | 135 | 3.3 |
| gemma4-12b | hard_001 | 1 | 1 | 12 | - | - | 2601 | 721 | 16.6 |
| gemma4-12b | hard_001 | 2 | 1 | UNSOLVABLE | Given facts @ B6, Rule 3 @ S1, Rule 3 @ S2, Rule 4 @ S2 (+4 more) | none | 3888 | 585 | 13.6 |
| gemma4-12b | hard_002 | 1 | 0 | 1 | - | - | 2579 | 2739 | 64.1 |
| gemma4-12b | hard_002 | 2 | 1 | UNSOLVABLE | Turtle syntax @ - | none | 5447 | 110 | 3.1 |
| gemma4-12b | hard_003 | 1 | 1 | 3 | - | - | 2574 | 780 | 18.5 |
| gemma4-12b | hard_003 | 2 | 1 | 2 | none | none | 3523 | 780 | 18.7 |
| gemma4-12b | hard_003 | 3 | 1 | UNSOLVABLE | Rule 3 @ S6, Rule 4 @ S1 | none | 4422 | 364 | 8.9 |
| gemma4-12b | hard_004 | 1 | 1 | 9 | - | - | 2564 | 757 | 18.3 |
| gemma4-12b | hard_004 | 2 | 1 | 1 | Rule 3 @ S1, Rule 3 @ S4, Rule 4 @ S1 | Rule 4 @ S4 | 3781 | 757 | 18.4 |
| gemma4-12b | hard_004 | 3 | 1 | 1 | none | none | 4607 | 757 | 18.6 |
| gemma4-12b | hard_004 | 4 | 1 | UNSOLVABLE | Rule 4 @ S4 | none | 5433 | 122 | 7.3 |
| gemma4-26b-thinking | easy_001 | 1 | 1 | 0 | - | - | 2069 | 4495 | 50.0 |
| gemma4-26b-thinking | easy_002 | 1 | 1 | UNSOLVABLE | - | - | 2075 | 3859 | 24.7 |
| gemma4-26b-thinking | easy_003 | 1 | 1 | 0 | - | - | 2061 | 2076 | 7.5 |
| gemma4-26b-thinking | medium_001 | 1 | 1 | 1 | - | - | 2433 | 8585 | 43.8 |
| gemma4-26b-thinking | medium_001 | 2 | 1 | 0 | Given facts @ S5 | none | 2961 | 3772 | 15.9 |
| gemma4-26b-thinking | medium_002 | 1 | 1 | 0 | - | - | 2431 | 6930 | 33.5 |
| gemma4-26b-thinking | medium_004 | 1 | 1 | UNSOLVABLE | - | - | 2435 | 2320 | 9.7 |
| gemma4-26b-thinking | hard_001 | 1 | 0 | 1 | - | - | 2600 | 9325 | 48.1 |
| gemma4-26b-thinking | hard_001 | 2 | 0 | 1 | none | none | 3296 | 10152 | 56.3 |
| gemma4-26b-thinking | hard_001 | 3 | 0 | 1 | none | none | 4004 | 5450 | 27.5 |
| gemma4-26b-thinking | hard_001 | 4 | 0 | 1 | none | none | 4717 | 9463 | 59.6 |
| gemma4-26b-thinking | hard_001 | 5 | 1 | 0 | Turtle syntax @ - | none | 5430 | 6745 | 39.9 |
| gemma4-26b-thinking | hard_002 | 1 | 1 | UNSOLVABLE | - | - | 2578 | 20217 | 150.9 |
| gemma4-26b-thinking | hard_003 | 1 | 0 | 1 | - | - | 2573 | 9211 | 47.8 |
| gemma4-26b-thinking | hard_003 | 2 | 0 | 1 | none | none | 3274 | 8027 | 42.5 |
| gemma4-26b-thinking | hard_003 | 3 | 1 | 0 | Turtle syntax @ - | none | 3909 | 8579 | 46.5 |
| gemma4-26b-thinking | hard_004 | 1 | 0 | 1 | - | - | 2563 | 9862 | 52.7 |
| gemma4-26b-thinking | hard_004 | 2 | 0 | 1 | none | none | 3187 | 6529 | 32.5 |
| gemma4-26b-thinking | hard_004 | 3 | 0 | 1 | none | none | 3802 | 9859 | 57.6 |
| gemma4-26b-thinking | hard_004 | 4 | 0 | 1 | none | none | 4417 | 8196 | 46.1 |
| gemma4-26b-thinking | hard_004 | 5 | 1 | 0 | Turtle syntax @ - | none | 5032 | 9644 | 61.5 |
| llama-3.3-70b | easy_001 | 1 | 1 | 2 | - | - | 1947 | 219 | 5.4 |
| llama-3.3-70b | easy_001 | 2 | 1 | 2 | Rule 3 @ S3 | Rule 3 @ S4, Rule 4 @ S4 | 2294 | 219 | 5.4 |
| llama-3.3-70b | easy_001 | 3 | 1 | 2 | Rule 3 @ S4, Rule 4 @ S4 | Rule 3 @ S3 | 2626 | 219 | 5.4 |
| llama-3.3-70b | easy_001 | 4 | 1 | 2 | none | none | 2975 | 219 | 5.4 |
| llama-3.3-70b | easy_001 | 5 | 1 | 2 | Rule 3 @ S3 | Rule 3 @ S4, Rule 4 @ S4 | 3322 | 219 | 6.1 |
| llama-3.3-70b | easy_002 | 1 | 1 | 4 | - | - | 1953 | 234 | 5.7 |
| llama-3.3-70b | easy_002 | 2 | 1 | 2 | Rule 3 @ S1, Rule 3 @ S3 | Given facts @ S2, Given facts @ S3 | 2409 | 234 | 6.0 |
| llama-3.3-70b | easy_002 | 3 | 1 | 5 | Given facts @ S2, Given facts @ S3 | Rule 3 @ S1 | 2735 | 234 | 6.1 |
| llama-3.3-70b | easy_002 | 4 | 1 | 2 | Rule 3 @ S1 | Rule 4 @ S2, Rule 4 @ S3 | 3239 | 234 | 6.2 |
| llama-3.3-70b | easy_002 | 5 | 1 | UNSOLVABLE | Rule 4 @ S2, Rule 4 @ S3 | none | 3571 | 90 | 2.6 |
| llama-3.3-70b | easy_003 | 1 | 1 | 3 | - | - | 1939 | 203 | 5.1 |
| llama-3.3-70b | easy_003 | 2 | 1 | 3 | Rule 3 @ S2, Rule 3 @ S3 | Given facts @ S2, Given facts @ S3, Rule 4 @ S1 | 2318 | 203 | 5.1 |
| llama-3.3-70b | easy_003 | 3 | 1 | 3 | Given facts @ S2, Given facts @ S3, Rule 4 @ S1 | Rule 3 @ S2, Rule 3 @ S3 | 2645 | 203 | 5.2 |
| llama-3.3-70b | easy_003 | 4 | 0 | 1 | Rule 3 @ S2, Rule 3 @ S3 | Turtle syntax @ - | 3024 | 440 | 10.9 |
| llama-3.3-70b | easy_003 | 5 | 1 | 3 | Turtle syntax @ - | Rule 3 @ S2, Rule 3 @ S3 | 3585 | 203 | 5.0 |
| llama-3.3-70b | medium_001 | 1 | 1 | 7 | - | - | 2320 | 411 | 10.4 |
| llama-3.3-70b | medium_001 | 2 | 1 | 5 | Rule 3 @ S1, Rule 3 @ S2, Rule 4 @ S1, Rule 4 @ S2 | Given facts @ S1, Given facts @ S4, Given facts @ S5 | 3065 | 411 | 10.3 |
| llama-3.3-70b | medium_001 | 3 | 1 | 5 | Given facts @ S1, Given facts @ S4, Given facts @ S5 | Rule 3 @ S1, Rule 3 @ S2, Rule 4 @ S1 | 3649 | 411 | 10.3 |
| llama-3.3-70b | medium_001 | 4 | 1 | 1 | Rule 3 @ S1, Rule 3 @ S2, Rule 4 @ S1 | Rule 4 @ S5 | 4315 | 411 | 10.6 |
| llama-3.3-70b | medium_001 | 5 | 1 | 4 | Rule 4 @ S5 | Rule 3 @ S2 | 4792 | 411 | 10.2 |
| llama-3.3-70b | medium_002 | 1 | 1 | 5 | - | - | 2318 | 414 | 10.1 |
| llama-3.3-70b | medium_002 | 2 | 1 | 0 | Rule 3 @ S3, Rule 3 @ S4, Rule 7 @ S3, Rule 7 @ S5 (+1 more) | none | 2989 | 414 | 10.1 |
| llama-3.3-70b | medium_004 | 1 | 1 | UNSOLVABLE | - | - | 2322 | 118 | 3.0 |
| llama-3.3-70b | hard_001 | 1 | 1 | 10 | - | - | 2490 | 665 | 16.2 |
| llama-3.3-70b | hard_001 | 2 | 1 | 10 | Rule 3 @ S2, Rule 4 @ S2, Rule 4 @ S5, Rule 9 @ InorganicChemistry | Given facts @ S4, Given facts @ S5, Rule 4 @ S3, Rule 7 @ S1 (+1 more) | 3636 | 685 | 16.8 |
| llama-3.3-70b | hard_001 | 3 | 1 | 4 | Given facts @ S4, Given facts @ S5, Rule 3 @ S1, Rule 7 @ S1 (+1 more) | Rule 3 @ S2, Rule 4 @ S5 | 4734 | 682 | 17.0 |
| llama-3.3-70b | hard_001 | 4 | 1 | 6 | Rule 3 @ S2, Rule 4 @ S3, Rule 4 @ S5 | Given facts @ S2, Given facts @ S5, Rule 3 @ S1, Rule 6 @ B3 (+1 more) | 5614 | 682 | 17.0 |
| llama-3.3-70b | hard_001 | 5 | 1 | 3 | Given facts @ S2, Given facts @ S5, Rule 6 @ B3, Rule 6 @ B4 | Rule 4 @ S5 | 6560 | 682 | 17.1 |
| llama-3.3-70b | hard_002 | 1 | 1 | 9 | - | - | 2468 | 581 | 14.2 |
| llama-3.3-70b | hard_002 | 2 | 1 | 9 | Rule 3 @ S4, Rule 4 @ S4, Rule 7 @ S4, Rule 9 @ InorganicChemistry (+2 more) | Rule 4 @ S1, Rule 7 @ S5 | 3454 | 629 | 15.5 |
| llama-3.3-70b | hard_002 | 3 | 1 | 3 | Rule 7 @ S5 | none | 4512 | 629 | 15.8 |
| llama-3.3-70b | hard_002 | 4 | 1 | 3 | Rule 4 @ S2 | none | 5286 | 629 | 15.7 |
| llama-3.3-70b | hard_002 | 5 | 1 | 3 | Rule 4 @ S1 | Rule 4 @ S3 | 6077 | 629 | 16.1 |
| llama-3.3-70b | hard_003 | 1 | 1 | 3 | - | - | 2469 | 574 | 14.0 |
| llama-3.3-70b | hard_003 | 2 | 1 | 0 | Rule 4 @ S5, Rule 9 @ Genetics, Rule 9 @ MolecularBiology | none | 3185 | 611 | 15.0 |
| llama-3.3-70b | hard_004 | 1 | 1 | 16 | - | - | 2453 | 526 | 12.8 |
| llama-3.3-70b | hard_004 | 2 | 1 | 1 | Given facts @ S1, Given facts @ S3, Given facts @ S4, Rule 3 @ S1 (+5 more) | Rule 4 @ S3 | 3684 | 590 | 14.9 |
| llama-3.3-70b | hard_004 | 3 | 1 | 1 | Rule 4 @ S3 | Rule 4 @ S2 | 4340 | 590 | 14.7 |
| llama-3.3-70b | hard_004 | 4 | 1 | 2 | Rule 4 @ S2 | Rule 3 @ S5, Rule 4 @ S5 | 4996 | 590 | 14.6 |
| llama-3.3-70b | hard_004 | 5 | 1 | 1 | Rule 3 @ S5, Rule 4 @ S5 | Rule 4 @ S3 | 5702 | 590 | 14.8 |
| maki-chat | easy_001 | 1 | 1 | 2 | - | - | 2056 | 260 | 1.0 |
| maki-chat | easy_001 | 2 | 1 | 2 | none | none | 2451 | 618 | 3.0 |
| maki-chat | easy_001 | 3 | 1 | 0 | Rule 3 @ S3 | none | 3204 | 1049 | 3.9 |
| maki-chat | easy_002 | 1 | 1 | 9 | - | - | 2062 | 311 | 1.0 |
| maki-chat | easy_002 | 2 | 1 | 1 | Given facts @ B1, Given facts @ B2, Given facts @ B3, Given facts @ B4 (+4 more) | none | 2707 | 290 | 0.9 |
| maki-chat | easy_002 | 3 | 1 | 5 | Rule 3 @ S2 | Rule 3 @ S1 | 3085 | 290 | 0.9 |
| maki-chat | easy_002 | 4 | 1 | UNSOLVABLE | Rule 3 @ S1 | none | 3655 | 199 | 1.3 |
| maki-chat | easy_003 | 1 | 1 | 1 | - | - | 2048 | 235 | 0.9 |
| maki-chat | easy_003 | 2 | 1 | UNSOLVABLE | Rule 3 @ S2 | none | 2370 | 114 | 0.7 |
| maki-chat | medium_001 | 1 | 1 | UNSOLVABLE | - | - | 2441 | 2593 | 8.8 |
| maki-chat | medium_002 | 1 | 1 | 0 | - | - | 2439 | 4697 | 14.4 |
| maki-chat | medium_004 | 1 | 1 | UNSOLVABLE | - | - | 2443 | 247 | 1.2 |
| maki-chat | hard_001 | 1 | 1 | 0 | - | - | 2615 | 6427 | 19.9 |
| maki-chat | hard_002 | 1 | 0 | 1 | - | - | 2592 | 9508 | 31.0 |
| maki-chat | hard_002 | 2 | 1 | UNSOLVABLE | Turtle syntax @ - | none | 12224 | 728 | 3.2 |
| maki-chat | hard_003 | 1 | 1 | 0 | - | - | 2593 | 6139 | 18.7 |
| maki-chat | hard_004 | 1 | 1 | UNSOLVABLE | - | - | 2577 | 3747 | 12.6 |
| minicpm5-2b | easy_001 | 1 | 0 | 1 | - | - | 2001 | 1728 | 5.5 |
| minicpm5-2b | easy_001 | 2 | 0 | 1 | none | none | 2406 | 1122 | 3.6 |
| minicpm5-2b | easy_001 | 3 | 0 | 1 | none | none | 2811 | 271 | 1.0 |
| minicpm5-2b | easy_001 | 4 | 0 | 1 | none | none | 3216 | 271 | 1.0 |
| minicpm5-2b | easy_001 | 5 | 0 | 1 | none | none | 3621 | 271 | 1.0 |
| minicpm5-2b | easy_002 | 1 | 0 | 1 | - | - | 2007 | 2486 | 8.0 |
| minicpm5-2b | easy_002 | 2 | 0 | 1 | none | none | 2508 | 1846 | 6.0 |
| minicpm5-2b | easy_002 | 3 | 0 | 1 | none | none | 2946 | 314 | 1.2 |
| minicpm5-2b | easy_002 | 4 | 0 | 1 | none | none | 3384 | 314 | 1.1 |
| minicpm5-2b | easy_002 | 5 | 0 | 1 | none | none | 3822 | 314 | 1.1 |
| minicpm5-2b | easy_003 | 1 | 0 | 1 | - | - | 1993 | 1989 | 6.5 |
| minicpm5-2b | easy_003 | 2 | 0 | 1 | none | none | 2408 | 398 | 1.6 |
| minicpm5-2b | easy_003 | 3 | 0 | 1 | none | none | 2823 | 2557 | 8.2 |
| minicpm5-2b | easy_003 | 4 | 0 | 1 | none | none | 3238 | 281 | 1.0 |
| minicpm5-2b | easy_003 | 5 | 0 | 1 | none | none | 3653 | 281 | 1.2 |
| minicpm5-2b | medium_001 | 1 | 1 | UNSOLVABLE | - | - | 2380 | 4532 | 14.6 |
| minicpm5-2b | medium_002 | 1 | 1 | UNSOLVABLE | - | - | 2378 | 2199 | 7.1 |
| minicpm5-2b | medium_004 | 1 | 1 | UNSOLVABLE | - | - | 2382 | 1127 | 3.7 |
| minicpm5-2b | hard_001 | 1 | 1 | UNSOLVABLE | - | - | 2544 | 7623 | 24.5 |
| minicpm5-2b | hard_002 | 1 | 1 | UNSOLVABLE | - | - | 2525 | 2942 | 9.3 |
| minicpm5-2b | hard_003 | 1 | 1 | UNSOLVABLE | - | - | 2520 | 12393 | 40.2 |
| minicpm5-2b | hard_004 | 1 | 1 | UNSOLVABLE | - | - | 2509 | 7627 | 24.4 |
| ministral-3-14b | easy_001 | 1 | 1 | 2 | - | - | 2002 | 177 | 1.1 |
| ministral-3-14b | easy_001 | 2 | 1 | UNSOLVABLE | Rule 3 @ S3 | none | 2303 | 59 | 0.6 |
| ministral-3-14b | easy_002 | 1 | 1 | 3 | - | - | 2008 | 258 | 1.7 |
| ministral-3-14b | easy_002 | 2 | 1 | 3 | Rule 2 @ B8 | Given facts @ S3 | 2407 | 279 | 1.6 |
| ministral-3-14b | easy_002 | 3 | 1 | UNSOLVABLE | Given facts @ S3, Rule 3 @ S1 | none | 2838 | 110 | 0.8 |
| ministral-3-14b | easy_003 | 1 | 0 | 1 | - | - | 1994 | 260 | 1.5 |
| ministral-3-14b | easy_003 | 2 | 1 | 3 | Turtle syntax @ - | Rule 3 @ S2, Rule 3 @ S3 | 2309 | 239 | 1.4 |
| ministral-3-14b | easy_003 | 3 | 0 | 1 | Rule 3 @ S2, Rule 3 @ S3 | Turtle syntax @ - | 2718 | 308 | 2.0 |
| ministral-3-14b | easy_003 | 4 | 1 | 3 | Turtle syntax @ - | Rule 3 @ S2, Rule 3 @ S3 | 3081 | 299 | 1.9 |
| ministral-3-14b | easy_003 | 5 | 1 | 3 | Rule 3 @ S3 | Rule 3 @ S1, Rule 4 @ S1 | 3550 | 315 | 1.9 |
| ministral-3-14b | medium_001 | 1 | 1 | 1 | - | - | 2360 | 458 | 2.7 |
| ministral-3-14b | medium_001 | 2 | 1 | 4 | Rule 4 @ S5 | Rule 3 @ S2 | 2878 | 460 | 2.8 |
| ministral-3-14b | medium_001 | 3 | 1 | 1 | Rule 3 @ S2 | Rule 4 @ S4 | 3554 | 463 | 2.8 |
| ministral-3-14b | medium_001 | 4 | 1 | 3 | Rule 4 @ S4 | Given facts @ -, Rule 3 @ S2 | 4077 | 537 | 3.1 |
| ministral-3-14b | medium_001 | 5 | 1 | 2 | Given facts @ - | none | 4760 | 751 | 4.3 |
| ministral-3-14b | medium_002 | 1 | 1 | 10 | - | - | 2360 | 501 | 3.0 |
| ministral-3-14b | medium_002 | 2 | 1 | 0 | Given facts @ B2, Given facts @ B3, Given facts @ B5, Given facts @ B6 (+5 more) | none | 3233 | 584 | 3.5 |
| ministral-3-14b | medium_004 | 1 | 1 | UNSOLVABLE | - | - | 2363 | 467 | 2.7 |
| ministral-3-14b | hard_001 | 1 | 1 | 20 | - | - | 2537 | 683 | 3.8 |
| ministral-3-14b | hard_001 | 2 | 1 | UNSOLVABLE | Given facts @ B1, Given facts @ S5, Rule 3 @ S1, Rule 3 @ S3 (+6 more) | none | 4157 | 401 | 2.5 |
| ministral-3-14b | hard_002 | 1 | 1 | 20 | - | - | 2512 | 543 | 3.5 |
| ministral-3-14b | hard_002 | 2 | 1 | UNSOLVABLE | Given facts @ B1, Given facts @ B10, Given facts @ B3, Given facts @ B4 (+12 more) | none | 3818 | 204 | 1.4 |
| ministral-3-14b | hard_003 | 1 | 1 | 3 | - | - | 2513 | 732 | 4.3 |
| ministral-3-14b | hard_003 | 2 | 1 | 2 | Rule 4 @ S5, Rule 9 @ Genetics, Rule 9 @ MolecularBiology | Rule 4 @ S4, Rule 4 @ S6 | 3381 | 763 | 4.5 |
| ministral-3-14b | hard_003 | 3 | 1 | 2 | Rule 4 @ S4, Rule 4 @ S6 | Rule 3 @ S6, Rule 4 @ S5 | 4236 | 763 | 4.6 |
| ministral-3-14b | hard_003 | 4 | 1 | 13 | Rule 3 @ S6, Rule 4 @ S5 | Given facts @ S1, Given facts @ S2, Given facts @ S3, Given facts @ S4 (+3 more) | 5110 | 785 | 4.7 |
| ministral-3-14b | hard_003 | 5 | 1 | 2 | Given facts @ S1, Given facts @ S2, Given facts @ S3, Given facts @ S4 (+3 more) | Rule 2 @ B6, Rule 4 @ S5 | 6336 | 768 | 4.7 |
| ministral-3-14b | hard_004 | 1 | 1 | 18 | - | - | 2497 | 439 | 2.7 |
| ministral-3-14b | hard_004 | 2 | 1 | UNSOLVABLE | Given facts @ B1, Given facts @ B10, Given facts @ B11, Given facts @ B2 (+8 more) | none | 3488 | 118 | 1.3 |
| qwen3.5-122b | easy_001 | 1 | 1 | 2 | - | - | 2056 | 262 | 2.5 |
| qwen3.5-122b | easy_001 | 2 | 1 | 0 | Rule 3 @ S3 | none | 2449 | 231 | 2.5 |
| qwen3.5-122b | easy_002 | 1 | 1 | 9 | - | - | 2062 | 337 | 3.5 |
| qwen3.5-122b | easy_002 | 2 | 1 | 9 | none | none | 2853 | 337 | 3.3 |
| qwen3.5-122b | easy_002 | 3 | 1 | UNSOLVABLE | Rule 3 @ S1, Rule 4 @ S1 | none | 3644 | 1312 | 11.6 |
| qwen3.5-122b | easy_003 | 1 | 1 | 0 | - | - | 2048 | 216 | 2.2 |
| qwen3.5-122b | medium_001 | 1 | 1 | 9 | - | - | 2441 | 1541 | 13.2 |
| qwen3.5-122b | medium_001 | 2 | 1 | 4 | Rule 4 @ S2 | none | 4434 | 1541 | 13.4 |
| qwen3.5-122b | medium_001 | 3 | 1 | 1 | Rule 3 @ S2 | Rule 4 @ S4 | 6202 | 1541 | 13.3 |
| qwen3.5-122b | medium_001 | 4 | 1 | 2 | Rule 4 @ S4 | Rule 3 @ S2 | 7811 | 1541 | 13.4 |
| qwen3.5-122b | medium_001 | 5 | 1 | 1 | Rule 3 @ S2 | Rule 4 @ S4 | 9483 | 1541 | 13.6 |
| qwen3.5-122b | medium_002 | 1 | 1 | 2 | - | - | 2439 | 482 | 4.5 |
| qwen3.5-122b | medium_002 | 2 | 1 | 0 | Rule 7 @ S3 | none | 3052 | 5845 | 49.6 |
| qwen3.5-122b | medium_004 | 1 | 1 | UNSOLVABLE | - | - | 2443 | 138 | 1.4 |
| qwen3.5-122b | hard_001 | 1 | 1 | UNSOLVABLE | - | - | 2615 | 4715 | 40.0 |
| qwen3.5-122b | hard_002 | 1 | 1 | UNSOLVABLE | - | - | 2592 | 7652 | 681.9 |
| qwen3.5-122b | hard_003 | 1 | 1 | UNSOLVABLE | - | - | 2593 | 9742 | 104.4 |
| qwen3.5-122b | hard_004 | 1 | 1 | 0 | - | - | 2577 | 8161 | 88.7 |
| qwen3.5-122b-thinking | easy_001 | 1 | 1 | 0 | - | - | 2054 | 3778 | 41.6 |
| qwen3.5-122b-thinking | easy_002 | 1 | 1 | UNSOLVABLE | - | - | 2060 | 6803 | 75.2 |
| qwen3.5-122b-thinking | easy_003 | 1 | 1 | 0 | - | - | 2046 | 759 | 8.8 |
| qwen3.5-122b-thinking | medium_001 | 1 | 1 | 0 | - | - | 2439 | 9158 | 102.3 |
| qwen3.5-122b-thinking | medium_002 | 1 | 1 | 0 | - | - | 2437 | 11570 | 131.4 |
| qwen3.5-122b-thinking | medium_004 | 1 | 1 | UNSOLVABLE | - | - | 2441 | 7066 | 81.0 |
| qwen3.5-122b-thinking | hard_001 | 1 | 1 | 7 | - | - | 2613 | 19188 | 223.4 |
| qwen3.5-122b-thinking | hard_001 | 2 | 1 | 0 | Given facts @ B1, Rule 4 @ S1, Rule 4 @ S2, Rule 4 @ S3 (+3 more) | none | 3894 | 1950 | 23.5 |
| qwen3.5-122b-thinking | hard_002 | 1 | 1 | UNSOLVABLE | - | - | 2590 | 16660 | 198.7 |
| qwen3.5-122b-thinking | hard_003 | 1 | 1 | 2 | - | - | 2591 | 11622 | 141.4 |
| qwen3.5-122b-thinking | hard_003 | 2 | 1 | 0 | Rule 9 @ Genetics, Rule 9 @ MolecularBiology | none | 3432 | 1410 | 17.7 |
| qwen3.5-122b-thinking | hard_004 | 1 | 1 | 0 | - | - | 2575 | 14403 | 178.1 |
| qwen3.6-36b | easy_001 | 1 | 1 | 0 | - | - | 2056 | 252 | 1.6 |
| qwen3.6-36b | easy_002 | 1 | 1 | 5 | - | - | 2062 | 286 | 1.7 |
| qwen3.6-36b | easy_002 | 2 | 1 | 5 | none | none | 2624 | 286 | 1.9 |
| qwen3.6-36b | easy_002 | 3 | 1 | 5 | none | none | 3186 | 286 | 1.7 |
| qwen3.6-36b | easy_002 | 4 | 1 | 5 | none | none | 3748 | 286 | 1.8 |
| qwen3.6-36b | easy_002 | 5 | 1 | 5 | none | none | 4310 | 286 | 1.8 |
| qwen3.6-36b | easy_003 | 1 | 1 | 1 | - | - | 2048 | 217 | 1.4 |
| qwen3.6-36b | easy_003 | 2 | 1 | 1 | none | none | 2347 | 216 | 1.3 |
| qwen3.6-36b | easy_003 | 3 | 1 | 1 | none | none | 2646 | 216 | 1.3 |
| qwen3.6-36b | easy_003 | 4 | 1 | 0 | Rule 3 @ S2 | none | 2945 | 216 | 1.4 |
| qwen3.6-36b | medium_001 | 1 | 1 | 9 | - | - | 2441 | 475 | 2.6 |
| qwen3.6-36b | medium_001 | 2 | 1 | 0 | Rule 3 @ S2, Rule 4 @ S2 | none | 3368 | 475 | 2.7 |
| qwen3.6-36b | medium_002 | 1 | 1 | 3 | - | - | 2439 | 469 | 2.7 |
| qwen3.6-36b | medium_002 | 2 | 1 | 0 | Rule 4 @ S5, Rule 7 @ S5 | none | 3072 | 3074 | 16.2 |
| qwen3.6-36b | medium_004 | 1 | 0 | 1 | - | - | 2443 | 930 | 5.2 |
| qwen3.6-36b | medium_004 | 2 | 0 | 1 | none | none | 3502 | 430 | 2.6 |
| qwen3.6-36b | medium_004 | 3 | 0 | 1 | none | none | 4061 | 323 | 1.9 |
| qwen3.6-36b | medium_004 | 4 | 0 | 1 | none | none | 4513 | 367 | 2.1 |
| qwen3.6-36b | medium_004 | 5 | 0 | 1 | none | none | 5009 | 199 | 1.2 |
| qwen3.6-36b | hard_001 | 1 | 1 | 5 | - | - | 2615 | 783 | 4.3 |
| qwen3.6-36b | hard_001 | 2 | 1 | 4 | Given facts @ B1 | none | 3649 | 789 | 4.5 |
| qwen3.6-36b | hard_001 | 3 | 1 | 8 | Rule 3 @ S1 | Rule 3 @ S2, Rule 4 @ S2 | 4660 | 789 | 4.4 |
| qwen3.6-36b | hard_001 | 4 | 1 | 7 | none | Rule 3 @ S1 | 5846 | 789 | 4.5 |
| qwen3.6-36b | hard_001 | 5 | 1 | 7 | none | none | 6984 | 789 | 4.4 |
| qwen3.6-36b | hard_002 | 1 | 1 | 14 | - | - | 2592 | 661 | 3.6 |
| qwen3.6-36b | hard_002 | 2 | 1 | 8 | Rule 3 @ S4, Rule 4 @ S4, Rule 9 @ InorganicChemistry, Rule 9 @ Optics (+1 more) | Rule 4 @ S2 | 3944 | 715 | 4.2 |
| qwen3.6-36b | hard_002 | 3 | 1 | 8 | none | none | 5069 | 715 | 4.1 |
| qwen3.6-36b | hard_002 | 4 | 1 | 8 | none | none | 6194 | 715 | 4.0 |
| qwen3.6-36b | hard_002 | 5 | 1 | 8 | none | none | 7319 | 715 | 4.2 |
| qwen3.6-36b | hard_003 | 1 | 1 | 11 | - | - | 2593 | 6101 | 32.0 |
| qwen3.6-36b | hard_003 | 2 | 1 | 0 | Rule 3 @ S1, Rule 3 @ S6, Rule 9 @ InorganicChemistry, Rule 9 @ InorganicChemistry_parent (+6 more) | none | 9179 | 1795 | 9.7 |
| qwen3.6-36b | hard_004 | 1 | 1 | 5 | - | - | 2577 | 618 | 3.3 |
| qwen3.6-36b | hard_004 | 2 | 1 | 5 | Rule 4 @ S5, Rule 9 @ Genetics, Rule 9 @ InorganicChemistry, Rule 9 @ Mechanics (+1 more) | Rule 3 @ S4, Rule 4 @ S4 | 3420 | 703 | 4.0 |
| qwen3.6-36b | hard_004 | 3 | 1 | 1 | Rule 3 @ S4, Rule 4 @ S4 | Rule 4 @ S5 | 4394 | 703 | 4.0 |
| qwen3.6-36b | hard_004 | 4 | 1 | 3 | none | Rule 3 @ S4 | 5165 | 703 | 3.9 |
| qwen3.6-36b | hard_004 | 5 | 1 | 4 | Rule 4 @ S5 | Rule 4 @ S4 | 6038 | 703 | 4.1 |
| qwen3.6-36b-thinking | easy_001 | 1 | 1 | 0 | - | - | 2054 | 3626 | 19.1 |
| qwen3.6-36b-thinking | easy_002 | 1 | 1 | UNSOLVABLE | - | - | 2060 | 3813 | 20.2 |
| qwen3.6-36b-thinking | easy_003 | 1 | 1 | 0 | - | - | 2046 | 3383 | 17.7 |
| qwen3.6-36b-thinking | medium_001 | 1 | 1 | 0 | - | - | 2439 | 6350 | 33.2 |
| qwen3.6-36b-thinking | medium_002 | 1 | 1 | 0 | - | - | 2437 | 7281 | 38.4 |
| qwen3.6-36b-thinking | medium_004 | 1 | 1 | UNSOLVABLE | - | - | 2441 | 3006 | 16.3 |
| qwen3.6-36b-thinking | hard_001 | 1 | 1 | 2 | - | - | 2613 | 15289 | 80.7 |
| qwen3.6-36b-thinking | hard_001 | 2 | 1 | 0 | Rule 7 @ S1 | none | 3453 | 9949 | 52.5 |
| qwen3.6-36b-thinking | hard_002 | 1 | 1 | UNSOLVABLE | - | - | 2590 | 12175 | 66.8 |
| qwen3.6-36b-thinking | hard_003 | 1 | 1 | UNSOLVABLE | - | - | 2591 | 12451 | 65.7 |
| qwen3.6-36b-thinking | hard_004 | 1 | 1 | 0 | - | - | 2575 | 9857 | 51.7 |
| qwen3.8-27b | easy_001 | 1 | 1 | 6 | - | - | 2056 | 250 | 0.9 |
| qwen3.8-27b | easy_001 | 2 | 1 | UNSOLVABLE | Given facts @ B1, Given facts @ B2, Given facts @ B5, Given facts @ B6 (+1 more) | none | 2559 | 1870 | 7.1 |
| qwen3.8-27b | easy_002 | 1 | 0 | 1 | - | - | 2062 | 4822 | 17.7 |
| qwen3.8-27b | easy_002 | 2 | 1 | UNSOLVABLE | Turtle syntax @ - | none | 7008 | 657 | 3.7 |
| qwen3.8-27b | easy_003 | 1 | 1 | 3 | - | - | 2048 | 235 | 0.8 |
| qwen3.8-27b | easy_003 | 2 | 1 | 0 | Rule 3 @ S2, Rule 3 @ S3 | none | 2467 | 810 | 2.5 |
| qwen3.8-27b | medium_001 | 1 | 1 | 8 | - | - | 2441 | 4393 | 13.2 |
| qwen3.8-27b | medium_001 | 2 | 1 | 0 | Given facts @ B1, Given facts @ B2, Given facts @ B3, Given facts @ B4 (+4 more) | none | 7114 | 508 | 1.4 |
| qwen3.8-27b | medium_002 | 1 | 1 | UNSOLVABLE | - | - | 2439 | 4634 | 15.3 |
| qwen3.8-27b | medium_004 | 1 | 1 | UNSOLVABLE | - | - | 2443 | 373 | 2.2 |
| qwen3.8-27b | hard_001 | 1 | 1 | 0 | - | - | 2615 | 6058 | 17.6 |
| qwen3.8-27b | hard_002 | 1 | 0 | 1 | - | - | 2592 | 11043 | 36.2 |
| qwen3.8-27b | hard_002 | 2 | 1 | UNSOLVABLE | Turtle syntax @ - | none | 13759 | 547 | 3.1 |
| qwen3.8-27b | hard_003 | 1 | 1 | 0 | - | - | 2593 | 7082 | 21.6 |
| qwen3.8-27b | hard_004 | 1 | 1 | 0 | - | - | 2577 | 5030 | 16.0 |
| qwen3.8-27b-short | easy_001 | 1 | 1 | 2 | - | - | 2056 | 272 | 0.9 |
| qwen3.8-27b-short | easy_001 | 2 | 1 | 0 | Rule 3 @ S3 | none | 2465 | 896 | 2.5 |
| qwen3.8-27b-short | easy_002 | 1 | 1 | 13 | - | - | 2062 | 303 | 1.1 |
| qwen3.8-27b-short | easy_002 | 2 | 1 | 5 | Given facts @ B1, Given facts @ B2, Given facts @ B3, Given facts @ B4 (+4 more) | none | 2910 | 282 | 1.0 |
| qwen3.8-27b-short | easy_002 | 3 | 1 | 5 | none | none | 3472 | 282 | 0.8 |
| qwen3.8-27b-short | easy_002 | 4 | 1 | 5 | none | none | 4034 | 282 | 0.8 |
| qwen3.8-27b-short | easy_002 | 5 | 1 | 5 | none | none | 4596 | 282 | 0.8 |
| qwen3.8-27b-short | easy_003 | 1 | 1 | 1 | - | - | 2048 | 235 | 0.9 |
| qwen3.8-27b-short | easy_003 | 2 | 1 | 0 | Rule 3 @ S2 | none | 2370 | 998 | 3.3 |
| qwen3.8-27b-short | medium_001 | 1 | 1 | UNSOLVABLE | - | - | 2441 | 3395 | 11.7 |
| qwen3.8-27b-short | medium_002 | 1 | 1 | 0 | - | - | 2439 | 4528 | 13.6 |
| qwen3.8-27b-short | medium_004 | 1 | 0 | 1 | - | - | 2443 | 900 | 3.0 |
| qwen3.8-27b-short | medium_004 | 2 | 1 | UNSOLVABLE | Turtle syntax @ - | none | 3467 | 104 | 0.5 |
| qwen3.8-27b-short | hard_001 | 1 | 1 | 0 | - | - | 2615 | 8376 | 25.2 |
| qwen3.8-27b-short | hard_002 | 1 | 1 | UNSOLVABLE | - | - | 2592 | 4172 | 13.5 |
| qwen3.8-27b-short | hard_003 | 1 | 1 | 2 | - | - | 2593 | 5165 | 14.9 |
| qwen3.8-27b-short | hard_003 | 2 | 1 | 0 | Rule 9 @ Genetics, Rule 9 @ MolecularBiology | none | 7875 | 880 | 2.5 |
| qwen3.8-27b-short | hard_004 | 1 | 1 | 0 | - | - | 2577 | 7187 | 22.7 |
| qwen3.8-27b-thinking | easy_001 | 1 | 1 | 0 | - | - | 2054 | 878 | 2.7 |
| qwen3.8-27b-thinking | easy_002 | 1 | 1 | UNSOLVABLE | - | - | 2060 | 1916 | 6.5 |
| qwen3.8-27b-thinking | easy_003 | 1 | 1 | 2 | - | - | 2046 | 688 | 2.0 |
| qwen3.8-27b-thinking | easy_003 | 2 | 1 | 0 | Rule 3 @ S1, Rule 4 @ S1 | none | 2428 | 755 | 2.3 |
| qwen3.8-27b-thinking | medium_001 | 1 | 1 | 0 | - | - | 2439 | 2544 | 7.8 |
| qwen3.8-27b-thinking | medium_002 | 1 | 1 | 0 | - | - | 2437 | 3109 | 9.6 |
| qwen3.8-27b-thinking | medium_004 | 1 | 1 | UNSOLVABLE | - | - | 2441 | 1080 | 3.2 |
| qwen3.8-27b-thinking | hard_001 | 1 | 1 | 0 | - | - | 2613 | 5391 | 16.7 |
| qwen3.8-27b-thinking | hard_002 | 1 | 1 | UNSOLVABLE | - | - | 2590 | 11588 | 41.4 |
| qwen3.8-27b-thinking | hard_003 | 1 | 1 | 0 | - | - | 2591 | 3922 | 11.4 |
| qwen3.8-27b-thinking | hard_004 | 1 | 1 | 0 | - | - | 2575 | 3219 | 9.7 |
| qwen3.8-flash-next | easy_001 | 1 | 1 | 0 | - | - | 2092 | 1339 | 6.0 |
| qwen3.8-flash-next | easy_002 | 1 | 1 | UNSOLVABLE | - | - | 2098 | 1476 | 7.6 |
| qwen3.8-flash-next | easy_003 | 1 | 1 | 0 | - | - | 2084 | 885 | 3.9 |
| qwen3.8-flash-next | medium_001 | 1 | 1 | 0 | - | - | 2477 | 2796 | 11.6 |
| qwen3.8-flash-next | medium_002 | 1 | 1 | 0 | - | - | 2475 | 3376 | 16.0 |
| qwen3.8-flash-next | medium_004 | 1 | 1 | UNSOLVABLE | - | - | 2479 | 672 | 3.5 |
| qwen3.8-flash-next | hard_001 | 1 | 1 | 1 | - | - | 2651 | 4096 | 20.4 |
| qwen3.8-flash-next | hard_001 | 2 | 1 | 1 | none | none | 2726 | 4096 | 20.2 |
| qwen3.8-flash-next | hard_001 | 3 | 1 | 1 | none | none | 2801 | 4096 | 19.8 |
| qwen3.8-flash-next | hard_001 | 4 | 1 | 1 | none | none | 2876 | 4096 | 19.4 |
| qwen3.8-flash-next | hard_001 | 5 | 1 | 1 | none | none | 2951 | 4096 | 19.7 |
| qwen3.8-flash-next | hard_002 | 1 | 1 | 1 | - | - | 2628 | 4096 | 20.8 |
| qwen3.8-flash-next | hard_002 | 2 | 1 | 1 | none | none | 2703 | 4096 | 20.6 |
| qwen3.8-flash-next | hard_002 | 3 | 1 | 1 | none | none | 2778 | 4096 | 20.5 |
| qwen3.8-flash-next | hard_002 | 4 | 1 | 1 | none | none | 2853 | 4096 | 21.0 |
| qwen3.8-flash-next | hard_002 | 5 | 1 | 1 | none | none | 2928 | 4096 | 20.2 |
| qwen3.8-flash-next | hard_003 | 1 | 0 | 1 | - | - | 2629 | 4096 | 17.4 |
| qwen3.8-flash-next | hard_003 | 2 | 1 | 1 | Turtle syntax @ - | Given facts @ - | 3006 | 4096 | 18.6 |
| qwen3.8-flash-next | hard_003 | 3 | 1 | 1 | none | none | 3081 | 4096 | 19.0 |
| qwen3.8-flash-next | hard_003 | 4 | 0 | 1 | Given facts @ - | Turtle syntax @ - | 3156 | 4096 | 17.9 |
| qwen3.8-flash-next | hard_003 | 5 | 0 | 1 | none | none | 3787 | 4096 | 18.3 |
| qwen3.8-flash-next | hard_004 | 1 | 0 | 1 | - | - | 2613 | 4096 | 17.6 |
| qwen3.8-flash-next | hard_004 | 2 | 1 | 0 | Turtle syntax @ - | none | 3078 | 3599 | 15.3 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| gemma4-12b | easy_001 | 2 | 5.0 | 5.3 |
| gemma4-12b | easy_002 | 2 | 7.6 | 7.8 |
| gemma4-12b | easy_003 | 3 | 17.3 | 17.7 |
| gemma4-12b | medium_001 | 5 | 646.8 | 647.8 |
| gemma4-12b | medium_002 | 2 | 21.6 | 21.9 |
| gemma4-12b | medium_004 | 1 | 3.3 | 3.3 |
| gemma4-12b | hard_001 | 2 | 30.2 | 30.5 |
| gemma4-12b | hard_002 | 2 | 67.2 | 67.2 |
| gemma4-12b | hard_003 | 3 | 46.1 | 46.7 |
| gemma4-12b | hard_004 | 4 | 62.7 | 63.5 |
| gemma4-26b-thinking | easy_001 | 1 | 50.0 | 50.2 |
| gemma4-26b-thinking | easy_002 | 1 | 24.7 | 24.7 |
| gemma4-26b-thinking | easy_003 | 1 | 7.5 | 7.7 |
| gemma4-26b-thinking | medium_001 | 2 | 59.7 | 60.2 |
| gemma4-26b-thinking | medium_002 | 1 | 33.5 | 33.8 |
| gemma4-26b-thinking | medium_004 | 1 | 9.7 | 9.7 |
| gemma4-26b-thinking | hard_001 | 5 | 231.3 | 231.7 |
| gemma4-26b-thinking | hard_002 | 1 | 150.9 | 150.9 |
| gemma4-26b-thinking | hard_003 | 3 | 136.8 | 137.1 |
| gemma4-26b-thinking | hard_004 | 5 | 250.4 | 250.7 |
| llama-3.3-70b | easy_001 | 5 | 27.7 | 28.7 |
| llama-3.3-70b | easy_002 | 5 | 26.6 | 27.4 |
| llama-3.3-70b | easy_003 | 5 | 31.2 | 31.9 |
| llama-3.3-70b | medium_001 | 5 | 51.8 | 53.0 |
| llama-3.3-70b | medium_002 | 2 | 20.2 | 20.7 |
| llama-3.3-70b | medium_004 | 1 | 3.0 | 3.0 |
| llama-3.3-70b | hard_001 | 5 | 84.2 | 85.6 |
| llama-3.3-70b | hard_002 | 5 | 77.2 | 78.6 |
| llama-3.3-70b | hard_003 | 2 | 29.0 | 29.6 |
| llama-3.3-70b | hard_004 | 5 | 71.8 | 73.1 |
| maki-chat | easy_001 | 3 | 7.8 | 8.4 |
| maki-chat | easy_002 | 4 | 4.2 | 4.7 |
| maki-chat | easy_003 | 2 | 1.6 | 1.8 |
| maki-chat | medium_001 | 1 | 8.8 | 8.8 |
| maki-chat | medium_002 | 1 | 14.4 | 14.6 |
| maki-chat | medium_004 | 1 | 1.2 | 1.2 |
| maki-chat | hard_001 | 1 | 19.9 | 20.2 |
| maki-chat | hard_002 | 2 | 34.2 | 34.2 |
| maki-chat | hard_003 | 1 | 18.7 | 19.0 |
| maki-chat | hard_004 | 1 | 12.6 | 12.6 |
| minicpm5-2b | easy_001 | 5 | 12.2 | 12.2 |
| minicpm5-2b | easy_002 | 5 | 17.3 | 17.4 |
| minicpm5-2b | easy_003 | 5 | 18.5 | 18.6 |
| minicpm5-2b | medium_001 | 1 | 14.6 | 14.6 |
| minicpm5-2b | medium_002 | 1 | 7.1 | 7.1 |
| minicpm5-2b | medium_004 | 1 | 3.7 | 3.7 |
| minicpm5-2b | hard_001 | 1 | 24.5 | 24.5 |
| minicpm5-2b | hard_002 | 1 | 9.3 | 9.3 |
| minicpm5-2b | hard_003 | 1 | 40.2 | 40.2 |
| minicpm5-2b | hard_004 | 1 | 24.4 | 24.5 |
| ministral-3-14b | easy_001 | 2 | 1.7 | 1.9 |
| ministral-3-14b | easy_002 | 3 | 4.1 | 4.5 |
| ministral-3-14b | easy_003 | 5 | 8.8 | 9.4 |
| ministral-3-14b | medium_001 | 5 | 15.8 | 16.9 |
| ministral-3-14b | medium_002 | 2 | 6.6 | 7.1 |
| ministral-3-14b | medium_004 | 1 | 2.7 | 2.7 |
| ministral-3-14b | hard_001 | 2 | 6.3 | 6.5 |
| ministral-3-14b | hard_002 | 2 | 4.9 | 5.1 |
| ministral-3-14b | hard_003 | 5 | 22.9 | 24.3 |
| ministral-3-14b | hard_004 | 2 | 3.9 | 4.2 |
| qwen3.5-122b | easy_001 | 2 | 5.0 | 5.4 |
| qwen3.5-122b | easy_002 | 3 | 18.4 | 18.8 |
| qwen3.5-122b | easy_003 | 1 | 2.2 | 2.4 |
| qwen3.5-122b | medium_001 | 5 | 66.9 | 68.1 |
| qwen3.5-122b | medium_002 | 2 | 54.0 | 54.5 |
| qwen3.5-122b | medium_004 | 1 | 1.4 | 1.4 |
| qwen3.5-122b | hard_001 | 1 | 40.0 | 40.0 |
| qwen3.5-122b | hard_002 | 1 | 681.9 | 681.9 |
| qwen3.5-122b | hard_003 | 1 | 104.4 | 104.7 |
| qwen3.5-122b | hard_004 | 1 | 88.7 | 88.9 |
| qwen3.5-122b-thinking | easy_001 | 1 | 41.6 | 41.9 |
| qwen3.5-122b-thinking | easy_002 | 1 | 75.2 | 75.2 |
| qwen3.5-122b-thinking | easy_003 | 1 | 8.8 | 9.0 |
| qwen3.5-122b-thinking | medium_001 | 1 | 102.3 | 102.6 |
| qwen3.5-122b-thinking | medium_002 | 1 | 131.4 | 131.6 |
| qwen3.5-122b-thinking | medium_004 | 1 | 81.0 | 81.0 |
| qwen3.5-122b-thinking | hard_001 | 2 | 246.9 | 247.4 |
| qwen3.5-122b-thinking | hard_002 | 1 | 198.7 | 198.7 |
| qwen3.5-122b-thinking | hard_003 | 2 | 159.1 | 159.7 |
| qwen3.5-122b-thinking | hard_004 | 1 | 178.1 | 178.3 |
| qwen3.6-36b | easy_001 | 1 | 1.6 | 1.8 |
| qwen3.6-36b | easy_002 | 5 | 8.8 | 9.7 |
| qwen3.6-36b | easy_003 | 4 | 5.4 | 6.2 |
| qwen3.6-36b | medium_001 | 2 | 5.3 | 5.8 |
| qwen3.6-36b | medium_002 | 2 | 18.9 | 19.5 |
| qwen3.6-36b | medium_004 | 5 | 13.0 | 13.0 |
| qwen3.6-36b | hard_001 | 5 | 22.2 | 23.6 |
| qwen3.6-36b | hard_002 | 5 | 20.2 | 21.6 |
| qwen3.6-36b | hard_003 | 2 | 41.7 | 42.3 |
| qwen3.6-36b | hard_004 | 5 | 19.3 | 20.6 |
| qwen3.6-36b-thinking | easy_001 | 1 | 19.1 | 19.2 |
| qwen3.6-36b-thinking | easy_002 | 1 | 20.2 | 20.2 |
| qwen3.6-36b-thinking | easy_003 | 1 | 17.7 | 17.9 |
| qwen3.6-36b-thinking | medium_001 | 1 | 33.2 | 33.4 |
| qwen3.6-36b-thinking | medium_002 | 1 | 38.4 | 38.6 |
| qwen3.6-36b-thinking | medium_004 | 1 | 16.3 | 16.3 |
| qwen3.6-36b-thinking | hard_001 | 2 | 133.3 | 133.9 |
| qwen3.6-36b-thinking | hard_002 | 1 | 66.8 | 66.8 |
| qwen3.6-36b-thinking | hard_003 | 1 | 65.7 | 65.7 |
| qwen3.6-36b-thinking | hard_004 | 1 | 51.7 | 52.0 |
| qwen3.8-27b | easy_001 | 2 | 8.0 | 8.2 |
| qwen3.8-27b | easy_002 | 2 | 21.4 | 21.4 |
| qwen3.8-27b | easy_003 | 2 | 3.3 | 3.6 |
| qwen3.8-27b | medium_001 | 2 | 14.6 | 15.1 |
| qwen3.8-27b | medium_002 | 1 | 15.3 | 15.3 |
| qwen3.8-27b | medium_004 | 1 | 2.2 | 2.2 |
| qwen3.8-27b | hard_001 | 1 | 17.6 | 17.9 |
| qwen3.8-27b | hard_002 | 2 | 39.4 | 39.4 |
| qwen3.8-27b | hard_003 | 1 | 21.6 | 21.9 |
| qwen3.8-27b | hard_004 | 1 | 16.0 | 16.2 |
| qwen3.8-27b-short | easy_001 | 2 | 3.4 | 3.8 |
| qwen3.8-27b-short | easy_002 | 5 | 4.5 | 5.5 |
| qwen3.8-27b-short | easy_003 | 2 | 4.2 | 4.5 |
| qwen3.8-27b-short | medium_001 | 1 | 11.7 | 11.7 |
| qwen3.8-27b-short | medium_002 | 1 | 13.6 | 13.8 |
| qwen3.8-27b-short | medium_004 | 2 | 3.5 | 3.6 |
| qwen3.8-27b-short | hard_001 | 1 | 25.2 | 25.5 |
| qwen3.8-27b-short | hard_002 | 1 | 13.5 | 13.6 |
| qwen3.8-27b-short | hard_003 | 2 | 17.4 | 17.9 |
| qwen3.8-27b-short | hard_004 | 1 | 22.7 | 23.0 |
| qwen3.8-27b-thinking | easy_001 | 1 | 2.7 | 2.9 |
| qwen3.8-27b-thinking | easy_002 | 1 | 6.5 | 6.5 |
| qwen3.8-27b-thinking | easy_003 | 2 | 4.3 | 4.7 |
| qwen3.8-27b-thinking | medium_001 | 1 | 7.8 | 8.1 |
| qwen3.8-27b-thinking | medium_002 | 1 | 9.6 | 9.8 |
| qwen3.8-27b-thinking | medium_004 | 1 | 3.2 | 3.2 |
| qwen3.8-27b-thinking | hard_001 | 1 | 16.7 | 17.0 |
| qwen3.8-27b-thinking | hard_002 | 1 | 41.4 | 41.4 |
| qwen3.8-27b-thinking | hard_003 | 1 | 11.4 | 11.6 |
| qwen3.8-27b-thinking | hard_004 | 1 | 9.7 | 9.9 |
| qwen3.8-flash-next | easy_001 | 1 | 6.0 | 6.2 |
| qwen3.8-flash-next | easy_002 | 1 | 7.6 | 7.6 |
| qwen3.8-flash-next | easy_003 | 1 | 3.9 | 4.0 |
| qwen3.8-flash-next | medium_001 | 1 | 11.6 | 11.9 |
| qwen3.8-flash-next | medium_002 | 1 | 16.0 | 16.3 |
| qwen3.8-flash-next | medium_004 | 1 | 3.5 | 3.5 |
| qwen3.8-flash-next | hard_001 | 5 | 99.5 | 99.7 |
| qwen3.8-flash-next | hard_002 | 5 | 103.2 | 103.4 |
| qwen3.8-flash-next | hard_003 | 5 | 91.1 | 91.2 |
| qwen3.8-flash-next | hard_004 | 2 | 32.9 | 33.2 |
