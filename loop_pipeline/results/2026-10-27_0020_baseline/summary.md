# Experiment 2026-10-27_0020_baseline

- **started**: 2026-10-27T00:20:17+01:00
- **finished**: 2026-10-27T02:41:45+01:00
- **seconds**: 8488.3
- **max_rounds**: 5
- **temperature**: 0.7
- **feedback_mode**: detailed
- **precheck**: False
- **case_ids**: ['easy_001', 'easy_002', 'easy_003', 'hard_001', 'hard_002', 'hard_003', 'hard_004', 'medium_001', 'medium_002', 'medium_004']

## 1. Outcome per case (rN = rounds used)

| model | easy_001 (solv) | easy_002 (unsolv) | easy_003 (solv) | medium_001 (solv) | medium_002 (solv) | medium_004 (unsolv) | hard_001 (solv) | hard_002 (unsolv) | hard_003 (solv) | hard_004 (solv) |
|---|---|---|---|---|---|---|---|---|---|---|
| gemma4-12b | UNSOLVABLE wrong (r2) | UNSOLVABLE ok (r2) | UNSOLVABLE wrong (r3) | failed (r5) | UNSOLVABLE wrong (r2) | UNSOLVABLE ok (r1) | UNSOLVABLE wrong (r4) | UNSOLVABLE ok (r2) | solved (r3) | UNSOLVABLE wrong (r4) |
| gemma4-26b-thinking | solved (r1) | UNSOLVABLE ok (r1) | solved (r1) | solved (r2) | solved (r5) | UNSOLVABLE ok (r1) | failed (r5) | UNSOLVABLE ok (r1) | solved (r4) | solved (r4) |
| llama-3.3-70b | failed (r5) | failed (r5) | failed (r5) | failed (r5) | solved (r2) | UNSOLVABLE ok (r1) | failed (r5) | failed (r5) | solved (r4) | failed (r5) |
| maki-chat | solved (r1) | UNSOLVABLE ok (r3) | UNSOLVABLE wrong (r5) | UNSOLVABLE wrong (r2) | UNSOLVABLE wrong (r1) | UNSOLVABLE ok (r1) | solved (r2) | UNSOLVABLE ok (r1) | UNSOLVABLE wrong (r1) | UNSOLVABLE wrong (r4) |
| minicpm5-2b | solved (r1) | UNSOLVABLE ok (r1) | UNSOLVABLE wrong (r1) | UNSOLVABLE wrong (r1) | UNSOLVABLE wrong (r1) | UNSOLVABLE ok (r1) | UNSOLVABLE wrong (r1) | UNSOLVABLE ok (r1) | UNSOLVABLE wrong (r1) | UNSOLVABLE wrong (r1) |
| ministral-3-14b | solved (r1) | failed (r5) | UNSOLVABLE wrong (r5) | failed (r5) | failed (r5) | failed (r5) | UNSOLVABLE wrong (r1) | UNSOLVABLE ok (r5) | UNSOLVABLE wrong (r5) | failed (r5) |
| qwen3.5-122b | solved (r1) | UNSOLVABLE ok (r4) | solved (r4) | failed (r5) | UNSOLVABLE wrong (r3) | UNSOLVABLE ok (r1) | UNSOLVABLE wrong (r1) | UNSOLVABLE ok (r2) | UNSOLVABLE wrong (r1) | UNSOLVABLE wrong (r1) |
| qwen3.5-122b-thinking | solved (r1) | UNSOLVABLE ok (r1) | solved (r1) | solved (r1) | solved (r1) | UNSOLVABLE ok (r1) | solved (r1) | UNSOLVABLE ok (r1) | solved (r1) | solved (r1) |
| qwen3.6-36b | solved (r1) | failed (r5) | failed (r5) | failed (r5) | UNSOLVABLE wrong (r2) | failed (r5) | failed (r5) | failed (r5) | solved (r1) | solved (r2) |
| qwen3.6-36b-thinking | solved (r1) | UNSOLVABLE ok (r1) | solved (r1) | solved (r1) | solved (r1) | UNSOLVABLE ok (r1) | solved (r1) | UNSOLVABLE ok (r1) | solved (r3) | solved (r1) |
| qwen3.8-27b | UNSOLVABLE wrong (r2) | UNSOLVABLE ok (r2) | UNSOLVABLE wrong (r2) | solved (r1) | UNSOLVABLE wrong (r1) | UNSOLVABLE ok (r1) | solved (r1) | UNSOLVABLE ok (r2) | UNSOLVABLE wrong (r1) | UNSOLVABLE wrong (r1) |
| qwen3.8-27b-short | solved (r1) | failed (r5) | UNSOLVABLE wrong (r2) | UNSOLVABLE wrong (r1) | UNSOLVABLE wrong (r1) | UNSOLVABLE ok (r1) | solved (r2) | UNSOLVABLE ok (r1) | solved (r1) | UNSOLVABLE wrong (r1) |
| qwen3.8-27b-thinking | solved (r1) | UNSOLVABLE ok (r1) | solved (r1) | solved (r1) | solved (r1) | UNSOLVABLE ok (r1) | solved (r1) | UNSOLVABLE ok (r3) | solved (r1) | solved (r1) |
| qwen3.8-flash-next | UNSOLVABLE wrong (r1) | UNSOLVABLE ok (r1) | solved (r1) | solved (r1) | solved (r2) | UNSOLVABLE ok (r1) | failed (r5) | failed (r5) | failed (r5) | failed (r5) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | total s | LLM s | avg response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| gemma4-12b | 1/7 | 6 | 0 | 3.0 | 3/3 | 5 | 28/28 | 18823 | 4385 | 204 | 199 | 7.1 |
| gemma4-26b-thinking | 6/7 | 1 | 2 | 2.8 | 3/3 | 0 | 9/25 | 196921 | 11134 | 1102 | 1101 | 44.0 |
| llama-3.3-70b | 2/7 | 5 | 0 | 3.0 | 1/3 | 0 | 42/42 | 21082 | 3972 | 525 | 516 | 12.3 |
| maki-chat | 2/7 | 5 | 1 | 1.5 | 3/3 | 5 | 21/21 | 55279 | 5776 | 3126 | 3123 | 148.7 |
| minicpm5-2b | 1/7 | 6 | 1 | 1.0 | 3/3 | 6 | 10/10 | 33706 | 5694 | 107 | 107 | 10.7 |
| ministral-3-14b | 1/7 | 6 | 1 | 1.0 | 1/3 | 3 | 36/42 | 21866 | 4314 | 133 | 126 | 3.0 |
| qwen3.5-122b | 2/7 | 5 | 1 | 2.5 | 3/3 | 4 | 22/23 | 43137 | 4935 | 639 | 636 | 27.7 |
| qwen3.5-122b-thinking | 7/7 | 0 | 7 | 1.0 | 3/3 | 0 | 10/10 | 87961 | 11181 | 1166 | 1164 | 116.4 |
| qwen3.6-36b | 3/7 | 4 | 2 | 1.3 | 0/3 | 1 | 30/36 | 32170 | 4601 | 180 | 174 | 4.8 |
| qwen3.6-36b-thinking | 7/7 | 0 | 6 | 1.3 | 3/3 | 0 | 11/12 | 85697 | 9764 | 451 | 449 | 37.4 |
| qwen3.8-27b | 2/7 | 5 | 2 | 1.0 | 3/3 | 5 | 12/14 | 47982 | 6817 | 158 | 157 | 11.2 |
| qwen3.8-27b-short | 3/7 | 4 | 2 | 1.3 | 2/3 | 4 | 16/16 | 36456 | 5567 | 116 | 114 | 7.1 |
| qwen3.8-27b-thinking | 7/7 | 0 | 7 | 1.0 | 3/3 | 0 | 12/12 | 41516 | 6097 | 135 | 132 | 11.0 |
| qwen3.8-flash-next | 3/7 | 4 | 2 | 1.3 | 2/3 | 1 | 26/27 | 95538 | 6212 | 446 | 445 | 16.5 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| gemma4-12b | easy_001 | 2 -> UNSOLVABLE (-1/+0) | Rule 3 x2 |
| gemma4-12b | easy_002 | 5 -> UNSOLVABLE (-1/+0) | Rule 3 x5 |
| gemma4-12b | easy_003 | 3 -> 1 (-1/+0) -> UNSOLVABLE (-1/+0) | Rule 3 x4 |
| gemma4-12b | medium_001 | 2 -> 16 (-0/+7) -> 2 (-7/+0) -> 16 (-0/+7) -> 2 (-7/+0) | Rule 3 x26, Rule 2 x8, Rule 4 x4 |
| gemma4-12b | medium_002 | 8 -> UNSOLVABLE (-7/+0) | Given facts x5, Rule 7 x2, Rule 4 x1 |
| gemma4-12b | medium_004 | UNSOLVABLE | - |
| gemma4-12b | hard_001 | 19 -> 3 (-7/+0) -> 4 (-0/+2) -> UNSOLVABLE (-3/+0) | Rule 3 x16, Rule 7 x6, Rule 4 x3 |
| gemma4-12b | hard_002 | 12 -> UNSOLVABLE (-3/+0) | Rule 3 x8, Rule 7 x3, Rule 4 x1 |
| gemma4-12b | hard_003 | 1 -> 1 (-1/+1) -> 0 (-1/+0) | Rule 3 x1, Rule 4 x1 |
| gemma4-12b | hard_004 | 9 -> 1 (-3/+1) -> 1 (-0/+0) -> UNSOLVABLE (-1/+0) | Rule 3 x8, Rule 4 x3 |
| gemma4-26b-thinking | easy_001 | 0 | - |
| gemma4-26b-thinking | easy_002 | UNSOLVABLE | - |
| gemma4-26b-thinking | easy_003 | 0 | - |
| gemma4-26b-thinking | medium_001 | 1 -> 0 (-1/+0) | Turtle syntax x1 |
| gemma4-26b-thinking | medium_002 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 0 (-1/+0) | Turtle syntax x4 |
| gemma4-26b-thinking | medium_004 | UNSOLVABLE | - |
| gemma4-26b-thinking | hard_001 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x5 |
| gemma4-26b-thinking | hard_002 | UNSOLVABLE | - |
| gemma4-26b-thinking | hard_003 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 0 (-1/+0) | Turtle syntax x3 |
| gemma4-26b-thinking | hard_004 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 0 (-1/+0) | Turtle syntax x3 |
| llama-3.3-70b | easy_001 | 3 -> 2 (-0/+0) -> 2 (-0/+0) -> 2 (-1/+2) -> 1 (-2/+1) | Rule 3 x8, Rule 4 x1, Given facts x1 |
| llama-3.3-70b | easy_002 | 4 -> 2 (-2/+2) -> 5 (-2/+1) -> 2 (-1/+2) -> 5 (-2/+1) | Rule 3 x14, Rule 4 x2, Given facts x2 |
| llama-3.3-70b | easy_003 | 3 -> 3 (-2/+3) -> 3 (-3/+2) -> 2 (-2/+2) -> 3 (-2/+1) | Rule 3 x9, Given facts x3, Rule 4 x2 |
| llama-3.3-70b | medium_001 | 8 -> 2 (-6/+2) -> 1 (-1/+0) -> 2 (-1/+1) -> 1 (-1/+1) | Rule 3 x6, Rule 4 x4, Given facts x2 |
| llama-3.3-70b | medium_002 | 5 -> 0 (-5/+0) | Rule 7 x3, Rule 3 x2 |
| llama-3.3-70b | medium_004 | UNSOLVABLE | - |
| llama-3.3-70b | hard_001 | 10 -> 8 (-4/+5) -> 4 (-5/+2) -> 1 (-3/+1) -> 4 (-1/+2) | Rule 3 x12, Rule 4 x5, Rule 7 x5 |
| llama-3.3-70b | hard_002 | 9 -> 9 (-6/+2) -> 3 (-1/+0) -> 3 (-1/+0) -> 4 (-0/+0) | Rule 3 x14, Rule 4 x8, Rule 9 x3 |
| llama-3.3-70b | hard_003 | 3 -> 2 (-3/+2) -> 1 (-2/+1) -> 0 (-1/+0) | Rule 9 x2, Rule 4 x2, Given facts x2 |
| llama-3.3-70b | hard_004 | 16 -> 1 (-9/+1) -> 1 (-1/+1) -> 1 (-1/+1) -> 4 (-1/+2) | Rule 3 x12, Rule 9 x4, Rule 4 x4 |
| maki-chat | easy_001 | 0 | - |
| maki-chat | easy_002 | 4 -> 1 (-2/+1) -> UNSOLVABLE (-1/+0) | Rule 3 x4, Rule 4 x1 |
| maki-chat | easy_003 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> UNSOLVABLE (-1/+0) | Rule 3 x4 |
| maki-chat | medium_001 | 9 -> UNSOLVABLE (-2/+0) | Rule 3 x8, Rule 4 x1 |
| maki-chat | medium_002 | UNSOLVABLE | - |
| maki-chat | medium_004 | UNSOLVABLE | - |
| maki-chat | hard_001 | 2 -> 0 (-2/+0) | Given facts x1, Rule 9 x1 |
| maki-chat | hard_002 | UNSOLVABLE | - |
| maki-chat | hard_003 | UNSOLVABLE | - |
| maki-chat | hard_004 | 13 -> 10 (-4/+1) -> 12 (-0/+1) -> UNSOLVABLE (-9/+0) | Rule 9 x18, Rule 3 x14, Rule 4 x3 |
| minicpm5-2b | easy_001 | 0 | - |
| minicpm5-2b | easy_002 | UNSOLVABLE | - |
| minicpm5-2b | easy_003 | UNSOLVABLE | - |
| minicpm5-2b | medium_001 | UNSOLVABLE | - |
| minicpm5-2b | medium_002 | UNSOLVABLE | - |
| minicpm5-2b | medium_004 | UNSOLVABLE | - |
| minicpm5-2b | hard_001 | UNSOLVABLE | - |
| minicpm5-2b | hard_002 | UNSOLVABLE | - |
| minicpm5-2b | hard_003 | UNSOLVABLE | - |
| minicpm5-2b | hard_004 | UNSOLVABLE | - |
| ministral-3-14b | easy_001 | 0 | - |
| ministral-3-14b | easy_002 | 4 -> 3 (-1/+2) -> 1 (-3/+1) -> 3 (-1/+2) -> 5 (-1/+2) | Rule 3 x11, Rule 4 x2, Given facts x2 |
| ministral-3-14b | easy_003 | 3 -> 1 (-2/+1) -> 3 (-1/+3) -> 1 (-2/+0) -> UNSOLVABLE (-1/+0) | Rule 3 x6, Given facts x1, Rule 4 x1 |
| ministral-3-14b | medium_001 | 1 -> 1 (-1/+1) -> 4 (-1/+1) -> 2 (-0/+0) -> 1 (-1/+1) | Rule 3 x6, Given facts x2, Rule 4 x1 |
| ministral-3-14b | medium_002 | 15 -> 2 (-9/+1) -> 2 (-2/+2) -> 1 (-2/+1) -> 1 (-1/+1) | Given facts x10, Rule 7 x4, Rule 2 x3 |
| ministral-3-14b | medium_004 | 1 -> 8 (-1/+6) -> 13 (-5/+8) -> 1 (-9/+1) -> 1 (-0/+0) | Rule 3 x8, Given facts x5, Rule 7 x4 |
| ministral-3-14b | hard_001 | UNSOLVABLE | - |
| ministral-3-14b | hard_002 | 17 -> 11 (-9/+3) -> 4 (-5/+4) -> 6 (-4/+3) -> UNSOLVABLE (-3/+0) | Given facts x13, Rule 3 x13, Rule 7 x6 |
| ministral-3-14b | hard_003 | 4 -> 8 (-3/+5) -> 9 (-5/+5) -> 3 (-3/+1) -> UNSOLVABLE (-3/+0) | Rule 3 x9, Given facts x8, Rule 4 x5 |
| ministral-3-14b | hard_004 | 33 -> 1 (-18/+1) -> 1 (-0/+0) -> 13 (-1/+2) -> 6 (-2/+3) | Rule 3 x23, Given facts x22, Rule 9 x4 |
| qwen3.5-122b | easy_001 | 0 | - |
| qwen3.5-122b | easy_002 | 11 -> 4 (-4/+2) -> 14 (-2/+2) -> UNSOLVABLE (-3/+0) | Rule 3 x16, Given facts x10, Rule 4 x3 |
| qwen3.5-122b | easy_003 | 3 -> 1 (-1/+0) -> 1 (-1/+1) -> 0 (-1/+0) | Rule 3 x4, Turtle syntax x1 |
| qwen3.5-122b | medium_001 | 1 -> 7 (-1/+2) -> 2 (-1/+0) -> 1 (-1/+1) -> 2 (-1/+1) | Rule 3 x10, Rule 4 x3 |
| qwen3.5-122b | medium_002 | 10 -> 2 (-7/+1) -> UNSOLVABLE (-1/+0) | Given facts x8, Rule 7 x4 |
| qwen3.5-122b | medium_004 | UNSOLVABLE | - |
| qwen3.5-122b | hard_001 | UNSOLVABLE | - |
| qwen3.5-122b | hard_002 | 6 -> UNSOLVABLE (-6/+0) | Rule 9 x3, Rule 4 x2, Rule 3 x1 |
| qwen3.5-122b | hard_003 | UNSOLVABLE | - |
| qwen3.5-122b | hard_004 | UNSOLVABLE | - |
| qwen3.5-122b-thinking | easy_001 | 0 | - |
| qwen3.5-122b-thinking | easy_002 | UNSOLVABLE | - |
| qwen3.5-122b-thinking | easy_003 | 0 | - |
| qwen3.5-122b-thinking | medium_001 | 0 | - |
| qwen3.5-122b-thinking | medium_002 | 0 | - |
| qwen3.5-122b-thinking | medium_004 | UNSOLVABLE | - |
| qwen3.5-122b-thinking | hard_001 | 0 | - |
| qwen3.5-122b-thinking | hard_002 | UNSOLVABLE | - |
| qwen3.5-122b-thinking | hard_003 | 0 | - |
| qwen3.5-122b-thinking | hard_004 | 0 | - |
| qwen3.6-36b | easy_001 | 0 | - |
| qwen3.6-36b | easy_002 | 3 -> 3 (-0/+0) -> 3 (-0/+0) -> 3 (-0/+0) -> 3 (-0/+0) | Rule 3 x15 |
| qwen3.6-36b | easy_003 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Rule 3 x5 |
| qwen3.6-36b | medium_001 | 8 -> 1 (-7/+1) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Given facts x6, Rule 4 x4, Rule 3 x2 |
| qwen3.6-36b | medium_002 | 13 -> UNSOLVABLE (-5/+0) | Rule 3 x10, Rule 4 x2, Rule 7 x1 |
| qwen3.6-36b | medium_004 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x5 |
| qwen3.6-36b | hard_001 | 1 -> 6 (-1/+5) -> 4 (-4/+1) -> 8 (-2/+3) -> 6 (-2/+0) | Rule 3 x15, Rule 7 x5, Rule 4 x3 |
| qwen3.6-36b | hard_002 | 13 -> 8 (-6/+1) -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) | Rule 3 x26, Rule 7 x10, Rule 4 x6 |
| qwen3.6-36b | hard_003 | 0 | - |
| qwen3.6-36b | hard_004 | 9 -> 0 (-2/+0) | Rule 3 x8, Rule 4 x1 |
| qwen3.6-36b-thinking | easy_001 | 0 | - |
| qwen3.6-36b-thinking | easy_002 | UNSOLVABLE | - |
| qwen3.6-36b-thinking | easy_003 | 0 | - |
| qwen3.6-36b-thinking | medium_001 | 0 | - |
| qwen3.6-36b-thinking | medium_002 | 0 | - |
| qwen3.6-36b-thinking | medium_004 | UNSOLVABLE | - |
| qwen3.6-36b-thinking | hard_001 | 0 | - |
| qwen3.6-36b-thinking | hard_002 | UNSOLVABLE | - |
| qwen3.6-36b-thinking | hard_003 | 1 -> 2 (-1/+2) -> 0 (-2/+0) | Given facts x2, Turtle syntax x1 |
| qwen3.6-36b-thinking | hard_004 | 0 | - |
| qwen3.8-27b | easy_001 | 2 -> UNSOLVABLE (-1/+0) | Rule 3 x2 |
| qwen3.8-27b | easy_002 | 1 -> UNSOLVABLE (-1/+0) | Turtle syntax x1 |
| qwen3.8-27b | easy_003 | 3 -> UNSOLVABLE (-2/+0) | Rule 3 x3 |
| qwen3.8-27b | medium_001 | 0 | - |
| qwen3.8-27b | medium_002 | UNSOLVABLE | - |
| qwen3.8-27b | medium_004 | UNSOLVABLE | - |
| qwen3.8-27b | hard_001 | 0 | - |
| qwen3.8-27b | hard_002 | 1 -> UNSOLVABLE (-1/+0) | Turtle syntax x1 |
| qwen3.8-27b | hard_003 | UNSOLVABLE | - |
| qwen3.8-27b | hard_004 | UNSOLVABLE | - |
| qwen3.8-27b-short | easy_001 | 0 | - |
| qwen3.8-27b-short | easy_002 | 12 -> 4 (-8/+0) -> 2 (-1/+1) -> 4 (-1/+1) -> 5 (-1/+0) | Rule 3 x18, Given facts x8, Rule 2 x1 |
| qwen3.8-27b-short | easy_003 | 3 -> UNSOLVABLE (-2/+0) | Rule 3 x3 |
| qwen3.8-27b-short | medium_001 | UNSOLVABLE | - |
| qwen3.8-27b-short | medium_002 | UNSOLVABLE | - |
| qwen3.8-27b-short | medium_004 | UNSOLVABLE | - |
| qwen3.8-27b-short | hard_001 | 1 -> 0 (-1/+0) | Rule 9 x1 |
| qwen3.8-27b-short | hard_002 | UNSOLVABLE | - |
| qwen3.8-27b-short | hard_003 | 0 | - |
| qwen3.8-27b-short | hard_004 | UNSOLVABLE | - |
| qwen3.8-27b-thinking | easy_001 | 0 | - |
| qwen3.8-27b-thinking | easy_002 | UNSOLVABLE | - |
| qwen3.8-27b-thinking | easy_003 | 0 | - |
| qwen3.8-27b-thinking | medium_001 | 0 | - |
| qwen3.8-27b-thinking | medium_002 | 0 | - |
| qwen3.8-27b-thinking | medium_004 | UNSOLVABLE | - |
| qwen3.8-27b-thinking | hard_001 | 0 | - |
| qwen3.8-27b-thinking | hard_002 | 1 -> 4 (-1/+2) -> UNSOLVABLE (-2/+0) | Rule 3 x3, Rule 4 x2 |
| qwen3.8-27b-thinking | hard_003 | 0 | - |
| qwen3.8-27b-thinking | hard_004 | 0 | - |
| qwen3.8-flash-next | easy_001 | UNSOLVABLE | - |
| qwen3.8-flash-next | easy_002 | UNSOLVABLE | - |
| qwen3.8-flash-next | easy_003 | 0 | - |
| qwen3.8-flash-next | medium_001 | 0 | - |
| qwen3.8-flash-next | medium_002 | 1 -> 0 (-1/+0) | Turtle syntax x1 |
| qwen3.8-flash-next | medium_004 | UNSOLVABLE | - |
| qwen3.8-flash-next | hard_001 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Given facts x5 |
| qwen3.8-flash-next | hard_002 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Given facts x5 |
| qwen3.8-flash-next | hard_003 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Given facts x5 |
| qwen3.8-flash-next | hard_004 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Given facts x5 |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | response s |
|---|---|---|---|---|---|---|---|---|---|
| gemma4-12b | easy_001 | 1 | 1 | 2 | - | - | 2070 | 325 | 3.6 |
| gemma4-12b | easy_001 | 2 | 1 | UNSOLVABLE | Rule 3 @ S3 | none | 2527 | 620 | 6.4 |
| gemma4-12b | easy_002 | 1 | 1 | 5 | - | - | 2076 | 360 | 3.7 |
| gemma4-12b | easy_002 | 2 | 1 | UNSOLVABLE | Rule 3 @ S1 | none | 2712 | 286 | 2.9 |
| gemma4-12b | easy_003 | 1 | 1 | 3 | - | - | 2062 | 310 | 3.1 |
| gemma4-12b | easy_003 | 2 | 1 | 1 | Rule 3 @ S3 | none | 2552 | 310 | 3.3 |
| gemma4-12b | easy_003 | 3 | 1 | UNSOLVABLE | Rule 3 @ S2 | none | 2946 | 856 | 8.8 |
| gemma4-12b | medium_001 | 1 | 1 | 2 | - | - | 2434 | 565 | 5.6 |
| gemma4-12b | medium_001 | 2 | 1 | 16 | none | Rule 2 @ B1, Rule 2 @ B2, Rule 2 @ B5, Rule 2 @ B7 (+3 more) | 3131 | 1949 | 20.1 |
| gemma4-12b | medium_001 | 3 | 1 | 2 | Rule 2 @ B1, Rule 2 @ B2, Rule 2 @ B5, Rule 2 @ B7 (+3 more) | none | 5782 | 569 | 6.4 |
| gemma4-12b | medium_001 | 4 | 1 | 16 | none | Rule 2 @ B1, Rule 2 @ B2, Rule 2 @ B5, Rule 2 @ B7 (+3 more) | 6479 | 1672 | 18.4 |
| gemma4-12b | medium_001 | 5 | 1 | 2 | Rule 2 @ B1, Rule 2 @ B2, Rule 2 @ B5, Rule 2 @ B7 (+3 more) | none | 8853 | 569 | 6.7 |
| gemma4-12b | medium_002 | 1 | 1 | 8 | - | - | 2432 | 524 | 5.3 |
| gemma4-12b | medium_002 | 2 | 1 | UNSOLVABLE | Given facts @ B2, Given facts @ B3, Given facts @ B5, Given facts @ B6 (+3 more) | none | 3266 | 557 | 5.8 |
| gemma4-12b | medium_004 | 1 | 1 | UNSOLVABLE | - | - | 2436 | 95 | 1.0 |
| gemma4-12b | hard_001 | 1 | 1 | 19 | - | - | 2601 | 855 | 8.7 |
| gemma4-12b | hard_001 | 2 | 1 | 3 | Given facts @ B6, Rule 3 @ S2, Rule 4 @ S2, Rule 4 @ S5 (+3 more) | none | 4385 | 863 | 9.1 |
| gemma4-12b | hard_001 | 3 | 1 | 4 | none | Rule 3 @ S4, Rule 4 @ S4 | 5433 | 863 | 9.5 |
| gemma4-12b | hard_001 | 4 | 1 | UNSOLVABLE | Rule 3 @ S1, Rule 3 @ S4, Rule 4 @ S4 | none | 6515 | 242 | 2.9 |
| gemma4-12b | hard_002 | 1 | 1 | 12 | - | - | 2579 | 799 | 8.0 |
| gemma4-12b | hard_002 | 2 | 1 | UNSOLVABLE | Rule 3 @ S5, Rule 4 @ S5, Rule 7 @ S5 | none | 3993 | 189 | 2.1 |
| gemma4-12b | hard_003 | 1 | 1 | 1 | - | - | 2574 | 780 | 8.0 |
| gemma4-12b | hard_003 | 2 | 1 | 1 | Rule 3 @ S1 | Rule 4 @ S5 | 3440 | 780 | 8.1 |
| gemma4-12b | hard_003 | 3 | 1 | 0 | Rule 4 @ S5 | none | 4289 | 780 | 8.2 |
| gemma4-12b | hard_004 | 1 | 1 | 9 | - | - | 2564 | 757 | 7.8 |
| gemma4-12b | hard_004 | 2 | 1 | 1 | Rule 3 @ S1, Rule 3 @ S4, Rule 4 @ S1 | Rule 4 @ S4 | 3781 | 757 | 7.9 |
| gemma4-12b | hard_004 | 3 | 1 | 1 | none | none | 4607 | 757 | 8.1 |
| gemma4-12b | hard_004 | 4 | 1 | UNSOLVABLE | Rule 4 @ S4 | none | 5433 | 834 | 9.0 |
| gemma4-26b-thinking | easy_001 | 1 | 1 | 0 | - | - | 2069 | 3769 | 15.5 |
| gemma4-26b-thinking | easy_002 | 1 | 1 | UNSOLVABLE | - | - | 2075 | 4521 | 20.2 |
| gemma4-26b-thinking | easy_003 | 1 | 1 | 0 | - | - | 2061 | 4177 | 17.6 |
| gemma4-26b-thinking | medium_001 | 1 | 0 | 1 | - | - | 2433 | 8786 | 45.3 |
| gemma4-26b-thinking | medium_001 | 2 | 1 | 0 | Turtle syntax @ - | none | 2896 | 8030 | 39.8 |
| gemma4-26b-thinking | medium_002 | 1 | 0 | 1 | - | - | 2431 | 8025 | 40.0 |
| gemma4-26b-thinking | medium_002 | 2 | 0 | 1 | none | none | 2891 | 6636 | 32.0 |
| gemma4-26b-thinking | medium_002 | 3 | 0 | 1 | none | none | 3351 | 8142 | 42.8 |
| gemma4-26b-thinking | medium_002 | 4 | 0 | 1 | none | none | 3811 | 7421 | 40.0 |
| gemma4-26b-thinking | medium_002 | 5 | 1 | 0 | Turtle syntax @ - | none | 4271 | 8846 | 53.1 |
| gemma4-26b-thinking | medium_004 | 1 | 1 | UNSOLVABLE | - | - | 2435 | 2279 | 9.0 |
| gemma4-26b-thinking | hard_001 | 1 | 0 | 1 | - | - | 2600 | 10047 | 54.2 |
| gemma4-26b-thinking | hard_001 | 2 | 0 | 1 | none | none | 3304 | 10771 | 61.4 |
| gemma4-26b-thinking | hard_001 | 3 | 0 | 1 | none | none | 3996 | 10467 | 62.0 |
| gemma4-26b-thinking | hard_001 | 4 | 0 | 1 | none | none | 4702 | 6694 | 37.4 |
| gemma4-26b-thinking | hard_001 | 5 | 0 | 1 | none | none | 5413 | 9993 | 65.8 |
| gemma4-26b-thinking | hard_002 | 1 | 1 | UNSOLVABLE | - | - | 2578 | 22220 | 173.3 |
| gemma4-26b-thinking | hard_003 | 1 | 0 | 1 | - | - | 2573 | 7435 | 36.8 |
| gemma4-26b-thinking | hard_003 | 2 | 0 | 1 | none | none | 3146 | 8324 | 43.7 |
| gemma4-26b-thinking | hard_003 | 3 | 0 | 1 | none | none | 3790 | 6973 | 36.0 |
| gemma4-26b-thinking | hard_003 | 4 | 1 | 0 | Turtle syntax @ - | none | 4425 | 5828 | 32.0 |
| gemma4-26b-thinking | hard_004 | 1 | 0 | 1 | - | - | 2563 | 7061 | 34.0 |
| gemma4-26b-thinking | hard_004 | 2 | 0 | 1 | none | none | 3254 | 4952 | 22.7 |
| gemma4-26b-thinking | hard_004 | 3 | 0 | 1 | none | none | 3879 | 7320 | 38.6 |
| gemma4-26b-thinking | hard_004 | 4 | 1 | 0 | Turtle syntax @ - | none | 4494 | 8204 | 47.5 |
| llama-3.3-70b | easy_001 | 1 | 1 | 3 | - | - | 1947 | 219 | 5.4 |
| llama-3.3-70b | easy_001 | 2 | 1 | 2 | none | none | 2342 | 219 | 5.4 |
| llama-3.3-70b | easy_001 | 3 | 1 | 2 | none | none | 2691 | 216 | 5.4 |
| llama-3.3-70b | easy_001 | 4 | 1 | 2 | Rule 3 @ S3 | Rule 3 @ S4, Rule 4 @ S4 | 3035 | 216 | 5.4 |
| llama-3.3-70b | easy_001 | 5 | 1 | 1 | Rule 3 @ S4, Rule 4 @ S4 | Given facts @ - | 3364 | 229 | 5.6 |
| llama-3.3-70b | easy_002 | 1 | 1 | 4 | - | - | 1953 | 234 | 5.8 |
| llama-3.3-70b | easy_002 | 2 | 1 | 2 | Rule 3 @ S1, Rule 3 @ S3 | Rule 4 @ S2, Rule 4 @ S3 | 2409 | 297 | 7.3 |
| llama-3.3-70b | easy_002 | 3 | 1 | 5 | Rule 4 @ S2, Rule 4 @ S3 | Rule 3 @ S1 | 2804 | 296 | 7.2 |
| llama-3.3-70b | easy_002 | 4 | 1 | 2 | Rule 3 @ S1 | Given facts @ S2, Given facts @ S3 | 3370 | 297 | 7.4 |
| llama-3.3-70b | easy_002 | 5 | 1 | 5 | Given facts @ S2, Given facts @ S3 | Rule 3 @ S1 | 3759 | 2995 | 73.0 |
| llama-3.3-70b | easy_003 | 1 | 1 | 3 | - | - | 1939 | 206 | 5.0 |
| llama-3.3-70b | easy_003 | 2 | 1 | 3 | Rule 3 @ S2, Rule 3 @ S3 | Given facts @ S1, Given facts @ S2, Given facts @ S3 | 2321 | 206 | 5.1 |
| llama-3.3-70b | easy_003 | 3 | 1 | 3 | Given facts @ S1, Given facts @ S2, Given facts @ S3 | Rule 3 @ S2, Rule 3 @ S3 | 2648 | 206 | 5.1 |
| llama-3.3-70b | easy_003 | 4 | 1 | 2 | Rule 3 @ S2, Rule 3 @ S3 | Rule 4 @ S1, Rule 4 @ S2 | 3030 | 206 | 5.1 |
| llama-3.3-70b | easy_003 | 5 | 1 | 3 | Rule 4 @ S1, Rule 4 @ S2 | Rule 3 @ S3 | 3334 | 206 | 5.1 |
| llama-3.3-70b | medium_001 | 1 | 1 | 8 | - | - | 2320 | 411 | 10.2 |
| llama-3.3-70b | medium_001 | 2 | 1 | 2 | Given facts @ S2, Rule 1 @ S2, Rule 2 @ S2, Rule 3 @ S1 (+2 more) | Given facts @ S5, Rule 4 @ S4 | 3050 | 411 | 10.0 |
| llama-3.3-70b | medium_001 | 3 | 1 | 1 | Given facts @ S5 | none | 3554 | 411 | 10.0 |
| llama-3.3-70b | medium_001 | 4 | 1 | 2 | Rule 4 @ S4 | Rule 3 @ S2 | 4031 | 411 | 10.1 |
| llama-3.3-70b | medium_001 | 5 | 1 | 1 | Rule 3 @ S2 | Rule 4 @ S5 | 4570 | 411 | 10.1 |
| llama-3.3-70b | medium_002 | 1 | 1 | 5 | - | - | 2318 | 414 | 10.0 |
| llama-3.3-70b | medium_002 | 2 | 1 | 0 | Rule 3 @ S3, Rule 3 @ S4, Rule 7 @ S3, Rule 7 @ S5 (+1 more) | none | 2989 | 414 | 10.1 |
| llama-3.3-70b | medium_004 | 1 | 1 | UNSOLVABLE | - | - | 2322 | 165 | 4.1 |
| llama-3.3-70b | hard_001 | 1 | 1 | 10 | - | - | 2490 | 665 | 16.1 |
| llama-3.3-70b | hard_001 | 2 | 1 | 8 | Rule 3 @ S2, Rule 4 @ S2, Rule 4 @ S5, Rule 9 @ InorganicChemistry | Given facts @ S1, Given facts @ S4, Rule 4 @ S3, Rule 6 @ B2 (+1 more) | 3636 | 685 | 16.8 |
| llama-3.3-70b | hard_001 | 3 | 1 | 4 | Given facts @ S1, Given facts @ S4, Rule 3 @ S1, Rule 6 @ B2 (+1 more) | Given facts @ S5, Rule 3 @ S2 | 4667 | 682 | 16.8 |
| llama-3.3-70b | hard_001 | 4 | 1 | 1 | Given facts @ S5, Rule 3 @ S2, Rule 4 @ S3 | Rule 4 @ S5 | 5544 | 682 | 16.7 |
| llama-3.3-70b | hard_001 | 5 | 1 | 4 | Rule 4 @ S5 | Rule 7 @ S1, Rule 7 @ Series1 | 6292 | 682 | 16.8 |
| llama-3.3-70b | hard_002 | 1 | 1 | 9 | - | - | 2468 | 581 | 14.1 |
| llama-3.3-70b | hard_002 | 2 | 1 | 9 | Rule 3 @ S4, Rule 4 @ S4, Rule 7 @ S4, Rule 9 @ InorganicChemistry (+2 more) | Rule 4 @ S1, Rule 7 @ S5 | 3454 | 629 | 15.3 |
| llama-3.3-70b | hard_002 | 3 | 1 | 3 | Rule 7 @ S5 | none | 4512 | 629 | 15.4 |
| llama-3.3-70b | hard_002 | 4 | 1 | 3 | Rule 4 @ S2 | none | 5286 | 629 | 15.4 |
| llama-3.3-70b | hard_002 | 5 | 1 | 4 | none | none | 6077 | 629 | 15.5 |
| llama-3.3-70b | hard_003 | 1 | 1 | 3 | - | - | 2469 | 574 | 13.8 |
| llama-3.3-70b | hard_003 | 2 | 1 | 2 | Rule 4 @ S5, Rule 9 @ Genetics, Rule 9 @ MolecularBiology | Given facts @ S3, Given facts @ S5 | 3185 | 611 | 15.0 |
| llama-3.3-70b | hard_003 | 3 | 1 | 1 | Given facts @ S3, Given facts @ S5 | Rule 4 @ S4 | 3888 | 611 | 15.1 |
| llama-3.3-70b | hard_003 | 4 | 1 | 0 | Rule 4 @ S4 | none | 4565 | 611 | 14.9 |
| llama-3.3-70b | hard_004 | 1 | 1 | 16 | - | - | 2453 | 526 | 12.7 |
| llama-3.3-70b | hard_004 | 2 | 1 | 1 | Given facts @ S1, Given facts @ S3, Given facts @ S4, Rule 3 @ S1 (+5 more) | Rule 4 @ S3 | 3684 | 590 | 14.6 |
| llama-3.3-70b | hard_004 | 3 | 1 | 1 | Rule 4 @ S3 | Rule 4 @ S2 | 4340 | 590 | 14.4 |
| llama-3.3-70b | hard_004 | 4 | 1 | 1 | Rule 4 @ S2 | Rule 4 @ S3 | 4996 | 590 | 14.4 |
| llama-3.3-70b | hard_004 | 5 | 1 | 4 | Rule 4 @ S3 | Rule 3 @ S4, Rule 4 @ S4 | 5652 | 590 | 14.5 |
| maki-chat | easy_001 | 1 | 1 | 0 | - | - | 2056 | 231 | 2.1 |
| maki-chat | easy_002 | 1 | 1 | 4 | - | - | 2062 | 349 | 3.1 |
| maki-chat | easy_002 | 2 | 1 | 1 | Rule 3 @ S1, Rule 3 @ S2 | Rule 4 @ S3 | 2638 | 337 | 3.0 |
| maki-chat | easy_002 | 3 | 1 | UNSOLVABLE | Rule 4 @ S3 | none | 3043 | 212 | 2.1 |
| maki-chat | easy_003 | 1 | 1 | 1 | - | - | 2048 | 235 | 2.2 |
| maki-chat | easy_003 | 2 | 1 | 1 | none | none | 2366 | 229 | 2.1 |
| maki-chat | easy_003 | 3 | 1 | 1 | none | none | 2678 | 229 | 2.1 |
| maki-chat | easy_003 | 4 | 1 | 1 | none | none | 2990 | 229 | 2.2 |
| maki-chat | easy_003 | 5 | 1 | UNSOLVABLE | Rule 3 @ S2 | none | 3302 | 997 | 8.7 |
| maki-chat | medium_001 | 1 | 1 | 9 | - | - | 2441 | 482 | 4.2 |
| maki-chat | medium_001 | 2 | 1 | UNSOLVABLE | Rule 3 @ S2, Rule 4 @ S2 | none | 3375 | 6066 | 51.3 |
| maki-chat | medium_002 | 1 | 1 | UNSOLVABLE | - | - | 2439 | 6584 | 55.5 |
| maki-chat | medium_004 | 1 | 1 | UNSOLVABLE | - | - | 2443 | 100 | 1.1 |
| maki-chat | hard_001 | 1 | 1 | 2 | - | - | 2615 | 9228 | 1322.4 |
| maki-chat | hard_001 | 2 | 1 | 0 | Given facts @ B1, Rule 9 @ InorganicChemistry | none | 3687 | 1006 | 13.6 |
| maki-chat | hard_002 | 1 | 1 | UNSOLVABLE | - | - | 2592 | 4774 | 1274.2 |
| maki-chat | hard_003 | 1 | 1 | UNSOLVABLE | - | - | 2593 | 10937 | 168.1 |
| maki-chat | hard_004 | 1 | 1 | 13 | - | - | 2577 | 1132 | 17.9 |
| maki-chat | hard_004 | 2 | 1 | 10 | Rule 3 @ S2, Rule 3 @ S4, Rule 4 @ S2, Rule 4 @ S4 | Rule 3 @ S1 | 4299 | 5488 | 85.7 |
| maki-chat | hard_004 | 3 | 1 | 12 | none | Rule 4 @ S3 | 6022 | 1166 | 18.6 |
| maki-chat | hard_004 | 4 | 1 | UNSOLVABLE | Rule 3 @ S1, Rule 3 @ S3, Rule 4 @ S3, Rule 9 @ Genetics (+5 more) | none | 7744 | 5268 | 83.3 |
| minicpm5-2b | easy_001 | 1 | 1 | 0 | - | - | 2001 | 3194 | 10.1 |
| minicpm5-2b | easy_002 | 1 | 1 | UNSOLVABLE | - | - | 2007 | 1642 | 5.2 |
| minicpm5-2b | easy_003 | 1 | 1 | UNSOLVABLE | - | - | 1993 | 2596 | 8.2 |
| minicpm5-2b | medium_001 | 1 | 1 | UNSOLVABLE | - | - | 2380 | 3322 | 10.5 |
| minicpm5-2b | medium_002 | 1 | 1 | UNSOLVABLE | - | - | 2378 | 3874 | 12.2 |
| minicpm5-2b | medium_004 | 1 | 1 | UNSOLVABLE | - | - | 2382 | 1136 | 3.6 |
| minicpm5-2b | hard_001 | 1 | 1 | UNSOLVABLE | - | - | 2544 | 2918 | 9.2 |
| minicpm5-2b | hard_002 | 1 | 1 | UNSOLVABLE | - | - | 2525 | 5075 | 16.4 |
| minicpm5-2b | hard_003 | 1 | 1 | UNSOLVABLE | - | - | 2520 | 5829 | 18.6 |
| minicpm5-2b | hard_004 | 1 | 1 | UNSOLVABLE | - | - | 2509 | 4120 | 13.0 |
| ministral-3-14b | easy_001 | 1 | 1 | 0 | - | - | 2002 | 237 | 1.4 |
| ministral-3-14b | easy_002 | 1 | 1 | 4 | - | - | 2008 | 285 | 1.6 |
| ministral-3-14b | easy_002 | 2 | 1 | 3 | Rule 4 @ S3 | Given facts @ -, Rule 3 @ S4 | 2494 | 300 | 1.7 |
| ministral-3-14b | easy_002 | 3 | 0 | 1 | Given facts @ -, Rule 3 @ S1, Rule 3 @ S4 | Turtle syntax @ - | 2945 | 245 | 1.5 |
| ministral-3-14b | easy_002 | 4 | 1 | 3 | Turtle syntax @ - | Given facts @ -, Rule 3 @ S1 | 3315 | 221 | 1.3 |
| ministral-3-14b | easy_002 | 5 | 1 | 5 | Given facts @ - | Rule 3 @ S2, Rule 4 @ S2 | 3685 | 285 | 1.6 |
| ministral-3-14b | easy_003 | 1 | 1 | 3 | - | - | 1994 | 227 | 1.3 |
| ministral-3-14b | easy_003 | 2 | 1 | 1 | Rule 3 @ S2, Rule 3 @ S3 | Given facts @ - | 2391 | 242 | 1.4 |
| ministral-3-14b | easy_003 | 3 | 1 | 3 | Given facts @ - | Rule 3 @ S1, Rule 3 @ S2, Rule 4 @ S1 | 2690 | 298 | 1.7 |
| ministral-3-14b | easy_003 | 4 | 1 | 1 | Rule 3 @ S1, Rule 4 @ S1 | none | 3143 | 307 | 1.8 |
| ministral-3-14b | easy_003 | 5 | 1 | UNSOLVABLE | Rule 3 @ S2 | none | 3525 | 133 | 0.9 |
| ministral-3-14b | medium_001 | 1 | 1 | 1 | - | - | 2360 | 495 | 2.8 |
| ministral-3-14b | medium_001 | 2 | 1 | 1 | Given facts @ - | Rule 4 @ S5 | 2907 | 536 | 3.1 |
| ministral-3-14b | medium_001 | 3 | 1 | 4 | Rule 4 @ S5 | Rule 3 @ S2 | 3503 | 536 | 3.0 |
| ministral-3-14b | medium_001 | 4 | 1 | 2 | none | none | 4255 | 1653 | 9.3 |
| ministral-3-14b | medium_001 | 5 | 1 | 1 | Rule 3 @ S2 | Given facts @ S4 | 6030 | 658 | 3.8 |
| ministral-3-14b | medium_002 | 1 | 1 | 15 | - | - | 2360 | 336 | 1.9 |
| ministral-3-14b | medium_002 | 2 | 1 | 2 | Given facts @ B2, Given facts @ B3, Given facts @ B5, Given facts @ B6 (+5 more) | Rule 2 @ B3 | 3232 | 492 | 2.9 |
| ministral-3-14b | medium_002 | 3 | 1 | 2 | Rule 2 @ B3, Rule 7 @ S3 | Rule 2 @ B7, Rule 2 @ B8 | 3818 | 486 | 2.8 |
| ministral-3-14b | medium_002 | 4 | 1 | 1 | Rule 2 @ B7, Rule 2 @ B8 | Rule 7 @ S3 | 4370 | 508 | 2.9 |
| ministral-3-14b | medium_002 | 5 | 1 | 1 | Rule 7 @ S3 | Rule 4 @ S1 | 4953 | 508 | 3.0 |
| ministral-3-14b | medium_004 | 1 | 0 | 1 | - | - | 2363 | 606 | 3.5 |
| ministral-3-14b | medium_004 | 2 | 1 | 8 | Turtle syntax @ - | Rule 3 @ S2, Rule 3 @ S4, Rule 4 @ S3, Rule 7 @ S2 (+2 more) | 3105 | 549 | 3.2 |
| ministral-3-14b | medium_004 | 3 | 1 | 13 | Rule 3 @ S2, Rule 4 @ S3, Rule 7 @ S2, Rule 7 @ Series1 (+1 more) | Given facts @ B8, Given facts @ S2, Given facts @ S3, Given facts @ S4 (+4 more) | 4023 | 572 | 3.3 |
| ministral-3-14b | medium_004 | 4 | 0 | 1 | Given facts @ B8, Given facts @ S2, Given facts @ S3, Given facts @ S4 (+5 more) | Turtle syntax @ - | 5094 | 749 | 4.3 |
| ministral-3-14b | medium_004 | 5 | 0 | 1 | none | none | 5952 | 554 | 3.2 |
| ministral-3-14b | hard_001 | 1 | 1 | UNSOLVABLE | - | - | 2537 | 180 | 1.1 |
| ministral-3-14b | hard_002 | 1 | 1 | 17 | - | - | 2512 | 617 | 3.5 |
| ministral-3-14b | hard_002 | 2 | 1 | 11 | Given facts @ B1, Given facts @ B10, Given facts @ B3, Given facts @ B4 (+5 more) | Rule 3 @ S5, Rule 7 @ S5, Rule 7 @ Series1 | 3719 | 821 | 4.7 |
| ministral-3-14b | hard_002 | 3 | 1 | 4 | Rule 3 @ S4, Rule 3 @ S5, Rule 7 @ S4, Rule 7 @ S5 (+1 more) | Given facts @ -, Rule 4 @ S2, Rule 9 @ InorganicChemistry, Rule 9 @ OrganicChemistry | 5087 | 838 | 4.8 |
| ministral-3-14b | hard_002 | 4 | 1 | 6 | Given facts @ -, Rule 4 @ S2, Rule 9 @ InorganicChemistry, Rule 9 @ OrganicChemistry | Rule 3 @ S1, Rule 3 @ S5, Rule 4 @ S1 | 6099 | 1003 | 5.8 |
| ministral-3-14b | hard_002 | 5 | 1 | UNSOLVABLE | Rule 3 @ S1, Rule 3 @ S5, Rule 4 @ S1 | none | 7410 | 263 | 1.6 |
| ministral-3-14b | hard_003 | 1 | 1 | 4 | - | - | 2513 | 598 | 3.3 |
| ministral-3-14b | hard_003 | 2 | 1 | 8 | Given facts @ B1, Rule 3 @ S5, Rule 4 @ S6 | Given facts @ S2, Given facts @ S3, Given facts @ S4, Given facts @ S5 (+1 more) | 3297 | 613 | 3.5 |
| ministral-3-14b | hard_003 | 3 | 1 | 9 | Given facts @ S2, Given facts @ S3, Given facts @ S4, Given facts @ S5 (+1 more) | Rule 3 @ S5, Rule 3 @ S6, Rule 4 @ S6, Rule 9 @ Genetics (+1 more) | 4179 | 566 | 3.3 |
| ministral-3-14b | hard_003 | 4 | 1 | 3 | Rule 3 @ S6, Rule 9 @ Genetics, Rule 9 @ MolecularBiology | Rule 4 @ S4 | 5179 | 828 | 4.8 |
| ministral-3-14b | hard_003 | 5 | 1 | UNSOLVABLE | Rule 3 @ S5, Rule 4 @ S4, Rule 4 @ S6 | none | 6147 | 274 | 1.7 |
| ministral-3-14b | hard_004 | 1 | 1 | 33 | - | - | 2497 | 375 | 2.1 |
| ministral-3-14b | hard_004 | 2 | 0 | 1 | Given facts @ B1, Given facts @ B10, Given facts @ B11, Given facts @ B2 (+14 more) | Turtle syntax @ - | 3527 | 658 | 3.7 |
| ministral-3-14b | hard_004 | 3 | 0 | 1 | none | none | 4298 | 764 | 4.4 |
| ministral-3-14b | hard_004 | 4 | 1 | 13 | Turtle syntax @ - | Rule 3 @ S1, Rule 4 @ S1 | 5177 | 797 | 4.6 |
| ministral-3-14b | hard_004 | 5 | 1 | 6 | Rule 3 @ S1, Rule 4 @ S1 | Given facts @ B10, Given facts @ S3, Given facts @ S4 | 6612 | 653 | 3.8 |
| qwen3.5-122b | easy_001 | 1 | 1 | 0 | - | - | 2056 | 231 | 3.6 |
| qwen3.5-122b | easy_002 | 1 | 1 | 11 | - | - | 2062 | 297 | 4.5 |
| qwen3.5-122b | easy_002 | 2 | 1 | 4 | Given facts @ S1, Given facts @ S2, Given facts @ S3, Rule 3 @ Shelf1 | Rule 4 @ S2, Rule 4 @ S3 | 2860 | 283 | 4.4 |
| qwen3.5-122b | easy_002 | 3 | 1 | 14 | Rule 4 @ S2, Rule 4 @ S3 | Rule 3 @ S1, Rule 4 @ S1 | 3336 | 283 | 4.4 |
| qwen3.5-122b | easy_002 | 4 | 1 | UNSOLVABLE | Given facts @ -, Rule 3 @ S1, Rule 4 @ S1 | none | 4337 | 255 | 4.1 |
| qwen3.5-122b | easy_003 | 1 | 1 | 3 | - | - | 2048 | 216 | 3.4 |
| qwen3.5-122b | easy_003 | 2 | 1 | 1 | Rule 3 @ S3 | none | 2444 | 216 | 3.4 |
| qwen3.5-122b | easy_003 | 3 | 0 | 1 | Rule 3 @ S2 | Turtle syntax @ - | 2743 | 792 | 11.7 |
| qwen3.5-122b | easy_003 | 4 | 1 | 0 | Turtle syntax @ - | none | 3654 | 216 | 3.5 |
| qwen3.5-122b | medium_001 | 1 | 1 | 1 | - | - | 2441 | 480 | 7.2 |
| qwen3.5-122b | medium_001 | 2 | 1 | 7 | Rule 4 @ S5 | Rule 3 @ S2, Rule 4 @ S2 | 2989 | 480 | 7.3 |
| qwen3.5-122b | medium_001 | 3 | 1 | 2 | Rule 4 @ S2 | none | 3825 | 480 | 7.2 |
| qwen3.5-122b | medium_001 | 4 | 1 | 1 | Rule 3 @ S2 | Rule 4 @ S4 | 4436 | 480 | 7.3 |
| qwen3.5-122b | medium_001 | 5 | 1 | 2 | Rule 4 @ S4 | Rule 3 @ S2 | 4984 | 480 | 7.1 |
| qwen3.5-122b | medium_002 | 1 | 1 | 10 | - | - | 2439 | 495 | 7.4 |
| qwen3.5-122b | medium_002 | 2 | 1 | 2 | Given facts @ -, Given facts @ S1, Given facts @ S2, Given facts @ S3 (+3 more) | Rule 7 @ S3 | 3374 | 469 | 7.1 |
| qwen3.5-122b | medium_002 | 3 | 1 | UNSOLVABLE | Rule 7 @ S3 | none | 3974 | 6579 | 95.0 |
| qwen3.5-122b | medium_004 | 1 | 1 | UNSOLVABLE | - | - | 2443 | 80 | 1.5 |
| qwen3.5-122b | hard_001 | 1 | 1 | UNSOLVABLE | - | - | 2615 | 6326 | 91.8 |
| qwen3.5-122b | hard_002 | 1 | 1 | 6 | - | - | 2592 | 674 | 10.2 |
| qwen3.5-122b | hard_002 | 2 | 1 | UNSOLVABLE | Rule 3 @ S5, Rule 4 @ S2, Rule 4 @ S3, Rule 9 @ InorganicChemistry (+2 more) | none | 3535 | 4423 | 64.7 |
| qwen3.5-122b | hard_003 | 1 | 1 | UNSOLVABLE | - | - | 2593 | 10588 | 155.9 |
| qwen3.5-122b | hard_004 | 1 | 1 | UNSOLVABLE | - | - | 2577 | 8314 | 123.5 |
| qwen3.5-122b-thinking | easy_001 | 1 | 1 | 0 | - | - | 2054 | 5247 | 78.7 |
| qwen3.5-122b-thinking | easy_002 | 1 | 1 | UNSOLVABLE | - | - | 2060 | 7368 | 111.6 |
| qwen3.5-122b-thinking | easy_003 | 1 | 1 | 0 | - | - | 2046 | 3624 | 55.4 |
| qwen3.5-122b-thinking | medium_001 | 1 | 1 | 0 | - | - | 2439 | 8995 | 121.2 |
| qwen3.5-122b-thinking | medium_002 | 1 | 1 | 0 | - | - | 2437 | 10062 | 126.5 |
| qwen3.5-122b-thinking | medium_004 | 1 | 1 | UNSOLVABLE | - | - | 2441 | 4983 | 63.4 |
| qwen3.5-122b-thinking | hard_001 | 1 | 1 | 0 | - | - | 2613 | 10975 | 140.6 |
| qwen3.5-122b-thinking | hard_002 | 1 | 1 | UNSOLVABLE | - | - | 2590 | 15417 | 200.3 |
| qwen3.5-122b-thinking | hard_003 | 1 | 1 | 0 | - | - | 2591 | 9688 | 128.0 |
| qwen3.5-122b-thinking | hard_004 | 1 | 1 | 0 | - | - | 2575 | 11602 | 138.8 |
| qwen3.6-36b | easy_001 | 1 | 1 | 0 | - | - | 2056 | 251 | 1.5 |
| qwen3.6-36b | easy_002 | 1 | 1 | 3 | - | - | 2062 | 286 | 1.7 |
| qwen3.6-36b | easy_002 | 2 | 1 | 3 | none | none | 2530 | 286 | 1.7 |
| qwen3.6-36b | easy_002 | 3 | 1 | 3 | none | none | 2998 | 286 | 1.7 |
| qwen3.6-36b | easy_002 | 4 | 1 | 3 | none | none | 3466 | 286 | 1.7 |
| qwen3.6-36b | easy_002 | 5 | 1 | 3 | none | none | 3934 | 286 | 1.6 |
| qwen3.6-36b | easy_003 | 1 | 1 | 1 | - | - | 2048 | 232 | 1.4 |
| qwen3.6-36b | easy_003 | 2 | 1 | 1 | none | none | 2362 | 231 | 1.4 |
| qwen3.6-36b | easy_003 | 3 | 1 | 1 | none | none | 2676 | 231 | 1.4 |
| qwen3.6-36b | easy_003 | 4 | 1 | 1 | none | none | 2990 | 231 | 1.4 |
| qwen3.6-36b | easy_003 | 5 | 1 | 1 | none | none | 3304 | 231 | 1.3 |
| qwen3.6-36b | medium_001 | 1 | 1 | 8 | - | - | 2441 | 413 | 2.3 |
| qwen3.6-36b | medium_001 | 2 | 1 | 1 | Given facts @ B2, Given facts @ B3, Given facts @ B4, Given facts @ B5 (+3 more) | Rule 4 @ S4 | 3158 | 466 | 2.5 |
| qwen3.6-36b | medium_001 | 3 | 1 | 1 | none | none | 3692 | 466 | 2.5 |
| qwen3.6-36b | medium_001 | 4 | 1 | 1 | none | none | 4226 | 466 | 2.6 |
| qwen3.6-36b | medium_001 | 5 | 1 | 1 | none | none | 4760 | 466 | 2.6 |
| qwen3.6-36b | medium_002 | 1 | 1 | 13 | - | - | 2439 | 354 | 2.0 |
| qwen3.6-36b | medium_002 | 2 | 1 | UNSOLVABLE | Rule 3 @ S2, Rule 3 @ S3, Rule 4 @ S2, Rule 4 @ S3 (+1 more) | none | 3430 | 2848 | 15.0 |
| qwen3.6-36b | medium_004 | 1 | 0 | 1 | - | - | 2443 | 348 | 1.9 |
| qwen3.6-36b | medium_004 | 2 | 0 | 1 | none | none | 2920 | 348 | 1.9 |
| qwen3.6-36b | medium_004 | 3 | 0 | 1 | none | none | 3397 | 348 | 2.0 |
| qwen3.6-36b | medium_004 | 4 | 0 | 1 | none | none | 3874 | 293 | 1.6 |
| qwen3.6-36b | medium_004 | 5 | 0 | 1 | none | none | 4296 | 293 | 1.7 |
| qwen3.6-36b | hard_001 | 1 | 0 | 1 | - | - | 2615 | 832 | 4.5 |
| qwen3.6-36b | hard_001 | 2 | 1 | 6 | Turtle syntax @ - | Rule 4 @ S5, Rule 7 @ S1, Rule 7 @ S2, Rule 7 @ Series1 (+1 more) | 3626 | 812 | 4.4 |
| qwen3.6-36b | hard_001 | 3 | 1 | 4 | Rule 7 @ S1, Rule 7 @ S2, Rule 7 @ Series1, Rule 9 @ InorganicChemistry | Rule 3 @ S5 | 4728 | 831 | 4.5 |
| qwen3.6-36b | hard_001 | 4 | 1 | 8 | Rule 3 @ S5, Rule 4 @ S5 | Rule 3 @ S1, Rule 4 @ S2, Rule 7 @ S2 | 5775 | 831 | 4.5 |
| qwen3.6-36b | hard_001 | 5 | 1 | 6 | Rule 4 @ S2, Rule 7 @ S2 | none | 7024 | 831 | 4.6 |
| qwen3.6-36b | hard_002 | 1 | 1 | 13 | - | - | 2592 | 731 | 3.8 |
| qwen3.6-36b | hard_002 | 2 | 1 | 8 | Rule 3 @ S4, Rule 4 @ S4, Rule 7 @ S4, Rule 9 @ InorganicChemistry (+2 more) | Rule 7 @ S5 | 3943 | 785 | 4.2 |
| qwen3.6-36b | hard_002 | 3 | 1 | 8 | none | none | 5136 | 785 | 4.3 |
| qwen3.6-36b | hard_002 | 4 | 1 | 8 | none | none | 6329 | 785 | 4.3 |
| qwen3.6-36b | hard_002 | 5 | 1 | 8 | none | none | 7522 | 785 | 4.3 |
| qwen3.6-36b | hard_003 | 1 | 1 | 0 | - | - | 2593 | 8796 | 46.2 |
| qwen3.6-36b | hard_004 | 1 | 1 | 9 | - | - | 2577 | 4456 | 23.3 |
| qwen3.6-36b | hard_004 | 2 | 1 | 0 | Rule 3 @ S1, Rule 4 @ S1 | none | 7491 | 964 | 5.3 |
| qwen3.6-36b-thinking | easy_001 | 1 | 1 | 0 | - | - | 2054 | 3453 | 18.0 |
| qwen3.6-36b-thinking | easy_002 | 1 | 1 | UNSOLVABLE | - | - | 2060 | 4514 | 23.5 |
| qwen3.6-36b-thinking | easy_003 | 1 | 1 | 0 | - | - | 2046 | 2847 | 14.8 |
| qwen3.6-36b-thinking | medium_001 | 1 | 1 | 0 | - | - | 2439 | 5967 | 31.2 |
| qwen3.6-36b-thinking | medium_002 | 1 | 1 | 0 | - | - | 2437 | 8848 | 46.3 |
| qwen3.6-36b-thinking | medium_004 | 1 | 1 | UNSOLVABLE | - | - | 2441 | 2743 | 14.3 |
| qwen3.6-36b-thinking | hard_001 | 1 | 1 | 0 | - | - | 2613 | 11761 | 61.7 |
| qwen3.6-36b-thinking | hard_002 | 1 | 1 | UNSOLVABLE | - | - | 2590 | 15019 | 79.2 |
| qwen3.6-36b-thinking | hard_003 | 1 | 0 | 1 | - | - | 2591 | 8916 | 46.7 |
| qwen3.6-36b-thinking | hard_003 | 2 | 1 | 2 | Turtle syntax @ - | Given facts @ B3, Given facts @ B8 | 3431 | 6480 | 34.0 |
| qwen3.6-36b-thinking | hard_003 | 3 | 1 | 0 | Given facts @ B3, Given facts @ B8 | none | 4191 | 4963 | 26.1 |
| qwen3.6-36b-thinking | hard_004 | 1 | 1 | 0 | - | - | 2575 | 10186 | 53.4 |
| qwen3.8-27b | easy_001 | 1 | 1 | 2 | - | - | 2056 | 272 | 0.9 |
| qwen3.8-27b | easy_001 | 2 | 1 | UNSOLVABLE | Rule 3 @ S3 | none | 2463 | 248 | 1.3 |
| qwen3.8-27b | easy_002 | 1 | 0 | 1 | - | - | 2062 | 4125 | 14.3 |
| qwen3.8-27b | easy_002 | 2 | 1 | UNSOLVABLE | Turtle syntax @ - | none | 6311 | 142 | 0.6 |
| qwen3.8-27b | easy_003 | 1 | 1 | 3 | - | - | 2048 | 235 | 0.8 |
| qwen3.8-27b | easy_003 | 2 | 1 | UNSOLVABLE | Rule 3 @ S2, Rule 3 @ S3 | none | 2467 | 1029 | 3.5 |
| qwen3.8-27b | medium_001 | 1 | 1 | 0 | - | - | 2441 | 5445 | 16.8 |
| qwen3.8-27b | medium_002 | 1 | 1 | UNSOLVABLE | - | - | 2439 | 3971 | 12.6 |
| qwen3.8-27b | medium_004 | 1 | 1 | UNSOLVABLE | - | - | 2443 | 296 | 1.3 |
| qwen3.8-27b | hard_001 | 1 | 1 | 0 | - | - | 2615 | 10861 | 34.4 |
| qwen3.8-27b | hard_002 | 1 | 0 | 1 | - | - | 2592 | 9632 | 32.6 |
| qwen3.8-27b | hard_002 | 2 | 1 | UNSOLVABLE | Turtle syntax @ - | none | 12348 | 364 | 1.9 |
| qwen3.8-27b | hard_003 | 1 | 1 | UNSOLVABLE | - | - | 2593 | 7655 | 24.5 |
| qwen3.8-27b | hard_004 | 1 | 1 | UNSOLVABLE | - | - | 2577 | 3707 | 12.1 |
| qwen3.8-27b-short | easy_001 | 1 | 1 | 0 | - | - | 2056 | 282 | 0.8 |
| qwen3.8-27b-short | easy_002 | 1 | 1 | 12 | - | - | 2062 | 311 | 1.1 |
| qwen3.8-27b-short | easy_002 | 2 | 1 | 4 | Given facts @ B1, Given facts @ B2, Given facts @ B3, Given facts @ B4 (+4 more) | none | 2864 | 290 | 0.8 |
| qwen3.8-27b-short | easy_002 | 3 | 1 | 2 | Rule 3 @ S1 | Rule 2 @ B1 | 3385 | 280 | 0.7 |
| qwen3.8-27b-short | easy_002 | 4 | 1 | 4 | Rule 2 @ B1 | Rule 3 @ S1 | 3772 | 290 | 0.7 |
| qwen3.8-27b-short | easy_002 | 5 | 1 | 5 | Rule 3 @ S3 | none | 4293 | 290 | 0.8 |
| qwen3.8-27b-short | easy_003 | 1 | 1 | 3 | - | - | 2048 | 235 | 0.7 |
| qwen3.8-27b-short | easy_003 | 2 | 1 | UNSOLVABLE | Rule 3 @ S2, Rule 3 @ S3 | none | 2467 | 854 | 3.3 |
| qwen3.8-27b-short | medium_001 | 1 | 1 | UNSOLVABLE | - | - | 2441 | 600 | 2.1 |
| qwen3.8-27b-short | medium_002 | 1 | 1 | UNSOLVABLE | - | - | 2439 | 4931 | 15.4 |
| qwen3.8-27b-short | medium_004 | 1 | 1 | UNSOLVABLE | - | - | 2443 | 77 | 0.5 |
| qwen3.8-27b-short | hard_001 | 1 | 1 | 1 | - | - | 2615 | 9276 | 28.0 |
| qwen3.8-27b-short | hard_001 | 2 | 1 | 0 | Rule 9 @ InorganicChemistry | none | 11971 | 856 | 2.1 |
| qwen3.8-27b-short | hard_002 | 1 | 1 | UNSOLVABLE | - | - | 2592 | 6288 | 21.7 |
| qwen3.8-27b-short | hard_003 | 1 | 1 | 0 | - | - | 2593 | 5933 | 17.2 |
| qwen3.8-27b-short | hard_004 | 1 | 1 | UNSOLVABLE | - | - | 2577 | 5663 | 18.0 |
| qwen3.8-27b-thinking | easy_001 | 1 | 1 | 0 | - | - | 2054 | 834 | 2.2 |
| qwen3.8-27b-thinking | easy_002 | 1 | 1 | UNSOLVABLE | - | - | 2060 | 3154 | 11.4 |
| qwen3.8-27b-thinking | easy_003 | 1 | 1 | 0 | - | - | 2046 | 652 | 2.0 |
| qwen3.8-27b-thinking | medium_001 | 1 | 1 | 0 | - | - | 2439 | 1887 | 5.9 |
| qwen3.8-27b-thinking | medium_002 | 1 | 1 | 0 | - | - | 2437 | 2260 | 6.7 |
| qwen3.8-27b-thinking | medium_004 | 1 | 1 | UNSOLVABLE | - | - | 2441 | 1157 | 3.6 |
| qwen3.8-27b-thinking | hard_001 | 1 | 1 | 0 | - | - | 2613 | 9069 | 28.7 |
| qwen3.8-27b-thinking | hard_002 | 1 | 1 | 1 | - | - | 2590 | 4063 | 12.4 |
| qwen3.8-27b-thinking | hard_002 | 2 | 1 | 4 | Rule 4 @ S3 | Rule 3 @ S1, Rule 4 @ S1 | 3414 | 2933 | 8.8 |
| qwen3.8-27b-thinking | hard_002 | 3 | 1 | UNSOLVABLE | Rule 3 @ S1, Rule 4 @ S1 | none | 4393 | 7956 | 28.8 |
| qwen3.8-27b-thinking | hard_003 | 1 | 1 | 0 | - | - | 2591 | 4393 | 12.2 |
| qwen3.8-27b-thinking | hard_004 | 1 | 1 | 0 | - | - | 2575 | 3158 | 9.7 |
| qwen3.8-flash-next | easy_001 | 1 | 1 | UNSOLVABLE | - | - | 2092 | 517 | 2.6 |
| qwen3.8-flash-next | easy_002 | 1 | 1 | UNSOLVABLE | - | - | 2098 | 1162 | 5.6 |
| qwen3.8-flash-next | easy_003 | 1 | 1 | 0 | - | - | 2084 | 849 | 4.0 |
| qwen3.8-flash-next | medium_001 | 1 | 1 | 0 | - | - | 2477 | 2895 | 12.7 |
| qwen3.8-flash-next | medium_002 | 1 | 0 | 1 | - | - | 2475 | 4096 | 18.4 |
| qwen3.8-flash-next | medium_002 | 2 | 1 | 0 | Turtle syntax @ - | none | 2880 | 3331 | 14.3 |
| qwen3.8-flash-next | medium_004 | 1 | 1 | UNSOLVABLE | - | - | 2479 | 768 | 3.4 |
| qwen3.8-flash-next | hard_001 | 1 | 1 | 1 | - | - | 2651 | 4096 | 19.6 |
| qwen3.8-flash-next | hard_001 | 2 | 1 | 1 | none | none | 2726 | 4096 | 19.9 |
| qwen3.8-flash-next | hard_001 | 3 | 1 | 1 | none | none | 2801 | 4096 | 19.5 |
| qwen3.8-flash-next | hard_001 | 4 | 1 | 1 | none | none | 2876 | 4096 | 19.4 |
| qwen3.8-flash-next | hard_001 | 5 | 1 | 1 | none | none | 2951 | 4096 | 19.6 |
| qwen3.8-flash-next | hard_002 | 1 | 1 | 1 | - | - | 2628 | 4096 | 20.1 |
| qwen3.8-flash-next | hard_002 | 2 | 1 | 1 | none | none | 2703 | 4096 | 19.9 |
| qwen3.8-flash-next | hard_002 | 3 | 1 | 1 | none | none | 2778 | 4096 | 20.7 |
| qwen3.8-flash-next | hard_002 | 4 | 1 | 1 | none | none | 2853 | 4096 | 19.4 |
| qwen3.8-flash-next | hard_002 | 5 | 1 | 1 | none | none | 2928 | 4096 | 20.1 |
| qwen3.8-flash-next | hard_003 | 1 | 1 | 1 | - | - | 2629 | 4096 | 18.8 |
| qwen3.8-flash-next | hard_003 | 2 | 1 | 1 | none | none | 2704 | 4096 | 19.7 |
| qwen3.8-flash-next | hard_003 | 3 | 1 | 1 | none | none | 2779 | 4096 | 18.9 |
| qwen3.8-flash-next | hard_003 | 4 | 1 | 1 | none | none | 2854 | 4096 | 18.6 |
| qwen3.8-flash-next | hard_003 | 5 | 1 | 1 | none | none | 2929 | 4096 | 18.9 |
| qwen3.8-flash-next | hard_004 | 1 | 1 | 1 | - | - | 2613 | 4096 | 19.0 |
| qwen3.8-flash-next | hard_004 | 2 | 1 | 1 | none | none | 2688 | 4096 | 19.0 |
| qwen3.8-flash-next | hard_004 | 3 | 1 | 1 | none | none | 2763 | 4096 | 19.2 |
| qwen3.8-flash-next | hard_004 | 4 | 1 | 1 | none | none | 2838 | 4096 | 18.5 |
| qwen3.8-flash-next | hard_004 | 5 | 1 | 1 | none | none | 2913 | 4096 | 15.5 |

