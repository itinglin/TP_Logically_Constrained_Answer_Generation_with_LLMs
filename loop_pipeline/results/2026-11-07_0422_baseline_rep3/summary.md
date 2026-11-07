# Experiment 2026-11-07_0422_baseline_rep3

- **note**: baseline repetition 3 of 3
- **wall-clock seconds**: 5054.0
- **started**: 2026-11-07T04:22:48+03:00
- **finished**: 2026-11-07T05:47:02+03:00
- **max_rounds**: 5
- **temperature**: 0.7
- **feedback_mode**: detailed
- **precheck**: False
- **case_ids**: ['easy_001', 'easy_002', 'easy_003', 'hard_001', 'hard_002', 'hard_003', 'hard_004', 'medium_001', 'medium_002', 'medium_004']

## 1. Outcome per case (rN = rounds used)

| model | easy_001 (solv) | easy_002 (unsolv) | easy_003 (solv) | medium_001 (solv) | medium_002 (solv) | medium_004 (unsolv) | hard_001 (solv) | hard_002 (unsolv) | hard_003 (solv) | hard_004 (solv) |
|---|---|---|---|---|---|---|---|---|---|---|
| gemma4-12b | UNSOLVABLE wrong (r2) | UNSOLVABLE ok (r2) | UNSOLVABLE wrong (r3) | UNSOLVABLE wrong (r4) | UNSOLVABLE wrong (r2) | UNSOLVABLE ok (r1) | UNSOLVABLE wrong (r2) | UNSOLVABLE ok (r2) | UNSOLVABLE wrong (r5) | UNSOLVABLE wrong (r5) |
| gemma4-26b-thinking | solved (r1) | UNSOLVABLE ok (r1) | solved (r1) | solved (r1) | solved (r1) | UNSOLVABLE ok (r1) | solved (r3) | UNSOLVABLE ok (r1) | solved (r2) | solved (r4) |
| llama-3.3-70b | failed (r5) | failed (r5) | failed (r5) | failed (r5) | solved (r2) | UNSOLVABLE ok (r1) | failed (r5) | failed (r5) | failed (r5) | failed (r5) |
| maki-chat | solved (r2) | UNSOLVABLE ok (r2) | solved (r2) | UNSOLVABLE wrong (r2) | solved (r1) | UNSOLVABLE ok (r2) | UNSOLVABLE wrong (r2) | UNSOLVABLE ok (r3) | solved (r1) | solved (r1) |
| minicpm5-2b | failed (r5) | UNSOLVABLE ok (r1) | solved (r1) | UNSOLVABLE wrong (r1) | failed (r5) | UNSOLVABLE ok (r1) | UNSOLVABLE wrong (r1) | UNSOLVABLE ok (r1) | UNSOLVABLE wrong (r1) | solved (r3) |
| ministral-3-14b | UNSOLVABLE wrong (r4) | UNSOLVABLE ok (r4) | UNSOLVABLE wrong (r2) | UNSOLVABLE wrong (r2) | failed (r5) | failed (r5) | failed (r5) | UNSOLVABLE ok (r1) | UNSOLVABLE wrong (r2) | UNSOLVABLE wrong (r5) |
| qwen3.5-122b | UNSOLVABLE wrong (r4) | failed (r5) | UNSOLVABLE wrong (r5) | failed (r5) | solved (r3) | UNSOLVABLE ok (r1) | UNSOLVABLE wrong (r1) | UNSOLVABLE ok (r1) | solved (r1) | UNSOLVABLE wrong (r1) |
| qwen3.5-122b-thinking | solved (r1) | UNSOLVABLE ok (r1) | solved (r1) | solved (r1) | solved (r1) | UNSOLVABLE ok (r1) | solved (r1) | UNSOLVABLE ok (r1) | solved (r2) | solved (r1) |
| qwen3.6-36b | solved (r3) | failed (r5) | solved (r3) | failed (r5) | solved (r2) | failed (r5) | solved (r5) | UNSOLVABLE ok (r3) | failed (r5) | UNSOLVABLE wrong (r2) |
| qwen3.6-36b-thinking | solved (r1) | UNSOLVABLE ok (r1) | solved (r1) | solved (r1) | solved (r2) | UNSOLVABLE ok (r1) | solved (r2) | UNSOLVABLE ok (r1) | UNSOLVABLE wrong (r1) | solved (r1) |
| qwen3.8-27b | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | solved (r1) | solved (r1) | UNSOLVABLE ok (r1) | UNSOLVABLE wrong (r2) | UNSOLVABLE ok (r1) | solved (r1) | solved (r3) |
| qwen3.8-27b-short | solved (r1) | UNSOLVABLE ok (r4) | solved (r2) | UNSOLVABLE wrong (r1) | UNSOLVABLE wrong (r1) | UNSOLVABLE ok (r1) | solved (r1) | UNSOLVABLE ok (r1) | solved (r1) | solved (r1) |
| qwen3.8-27b-thinking | solved (r1) | UNSOLVABLE ok (r1) | solved (r2) | solved (r2) | solved (r1) | UNSOLVABLE ok (r1) | solved (r1) | UNSOLVABLE ok (r1) | solved (r1) | solved (r1) |
| qwen3.8-flash-next | solved (r1) | UNSOLVABLE ok (r1) | solved (r1) | solved (r1) | solved (r3) | UNSOLVABLE ok (r1) | failed (r5) | failed (r5) | failed (r5) | solved (r3) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| gemma4-12b | 0/7 | 7 | 0 | - | 3/3 | 7 | 28/28 | 22398 | 4445 | 245 | 240 | 24.0 | 8.6 |
| gemma4-26b-thinking | 7/7 | 0 | 4 | 1.9 | 3/3 | 0 | 11/16 | 127505 | 10816 | 1305 | 1303 | 130.3 | 81.4 |
| llama-3.3-70b | 1/7 | 6 | 0 | 2.0 | 1/3 | 0 | 43/43 | 19188 | 3977 | 487 | 477 | 47.7 | 11.1 |
| maki-chat | 5/7 | 2 | 3 | 1.4 | 3/3 | 2 | 14/18 | 35409 | 4985 | 116 | 114 | 11.4 | 6.3 |
| minicpm5-2b | 2/7 | 5 | 1 | 2.0 | 3/3 | 3 | 15/20 | 78162 | 7111 | 256 | 253 | 25.3 | 12.7 |
| ministral-3-14b | 0/7 | 7 | 0 | - | 2/3 | 5 | 32/35 | 15364 | 4066 | 101 | 95 | 9.5 | 2.7 |
| qwen3.5-122b | 2/7 | 5 | 1 | 2.0 | 2/3 | 4 | 26/27 | 43147 | 4956 | 379 | 374 | 37.4 | 13.9 |
| qwen3.5-122b-thinking | 7/7 | 0 | 6 | 1.1 | 3/3 | 0 | 11/11 | 89789 | 10644 | 764 | 762 | 76.2 | 69.3 |
| qwen3.6-36b | 4/7 | 3 | 0 | 3.2 | 1/3 | 1 | 31/38 | 33343 | 4588 | 191 | 184 | 18.4 | 4.8 |
| qwen3.6-36b-thinking | 6/7 | 1 | 4 | 1.3 | 3/3 | 1 | 12/12 | 75843 | 8859 | 405 | 403 | 40.3 | 33.6 |
| qwen3.8-27b | 6/7 | 1 | 5 | 1.3 | 3/3 | 1 | 12/14 | 40033 | 7188 | 131 | 129 | 12.9 | 9.2 |
| qwen3.8-27b-short | 5/7 | 2 | 4 | 1.2 | 3/3 | 2 | 14/14 | 41829 | 5536 | 132 | 130 | 13.0 | 9.3 |
| qwen3.8-27b-thinking | 7/7 | 0 | 5 | 1.3 | 3/3 | 0 | 12/12 | 35637 | 5429 | 115 | 113 | 11.3 | 9.4 |
| qwen3.8-flash-next | 5/7 | 2 | 3 | 1.8 | 2/3 | 0 | 23/26 | 91183 | 6196 | 428 | 426 | 42.6 | 16.4 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| gemma4-12b | easy_001 | 2 -> UNSOLVABLE (-1/+0) | Rule 3 x2 |
| gemma4-12b | easy_002 | 5 -> UNSOLVABLE (-1/+0) | Rule 3 x5 |
| gemma4-12b | easy_003 | 3 -> 1 (-1/+0) -> UNSOLVABLE (-1/+0) | Rule 3 x4 |
| gemma4-12b | medium_001 | 2 -> 19 (-0/+10) -> 2 (-10/+0) -> UNSOLVABLE (-1/+0) | Rule 3 x15, Rule 2 x5, Rule 4 x3 |
| gemma4-12b | medium_002 | 9 -> UNSOLVABLE (-8/+0) | Given facts x4, Rule 2 x2, Rule 7 x2 |
| gemma4-12b | medium_004 | UNSOLVABLE | - |
| gemma4-12b | hard_001 | 10 -> UNSOLVABLE (-7/+0) | Rule 3 x4, Rule 7 x4, Given facts x1 |
| gemma4-12b | hard_002 | 10 -> UNSOLVABLE (-4/+0) | Rule 3 x7, Rule 7 x2, Rule 4 x1 |
| gemma4-12b | hard_003 | 4 -> 1 (-2/+1) -> 2 (-1/+1) -> 1 (-1/+1) -> UNSOLVABLE (-1/+0) | Rule 3 x6, Rule 4 x2 |
| gemma4-12b | hard_004 | 6 -> 1 (-2/+1) -> 5 (-1/+3) -> 3 (-2/+1) -> UNSOLVABLE (-2/+0) | Rule 3 x12, Rule 4 x3 |
| gemma4-26b-thinking | easy_001 | 0 | - |
| gemma4-26b-thinking | easy_002 | UNSOLVABLE | - |
| gemma4-26b-thinking | easy_003 | 0 | - |
| gemma4-26b-thinking | medium_001 | 0 | - |
| gemma4-26b-thinking | medium_002 | 0 | - |
| gemma4-26b-thinking | medium_004 | UNSOLVABLE | - |
| gemma4-26b-thinking | hard_001 | 1 -> 1 (-0/+0) -> 0 (-1/+0) | Turtle syntax x2 |
| gemma4-26b-thinking | hard_002 | UNSOLVABLE | - |
| gemma4-26b-thinking | hard_003 | 2 -> 0 (-2/+0) | Given facts x2 |
| gemma4-26b-thinking | hard_004 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 0 (-1/+0) | Turtle syntax x3 |
| llama-3.3-70b | easy_001 | 2 -> 3 (-1/+3) -> 2 (-3/+1) -> 2 (-1/+2) -> 2 (-2/+1) | Rule 3 x7, Rule 4 x3, Given facts x1 |
| llama-3.3-70b | easy_002 | 4 -> 2 (-2/+2) -> 5 (-2/+1) -> 2 (-1/+2) -> 5 (-2/+1) | Rule 3 x14, Given facts x2, Rule 4 x2 |
| llama-3.3-70b | easy_003 | 3 -> 3 (-2/+3) -> 3 (-3/+2) -> 2 (-2/+2) -> 3 (-2/+1) | Rule 3 x9, Rule 4 x3, Given facts x2 |
| llama-3.3-70b | medium_001 | 7 -> 6 (-4/+3) -> 7 (-3/+2) -> 1 (-2/+1) -> 2 (-1/+1) | Rule 3 x13, Given facts x6, Rule 4 x4 |
| llama-3.3-70b | medium_002 | 5 -> 0 (-5/+0) | Rule 7 x3, Rule 3 x2 |
| llama-3.3-70b | medium_004 | UNSOLVABLE | - |
| llama-3.3-70b | hard_001 | 7 -> 6 (-4/+4) -> 4 (-5/+3) -> 3 (-3/+2) -> 2 (-2/+2) | Rule 3 x7, Rule 4 x7, Rule 7 x4 |
| llama-3.3-70b | hard_002 | 9 -> 9 (-6/+2) -> 4 (-2/+2) -> 5 (-3/+3) -> 8 (-1/+0) | Rule 3 x16, Rule 4 x8, Rule 7 x6 |
| llama-3.3-70b | hard_003 | 5 -> 3 (-4/+3) -> 1 (-3/+1) -> 2 (-1/+1) -> 1 (-1/+1) | Rule 3 x4, Rule 4 x3, Given facts x3 |
| llama-3.3-70b | hard_004 | 13 -> 3 (-10/+3) -> 4 (-3/+2) -> 3 (-2/+3) -> 1 (-3/+1) | Rule 3 x8, Given facts x6, Rule 4 x6 |
| maki-chat | easy_001 | 2 -> 0 (-1/+0) | Rule 3 x2 |
| maki-chat | easy_002 | 12 -> UNSOLVABLE (-10/+0) | Given facts x8, Rule 3 x4 |
| maki-chat | easy_003 | 1 -> 0 (-1/+0) | Rule 3 x1 |
| maki-chat | medium_001 | 9 -> UNSOLVABLE (-6/+0) | Rule 3 x5, Rule 2 x2, Rule 4 x2 |
| maki-chat | medium_002 | 0 | - |
| maki-chat | medium_004 | 1 -> UNSOLVABLE (-1/+0) | Turtle syntax x1 |
| maki-chat | hard_001 | 1 -> UNSOLVABLE (-1/+0) | Turtle syntax x1 |
| maki-chat | hard_002 | 1 -> 1 (-0/+0) -> UNSOLVABLE (-1/+0) | Turtle syntax x2 |
| maki-chat | hard_003 | 0 | - |
| maki-chat | hard_004 | 0 | - |
| minicpm5-2b | easy_001 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x5 |
| minicpm5-2b | easy_002 | UNSOLVABLE | - |
| minicpm5-2b | easy_003 | 0 | - |
| minicpm5-2b | medium_001 | UNSOLVABLE | - |
| minicpm5-2b | medium_002 | 23 -> 8 (-16/+3) -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) | Given facts x22, Rule 6 x17, Rule 4 x8 |
| minicpm5-2b | medium_004 | UNSOLVABLE | - |
| minicpm5-2b | hard_001 | UNSOLVABLE | - |
| minicpm5-2b | hard_002 | UNSOLVABLE | - |
| minicpm5-2b | hard_003 | UNSOLVABLE | - |
| minicpm5-2b | hard_004 | 3 -> 12 (-1/+12) -> 0 (-12/+0) | Given facts x8, Rule 9 x4, Rule 3 x3 |
| ministral-3-14b | easy_001 | 2 -> 2 (-0/+1) -> 2 (-2/+2) -> UNSOLVABLE (-2/+0) | Rule 3 x4, Rule 4 x1, Given facts x1 |
| ministral-3-14b | easy_002 | 4 -> 5 (-4/+1) -> 3 (-0/+1) -> UNSOLVABLE (-2/+0) | Rule 3 x7, Rule 2 x4, Rule 4 x1 |
| ministral-3-14b | easy_003 | 2 -> UNSOLVABLE (-2/+0) | Rule 3 x1, Rule 4 x1 |
| ministral-3-14b | medium_001 | 4 -> UNSOLVABLE (-3/+0) | Rule 3 x2, Given facts x1, Rule 4 x1 |
| ministral-3-14b | medium_002 | 2 -> 2 (-1/+2) -> 2 (-2/+1) -> 1 (-1/+1) -> 3 (-1/+3) | Rule 3 x4, Given facts x4, Rule 4 x1 |
| ministral-3-14b | medium_004 | 9 -> 9 (-1/+2) -> 10 (-5/+1) -> 1 (-5/+1) -> 1 (-0/+0) | Rule 7 x12, Rule 3 x9, Rule 4 x5 |
| ministral-3-14b | hard_001 | 26 -> 9 (-12/+7) -> 8 (-8/+7) -> 8 (-6/+7) -> 1 (-8/+1) | Rule 3 x15, Rule 7 x13, Given facts x9 |
| ministral-3-14b | hard_002 | UNSOLVABLE | - |
| ministral-3-14b | hard_003 | 9 -> UNSOLVABLE (-7/+0) | Rule 3 x3, Rule 4 x3, Rule 9 x2 |
| ministral-3-14b | hard_004 | 13 -> 5 (-11/+5) -> 5 (-5/+2) -> 2 (-1/+1) -> UNSOLVABLE (-2/+0) | Given facts x10, Rule 3 x8, Rule 9 x4 |
| qwen3.5-122b | easy_001 | 2 -> 2 (-0/+0) -> 2 (-0/+0) -> UNSOLVABLE (-1/+0) | Rule 3 x6 |
| qwen3.5-122b | easy_002 | 17 -> 17 (-0/+0) -> 11 (-1/+1) -> 13 (-1/+0) -> 17 (-0/+1) | Given facts x40, Rule 3 x31, Rule 4 x4 |
| qwen3.5-122b | easy_003 | 7 -> 3 (-4/+1) -> 3 (-0/+0) -> 3 (-0/+0) -> UNSOLVABLE (-2/+0) | Given facts x12, Rule 3 x4 |
| qwen3.5-122b | medium_001 | 12 -> 16 (-0/+8) -> 8 (-8/+0) -> 8 (-0/+0) -> 1 (-7/+1) | Given facts x34, Rule 3 x10, Turtle syntax x1 |
| qwen3.5-122b | medium_002 | 10 -> 1 (-2/+0) -> 0 (-1/+0) | Rule 3 x6, Rule 7 x4, Rule 4 x1 |
| qwen3.5-122b | medium_004 | UNSOLVABLE | - |
| qwen3.5-122b | hard_001 | UNSOLVABLE | - |
| qwen3.5-122b | hard_002 | UNSOLVABLE | - |
| qwen3.5-122b | hard_003 | 0 | - |
| qwen3.5-122b | hard_004 | UNSOLVABLE | - |
| qwen3.5-122b-thinking | easy_001 | 0 | - |
| qwen3.5-122b-thinking | easy_002 | UNSOLVABLE | - |
| qwen3.5-122b-thinking | easy_003 | 0 | - |
| qwen3.5-122b-thinking | medium_001 | 0 | - |
| qwen3.5-122b-thinking | medium_002 | 0 | - |
| qwen3.5-122b-thinking | medium_004 | UNSOLVABLE | - |
| qwen3.5-122b-thinking | hard_001 | 0 | - |
| qwen3.5-122b-thinking | hard_002 | UNSOLVABLE | - |
| qwen3.5-122b-thinking | hard_003 | 1 -> 0 (-1/+0) | Given facts x1 |
| qwen3.5-122b-thinking | hard_004 | 0 | - |
| qwen3.6-36b | easy_001 | 1 -> 1 (-1/+1) -> 0 (-1/+0) | Rule 4 x1, Turtle syntax x1 |
| qwen3.6-36b | easy_002 | 5 -> 2 (-1/+2) -> 6 (-2/+2) -> 6 (-0/+0) -> 6 (-0/+0) | Rule 3 x23, Rule 4 x2 |
| qwen3.6-36b | easy_003 | 1 -> 1 (-0/+0) -> 0 (-1/+0) | Rule 3 x2 |
| qwen3.6-36b | medium_001 | 2 -> 1 (-1/+1) -> 2 (-1/+1) -> 1 (-1/+1) -> 2 (-1/+1) | Rule 3 x6, Rule 4 x2 |
| qwen3.6-36b | medium_002 | 4 -> 0 (-3/+0) | Rule 7 x2, Given facts x1, Rule 4 x1 |
| qwen3.6-36b | medium_004 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x5 |
| qwen3.6-36b | hard_001 | 6 -> 1 (-5/+1) -> 2 (-1/+2) -> 1 (-2/+1) -> 0 (-1/+0) | Rule 4 x4, Rule 3 x3, Rule 7 x2 |
| qwen3.6-36b | hard_002 | 9 -> 6 (-5/+2) -> UNSOLVABLE (-4/+0) | Rule 3 x8, Rule 4 x4, Rule 9 x3 |
| qwen3.6-36b | hard_003 | 11 -> 11 (-0/+0) -> 2 (-3/+1) -> 6 (-1/+2) -> 3 (-2/+1) | Rule 3 x24, Rule 4 x9 |
| qwen3.6-36b | hard_004 | 1 -> UNSOLVABLE (-1/+0) | Turtle syntax x1 |
| qwen3.6-36b-thinking | easy_001 | 0 | - |
| qwen3.6-36b-thinking | easy_002 | UNSOLVABLE | - |
| qwen3.6-36b-thinking | easy_003 | 0 | - |
| qwen3.6-36b-thinking | medium_001 | 0 | - |
| qwen3.6-36b-thinking | medium_002 | 1 -> 0 (-1/+0) | Given facts x1 |
| qwen3.6-36b-thinking | medium_004 | UNSOLVABLE | - |
| qwen3.6-36b-thinking | hard_001 | 2 -> 0 (-1/+0) | Given facts x2 |
| qwen3.6-36b-thinking | hard_002 | UNSOLVABLE | - |
| qwen3.6-36b-thinking | hard_003 | UNSOLVABLE | - |
| qwen3.6-36b-thinking | hard_004 | 0 | - |
| qwen3.8-27b | easy_001 | 0 | - |
| qwen3.8-27b | easy_002 | 1 -> UNSOLVABLE (-1/+0) | Rule 4 x1 |
| qwen3.8-27b | easy_003 | 0 | - |
| qwen3.8-27b | medium_001 | 0 | - |
| qwen3.8-27b | medium_002 | 0 | - |
| qwen3.8-27b | medium_004 | UNSOLVABLE | - |
| qwen3.8-27b | hard_001 | 1 -> UNSOLVABLE (-1/+0) | Turtle syntax x1 |
| qwen3.8-27b | hard_002 | UNSOLVABLE | - |
| qwen3.8-27b | hard_003 | 0 | - |
| qwen3.8-27b | hard_004 | 1 -> 4 (-1/+4) -> 0 (-4/+0) | Rule 9 x4, Turtle syntax x1 |
| qwen3.8-27b-short | easy_001 | 0 | - |
| qwen3.8-27b-short | easy_002 | 4 -> 4 (-0/+0) -> 4 (-0/+0) -> UNSOLVABLE (-2/+0) | Rule 3 x12 |
| qwen3.8-27b-short | easy_003 | 3 -> 0 (-2/+0) | Rule 3 x3 |
| qwen3.8-27b-short | medium_001 | UNSOLVABLE | - |
| qwen3.8-27b-short | medium_002 | UNSOLVABLE | - |
| qwen3.8-27b-short | medium_004 | UNSOLVABLE | - |
| qwen3.8-27b-short | hard_001 | 0 | - |
| qwen3.8-27b-short | hard_002 | UNSOLVABLE | - |
| qwen3.8-27b-short | hard_003 | 0 | - |
| qwen3.8-27b-short | hard_004 | 0 | - |
| qwen3.8-27b-thinking | easy_001 | 0 | - |
| qwen3.8-27b-thinking | easy_002 | UNSOLVABLE | - |
| qwen3.8-27b-thinking | easy_003 | 2 -> 0 (-2/+0) | Rule 3 x1, Rule 4 x1 |
| qwen3.8-27b-thinking | medium_001 | 8 -> 0 (-8/+0) | Given facts x8 |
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
| qwen3.8-flash-next | medium_002 | 1 -> 1 (-1/+1) -> 0 (-1/+0) | Turtle syntax x1, Given facts x1 |
| qwen3.8-flash-next | medium_004 | UNSOLVABLE | - |
| qwen3.8-flash-next | hard_001 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Given facts x5 |
| qwen3.8-flash-next | hard_002 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-1/+1) -> 1 (-1/+1) | Given facts x4, Turtle syntax x1 |
| qwen3.8-flash-next | hard_003 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Given facts x5 |
| qwen3.8-flash-next | hard_004 | 1 -> 1 (-1/+1) -> 0 (-1/+0) | Given facts x1, Turtle syntax x1 |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| gemma4-12b | easy_001 | 1 | 1 | 2 | - | - | 2070 | 325 | 3.6 |
| gemma4-12b | easy_001 | 2 | 1 | UNSOLVABLE | Rule 3 @ S3 | none | 2527 | 322 | 3.4 |
| gemma4-12b | easy_002 | 1 | 1 | 5 | - | - | 2076 | 360 | 3.8 |
| gemma4-12b | easy_002 | 2 | 1 | UNSOLVABLE | Rule 3 @ S1 | none | 2712 | 183 | 1.9 |
| gemma4-12b | easy_003 | 1 | 1 | 3 | - | - | 2062 | 310 | 3.2 |
| gemma4-12b | easy_003 | 2 | 1 | 1 | Rule 3 @ S3 | none | 2552 | 310 | 3.3 |
| gemma4-12b | easy_003 | 3 | 1 | UNSOLVABLE | Rule 3 @ S2 | none | 2946 | 959 | 10.0 |
| gemma4-12b | medium_001 | 1 | 1 | 2 | - | - | 2434 | 565 | 5.8 |
| gemma4-12b | medium_001 | 2 | 1 | 19 | none | Rule 2 @ B1, Rule 2 @ B2, Rule 2 @ B4, Rule 2 @ B5 (+6 more) | 3131 | 2340 | 24.1 |
| gemma4-12b | medium_001 | 3 | 1 | 2 | Rule 2 @ B1, Rule 2 @ B2, Rule 2 @ B4, Rule 2 @ B5 (+6 more) | none | 6285 | 565 | 6.5 |
| gemma4-12b | medium_001 | 4 | 1 | UNSOLVABLE | Rule 3 @ S2 | none | 6982 | 1357 | 15.2 |
| gemma4-12b | medium_002 | 1 | 1 | 9 | - | - | 2432 | 1406 | 14.6 |
| gemma4-12b | medium_002 | 2 | 1 | UNSOLVABLE | Given facts @ B2, Given facts @ B3, Given facts @ B5, Given facts @ B8 (+4 more) | none | 4175 | 2837 | 30.1 |
| gemma4-12b | medium_004 | 1 | 1 | UNSOLVABLE | - | - | 2436 | 85 | 1.1 |
| gemma4-12b | hard_001 | 1 | 1 | 10 | - | - | 2601 | 855 | 8.8 |
| gemma4-12b | hard_001 | 2 | 1 | UNSOLVABLE | Given facts @ B6, Rule 3 @ S1, Rule 3 @ S2, Rule 4 @ S5 (+3 more) | none | 3936 | 1432 | 15.0 |
| gemma4-12b | hard_002 | 1 | 1 | 10 | - | - | 2579 | 1420 | 14.5 |
| gemma4-12b | hard_002 | 2 | 1 | UNSOLVABLE | Rule 3 @ S4, Rule 3 @ S5, Rule 4 @ S4, Rule 7 @ S5 | none | 4511 | 90 | 1.2 |
| gemma4-12b | hard_003 | 1 | 1 | 4 | - | - | 2574 | 662 | 6.8 |
| gemma4-12b | hard_003 | 2 | 1 | 1 | Rule 3 @ S5, Rule 3 @ S6 | Rule 4 @ S6 | 3475 | 662 | 7.5 |
| gemma4-12b | hard_003 | 3 | 1 | 2 | Rule 4 @ S6 | Rule 3 @ S5 | 4206 | 662 | 7.9 |
| gemma4-12b | hard_003 | 4 | 1 | 1 | Rule 3 @ S5 | Rule 4 @ S6 | 5006 | 662 | 7.3 |
| gemma4-12b | hard_003 | 5 | 1 | UNSOLVABLE | Rule 4 @ S6 | none | 5737 | 270 | 3.3 |
| gemma4-12b | hard_004 | 1 | 1 | 6 | - | - | 2564 | 757 | 7.8 |
| gemma4-12b | hard_004 | 2 | 1 | 1 | Rule 3 @ S1, Rule 3 @ S4 | Rule 4 @ S3 | 3649 | 757 | 8.0 |
| gemma4-12b | hard_004 | 3 | 1 | 5 | Rule 4 @ S3 | Rule 3 @ S3, Rule 3 @ S4, Rule 4 @ S4 | 4475 | 757 | 8.4 |
| gemma4-12b | hard_004 | 4 | 1 | 3 | Rule 3 @ S3, Rule 4 @ S4 | Rule 4 @ S3 | 5497 | 757 | 8.5 |
| gemma4-12b | hard_004 | 5 | 1 | UNSOLVABLE | Rule 3 @ S4, Rule 4 @ S3 | none | 6422 | 731 | 8.2 |
| gemma4-26b-thinking | easy_001 | 1 | 1 | 0 | - | - | 2069 | 3055 | 12.4 |
| gemma4-26b-thinking | easy_002 | 1 | 1 | UNSOLVABLE | - | - | 2075 | 6247 | 29.8 |
| gemma4-26b-thinking | easy_003 | 1 | 1 | 0 | - | - | 2061 | 3786 | 15.8 |
| gemma4-26b-thinking | medium_001 | 1 | 1 | 0 | - | - | 2433 | 7279 | 35.0 |
| gemma4-26b-thinking | medium_002 | 1 | 1 | 0 | - | - | 2431 | 9071 | 46.1 |
| gemma4-26b-thinking | medium_004 | 1 | 1 | UNSOLVABLE | - | - | 2435 | 1661 | 6.4 |
| gemma4-26b-thinking | hard_001 | 1 | 0 | 1 | - | - | 2600 | 8495 | 41.9 |
| gemma4-26b-thinking | hard_001 | 2 | 0 | 1 | none | none | 3236 | 6791 | 34.3 |
| gemma4-26b-thinking | hard_001 | 3 | 1 | 0 | Turtle syntax @ - | none | 3872 | 8645 | 47.9 |
| gemma4-26b-thinking | hard_002 | 1 | 1 | UNSOLVABLE | - | - | 2578 | 20373 | 751.0 |
| gemma4-26b-thinking | hard_003 | 1 | 1 | 2 | - | - | 2573 | 12096 | 69.4 |
| gemma4-26b-thinking | hard_003 | 2 | 1 | 0 | Given facts @ B1, Given facts @ B3 | none | 3246 | 5714 | 27.1 |
| gemma4-26b-thinking | hard_004 | 1 | 0 | 1 | - | - | 2563 | 7847 | 38.3 |
| gemma4-26b-thinking | hard_004 | 2 | 0 | 1 | none | none | 3191 | 10108 | 55.1 |
| gemma4-26b-thinking | hard_004 | 3 | 0 | 1 | none | none | 3797 | 9413 | 53.5 |
| gemma4-26b-thinking | hard_004 | 4 | 1 | 0 | Turtle syntax @ - | none | 4388 | 6924 | 38.5 |
| llama-3.3-70b | easy_001 | 1 | 1 | 2 | - | - | 1947 | 206 | 5.2 |
| llama-3.3-70b | easy_001 | 2 | 1 | 3 | Rule 3 @ S3 | Given facts @ S3, Rule 4 @ S1, Rule 4 @ S2 | 2281 | 206 | 5.2 |
| llama-3.3-70b | easy_001 | 3 | 1 | 2 | Given facts @ S3, Rule 4 @ S1, Rule 4 @ S2 | Rule 3 @ S3 | 2614 | 206 | 5.1 |
| llama-3.3-70b | easy_001 | 4 | 1 | 2 | Rule 3 @ S3 | Rule 3 @ S4, Rule 4 @ S4 | 2948 | 206 | 5.1 |
| llama-3.3-70b | easy_001 | 5 | 1 | 2 | Rule 3 @ S4, Rule 4 @ S4 | Rule 3 @ S3 | 3267 | 206 | 5.1 |
| llama-3.3-70b | easy_002 | 1 | 1 | 4 | - | - | 1953 | 234 | 6.0 |
| llama-3.3-70b | easy_002 | 2 | 1 | 2 | Rule 3 @ S1, Rule 3 @ S3 | Given facts @ S2, Given facts @ S3 | 2409 | 234 | 6.1 |
| llama-3.3-70b | easy_002 | 3 | 1 | 5 | Given facts @ S2, Given facts @ S3 | Rule 3 @ S1 | 2735 | 234 | 5.7 |
| llama-3.3-70b | easy_002 | 4 | 1 | 2 | Rule 3 @ S1 | Rule 4 @ S2, Rule 4 @ S3 | 3239 | 234 | 6.0 |
| llama-3.3-70b | easy_002 | 5 | 1 | 5 | Rule 4 @ S2, Rule 4 @ S3 | Rule 3 @ S1 | 3571 | 234 | 6.0 |
| llama-3.3-70b | easy_003 | 1 | 1 | 3 | - | - | 1939 | 194 | 4.8 |
| llama-3.3-70b | easy_003 | 2 | 1 | 3 | Rule 3 @ S2, Rule 3 @ S3 | Given facts @ S2, Given facts @ S3, Rule 4 @ S1 | 2309 | 194 | 4.8 |
| llama-3.3-70b | easy_003 | 3 | 1 | 3 | Given facts @ S2, Given facts @ S3, Rule 4 @ S1 | Rule 3 @ S2, Rule 3 @ S3 | 2627 | 194 | 4.9 |
| llama-3.3-70b | easy_003 | 4 | 1 | 2 | Rule 3 @ S2, Rule 3 @ S3 | Rule 4 @ S1, Rule 4 @ S2 | 2997 | 194 | 5.0 |
| llama-3.3-70b | easy_003 | 5 | 1 | 3 | Rule 4 @ S1, Rule 4 @ S2 | Rule 3 @ S3 | 3289 | 194 | 4.8 |
| llama-3.3-70b | medium_001 | 1 | 1 | 7 | - | - | 2320 | 411 | 10.0 |
| llama-3.3-70b | medium_001 | 2 | 1 | 6 | Rule 3 @ S1, Rule 3 @ S2, Rule 4 @ S1, Rule 4 @ S2 | Given facts @ S1, Given facts @ S4, Given facts @ S5 | 3065 | 411 | 10.2 |
| llama-3.3-70b | medium_001 | 3 | 1 | 7 | Given facts @ S1, Given facts @ S4, Given facts @ S5 | Rule 3 @ S2, Rule 4 @ S2 | 3678 | 868 | 21.2 |
| llama-3.3-70b | medium_001 | 4 | 1 | 1 | Rule 3 @ S2, Rule 4 @ S2 | Rule 4 @ S5 | 4894 | 411 | 10.4 |
| llama-3.3-70b | medium_001 | 5 | 1 | 2 | Rule 4 @ S5 | Rule 3 @ S2 | 5371 | 411 | 10.2 |
| llama-3.3-70b | medium_002 | 1 | 1 | 5 | - | - | 2318 | 414 | 10.2 |
| llama-3.3-70b | medium_002 | 2 | 1 | 0 | Rule 3 @ S3, Rule 3 @ S4, Rule 7 @ S3, Rule 7 @ S5 (+1 more) | none | 2989 | 414 | 10.2 |
| llama-3.3-70b | medium_004 | 1 | 1 | UNSOLVABLE | - | - | 2322 | 261 | 6.5 |
| llama-3.3-70b | hard_001 | 1 | 1 | 7 | - | - | 2490 | 671 | 16.2 |
| llama-3.3-70b | hard_001 | 2 | 1 | 6 | Rule 4 @ S2, Rule 4 @ S5, Rule 7 @ S2, Rule 9 @ InorganicChemistry | Given facts @ S1, Given facts @ S4, Rule 4 @ S3, Rule 6 @ B2 | 3494 | 688 | 16.9 |
| llama-3.3-70b | hard_001 | 3 | 1 | 4 | Given facts @ S1, Given facts @ S4, Rule 3 @ S1, Rule 4 @ S3 (+1 more) | Rule 4 @ S2, Rule 4 @ S5, Rule 7 @ S2 | 4439 | 688 | 17.0 |
| llama-3.3-70b | hard_001 | 4 | 1 | 3 | Rule 4 @ S2, Rule 4 @ S5, Rule 7 @ S2 | Rule 3 @ S1, Rule 4 @ S3 | 5319 | 688 | 17.0 |
| llama-3.3-70b | hard_001 | 5 | 1 | 2 | Rule 3 @ S1, Rule 4 @ S3 | Rule 3 @ S3, Rule 4 @ S5 | 6175 | 688 | 17.2 |
| llama-3.3-70b | hard_002 | 1 | 1 | 9 | - | - | 2468 | 581 | 14.1 |
| llama-3.3-70b | hard_002 | 2 | 1 | 9 | Rule 3 @ S4, Rule 4 @ S4, Rule 7 @ S4, Rule 9 @ InorganicChemistry (+2 more) | Rule 4 @ S1, Rule 7 @ S5 | 3454 | 629 | 15.5 |
| llama-3.3-70b | hard_002 | 3 | 1 | 4 | Rule 3 @ S5, Rule 7 @ S5 | Given facts @ S4, Rule 3 @ S4 | 4512 | 631 | 15.6 |
| llama-3.3-70b | hard_002 | 4 | 1 | 5 | Given facts @ S4, Rule 3 @ S4, Rule 4 @ S2 | Rule 3 @ S5, Rule 5 @ B8, Rule 7 @ S5 | 5316 | 629 | 15.7 |
| llama-3.3-70b | hard_002 | 5 | 1 | 8 | Rule 5 @ B8 | none | 6189 | 629 | 16.0 |
| llama-3.3-70b | hard_003 | 1 | 1 | 5 | - | - | 2469 | 574 | 13.9 |
| llama-3.3-70b | hard_003 | 2 | 1 | 3 | Rule 3 @ S6, Rule 4 @ S5, Rule 9 @ Genetics, Rule 9 @ MolecularBiology | Given facts @ S3, Given facts @ S5, Given facts @ S6 | 3287 | 611 | 15.1 |
| llama-3.3-70b | hard_003 | 3 | 1 | 1 | Given facts @ S3, Given facts @ S5, Given facts @ S6 | Rule 4 @ S5 | 4019 | 611 | 14.9 |
| llama-3.3-70b | hard_003 | 4 | 1 | 2 | Rule 4 @ S5 | Rule 3 @ S6 | 4696 | 611 | 15.1 |
| llama-3.3-70b | hard_003 | 5 | 1 | 1 | Rule 3 @ S6 | Rule 4 @ S5 | 5443 | 611 | 15.2 |
| llama-3.3-70b | hard_004 | 1 | 1 | 13 | - | - | 2453 | 526 | 12.8 |
| llama-3.3-70b | hard_004 | 2 | 1 | 3 | Given facts @ S1, Given facts @ S3, Given facts @ S4, Given facts @ S5 (+6 more) | Given facts @ S2, Rule 4 @ S2, Rule 4 @ S5 | 3521 | 581 | 14.4 |
| llama-3.3-70b | hard_004 | 3 | 1 | 4 | Given facts @ S2, Rule 4 @ S2, Rule 4 @ S5 | Rule 3 @ S4, Rule 4 @ S4 | 4229 | 590 | 15.1 |
| llama-3.3-70b | hard_004 | 4 | 1 | 3 | Rule 3 @ S4, Rule 4 @ S4 | Given facts @ S5, Rule 4 @ S2, Rule 4 @ S5 | 5033 | 590 | 15.5 |
| llama-3.3-70b | hard_004 | 5 | 1 | 1 | Given facts @ S5, Rule 4 @ S2, Rule 4 @ S5 | Rule 4 @ S3 | 5750 | 590 | 14.8 |
| maki-chat | easy_001 | 1 | 1 | 2 | - | - | 2056 | 260 | 0.8 |
| maki-chat | easy_001 | 2 | 1 | 0 | Rule 3 @ S3 | none | 2453 | 743 | 2.8 |
| maki-chat | easy_002 | 1 | 1 | 12 | - | - | 2062 | 311 | 1.1 |
| maki-chat | easy_002 | 2 | 1 | UNSOLVABLE | Given facts @ B1, Given facts @ B2, Given facts @ B3, Given facts @ B4 (+6 more) | none | 2864 | 322 | 1.6 |
| maki-chat | easy_003 | 1 | 1 | 1 | - | - | 2048 | 257 | 1.0 |
| maki-chat | easy_003 | 2 | 1 | 0 | Rule 3 @ S2 | none | 2392 | 926 | 3.2 |
| maki-chat | medium_001 | 1 | 1 | 9 | - | - | 2441 | 1920 | 6.2 |
| maki-chat | medium_001 | 2 | 1 | UNSOLVABLE | Rule 2 @ B1, Rule 2 @ B2, Rule 3 @ S1, Rule 3 @ S2 (+2 more) | none | 4763 | 2125 | 6.6 |
| maki-chat | medium_002 | 1 | 1 | 0 | - | - | 2439 | 5206 | 15.8 |
| maki-chat | medium_004 | 1 | 0 | 1 | - | - | 2443 | 509 | 1.9 |
| maki-chat | medium_004 | 2 | 1 | UNSOLVABLE | Turtle syntax @ - | none | 3075 | 86 | 0.4 |
| maki-chat | hard_001 | 1 | 0 | 1 | - | - | 2615 | 6608 | 22.4 |
| maki-chat | hard_001 | 2 | 1 | UNSOLVABLE | Turtle syntax @ - | none | 9346 | 430 | 2.2 |
| maki-chat | hard_002 | 1 | 0 | 1 | - | - | 2592 | 7 | 0.3 |
| maki-chat | hard_002 | 2 | 0 | 1 | none | none | 2716 | 7 | 0.2 |
| maki-chat | hard_002 | 3 | 1 | UNSOLVABLE | Turtle syntax @ - | none | 2840 | 1697 | 6.0 |
| maki-chat | hard_003 | 1 | 1 | 0 | - | - | 2593 | 6715 | 20.0 |
| maki-chat | hard_004 | 1 | 1 | 0 | - | - | 2577 | 7280 | 21.4 |
| minicpm5-2b | easy_001 | 1 | 0 | 1 | - | - | 2001 | 2276 | 7.4 |
| minicpm5-2b | easy_001 | 2 | 0 | 1 | none | none | 2415 | 973 | 3.2 |
| minicpm5-2b | easy_001 | 3 | 0 | 1 | none | none | 2829 | 292 | 1.0 |
| minicpm5-2b | easy_001 | 4 | 0 | 1 | none | none | 3243 | 292 | 1.2 |
| minicpm5-2b | easy_001 | 5 | 0 | 1 | none | none | 3657 | 292 | 1.1 |
| minicpm5-2b | easy_002 | 1 | 1 | UNSOLVABLE | - | - | 2007 | 2397 | 7.6 |
| minicpm5-2b | easy_003 | 1 | 1 | 0 | - | - | 1993 | 1612 | 5.2 |
| minicpm5-2b | medium_001 | 1 | 1 | UNSOLVABLE | - | - | 2380 | 2909 | 9.3 |
| minicpm5-2b | medium_002 | 1 | 1 | 23 | - | - | 2378 | 4688 | 15.0 |
| minicpm5-2b | medium_002 | 2 | 1 | 8 | Given facts @ -, Rule 1 @ S2, Rule 1 @ S3, Rule 1 @ S4 (+12 more) | Rule 6 @ B3, Rule 6 @ B7, Rule 6 @ B8 | 3373 | 11087 | 36.2 |
| minicpm5-2b | medium_002 | 3 | 1 | 8 | none | none | 4096 | 449 | 1.6 |
| minicpm5-2b | medium_002 | 4 | 1 | 8 | none | none | 4819 | 4022 | 13.0 |
| minicpm5-2b | medium_002 | 5 | 1 | 8 | none | none | 5542 | 449 | 1.7 |
| minicpm5-2b | medium_004 | 1 | 1 | UNSOLVABLE | - | - | 2382 | 1445 | 4.8 |
| minicpm5-2b | hard_001 | 1 | 1 | UNSOLVABLE | - | - | 2544 | 9065 | 29.1 |
| minicpm5-2b | hard_002 | 1 | 1 | UNSOLVABLE | - | - | 2525 | 10405 | 33.4 |
| minicpm5-2b | hard_003 | 1 | 1 | UNSOLVABLE | - | - | 2520 | 5281 | 16.8 |
| minicpm5-2b | hard_004 | 1 | 1 | 3 | - | - | 2509 | 6152 | 19.7 |
| minicpm5-2b | hard_004 | 2 | 1 | 12 | Rule 3 @ S1 | Given facts @ B1, Given facts @ B2, Given facts @ B3, Given facts @ B4 (+8 more) | 4903 | 9040 | 29.4 |
| minicpm5-2b | hard_004 | 3 | 1 | 0 | Given facts @ B1, Given facts @ B2, Given facts @ B3, Given facts @ B4 (+8 more) | none | 5945 | 5036 | 16.4 |
| ministral-3-14b | easy_001 | 1 | 1 | 2 | - | - | 2002 | 242 | 1.5 |
| ministral-3-14b | easy_001 | 2 | 1 | 2 | none | Rule 4 @ S1 | 2368 | 242 | 2.1 |
| ministral-3-14b | easy_001 | 3 | 1 | 2 | Rule 3 @ S3, Rule 4 @ S1 | Given facts @ S4, Rule 3 @ S4 | 2717 | 242 | 1.6 |
| ministral-3-14b | easy_001 | 4 | 1 | UNSOLVABLE | Given facts @ S4, Rule 3 @ S4 | none | 3064 | 119 | 0.8 |
| ministral-3-14b | easy_002 | 1 | 1 | 4 | - | - | 2008 | 220 | 1.3 |
| ministral-3-14b | easy_002 | 2 | 1 | 5 | Rule 2 @ B1, Rule 2 @ B3, Rule 2 @ B7, Rule 2 @ B8 | Rule 3 @ S1 | 2332 | 256 | 1.6 |
| ministral-3-14b | easy_002 | 3 | 1 | 3 | none | Rule 4 @ S3 | 2852 | 256 | 1.6 |
| ministral-3-14b | easy_002 | 4 | 1 | UNSOLVABLE | Rule 3 @ S1, Rule 4 @ S3 | none | 3262 | 116 | 0.9 |
| ministral-3-14b | easy_003 | 1 | 1 | 2 | - | - | 1994 | 224 | 1.5 |
| ministral-3-14b | easy_003 | 2 | 1 | UNSOLVABLE | Rule 3 @ S3, Rule 4 @ S1 | none | 2325 | 129 | 1.1 |
| ministral-3-14b | medium_001 | 1 | 1 | 4 | - | - | 2360 | 405 | 2.4 |
| ministral-3-14b | medium_001 | 2 | 1 | UNSOLVABLE | Given facts @ B6, Rule 3 @ S2, Rule 4 @ S5 | none | 2947 | 59 | 0.5 |
| ministral-3-14b | medium_002 | 1 | 1 | 2 | - | - | 2360 | 523 | 3.0 |
| ministral-3-14b | medium_002 | 2 | 1 | 2 | Rule 3 @ S3 | Rule 4 @ S5, Rule 7 @ S5 | 3005 | 536 | 3.3 |
| ministral-3-14b | medium_002 | 3 | 1 | 2 | Rule 4 @ S5, Rule 7 @ S5 | Rule 3 @ S3 | 3648 | 549 | 3.1 |
| ministral-3-14b | medium_002 | 4 | 1 | 1 | Rule 3 @ S3 | Given facts @ - | 4319 | 557 | 3.2 |
| ministral-3-14b | medium_002 | 5 | 1 | 3 | Given facts @ - | Given facts @ B2, Given facts @ B3, Given facts @ B8 | 4939 | 481 | 3.0 |
| ministral-3-14b | medium_004 | 1 | 1 | 9 | - | - | 2363 | 430 | 2.7 |
| ministral-3-14b | medium_004 | 2 | 1 | 9 | Rule 3 @ S2 | Given facts @ B4, Given facts @ S2 | 3193 | 423 | 2.5 |
| ministral-3-14b | medium_004 | 3 | 1 | 10 | Given facts @ B4, Given facts @ S2, Rule 3 @ S1, Rule 4 @ S1 (+1 more) | Rule 3 @ S2 | 3975 | 531 | 3.2 |
| ministral-3-14b | medium_004 | 4 | 0 | 1 | Rule 3 @ S2, Rule 4 @ S3, Rule 7 @ S2, Rule 7 @ Series1 (+1 more) | Turtle syntax @ - | 4970 | 560 | 3.4 |
| ministral-3-14b | medium_004 | 5 | 0 | 1 | none | none | 5648 | 545 | 3.4 |
| ministral-3-14b | hard_001 | 1 | 1 | 26 | - | - | 2537 | 876 | 5.1 |
| ministral-3-14b | hard_001 | 2 | 1 | 9 | Given facts @ B1, Rule 3 @ S1, Rule 3 @ S2, Rule 3 @ S3 (+8 more) | Given facts @ -, Given facts @ S2, Given facts @ S3, Given facts @ S4 (+3 more) | 4364 | 910 | 5.3 |
| ministral-3-14b | hard_001 | 3 | 1 | 8 | Given facts @ -, Given facts @ S2, Given facts @ S3, Given facts @ S4 (+4 more) | Given facts @ S1, Rule 3 @ S2, Rule 3 @ S3, Rule 5 @ B11 (+3 more) | 5609 | 841 | 5.5 |
| ministral-3-14b | hard_001 | 4 | 1 | 8 | Given facts @ S1, Rule 3 @ S2, Rule 3 @ S3, Rule 5 @ B11 (+2 more) | Given facts @ -, Given facts @ S2, Rule 4 @ S6, Rule 4 @ S7 (+3 more) | 6818 | 946 | 5.6 |
| ministral-3-14b | hard_001 | 5 | 0 | 1 | Given facts @ -, Given facts @ S2, Rule 4 @ S6, Rule 4 @ S7 (+4 more) | Turtle syntax @ - | 8044 | 199 | 1.4 |
| ministral-3-14b | hard_002 | 1 | 1 | UNSOLVABLE | - | - | 2512 | 180 | 1.2 |
| ministral-3-14b | hard_003 | 1 | 1 | 9 | - | - | 2513 | 572 | 3.2 |
| ministral-3-14b | hard_003 | 2 | 1 | UNSOLVABLE | Given facts @ B1, Rule 3 @ S6, Rule 4 @ S4, Rule 4 @ S5 (+3 more) | none | 3465 | 191 | 1.2 |
| ministral-3-14b | hard_004 | 1 | 1 | 13 | - | - | 2497 | 639 | 3.7 |
| ministral-3-14b | hard_004 | 2 | 1 | 5 | Given facts @ B1, Given facts @ B2, Given facts @ B3, Given facts @ B4 (+7 more) | Rule 4 @ S4, Rule 9 @ Genetics, Rule 9 @ InorganicChemistry, Rule 9 @ Mechanics (+1 more) | 3619 | 679 | 4.0 |
| ministral-3-14b | hard_004 | 3 | 1 | 5 | Rule 4 @ S4, Rule 9 @ Genetics, Rule 9 @ InorganicChemistry, Rule 9 @ Mechanics (+1 more) | Given facts @ -, Rule 3 @ S1 | 4511 | 712 | 4.3 |
| ministral-3-14b | hard_004 | 4 | 1 | 2 | Rule 3 @ S1 | Rule 4 @ S4 | 5472 | 764 | 4.9 |
| ministral-3-14b | hard_004 | 5 | 1 | UNSOLVABLE | Given facts @ -, Rule 4 @ S4 | none | 6331 | 210 | 1.7 |
| qwen3.5-122b | easy_001 | 1 | 1 | 2 | - | - | 2056 | 231 | 2.5 |
| qwen3.5-122b | easy_001 | 2 | 1 | 2 | none | none | 2418 | 231 | 2.4 |
| qwen3.5-122b | easy_001 | 3 | 1 | 2 | none | none | 2780 | 231 | 2.5 |
| qwen3.5-122b | easy_001 | 4 | 1 | UNSOLVABLE | Rule 3 @ S3 | none | 3142 | 1037 | 9.1 |
| qwen3.5-122b | easy_002 | 1 | 1 | 17 | - | - | 2062 | 328 | 3.1 |
| qwen3.5-122b | easy_002 | 2 | 1 | 17 | none | none | 3105 | 328 | 3.1 |
| qwen3.5-122b | easy_002 | 3 | 1 | 11 | Rule 4 @ S1 | Rule 4 @ S3 | 4148 | 337 | 3.2 |
| qwen3.5-122b | easy_002 | 4 | 1 | 13 | Rule 4 @ S3 | none | 4901 | 337 | 3.4 |
| qwen3.5-122b | easy_002 | 5 | 1 | 17 | none | Rule 4 @ S1 | 5779 | 337 | 3.1 |
| qwen3.5-122b | easy_003 | 1 | 1 | 7 | - | - | 2048 | 264 | 2.4 |
| qwen3.5-122b | easy_003 | 2 | 1 | 3 | Given facts @ S1, Given facts @ S2, Given facts @ S3, Rule 3 @ Shelf_S2 | Rule 3 @ S2 | 2611 | 243 | 2.7 |
| qwen3.5-122b | easy_003 | 3 | 1 | 3 | none | none | 3029 | 243 | 2.4 |
| qwen3.5-122b | easy_003 | 4 | 1 | 3 | none | none | 3447 | 243 | 2.5 |
| qwen3.5-122b | easy_003 | 5 | 1 | UNSOLVABLE | Given facts @ -, Rule 3 @ S2 | none | 3865 | 2409 | 20.8 |
| qwen3.5-122b | medium_001 | 1 | 1 | 12 | - | - | 2441 | 534 | 4.7 |
| qwen3.5-122b | medium_001 | 2 | 1 | 16 | none | Given facts @ B1, Given facts @ B2, Given facts @ B3, Given facts @ B4 (+4 more) | 3551 | 518 | 4.8 |
| qwen3.5-122b | medium_001 | 3 | 1 | 8 | Given facts @ B1, Given facts @ B2, Given facts @ B3, Given facts @ B4 (+4 more) | none | 4678 | 498 | 4.8 |
| qwen3.5-122b | medium_001 | 4 | 1 | 8 | none | none | 5530 | 498 | 4.7 |
| qwen3.5-122b | medium_001 | 5 | 0 | 1 | Given facts @ -, Given facts @ S1, Given facts @ S2, Given facts @ S3 (+3 more) | Turtle syntax @ - | 6382 | 465 | 4.4 |
| qwen3.5-122b | medium_002 | 1 | 1 | 10 | - | - | 2439 | 494 | 4.4 |
| qwen3.5-122b | medium_002 | 2 | 1 | 1 | Rule 3 @ S3, Rule 4 @ S3 | none | 3435 | 469 | 4.2 |
| qwen3.5-122b | medium_002 | 3 | 1 | 0 | Rule 7 @ S3 | none | 3987 | 469 | 4.4 |
| qwen3.5-122b | medium_004 | 1 | 1 | UNSOLVABLE | - | - | 2443 | 126 | 1.6 |
| qwen3.5-122b | hard_001 | 1 | 1 | UNSOLVABLE | - | - | 2615 | 8087 | 68.4 |
| qwen3.5-122b | hard_002 | 1 | 1 | UNSOLVABLE | - | - | 2592 | 10769 | 91.2 |
| qwen3.5-122b | hard_003 | 1 | 1 | 0 | - | - | 2593 | 7299 | 61.7 |
| qwen3.5-122b | hard_004 | 1 | 1 | UNSOLVABLE | - | - | 2577 | 6122 | 51.7 |
| qwen3.5-122b-thinking | easy_001 | 1 | 1 | 0 | - | - | 2054 | 4737 | 40.3 |
| qwen3.5-122b-thinking | easy_002 | 1 | 1 | UNSOLVABLE | - | - | 2060 | 4865 | 41.1 |
| qwen3.5-122b-thinking | easy_003 | 1 | 1 | 0 | - | - | 2046 | 3676 | 31.2 |
| qwen3.5-122b-thinking | medium_001 | 1 | 1 | 0 | - | - | 2439 | 8799 | 74.7 |
| qwen3.5-122b-thinking | medium_002 | 1 | 1 | 0 | - | - | 2437 | 10827 | 91.7 |
| qwen3.5-122b-thinking | medium_004 | 1 | 1 | UNSOLVABLE | - | - | 2441 | 5615 | 47.6 |
| qwen3.5-122b-thinking | hard_001 | 1 | 1 | 0 | - | - | 2613 | 15250 | 129.6 |
| qwen3.5-122b-thinking | hard_002 | 1 | 1 | UNSOLVABLE | - | - | 2590 | 13214 | 112.2 |
| qwen3.5-122b-thinking | hard_003 | 1 | 1 | 1 | - | - | 2591 | 10404 | 88.2 |
| qwen3.5-122b-thinking | hard_003 | 2 | 1 | 0 | Given facts @ B7 | none | 3454 | 1789 | 15.4 |
| qwen3.5-122b-thinking | hard_004 | 1 | 1 | 0 | - | - | 2575 | 10613 | 90.0 |
| qwen3.6-36b | easy_001 | 1 | 1 | 1 | - | - | 2056 | 252 | 1.7 |
| qwen3.6-36b | easy_001 | 2 | 0 | 1 | Rule 4 @ S3 | Turtle syntax @ - | 2375 | 1193 | 6.3 |
| qwen3.6-36b | easy_001 | 3 | 1 | 0 | Turtle syntax @ - | none | 3690 | 251 | 1.5 |
| qwen3.6-36b | easy_002 | 1 | 1 | 5 | - | - | 2062 | 286 | 1.7 |
| qwen3.6-36b | easy_002 | 2 | 1 | 2 | Rule 3 @ S1 | Rule 4 @ S2, Rule 4 @ S3 | 2624 | 286 | 1.7 |
| qwen3.6-36b | easy_002 | 3 | 1 | 6 | Rule 4 @ S2, Rule 4 @ S3 | Rule 3 @ S1, Rule 3 @ S3 | 3011 | 286 | 1.6 |
| qwen3.6-36b | easy_002 | 4 | 1 | 6 | none | none | 3622 | 286 | 1.7 |
| qwen3.6-36b | easy_002 | 5 | 1 | 6 | none | none | 4233 | 286 | 1.8 |
| qwen3.6-36b | easy_003 | 1 | 1 | 1 | - | - | 2048 | 231 | 1.6 |
| qwen3.6-36b | easy_003 | 2 | 1 | 1 | none | none | 2362 | 231 | 1.8 |
| qwen3.6-36b | easy_003 | 3 | 1 | 0 | Rule 3 @ S2 | none | 2676 | 231 | 1.4 |
| qwen3.6-36b | medium_001 | 1 | 1 | 2 | - | - | 2441 | 467 | 2.7 |
| qwen3.6-36b | medium_001 | 2 | 1 | 1 | Rule 3 @ S2 | Rule 4 @ S4 | 3039 | 467 | 2.7 |
| qwen3.6-36b | medium_001 | 3 | 1 | 2 | Rule 4 @ S4 | Rule 3 @ S2 | 3574 | 467 | 2.8 |
| qwen3.6-36b | medium_001 | 4 | 1 | 1 | Rule 3 @ S2 | Rule 4 @ S4 | 4172 | 467 | 2.8 |
| qwen3.6-36b | medium_001 | 5 | 1 | 2 | Rule 4 @ S4 | Rule 3 @ S2 | 4707 | 467 | 2.9 |
| qwen3.6-36b | medium_002 | 1 | 1 | 4 | - | - | 2439 | 470 | 2.6 |
| qwen3.6-36b | medium_002 | 2 | 1 | 0 | Given facts @ S1, Rule 4 @ S5, Rule 7 @ S5 | none | 3100 | 5408 | 28.4 |
| qwen3.6-36b | medium_004 | 1 | 0 | 1 | - | - | 2443 | 6 | 0.1 |
| qwen3.6-36b | medium_004 | 2 | 0 | 1 | none | none | 2559 | 833 | 4.4 |
| qwen3.6-36b | medium_004 | 3 | 0 | 1 | none | none | 3521 | 164 | 1.0 |
| qwen3.6-36b | medium_004 | 4 | 0 | 1 | none | none | 3814 | 504 | 2.9 |
| qwen3.6-36b | medium_004 | 5 | 0 | 1 | none | none | 4447 | 295 | 1.8 |
| qwen3.6-36b | hard_001 | 1 | 1 | 6 | - | - | 2615 | 757 | 4.1 |
| qwen3.6-36b | hard_001 | 2 | 1 | 1 | Rule 3 @ S1, Rule 3 @ S5, Rule 4 @ S2, Rule 7 @ S2 (+1 more) | Rule 4 @ S5 | 3682 | 776 | 4.4 |
| qwen3.6-36b | hard_001 | 3 | 1 | 2 | Rule 4 @ S5 | Rule 4 @ S2, Rule 7 @ S2 | 4526 | 776 | 4.4 |
| qwen3.6-36b | hard_001 | 4 | 1 | 1 | Rule 4 @ S2, Rule 7 @ S2 | Rule 4 @ S5 | 5419 | 776 | 4.2 |
| qwen3.6-36b | hard_001 | 5 | 1 | 0 | Rule 4 @ S5 | none | 6263 | 776 | 4.2 |
| qwen3.6-36b | hard_002 | 1 | 1 | 9 | - | - | 2592 | 661 | 3.7 |
| qwen3.6-36b | hard_002 | 2 | 1 | 6 | Rule 3 @ S2, Rule 4 @ S2, Rule 9 @ InorganicChemistry, Rule 9 @ Optics (+1 more) | Rule 3 @ S4, Rule 4 @ S4 | 3670 | 715 | 4.0 |
| qwen3.6-36b | hard_002 | 3 | 1 | UNSOLVABLE | Rule 3 @ S4, Rule 3 @ S5, Rule 4 @ S3, Rule 4 @ S4 | none | 4685 | 4008 | 21.2 |
| qwen3.6-36b | hard_003 | 1 | 1 | 11 | - | - | 2593 | 765 | 4.1 |
| qwen3.6-36b | hard_003 | 2 | 1 | 11 | none | none | 3927 | 765 | 4.1 |
| qwen3.6-36b | hard_003 | 3 | 1 | 2 | Rule 3 @ S1, Rule 3 @ S6, Rule 4 @ S6 | Rule 4 @ S5 | 5261 | 765 | 4.5 |
| qwen3.6-36b | hard_003 | 4 | 1 | 6 | Rule 4 @ S5 | Rule 3 @ S6, Rule 4 @ S6 | 6127 | 765 | 4.4 |
| qwen3.6-36b | hard_003 | 5 | 1 | 3 | Rule 3 @ S6, Rule 4 @ S6 | Rule 3 @ S5 | 7201 | 765 | 4.3 |
| qwen3.6-36b | hard_004 | 1 | 0 | 1 | - | - | 2577 | 6139 | 32.3 |
| qwen3.6-36b | hard_004 | 2 | 1 | UNSOLVABLE | Turtle syntax @ - | none | 8844 | 300 | 2.0 |
| qwen3.6-36b-thinking | easy_001 | 1 | 1 | 0 | - | - | 2054 | 3151 | 16.5 |
| qwen3.6-36b-thinking | easy_002 | 1 | 1 | UNSOLVABLE | - | - | 2060 | 4153 | 21.7 |
| qwen3.6-36b-thinking | easy_003 | 1 | 1 | 0 | - | - | 2046 | 1999 | 10.4 |
| qwen3.6-36b-thinking | medium_001 | 1 | 1 | 0 | - | - | 2439 | 7229 | 37.8 |
| qwen3.6-36b-thinking | medium_002 | 1 | 1 | 1 | - | - | 2437 | 6880 | 36.1 |
| qwen3.6-36b-thinking | medium_002 | 2 | 1 | 0 | Given facts @ S1 | none | 3024 | 6711 | 35.6 |
| qwen3.6-36b-thinking | medium_004 | 1 | 1 | UNSOLVABLE | - | - | 2441 | 2525 | 13.4 |
| qwen3.6-36b-thinking | hard_001 | 1 | 1 | 2 | - | - | 2613 | 12506 | 69.4 |
| qwen3.6-36b-thinking | hard_001 | 2 | 1 | 0 | Given facts @ - | none | 3594 | 5261 | 28.1 |
| qwen3.6-36b-thinking | hard_002 | 1 | 1 | UNSOLVABLE | - | - | 2590 | 10153 | 53.4 |
| qwen3.6-36b-thinking | hard_003 | 1 | 1 | UNSOLVABLE | - | - | 2591 | 6759 | 35.5 |
| qwen3.6-36b-thinking | hard_004 | 1 | 1 | 0 | - | - | 2575 | 8516 | 44.9 |
| qwen3.8-27b | easy_001 | 1 | 1 | 0 | - | - | 2056 | 1050 | 3.7 |
| qwen3.8-27b | easy_002 | 1 | 1 | 1 | - | - | 2062 | 292 | 1.1 |
| qwen3.8-27b | easy_002 | 2 | 1 | UNSOLVABLE | Rule 4 @ S3 | none | 2426 | 301 | 1.4 |
| qwen3.8-27b | easy_003 | 1 | 1 | 0 | - | - | 2048 | 235 | 0.9 |
| qwen3.8-27b | medium_001 | 1 | 1 | 0 | - | - | 2441 | 5057 | 15.8 |
| qwen3.8-27b | medium_002 | 1 | 1 | 0 | - | - | 2439 | 5340 | 17.4 |
| qwen3.8-27b | medium_004 | 1 | 1 | UNSOLVABLE | - | - | 2443 | 209 | 1.2 |
| qwen3.8-27b | hard_001 | 1 | 0 | 1 | - | - | 2615 | 10093 | 33.0 |
| qwen3.8-27b | hard_001 | 2 | 1 | UNSOLVABLE | Turtle syntax @ - | none | 12832 | 186 | 0.9 |
| qwen3.8-27b | hard_002 | 1 | 1 | UNSOLVABLE | - | - | 2592 | 5267 | 17.6 |
| qwen3.8-27b | hard_003 | 1 | 1 | 0 | - | - | 2593 | 2936 | 8.8 |
| qwen3.8-27b | hard_004 | 1 | 0 | 1 | - | - | 2577 | 7567 | 23.2 |
| qwen3.8-27b | hard_004 | 2 | 1 | 4 | Turtle syntax @ - | Rule 9 @ Genetics, Rule 9 @ InorganicChemistry, Rule 9 @ Mechanics, Rule 9 @ OrganicChemistry | 10268 | 737 | 2.1 |
| qwen3.8-27b | hard_004 | 3 | 1 | 0 | Rule 9 @ Genetics, Rule 9 @ InorganicChemistry, Rule 9 @ Mechanics, Rule 9 @ OrganicChemistry | none | 11201 | 763 | 2.0 |
| qwen3.8-27b-short | easy_001 | 1 | 1 | 0 | - | - | 2056 | 272 | 0.9 |
| qwen3.8-27b-short | easy_002 | 1 | 1 | 4 | - | - | 2062 | 292 | 1.0 |
| qwen3.8-27b-short | easy_002 | 2 | 1 | 4 | none | none | 2585 | 292 | 0.9 |
| qwen3.8-27b-short | easy_002 | 3 | 1 | 4 | none | none | 3108 | 292 | 0.9 |
| qwen3.8-27b-short | easy_002 | 4 | 1 | UNSOLVABLE | Rule 3 @ S1, Rule 3 @ S3 | none | 3631 | 366 | 1.8 |
| qwen3.8-27b-short | easy_003 | 1 | 1 | 3 | - | - | 2048 | 257 | 0.9 |
| qwen3.8-27b-short | easy_003 | 2 | 1 | 0 | Rule 3 @ S2, Rule 3 @ S3 | none | 2489 | 878 | 2.8 |
| qwen3.8-27b-short | medium_001 | 1 | 1 | UNSOLVABLE | - | - | 2441 | 4196 | 13.3 |
| qwen3.8-27b-short | medium_002 | 1 | 1 | UNSOLVABLE | - | - | 2439 | 4888 | 15.0 |
| qwen3.8-27b-short | medium_004 | 1 | 1 | UNSOLVABLE | - | - | 2443 | 165 | 0.9 |
| qwen3.8-27b-short | hard_001 | 1 | 1 | 0 | - | - | 2615 | 8719 | 25.6 |
| qwen3.8-27b-short | hard_002 | 1 | 1 | UNSOLVABLE | - | - | 2592 | 5028 | 18.2 |
| qwen3.8-27b-short | hard_003 | 1 | 1 | 0 | - | - | 2593 | 8318 | 24.5 |
| qwen3.8-27b-short | hard_004 | 1 | 1 | 0 | - | - | 2577 | 7866 | 22.9 |
| qwen3.8-27b-thinking | easy_001 | 1 | 1 | 0 | - | - | 2054 | 798 | 2.5 |
| qwen3.8-27b-thinking | easy_002 | 1 | 1 | UNSOLVABLE | - | - | 2060 | 1721 | 6.3 |
| qwen3.8-27b-thinking | easy_003 | 1 | 1 | 2 | - | - | 2046 | 715 | 2.0 |
| qwen3.8-27b-thinking | easy_003 | 2 | 1 | 0 | Rule 3 @ S1, Rule 4 @ S1 | none | 2418 | 879 | 2.4 |
| qwen3.8-27b-thinking | medium_001 | 1 | 1 | 8 | - | - | 2439 | 1995 | 6.1 |
| qwen3.8-27b-thinking | medium_001 | 2 | 1 | 0 | Given facts @ B1, Given facts @ B2, Given facts @ B3, Given facts @ B4 (+4 more) | none | 3242 | 1337 | 3.8 |
| qwen3.8-27b-thinking | medium_002 | 1 | 1 | 0 | - | - | 2437 | 3218 | 10.1 |
| qwen3.8-27b-thinking | medium_004 | 1 | 1 | UNSOLVABLE | - | - | 2441 | 852 | 2.6 |
| qwen3.8-27b-thinking | hard_001 | 1 | 1 | 0 | - | - | 2613 | 6869 | 21.5 |
| qwen3.8-27b-thinking | hard_002 | 1 | 1 | UNSOLVABLE | - | - | 2590 | 10352 | 35.8 |
| qwen3.8-27b-thinking | hard_003 | 1 | 1 | 0 | - | - | 2591 | 2968 | 8.3 |
| qwen3.8-27b-thinking | hard_004 | 1 | 1 | 0 | - | - | 2575 | 3933 | 11.5 |
| qwen3.8-flash-next | easy_001 | 1 | 1 | 0 | - | - | 2092 | 1086 | 4.8 |
| qwen3.8-flash-next | easy_002 | 1 | 1 | UNSOLVABLE | - | - | 2098 | 1820 | 9.6 |
| qwen3.8-flash-next | easy_003 | 1 | 1 | 0 | - | - | 2084 | 760 | 3.6 |
| qwen3.8-flash-next | medium_001 | 1 | 1 | 0 | - | - | 2477 | 2946 | 13.3 |
| qwen3.8-flash-next | medium_002 | 1 | 0 | 1 | - | - | 2475 | 4096 | 17.7 |
| qwen3.8-flash-next | medium_002 | 2 | 1 | 1 | Turtle syntax @ - | Given facts @ - | 3025 | 4096 | 20.0 |
| qwen3.8-flash-next | medium_002 | 3 | 1 | 0 | Given facts @ - | none | 3100 | 2604 | 11.8 |
| qwen3.8-flash-next | medium_004 | 1 | 1 | UNSOLVABLE | - | - | 2479 | 810 | 3.9 |
| qwen3.8-flash-next | hard_001 | 1 | 1 | 1 | - | - | 2651 | 4096 | 19.6 |
| qwen3.8-flash-next | hard_001 | 2 | 1 | 1 | none | none | 2726 | 4096 | 18.3 |
| qwen3.8-flash-next | hard_001 | 3 | 1 | 1 | none | none | 2801 | 4096 | 18.8 |
| qwen3.8-flash-next | hard_001 | 4 | 1 | 1 | none | none | 2876 | 4096 | 19.3 |
| qwen3.8-flash-next | hard_001 | 5 | 1 | 1 | none | none | 2951 | 4096 | 19.3 |
| qwen3.8-flash-next | hard_002 | 1 | 1 | 1 | - | - | 2628 | 4096 | 20.3 |
| qwen3.8-flash-next | hard_002 | 2 | 1 | 1 | none | none | 2703 | 4096 | 20.1 |
| qwen3.8-flash-next | hard_002 | 3 | 1 | 1 | none | none | 2778 | 4096 | 20.3 |
| qwen3.8-flash-next | hard_002 | 4 | 0 | 1 | Given facts @ - | Turtle syntax @ - | 2853 | 4096 | 18.7 |
| qwen3.8-flash-next | hard_002 | 5 | 1 | 1 | Turtle syntax @ - | Given facts @ - | 2939 | 4096 | 20.1 |
| qwen3.8-flash-next | hard_003 | 1 | 1 | 1 | - | - | 2629 | 4096 | 18.6 |
| qwen3.8-flash-next | hard_003 | 2 | 1 | 1 | none | none | 2704 | 4096 | 18.5 |
| qwen3.8-flash-next | hard_003 | 3 | 1 | 1 | none | none | 2779 | 4096 | 19.4 |
| qwen3.8-flash-next | hard_003 | 4 | 1 | 1 | none | none | 2854 | 4096 | 19.4 |
| qwen3.8-flash-next | hard_003 | 5 | 1 | 1 | none | none | 2929 | 4096 | 18.2 |
| qwen3.8-flash-next | hard_004 | 1 | 1 | 1 | - | - | 2613 | 4096 | 19.1 |
| qwen3.8-flash-next | hard_004 | 2 | 0 | 1 | Given facts @ - | Turtle syntax @ - | 2688 | 4096 | 18.8 |
| qwen3.8-flash-next | hard_004 | 3 | 1 | 0 | Turtle syntax @ - | none | 2981 | 3333 | 14.5 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| gemma4-12b | easy_001 | 2 | 7.0 | 7.3 |
| gemma4-12b | easy_002 | 2 | 5.7 | 5.9 |
| gemma4-12b | easy_003 | 3 | 16.5 | 16.9 |
| gemma4-12b | medium_001 | 4 | 51.7 | 52.4 |
| gemma4-12b | medium_002 | 2 | 44.8 | 45.0 |
| gemma4-12b | medium_004 | 1 | 1.1 | 1.1 |
| gemma4-12b | hard_001 | 2 | 23.8 | 24.1 |
| gemma4-12b | hard_002 | 2 | 15.8 | 16.1 |
| gemma4-12b | hard_003 | 5 | 32.7 | 33.9 |
| gemma4-12b | hard_004 | 5 | 40.9 | 42.1 |
| gemma4-26b-thinking | easy_001 | 1 | 12.4 | 12.6 |
| gemma4-26b-thinking | easy_002 | 1 | 29.8 | 29.8 |
| gemma4-26b-thinking | easy_003 | 1 | 15.8 | 15.9 |
| gemma4-26b-thinking | medium_001 | 1 | 35.0 | 35.3 |
| gemma4-26b-thinking | medium_002 | 1 | 46.1 | 46.4 |
| gemma4-26b-thinking | medium_004 | 1 | 6.4 | 6.5 |
| gemma4-26b-thinking | hard_001 | 3 | 124.1 | 124.4 |
| gemma4-26b-thinking | hard_002 | 1 | 751.0 | 751.1 |
| gemma4-26b-thinking | hard_003 | 2 | 96.4 | 97.0 |
| gemma4-26b-thinking | hard_004 | 4 | 185.4 | 185.7 |
| llama-3.3-70b | easy_001 | 5 | 25.7 | 26.7 |
| llama-3.3-70b | easy_002 | 5 | 29.8 | 30.7 |
| llama-3.3-70b | easy_003 | 5 | 24.4 | 25.3 |
| llama-3.3-70b | medium_001 | 5 | 62.0 | 63.2 |
| llama-3.3-70b | medium_002 | 2 | 20.4 | 20.9 |
| llama-3.3-70b | medium_004 | 1 | 6.5 | 6.5 |
| llama-3.3-70b | hard_001 | 5 | 84.3 | 85.7 |
| llama-3.3-70b | hard_002 | 5 | 76.9 | 78.3 |
| llama-3.3-70b | hard_003 | 5 | 74.3 | 75.8 |
| llama-3.3-70b | hard_004 | 5 | 72.6 | 74.0 |
| maki-chat | easy_001 | 2 | 3.6 | 4.0 |
| maki-chat | easy_002 | 2 | 2.8 | 3.0 |
| maki-chat | easy_003 | 2 | 4.2 | 4.6 |
| maki-chat | medium_001 | 2 | 12.8 | 13.0 |
| maki-chat | medium_002 | 1 | 15.8 | 16.1 |
| maki-chat | medium_004 | 2 | 2.2 | 2.3 |
| maki-chat | hard_001 | 2 | 24.6 | 24.6 |
| maki-chat | hard_002 | 3 | 6.5 | 6.6 |
| maki-chat | hard_003 | 1 | 20.0 | 20.3 |
| maki-chat | hard_004 | 1 | 21.4 | 21.7 |
| minicpm5-2b | easy_001 | 5 | 13.9 | 14.0 |
| minicpm5-2b | easy_002 | 1 | 7.6 | 7.6 |
| minicpm5-2b | easy_003 | 1 | 5.2 | 5.3 |
| minicpm5-2b | medium_001 | 1 | 9.3 | 9.3 |
| minicpm5-2b | medium_002 | 5 | 67.6 | 69.0 |
| minicpm5-2b | medium_004 | 1 | 4.8 | 4.8 |
| minicpm5-2b | hard_001 | 1 | 29.1 | 29.1 |
| minicpm5-2b | hard_002 | 1 | 33.4 | 33.4 |
| minicpm5-2b | hard_003 | 1 | 16.8 | 16.8 |
| minicpm5-2b | hard_004 | 3 | 65.4 | 66.2 |
| ministral-3-14b | easy_001 | 4 | 6.0 | 6.5 |
| ministral-3-14b | easy_002 | 4 | 5.4 | 6.0 |
| ministral-3-14b | easy_003 | 2 | 2.6 | 2.8 |
| ministral-3-14b | medium_001 | 2 | 2.9 | 3.1 |
| ministral-3-14b | medium_002 | 5 | 15.6 | 16.9 |
| ministral-3-14b | medium_004 | 5 | 15.2 | 16.0 |
| ministral-3-14b | hard_001 | 5 | 22.9 | 24.2 |
| ministral-3-14b | hard_002 | 1 | 1.2 | 1.2 |
| ministral-3-14b | hard_003 | 2 | 4.4 | 4.7 |
| ministral-3-14b | hard_004 | 5 | 18.6 | 19.7 |
| qwen3.5-122b | easy_001 | 4 | 16.4 | 17.0 |
| qwen3.5-122b | easy_002 | 5 | 15.8 | 16.8 |
| qwen3.5-122b | easy_003 | 5 | 30.8 | 31.7 |
| qwen3.5-122b | medium_001 | 5 | 23.4 | 24.4 |
| qwen3.5-122b | medium_002 | 3 | 13.1 | 13.8 |
| qwen3.5-122b | medium_004 | 1 | 1.6 | 1.6 |
| qwen3.5-122b | hard_001 | 1 | 68.4 | 68.4 |
| qwen3.5-122b | hard_002 | 1 | 91.2 | 91.2 |
| qwen3.5-122b | hard_003 | 1 | 61.7 | 62.0 |
| qwen3.5-122b | hard_004 | 1 | 51.7 | 52.0 |
| qwen3.5-122b-thinking | easy_001 | 1 | 40.3 | 40.6 |
| qwen3.5-122b-thinking | easy_002 | 1 | 41.1 | 41.1 |
| qwen3.5-122b-thinking | easy_003 | 1 | 31.2 | 31.4 |
| qwen3.5-122b-thinking | medium_001 | 1 | 74.7 | 74.9 |
| qwen3.5-122b-thinking | medium_002 | 1 | 91.7 | 92.0 |
| qwen3.5-122b-thinking | medium_004 | 1 | 47.6 | 47.6 |
| qwen3.5-122b-thinking | hard_001 | 1 | 129.6 | 129.9 |
| qwen3.5-122b-thinking | hard_002 | 1 | 112.2 | 112.5 |
| qwen3.5-122b-thinking | hard_003 | 2 | 103.5 | 104.1 |
| qwen3.5-122b-thinking | hard_004 | 1 | 90.0 | 90.3 |
| qwen3.6-36b | easy_001 | 3 | 9.6 | 10.0 |
| qwen3.6-36b | easy_002 | 5 | 8.6 | 9.6 |
| qwen3.6-36b | easy_003 | 3 | 4.8 | 5.3 |
| qwen3.6-36b | medium_001 | 5 | 13.9 | 15.1 |
| qwen3.6-36b | medium_002 | 2 | 31.0 | 31.4 |
| qwen3.6-36b | medium_004 | 5 | 10.2 | 10.3 |
| qwen3.6-36b | hard_001 | 5 | 21.3 | 22.7 |
| qwen3.6-36b | hard_002 | 3 | 28.9 | 29.5 |
| qwen3.6-36b | hard_003 | 5 | 21.4 | 22.9 |
| qwen3.6-36b | hard_004 | 2 | 34.3 | 34.3 |
| qwen3.6-36b-thinking | easy_001 | 1 | 16.5 | 16.7 |
| qwen3.6-36b-thinking | easy_002 | 1 | 21.7 | 21.7 |
| qwen3.6-36b-thinking | easy_003 | 1 | 10.4 | 10.6 |
| qwen3.6-36b-thinking | medium_001 | 1 | 37.8 | 38.0 |
| qwen3.6-36b-thinking | medium_002 | 2 | 71.8 | 72.3 |
| qwen3.6-36b-thinking | medium_004 | 1 | 13.4 | 13.4 |
| qwen3.6-36b-thinking | hard_001 | 2 | 97.5 | 98.1 |
| qwen3.6-36b-thinking | hard_002 | 1 | 53.4 | 53.4 |
| qwen3.6-36b-thinking | hard_003 | 1 | 35.5 | 35.5 |
| qwen3.6-36b-thinking | hard_004 | 1 | 44.9 | 45.1 |
| qwen3.8-27b | easy_001 | 1 | 3.7 | 3.9 |
| qwen3.8-27b | easy_002 | 2 | 2.5 | 2.7 |
| qwen3.8-27b | easy_003 | 1 | 0.9 | 1.1 |
| qwen3.8-27b | medium_001 | 1 | 15.8 | 16.1 |
| qwen3.8-27b | medium_002 | 1 | 17.4 | 17.6 |
| qwen3.8-27b | medium_004 | 1 | 1.2 | 1.2 |
| qwen3.8-27b | hard_001 | 2 | 34.0 | 34.0 |
| qwen3.8-27b | hard_002 | 1 | 17.6 | 17.6 |
| qwen3.8-27b | hard_003 | 1 | 8.8 | 9.0 |
| qwen3.8-27b | hard_004 | 3 | 27.3 | 27.9 |
| qwen3.8-27b-short | easy_001 | 1 | 0.9 | 1.1 |
| qwen3.8-27b-short | easy_002 | 4 | 4.7 | 5.2 |
| qwen3.8-27b-short | easy_003 | 2 | 3.7 | 4.1 |
| qwen3.8-27b-short | medium_001 | 1 | 13.3 | 13.3 |
| qwen3.8-27b-short | medium_002 | 1 | 15.0 | 15.0 |
| qwen3.8-27b-short | medium_004 | 1 | 0.9 | 0.9 |
| qwen3.8-27b-short | hard_001 | 1 | 25.6 | 25.9 |
| qwen3.8-27b-short | hard_002 | 1 | 18.2 | 18.3 |
| qwen3.8-27b-short | hard_003 | 1 | 24.5 | 24.8 |
| qwen3.8-27b-short | hard_004 | 1 | 22.9 | 23.1 |
| qwen3.8-27b-thinking | easy_001 | 1 | 2.5 | 2.6 |
| qwen3.8-27b-thinking | easy_002 | 1 | 6.3 | 6.3 |
| qwen3.8-27b-thinking | easy_003 | 2 | 4.5 | 4.8 |
| qwen3.8-27b-thinking | medium_001 | 2 | 9.9 | 10.3 |
| qwen3.8-27b-thinking | medium_002 | 1 | 10.1 | 10.3 |
| qwen3.8-27b-thinking | medium_004 | 1 | 2.6 | 2.6 |
| qwen3.8-27b-thinking | hard_001 | 1 | 21.5 | 21.9 |
| qwen3.8-27b-thinking | hard_002 | 1 | 35.8 | 35.8 |
| qwen3.8-27b-thinking | hard_003 | 1 | 8.3 | 8.6 |
| qwen3.8-27b-thinking | hard_004 | 1 | 11.5 | 11.8 |
| qwen3.8-flash-next | easy_001 | 1 | 4.8 | 5.0 |
| qwen3.8-flash-next | easy_002 | 1 | 9.6 | 9.6 |
| qwen3.8-flash-next | easy_003 | 1 | 3.6 | 3.8 |
| qwen3.8-flash-next | medium_001 | 1 | 13.3 | 13.6 |
| qwen3.8-flash-next | medium_002 | 3 | 49.5 | 49.8 |
| qwen3.8-flash-next | medium_004 | 1 | 3.9 | 3.9 |
| qwen3.8-flash-next | hard_001 | 5 | 95.3 | 95.5 |
| qwen3.8-flash-next | hard_002 | 5 | 99.4 | 99.6 |
| qwen3.8-flash-next | hard_003 | 5 | 94.0 | 94.2 |
| qwen3.8-flash-next | hard_004 | 3 | 52.4 | 52.7 |
