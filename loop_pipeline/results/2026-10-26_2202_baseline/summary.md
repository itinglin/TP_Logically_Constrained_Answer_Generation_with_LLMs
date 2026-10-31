# Experiment 2026-10-26_2202_baseline

- **started**: 2026-10-26T22:02:17+01:00
- **finished**: 2026-10-27T00:14:31+01:00
- **seconds**: 7934.3
- **max_rounds**: 5
- **temperature**: 0.7
- **feedback_mode**: detailed
- **precheck**: False
- **case_ids**: ['easy_001', 'easy_002', 'easy_003', 'hard_001', 'hard_002', 'hard_003', 'hard_004', 'medium_001', 'medium_002', 'medium_004']

## 1. Outcome per case (rN = rounds used)

| model | easy_001 (solv) | easy_002 (unsolv) | easy_003 (solv) | medium_001 (solv) | medium_002 (solv) | medium_004 (unsolv) | hard_001 (solv) | hard_002 (unsolv) | hard_003 (solv) | hard_004 (solv) |
|---|---|---|---|---|---|---|---|---|---|---|
| gemma4-12b | UNSOLVABLE wrong (r2) | UNSOLVABLE ok (r3) | UNSOLVABLE wrong (r3) | UNSOLVABLE wrong (r3) | UNSOLVABLE wrong (r2) | UNSOLVABLE ok (r1) | UNSOLVABLE wrong (r2) | UNSOLVABLE ok (r2) | failed (r5) | solved (r2) |
| gemma4-26b-thinking | solved (r1) | UNSOLVABLE ok (r1) | solved (r1) | solved (r4) | solved (r1) | UNSOLVABLE ok (r1) | solved (r3) | UNSOLVABLE ok (r1) | solved (r4) | failed (r5) |
| llama-3.3-70b | failed (r5) | failed (r5) | failed (r5) | UNSOLVABLE wrong (r4) | solved (r2) | UNSOLVABLE ok (r1) | failed (r5) | failed (r5) | failed (r5) | failed (r5) |
| maki-chat | UNSOLVABLE wrong (r3) | UNSOLVABLE ok (r5) | solved (r5) | failed (r5) | solved (r2) | UNSOLVABLE ok (r1) | UNSOLVABLE wrong (r3) | UNSOLVABLE ok (r1) | UNSOLVABLE wrong (r1) | UNSOLVABLE wrong (r2) |
| minicpm5-2b | UNSOLVABLE wrong (r1) | UNSOLVABLE ok (r1) | failed (r5) | UNSOLVABLE wrong (r1) | UNSOLVABLE wrong (r1) | UNSOLVABLE ok (r1) | UNSOLVABLE wrong (r1) | UNSOLVABLE ok (r1) | UNSOLVABLE wrong (r1) | solved (r2) |
| ministral-3-14b | solved (r2) | UNSOLVABLE ok (r3) | UNSOLVABLE wrong (r5) | UNSOLVABLE wrong (r2) | UNSOLVABLE wrong (r2) | UNSOLVABLE ok (r5) | UNSOLVABLE wrong (r4) | UNSOLVABLE ok (r2) | failed (r5) | failed (r5) |
| qwen3.5-122b | solved (r1) | UNSOLVABLE ok (r4) | UNSOLVABLE wrong (r5) | UNSOLVABLE wrong (r3) | UNSOLVABLE wrong (r2) | UNSOLVABLE ok (r1) | UNSOLVABLE wrong (r1) | UNSOLVABLE ok (r1) | UNSOLVABLE wrong (r1) | UNSOLVABLE wrong (r1) |
| qwen3.5-122b-thinking | solved (r1) | UNSOLVABLE ok (r1) | solved (r1) | solved (r1) | solved (r1) | UNSOLVABLE ok (r1) | solved (r2) | UNSOLVABLE ok (r1) | solved (r1) | solved (r1) |
| qwen3.6-36b | failed (r5) | failed (r5) | solved (r1) | solved (r1) | solved (r2) | failed (r5) | failed (r5) | failed (r5) | solved (r3) | failed (r5) |
| qwen3.6-36b-thinking | solved (r1) | UNSOLVABLE ok (r1) | solved (r1) | solved (r3) | solved (r2) | UNSOLVABLE ok (r1) | UNSOLVABLE wrong (r1) | UNSOLVABLE ok (r1) | solved (r1) | solved (r1) |
| qwen3.8-27b | UNSOLVABLE wrong (r2) | UNSOLVABLE ok (r5) | UNSOLVABLE wrong (r2) | solved (r1) | UNSOLVABLE wrong (r1) | UNSOLVABLE ok (r2) | failed (r5) | UNSOLVABLE ok (r1) | solved (r2) | solved (r1) |
| qwen3.8-27b-short | failed (r5) | UNSOLVABLE ok (r2) | UNSOLVABLE wrong (r2) | UNSOLVABLE wrong (r1) | solved (r1) | UNSOLVABLE ok (r1) | solved (r2) | UNSOLVABLE ok (r2) | solved (r1) | solved (r1) |
| qwen3.8-27b-thinking | solved (r1) | UNSOLVABLE ok (r1) | solved (r1) | solved (r1) | solved (r1) | UNSOLVABLE ok (r1) | solved (r1) | UNSOLVABLE ok (r1) | solved (r1) | solved (r1) |
| qwen3.8-flash-next | solved (r1) | UNSOLVABLE ok (r1) | solved (r1) | solved (r1) | solved (r1) | UNSOLVABLE ok (r1) | failed (r5) | failed (r5) | failed (r5) | failed (r5) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | total s | LLM s | avg response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| gemma4-12b | 1/7 | 6 | 0 | 2.0 | 3/3 | 5 | 23/25 | 19429 | 4082 | 208 | 204 | 8.2 |
| gemma4-26b-thinking | 6/7 | 1 | 3 | 2.3 | 3/3 | 0 | 10/22 | 189909 | 11794 | 1101 | 1099 | 50.0 |
| llama-3.3-70b | 1/7 | 6 | 0 | 2.0 | 1/3 | 1 | 41/42 | 18260 | 3928 | 457 | 448 | 10.7 |
| maki-chat | 2/7 | 5 | 0 | 3.5 | 3/3 | 4 | 22/28 | 40542 | 5238 | 1649 | 1646 | 58.8 |
| minicpm5-2b | 1/7 | 6 | 0 | 2.0 | 3/3 | 5 | 10/15 | 61912 | 6686 | 199 | 199 | 13.2 |
| ministral-3-14b | 1/7 | 6 | 0 | 2.0 | 3/3 | 4 | 31/35 | 15668 | 4001 | 96 | 91 | 2.6 |
| qwen3.5-122b | 1/7 | 6 | 1 | 1.0 | 3/3 | 6 | 20/20 | 42817 | 5354 | 1258 | 1255 | 62.8 |
| qwen3.5-122b-thinking | 7/7 | 0 | 6 | 1.1 | 3/3 | 0 | 11/11 | 96374 | 11269 | 1365 | 1363 | 123.9 |
| qwen3.6-36b | 4/7 | 3 | 2 | 1.8 | 0/3 | 0 | 28/37 | 38533 | 5581 | 214 | 208 | 5.6 |
| qwen3.6-36b-thinking | 6/7 | 1 | 4 | 1.5 | 3/3 | 1 | 11/13 | 84360 | 9098 | 444 | 443 | 34.0 |
| qwen3.8-27b | 3/7 | 4 | 2 | 1.3 | 3/3 | 3 | 16/22 | 75695 | 9727 | 255 | 253 | 11.5 |
| qwen3.8-27b-short | 4/7 | 3 | 3 | 1.2 | 3/3 | 2 | 16/18 | 46684 | 6403 | 150 | 147 | 8.2 |
| qwen3.8-27b-thinking | 7/7 | 0 | 7 | 1.0 | 3/3 | 0 | 10/10 | 32576 | 5642 | 106 | 104 | 10.4 |
| qwen3.8-flash-next | 4/7 | 3 | 4 | 1.0 | 2/3 | 0 | 24/26 | 92796 | 6273 | 434 | 433 | 16.6 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| gemma4-12b | easy_001 | 2 -> UNSOLVABLE (-1/+0) | Rule 3 x2 |
| gemma4-12b | easy_002 | 5 -> 5 (-0/+0) -> UNSOLVABLE (-1/+0) | Rule 3 x10 |
| gemma4-12b | easy_003 | 3 -> 1 (-1/+0) -> UNSOLVABLE (-1/+0) | Rule 3 x4 |
| gemma4-12b | medium_001 | 2 -> 1 (-1/+1) -> UNSOLVABLE (-1/+0) | Rule 3 x2, Turtle syntax x1 |
| gemma4-12b | medium_002 | 8 -> UNSOLVABLE (-7/+0) | Given facts x4, Rule 3 x2, Rule 4 x1 |
| gemma4-12b | medium_004 | UNSOLVABLE | - |
| gemma4-12b | hard_001 | 9 -> UNSOLVABLE (-6/+0) | Rule 3 x4, Rule 7 x4, Rule 4 x1 |
| gemma4-12b | hard_002 | 1 -> UNSOLVABLE (-1/+0) | Turtle syntax x1 |
| gemma4-12b | hard_003 | 1 -> 4 (-1/+3) -> 1 (-3/+1) -> 2 (-1/+1) -> 1 (-1/+1) | Rule 3 x5, Given facts x2, Rule 4 x2 |
| gemma4-12b | hard_004 | 33 -> 0 (-12/+0) | Rule 3 x23, Rule 2 x7, Rule 4 x3 |
| gemma4-26b-thinking | easy_001 | 0 | - |
| gemma4-26b-thinking | easy_002 | UNSOLVABLE | - |
| gemma4-26b-thinking | easy_003 | 0 | - |
| gemma4-26b-thinking | medium_001 | 1 -> 1 (-0/+0) -> 1 (-1/+1) -> 0 (-1/+0) | Turtle syntax x2, Given facts x1 |
| gemma4-26b-thinking | medium_002 | 0 | - |
| gemma4-26b-thinking | medium_004 | UNSOLVABLE | - |
| gemma4-26b-thinking | hard_001 | 1 -> 1 (-0/+0) -> 0 (-1/+0) | Turtle syntax x2 |
| gemma4-26b-thinking | hard_002 | UNSOLVABLE | - |
| gemma4-26b-thinking | hard_003 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 0 (-1/+0) | Turtle syntax x3 |
| gemma4-26b-thinking | hard_004 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x5 |
| llama-3.3-70b | easy_001 | 2 -> 3 (-1/+3) -> 2 (-3/+1) -> 2 (-1/+2) -> 2 (-2/+1) | Rule 3 x7, Rule 4 x3, Given facts x1 |
| llama-3.3-70b | easy_002 | 4 -> 2 (-2/+2) -> 5 (-2/+1) -> 2 (-1/+2) -> 5 (-2/+1) | Rule 3 x14, Given facts x2, Rule 4 x2 |
| llama-3.3-70b | easy_003 | 3 -> 3 (-2/+3) -> 3 (-3/+2) -> 1 (-2/+1) -> 3 (-1/+3) | Rule 3 x8, Given facts x2, Rule 4 x2 |
| llama-3.3-70b | medium_001 | 7 -> 6 (-4/+3) -> 7 (-3/+4) -> UNSOLVABLE (-4/+0) | Rule 3 x10, Given facts x6, Rule 4 x4 |
| llama-3.3-70b | medium_002 | 5 -> 0 (-5/+0) | Rule 7 x3, Rule 3 x2 |
| llama-3.3-70b | medium_004 | UNSOLVABLE | - |
| llama-3.3-70b | hard_001 | 10 -> 6 (-6/+3) -> 3 (-3/+1) -> 5 (-2/+3) -> 3 (-3/+1) | Rule 3 x15, Rule 4 x4, Rule 7 x4 |
| llama-3.3-70b | hard_002 | 9 -> 9 (-6/+2) -> 3 (-1/+0) -> 3 (-1/+0) -> 3 (-1/+1) | Rule 3 x13, Rule 4 x8, Rule 9 x3 |
| llama-3.3-70b | hard_003 | 5 -> 2 (-4/+2) -> 1 (-2/+1) -> 2 (-1/+1) -> 1 (-1/+1) | Rule 3 x4, Rule 4 x3, Rule 9 x2 |
| llama-3.3-70b | hard_004 | 12 -> 2 (-8/+2) -> 3 (-2/+1) -> 1 (-1/+1) -> 3 (-1/+1) | Rule 3 x12, Rule 9 x4, Rule 4 x3 |
| maki-chat | easy_001 | 3 -> 2 (-0/+0) -> UNSOLVABLE (-1/+0) | Rule 3 x5 |
| maki-chat | easy_002 | 5 -> 5 (-0/+0) -> 5 (-0/+1) -> 5 (-1/+0) -> UNSOLVABLE (-1/+0) | Rule 3 x19, Rule 4 x1 |
| maki-chat | easy_003 | 1 -> 2 (-1/+2) -> 1 (-2/+1) -> 1 (-1/+1) -> 0 (-1/+0) | Rule 3 x3, Rule 4 x1, Turtle syntax x1 |
| maki-chat | medium_001 | 17 -> 12 (-1/+0) -> 1 (-9/+1) -> 1 (-0/+0) -> 1 (-0/+0) | Given facts x16, Rule 3 x12, Turtle syntax x3 |
| maki-chat | medium_002 | 2 -> 0 (-1/+0) | Rule 7 x2 |
| maki-chat | medium_004 | UNSOLVABLE | - |
| maki-chat | hard_001 | 1 -> 1 (-0/+0) -> UNSOLVABLE (-1/+0) | Turtle syntax x2 |
| maki-chat | hard_002 | UNSOLVABLE | - |
| maki-chat | hard_003 | UNSOLVABLE | - |
| maki-chat | hard_004 | 22 -> UNSOLVABLE (-8/+0) | Rule 3 x15, Rule 9 x5, Rule 4 x2 |
| minicpm5-2b | easy_001 | UNSOLVABLE | - |
| minicpm5-2b | easy_002 | UNSOLVABLE | - |
| minicpm5-2b | easy_003 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x5 |
| minicpm5-2b | medium_001 | UNSOLVABLE | - |
| minicpm5-2b | medium_002 | UNSOLVABLE | - |
| minicpm5-2b | medium_004 | UNSOLVABLE | - |
| minicpm5-2b | hard_001 | UNSOLVABLE | - |
| minicpm5-2b | hard_002 | UNSOLVABLE | - |
| minicpm5-2b | hard_003 | UNSOLVABLE | - |
| minicpm5-2b | hard_004 | 5 -> 0 (-4/+0) | Given facts x2, Rule 1 x1, Rule 2 x1 |
| ministral-3-14b | easy_001 | 1 -> 0 (-1/+0) | Turtle syntax x1 |
| ministral-3-14b | easy_002 | 4 -> 3 (-2/+2) -> UNSOLVABLE (-2/+0) | Rule 3 x5, Rule 4 x1, Given facts x1 |
| ministral-3-14b | easy_003 | 3 -> 1 (-3/+1) -> 2 (-1/+2) -> 3 (-1/+2) -> UNSOLVABLE (-3/+0) | Rule 3 x5, Rule 4 x3, Given facts x1 |
| ministral-3-14b | medium_001 | 16 -> UNSOLVABLE (-9/+0) | Given facts x12, Rule 3 x4 |
| ministral-3-14b | medium_002 | 19 -> UNSOLVABLE (-9/+0) | Given facts x9, Rule 3 x6, Rule 7 x3 |
| ministral-3-14b | medium_004 | 7 -> 9 (-3/+6) -> 1 (-8/+1) -> 1 (-0/+0) -> UNSOLVABLE (-1/+0) | Given facts x6, Rule 7 x5, Rule 3 x4 |
| ministral-3-14b | hard_001 | 1 -> 9 (-1/+7) -> 9 (-4/+2) -> UNSOLVABLE (-5/+0) | Rule 3 x7, Rule 7 x7, Rule 4 x2 |
| ministral-3-14b | hard_002 | 23 -> UNSOLVABLE (-13/+0) | Given facts x12, Rule 3 x5, Rule 9 x3 |
| ministral-3-14b | hard_003 | 21 -> 2 (-16/+1) -> 2 (-2/+2) -> 4 (-2/+2) -> 1 (-2/+1) | Rule 3 x10, Given facts x7, Rule 4 x7 |
| ministral-3-14b | hard_004 | 12 -> 3 (-6/+3) -> 2 (-2/+1) -> 3 (-2/+1) -> 1 (-1/+1) | Rule 3 x10, Rule 9 x4, Rule 4 x4 |
| qwen3.5-122b | easy_001 | 0 | - |
| qwen3.5-122b | easy_002 | 17 -> 17 (-0/+0) -> 17 (-0/+0) -> UNSOLVABLE (-10/+0) | Given facts x24, Rule 3 x24, Rule 4 x3 |
| qwen3.5-122b | easy_003 | 3 -> 3 (-0/+0) -> 3 (-0/+0) -> 4 (-1/+1) -> UNSOLVABLE (-2/+0) | Rule 3 x12, Rule 4 x1 |
| qwen3.5-122b | medium_001 | 9 -> 1 (-2/+1) -> UNSOLVABLE (-1/+0) | Rule 3 x8, Rule 4 x2 |
| qwen3.5-122b | medium_002 | 13 -> UNSOLVABLE (-3/+0) | Rule 3 x8, Rule 7 x4, Rule 4 x1 |
| qwen3.5-122b | medium_004 | UNSOLVABLE | - |
| qwen3.5-122b | hard_001 | UNSOLVABLE | - |
| qwen3.5-122b | hard_002 | UNSOLVABLE | - |
| qwen3.5-122b | hard_003 | UNSOLVABLE | - |
| qwen3.5-122b | hard_004 | UNSOLVABLE | - |
| qwen3.5-122b-thinking | easy_001 | 0 | - |
| qwen3.5-122b-thinking | easy_002 | UNSOLVABLE | - |
| qwen3.5-122b-thinking | easy_003 | 0 | - |
| qwen3.5-122b-thinking | medium_001 | 0 | - |
| qwen3.5-122b-thinking | medium_002 | 0 | - |
| qwen3.5-122b-thinking | medium_004 | UNSOLVABLE | - |
| qwen3.5-122b-thinking | hard_001 | 1 -> 0 (-1/+0) | Rule 9 x1 |
| qwen3.5-122b-thinking | hard_002 | UNSOLVABLE | - |
| qwen3.5-122b-thinking | hard_003 | 0 | - |
| qwen3.5-122b-thinking | hard_004 | 0 | - |
| qwen3.6-36b | easy_001 | 2 -> 2 (-0/+0) -> 2 (-1/+2) -> 2 (-2/+1) -> 2 (-0/+0) | Rule 3 x9, Rule 4 x1 |
| qwen3.6-36b | easy_002 | 11 -> 3 (-6/+2) -> 5 (-1/+0) -> 5 (-0/+0) -> 5 (-0/+0) | Rule 3 x21, Given facts x6, Rule 4 x1 |
| qwen3.6-36b | easy_003 | 0 | - |
| qwen3.6-36b | medium_001 | 0 | - |
| qwen3.6-36b | medium_002 | 12 -> 0 (-11/+0) | Given facts x8, Rule 3 x2, Rule 4 x1 |
| qwen3.6-36b | medium_004 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x5 |
| qwen3.6-36b | hard_001 | 8 -> 1 (-4/+1) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Rule 7 x5, Turtle syntax x4, Rule 3 x3 |
| qwen3.6-36b | hard_002 | 9 -> 9 (-5/+4) -> 9 (-0/+0) -> 9 (-0/+0) -> 3 (-3/+1) | Rule 3 x21, Rule 4 x9, Rule 7 x6 |
| qwen3.6-36b | hard_003 | 3 -> 2 (-3/+2) -> 0 (-2/+0) | Rule 9 x4, Given facts x1 |
| qwen3.6-36b | hard_004 | 9 -> 2 (-2/+2) -> 2 (-0/+0) -> 3 (-1/+1) -> 2 (-1/+1) | Rule 3 x13, Rule 4 x5 |
| qwen3.6-36b-thinking | easy_001 | 0 | - |
| qwen3.6-36b-thinking | easy_002 | UNSOLVABLE | - |
| qwen3.6-36b-thinking | easy_003 | 0 | - |
| qwen3.6-36b-thinking | medium_001 | 1 -> 1 (-0/+0) -> 0 (-1/+0) | Turtle syntax x2 |
| qwen3.6-36b-thinking | medium_002 | 1 -> 0 (-1/+0) | Given facts x1 |
| qwen3.6-36b-thinking | medium_004 | UNSOLVABLE | - |
| qwen3.6-36b-thinking | hard_001 | UNSOLVABLE | - |
| qwen3.6-36b-thinking | hard_002 | UNSOLVABLE | - |
| qwen3.6-36b-thinking | hard_003 | 0 | - |
| qwen3.6-36b-thinking | hard_004 | 0 | - |
| qwen3.8-27b | easy_001 | 2 -> UNSOLVABLE (-1/+0) | Rule 3 x2 |
| qwen3.8-27b | easy_002 | 4 -> 4 (-0/+0) -> 4 (-0/+0) -> 1 (-1/+0) -> UNSOLVABLE (-1/+0) | Rule 3 x13 |
| qwen3.8-27b | easy_003 | 1 -> UNSOLVABLE (-1/+0) | Rule 3 x1 |
| qwen3.8-27b | medium_001 | 0 | - |
| qwen3.8-27b | medium_002 | UNSOLVABLE | - |
| qwen3.8-27b | medium_004 | 1 -> UNSOLVABLE (-1/+0) | Turtle syntax x1 |
| qwen3.8-27b | hard_001 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x5 |
| qwen3.8-27b | hard_002 | UNSOLVABLE | - |
| qwen3.8-27b | hard_003 | 2 -> 0 (-2/+0) | Rule 9 x2 |
| qwen3.8-27b | hard_004 | 0 | - |
| qwen3.8-27b-short | easy_001 | 2 -> 2 (-0/+0) -> 2 (-0/+0) -> 2 (-1/+2) -> 2 (-2/+1) | Rule 3 x8, Rule 4 x2 |
| qwen3.8-27b-short | easy_002 | 1 -> UNSOLVABLE (-1/+0) | Turtle syntax x1 |
| qwen3.8-27b-short | easy_003 | 1 -> UNSOLVABLE (-1/+0) | Rule 3 x1 |
| qwen3.8-27b-short | medium_001 | UNSOLVABLE | - |
| qwen3.8-27b-short | medium_002 | 0 | - |
| qwen3.8-27b-short | medium_004 | UNSOLVABLE | - |
| qwen3.8-27b-short | hard_001 | 8 -> 0 (-6/+0) | Given facts x8 |
| qwen3.8-27b-short | hard_002 | 1 -> UNSOLVABLE (-1/+0) | Turtle syntax x1 |
| qwen3.8-27b-short | hard_003 | 0 | - |
| qwen3.8-27b-short | hard_004 | 0 | - |
| qwen3.8-27b-thinking | easy_001 | 0 | - |
| qwen3.8-27b-thinking | easy_002 | UNSOLVABLE | - |
| qwen3.8-27b-thinking | easy_003 | 0 | - |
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
| qwen3.8-flash-next | hard_003 | 1 -> 1 (-0/+0) -> 1 (-1/+1) -> 1 (-1/+1) -> 1 (-0/+0) | Given facts x4, Turtle syntax x1 |
| qwen3.8-flash-next | hard_004 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-1/+1) -> 1 (-1/+1) | Given facts x4, Turtle syntax x1 |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | response s |
|---|---|---|---|---|---|---|---|---|---|
| gemma4-12b | easy_001 | 1 | 1 | 2 | - | - | 2070 | 325 | 3.6 |
| gemma4-12b | easy_001 | 2 | 1 | UNSOLVABLE | Rule 3 @ S3 | none | 2527 | 984 | 10.1 |
| gemma4-12b | easy_002 | 1 | 1 | 5 | - | - | 2076 | 360 | 3.7 |
| gemma4-12b | easy_002 | 2 | 1 | 5 | none | none | 2712 | 360 | 3.7 |
| gemma4-12b | easy_002 | 3 | 1 | UNSOLVABLE | Rule 3 @ S1 | none | 3348 | 291 | 3.0 |
| gemma4-12b | easy_003 | 1 | 1 | 3 | - | - | 2062 | 325 | 3.2 |
| gemma4-12b | easy_003 | 2 | 1 | 1 | Rule 3 @ S3 | none | 2567 | 325 | 3.3 |
| gemma4-12b | easy_003 | 3 | 1 | UNSOLVABLE | Rule 3 @ S2 | none | 2976 | 843 | 8.7 |
| gemma4-12b | medium_001 | 1 | 1 | 2 | - | - | 2434 | 565 | 5.8 |
| gemma4-12b | medium_001 | 2 | 0 | 1 | Rule 3 @ S2 | Turtle syntax @ - | 3131 | 1398 | 14.5 |
| gemma4-12b | medium_001 | 3 | 1 | UNSOLVABLE | Turtle syntax @ - | none | 4649 | 49 | 0.8 |
| gemma4-12b | medium_002 | 1 | 1 | 8 | - | - | 2432 | 532 | 5.5 |
| gemma4-12b | medium_002 | 2 | 1 | UNSOLVABLE | Given facts @ B2, Given facts @ B3, Given facts @ B5, Given facts @ B8 (+3 more) | none | 3293 | 301 | 3.2 |
| gemma4-12b | medium_004 | 1 | 1 | UNSOLVABLE | - | - | 2436 | 173 | 1.8 |
| gemma4-12b | hard_001 | 1 | 1 | 9 | - | - | 2601 | 863 | 8.9 |
| gemma4-12b | hard_001 | 2 | 1 | UNSOLVABLE | Rule 3 @ S1, Rule 3 @ S2, Rule 4 @ S5, Rule 7 @ S1 (+2 more) | none | 3913 | 2754 | 29.2 |
| gemma4-12b | hard_002 | 1 | 0 | 1 | - | - | 2579 | 1350 | 14.2 |
| gemma4-12b | hard_002 | 2 | 1 | UNSOLVABLE | Turtle syntax @ - | none | 4060 | 97 | 1.2 |
| gemma4-12b | hard_003 | 1 | 1 | 1 | - | - | 2574 | 780 | 8.0 |
| gemma4-12b | hard_003 | 2 | 1 | 4 | Rule 3 @ S1 | Given facts @ B10, Given facts @ B7, Rule 3 @ S6 | 3441 | 766 | 7.9 |
| gemma4-12b | hard_003 | 3 | 1 | 1 | Given facts @ B10, Given facts @ B7, Rule 3 @ S6 | Rule 4 @ S5 | 4404 | 780 | 8.3 |
| gemma4-12b | hard_003 | 4 | 1 | 2 | Rule 4 @ S5 | Rule 3 @ S6 | 5253 | 780 | 8.3 |
| gemma4-12b | hard_003 | 5 | 1 | 1 | Rule 3 @ S6 | Rule 4 @ S5 | 6171 | 780 | 8.5 |
| gemma4-12b | hard_004 | 1 | 1 | 33 | - | - | 2564 | 2891 | 29.7 |
| gemma4-12b | hard_004 | 2 | 1 | 0 | Rule 2 @ B1, Rule 2 @ B10, Rule 2 @ B11, Rule 2 @ B4 (+8 more) | none | 6349 | 757 | 8.5 |
| gemma4-26b-thinking | easy_001 | 1 | 1 | 0 | - | - | 2069 | 2094 | 7.5 |
| gemma4-26b-thinking | easy_002 | 1 | 1 | UNSOLVABLE | - | - | 2075 | 3389 | 14.2 |
| gemma4-26b-thinking | easy_003 | 1 | 1 | 0 | - | - | 2061 | 1972 | 7.3 |
| gemma4-26b-thinking | medium_001 | 1 | 0 | 1 | - | - | 2433 | 10257 | 56.2 |
| gemma4-26b-thinking | medium_001 | 2 | 0 | 1 | none | none | 2896 | 3345 | 13.8 |
| gemma4-26b-thinking | medium_001 | 3 | 1 | 1 | Turtle syntax @ - | Given facts @ S5 | 3353 | 9250 | 51.3 |
| gemma4-26b-thinking | medium_001 | 4 | 1 | 0 | Given facts @ S5 | none | 3881 | 5350 | 26.0 |
| gemma4-26b-thinking | medium_002 | 1 | 1 | 0 | - | - | 2431 | 11604 | 64.4 |
| gemma4-26b-thinking | medium_004 | 1 | 1 | UNSOLVABLE | - | - | 2435 | 4559 | 20.4 |
| gemma4-26b-thinking | hard_001 | 1 | 0 | 1 | - | - | 2600 | 12001 | 67.7 |
| gemma4-26b-thinking | hard_001 | 2 | 0 | 1 | none | none | 3343 | 8723 | 47.1 |
| gemma4-26b-thinking | hard_001 | 3 | 1 | 0 | Turtle syntax @ - | none | 4086 | 8507 | 46.9 |
| gemma4-26b-thinking | hard_002 | 1 | 1 | UNSOLVABLE | - | - | 2578 | 24873 | 204.2 |
| gemma4-26b-thinking | hard_003 | 1 | 0 | 1 | - | - | 2573 | 10154 | 53.6 |
| gemma4-26b-thinking | hard_003 | 2 | 0 | 1 | none | none | 3265 | 11174 | 63.5 |
| gemma4-26b-thinking | hard_003 | 3 | 0 | 1 | none | none | 3900 | 10502 | 61.2 |
| gemma4-26b-thinking | hard_003 | 4 | 1 | 0 | Turtle syntax @ - | none | 4535 | 7539 | 43.4 |
| gemma4-26b-thinking | hard_004 | 1 | 0 | 1 | - | - | 2563 | 9975 | 53.2 |
| gemma4-26b-thinking | hard_004 | 2 | 0 | 1 | none | none | 3187 | 8230 | 42.2 |
| gemma4-26b-thinking | hard_004 | 3 | 0 | 1 | none | none | 3811 | 8872 | 48.6 |
| gemma4-26b-thinking | hard_004 | 4 | 0 | 1 | none | none | 4435 | 12310 | 78.8 |
| gemma4-26b-thinking | hard_004 | 5 | 0 | 1 | none | none | 5059 | 5229 | 28.0 |
| llama-3.3-70b | easy_001 | 1 | 1 | 2 | - | - | 1947 | 206 | 5.1 |
| llama-3.3-70b | easy_001 | 2 | 1 | 3 | Rule 3 @ S3 | Given facts @ S3, Rule 4 @ S1, Rule 4 @ S2 | 2281 | 206 | 5.0 |
| llama-3.3-70b | easy_001 | 3 | 1 | 2 | Given facts @ S3, Rule 4 @ S1, Rule 4 @ S2 | Rule 3 @ S3 | 2614 | 206 | 5.1 |
| llama-3.3-70b | easy_001 | 4 | 1 | 2 | Rule 3 @ S3 | Rule 3 @ S4, Rule 4 @ S4 | 2948 | 206 | 5.2 |
| llama-3.3-70b | easy_001 | 5 | 1 | 2 | Rule 3 @ S4, Rule 4 @ S4 | Rule 3 @ S3 | 3267 | 206 | 5.0 |
| llama-3.3-70b | easy_002 | 1 | 1 | 4 | - | - | 1953 | 247 | 6.0 |
| llama-3.3-70b | easy_002 | 2 | 1 | 2 | Rule 3 @ S1, Rule 3 @ S3 | Given facts @ S2, Given facts @ S3 | 2422 | 247 | 6.3 |
| llama-3.3-70b | easy_002 | 3 | 1 | 5 | Given facts @ S2, Given facts @ S3 | Rule 3 @ S1 | 2761 | 247 | 6.1 |
| llama-3.3-70b | easy_002 | 4 | 1 | 2 | Rule 3 @ S1 | Rule 4 @ S2, Rule 4 @ S3 | 3278 | 247 | 6.2 |
| llama-3.3-70b | easy_002 | 5 | 1 | 5 | Rule 4 @ S2, Rule 4 @ S3 | Rule 3 @ S1 | 3623 | 247 | 6.0 |
| llama-3.3-70b | easy_003 | 1 | 1 | 3 | - | - | 1939 | 203 | 4.9 |
| llama-3.3-70b | easy_003 | 2 | 1 | 3 | Rule 3 @ S2, Rule 3 @ S3 | Given facts @ S2, Given facts @ S3, Rule 4 @ S1 | 2318 | 203 | 5.0 |
| llama-3.3-70b | easy_003 | 3 | 1 | 3 | Given facts @ S2, Given facts @ S3, Rule 4 @ S1 | Rule 3 @ S2, Rule 3 @ S3 | 2645 | 203 | 5.1 |
| llama-3.3-70b | easy_003 | 4 | 0 | 1 | Rule 3 @ S2, Rule 3 @ S3 | Turtle syntax @ - | 3024 | 430 | 10.4 |
| llama-3.3-70b | easy_003 | 5 | 1 | 3 | Turtle syntax @ - | Rule 3 @ S1, Rule 3 @ S2, Rule 4 @ S1 | 3577 | 203 | 5.0 |
| llama-3.3-70b | medium_001 | 1 | 1 | 7 | - | - | 2320 | 411 | 9.9 |
| llama-3.3-70b | medium_001 | 2 | 1 | 6 | Rule 3 @ S1, Rule 3 @ S2, Rule 4 @ S1, Rule 4 @ S2 | Given facts @ S1, Given facts @ S4, Given facts @ S5 | 3065 | 411 | 10.1 |
| llama-3.3-70b | medium_001 | 3 | 1 | 7 | Given facts @ S1, Given facts @ S4, Given facts @ S5 | Rule 3 @ S1, Rule 3 @ S2, Rule 4 @ S1, Rule 4 @ S2 | 3678 | 411 | 10.1 |
| llama-3.3-70b | medium_001 | 4 | 1 | UNSOLVABLE | Rule 3 @ S1, Rule 3 @ S2, Rule 4 @ S1, Rule 4 @ S2 | none | 4423 | 46 | 1.3 |
| llama-3.3-70b | medium_002 | 1 | 1 | 5 | - | - | 2318 | 414 | 10.0 |
| llama-3.3-70b | medium_002 | 2 | 1 | 0 | Rule 3 @ S3, Rule 3 @ S4, Rule 7 @ S3, Rule 7 @ S5 (+1 more) | none | 2989 | 414 | 10.0 |
| llama-3.3-70b | medium_004 | 1 | 1 | UNSOLVABLE | - | - | 2322 | 205 | 5.0 |
| llama-3.3-70b | hard_001 | 1 | 1 | 10 | - | - | 2490 | 665 | 16.1 |
| llama-3.3-70b | hard_001 | 2 | 1 | 6 | Rule 3 @ S3, Rule 4 @ S2, Rule 7 @ S2, Rule 7 @ S3 (+2 more) | Given facts @ S1, Given facts @ S4, Rule 6 @ B2 | 3637 | 676 | 16.5 |
| llama-3.3-70b | hard_001 | 3 | 1 | 3 | Given facts @ S1, Given facts @ S4, Rule 6 @ B2 | Rule 4 @ S4 | 4591 | 682 | 16.7 |
| llama-3.3-70b | hard_001 | 4 | 1 | 5 | Rule 3 @ S1, Rule 4 @ S4 | Rule 3 @ S3, Rule 4 @ S3, Rule 4 @ S5 | 5439 | 682 | 16.7 |
| llama-3.3-70b | hard_001 | 5 | 1 | 3 | Rule 3 @ S3, Rule 4 @ S3, Rule 4 @ S5 | Rule 3 @ S1 | 6373 | 682 | 16.9 |
| llama-3.3-70b | hard_002 | 1 | 1 | 9 | - | - | 2468 | 581 | 14.1 |
| llama-3.3-70b | hard_002 | 2 | 1 | 9 | Rule 3 @ S4, Rule 4 @ S4, Rule 7 @ S4, Rule 9 @ InorganicChemistry (+2 more) | Rule 4 @ S1, Rule 7 @ S5 | 3454 | 629 | 15.4 |
| llama-3.3-70b | hard_002 | 3 | 1 | 3 | Rule 7 @ S5 | none | 4512 | 629 | 15.4 |
| llama-3.3-70b | hard_002 | 4 | 1 | 3 | Rule 4 @ S2 | none | 5286 | 629 | 15.6 |
| llama-3.3-70b | hard_002 | 5 | 1 | 3 | Rule 4 @ S1 | Rule 4 @ S3 | 6077 | 629 | 15.7 |
| llama-3.3-70b | hard_003 | 1 | 1 | 5 | - | - | 2469 | 574 | 13.8 |
| llama-3.3-70b | hard_003 | 2 | 1 | 2 | Rule 3 @ S6, Rule 4 @ S5, Rule 9 @ Genetics, Rule 9 @ MolecularBiology | Given facts @ S3, Given facts @ S5 | 3287 | 611 | 14.9 |
| llama-3.3-70b | hard_003 | 3 | 1 | 1 | Given facts @ S3, Given facts @ S5 | Rule 4 @ S5 | 3990 | 611 | 15.0 |
| llama-3.3-70b | hard_003 | 4 | 1 | 2 | Rule 4 @ S5 | Rule 3 @ S6 | 4667 | 611 | 15.0 |
| llama-3.3-70b | hard_003 | 5 | 1 | 1 | Rule 3 @ S6 | Rule 4 @ S5 | 5414 | 611 | 15.4 |
| llama-3.3-70b | hard_004 | 1 | 1 | 12 | - | - | 2453 | 539 | 13.0 |
| llama-3.3-70b | hard_004 | 2 | 1 | 2 | Given facts @ S1, Given facts @ S4, Rule 3 @ S1, Rule 3 @ S4 (+4 more) | Rule 4 @ S2, Rule 4 @ S4 | 3526 | 600 | 14.7 |
| llama-3.3-70b | hard_004 | 3 | 1 | 3 | Rule 4 @ S2, Rule 4 @ S4 | Rule 3 @ S1 | 4224 | 600 | 14.6 |
| llama-3.3-70b | hard_004 | 4 | 1 | 1 | Rule 3 @ S1 | Rule 4 @ S4 | 4999 | 600 | 14.8 |
| llama-3.3-70b | hard_004 | 5 | 1 | 3 | Rule 4 @ S4 | Rule 3 @ S1 | 5665 | 600 | 14.7 |
| maki-chat | easy_001 | 1 | 1 | 3 | - | - | 2056 | 231 | 2.2 |
| maki-chat | easy_001 | 2 | 1 | 2 | none | none | 2467 | 231 | 2.2 |
| maki-chat | easy_001 | 3 | 1 | UNSOLVABLE | Rule 3 @ S3 | none | 2831 | 1599 | 13.7 |
| maki-chat | easy_002 | 1 | 1 | 5 | - | - | 2062 | 345 | 3.1 |
| maki-chat | easy_002 | 2 | 1 | 5 | none | none | 2683 | 345 | 3.1 |
| maki-chat | easy_002 | 3 | 1 | 5 | none | Rule 4 @ S1 | 3304 | 345 | 3.2 |
| maki-chat | easy_002 | 4 | 1 | 5 | Rule 4 @ S1 | none | 3909 | 345 | 3.2 |
| maki-chat | easy_002 | 5 | 1 | UNSOLVABLE | Rule 3 @ S1 | none | 4530 | 432 | 4.0 |
| maki-chat | easy_003 | 1 | 1 | 1 | - | - | 2048 | 216 | 2.0 |
| maki-chat | easy_003 | 2 | 1 | 2 | Rule 3 @ S2 | Rule 3 @ S1, Rule 4 @ S1 | 2347 | 216 | 2.0 |
| maki-chat | easy_003 | 3 | 1 | 1 | Rule 3 @ S1, Rule 4 @ S1 | Rule 3 @ S2 | 2679 | 216 | 2.1 |
| maki-chat | easy_003 | 4 | 0 | 1 | Rule 3 @ S2 | Turtle syntax @ - | 2978 | 1121 | 9.6 |
| maki-chat | easy_003 | 5 | 1 | 0 | Turtle syntax @ - | none | 4221 | 216 | 2.1 |
| maki-chat | medium_001 | 1 | 1 | 17 | - | - | 2441 | 436 | 3.9 |
| maki-chat | medium_001 | 2 | 1 | 12 | Rule 4 @ S2 | none | 3578 | 449 | 4.1 |
| maki-chat | medium_001 | 3 | 0 | 1 | Given facts @ B1, Given facts @ B2, Given facts @ B3, Given facts @ B4 (+5 more) | Turtle syntax @ - | 4511 | 390 | 3.7 |
| maki-chat | medium_001 | 4 | 0 | 1 | none | none | 5030 | 390 | 3.4 |
| maki-chat | medium_001 | 5 | 0 | 1 | none | none | 5549 | 449 | 4.0 |
| maki-chat | medium_002 | 1 | 1 | 2 | - | - | 2439 | 664 | 5.8 |
| maki-chat | medium_002 | 2 | 1 | 0 | Rule 7 @ S3 | none | 3234 | 664 | 5.9 |
| maki-chat | medium_004 | 1 | 1 | UNSOLVABLE | - | - | 2443 | 122 | 1.2 |
| maki-chat | hard_001 | 1 | 0 | 1 | - | - | 2615 | 8005 | 67.7 |
| maki-chat | hard_001 | 2 | 0 | 1 | none | none | 10748 | 2575 | 22.8 |
| maki-chat | hard_001 | 3 | 1 | UNSOLVABLE | Turtle syntax @ - | none | 13435 | 494 | 4.7 |
| maki-chat | hard_002 | 1 | 1 | UNSOLVABLE | - | - | 2592 | 10243 | 1335.5 |
| maki-chat | hard_003 | 1 | 1 | UNSOLVABLE | - | - | 2593 | 7878 | 104.3 |
| maki-chat | hard_004 | 1 | 1 | 22 | - | - | 2577 | 665 | 9.1 |
| maki-chat | hard_004 | 2 | 1 | UNSOLVABLE | Rule 3 @ S1, Rule 4 @ S1, Rule 4 @ S3, Rule 9 @ Genetics (+4 more) | none | 4228 | 1260 | 17.2 |
| minicpm5-2b | easy_001 | 1 | 1 | UNSOLVABLE | - | - | 2001 | 1262 | 4.1 |
| minicpm5-2b | easy_002 | 1 | 1 | UNSOLVABLE | - | - | 2007 | 2886 | 9.1 |
| minicpm5-2b | easy_003 | 1 | 0 | 1 | - | - | 1993 | 2284 | 7.2 |
| minicpm5-2b | easy_003 | 2 | 0 | 1 | none | none | 2380 | 896 | 2.9 |
| minicpm5-2b | easy_003 | 3 | 0 | 1 | none | none | 2711 | 1095 | 3.6 |
| minicpm5-2b | easy_003 | 4 | 0 | 1 | none | none | 3066 | 232 | 0.8 |
| minicpm5-2b | easy_003 | 5 | 0 | 1 | none | none | 3421 | 232 | 0.8 |
| minicpm5-2b | medium_001 | 1 | 1 | UNSOLVABLE | - | - | 2380 | 2053 | 6.5 |
| minicpm5-2b | medium_002 | 1 | 1 | UNSOLVABLE | - | - | 2378 | 1744 | 5.6 |
| minicpm5-2b | medium_004 | 1 | 1 | UNSOLVABLE | - | - | 2382 | 948 | 3.1 |
| minicpm5-2b | hard_001 | 1 | 1 | UNSOLVABLE | - | - | 2544 | 12324 | 39.8 |
| minicpm5-2b | hard_002 | 1 | 1 | UNSOLVABLE | - | - | 2525 | 13513 | 43.6 |
| minicpm5-2b | hard_003 | 1 | 1 | UNSOLVABLE | - | - | 2520 | 7563 | 24.1 |
| minicpm5-2b | hard_004 | 1 | 1 | 5 | - | - | 2509 | 10017 | 32.0 |
| minicpm5-2b | hard_004 | 2 | 1 | 0 | Given facts @ -, Rule 1 @ Book, Rule 2 @ Book, Rule 4 @ Shelf | none | 3555 | 4863 | 15.6 |
| ministral-3-14b | easy_001 | 1 | 0 | 1 | - | - | 2002 | 275 | 1.7 |
| ministral-3-14b | easy_001 | 2 | 1 | 0 | Turtle syntax @ - | none | 2392 | 282 | 1.6 |
| ministral-3-14b | easy_002 | 1 | 1 | 4 | - | - | 2008 | 283 | 1.6 |
| ministral-3-14b | easy_002 | 2 | 1 | 3 | Rule 3 @ S1, Rule 4 @ S3 | Given facts @ -, Rule 3 @ S4 | 2492 | 285 | 1.6 |
| ministral-3-14b | easy_002 | 3 | 1 | UNSOLVABLE | Given facts @ -, Rule 3 @ S4 | none | 2928 | 76 | 0.6 |
| ministral-3-14b | easy_003 | 1 | 1 | 3 | - | - | 1994 | 157 | 0.9 |
| ministral-3-14b | easy_003 | 2 | 1 | 1 | Given facts @ -, Rule 3 @ S1, Rule 4 @ S1 | Rule 3 @ S2 | 2282 | 176 | 1.0 |
| ministral-3-14b | easy_003 | 3 | 1 | 2 | Rule 3 @ S2 | Rule 3 @ S3, Rule 4 @ S1 | 2533 | 176 | 1.0 |
| ministral-3-14b | easy_003 | 4 | 1 | 3 | Rule 3 @ S3 | Rule 3 @ S1, Rule 3 @ S2 | 2816 | 263 | 1.6 |
| ministral-3-14b | easy_003 | 5 | 1 | UNSOLVABLE | Rule 3 @ S1, Rule 3 @ S2, Rule 4 @ S1 | none | 3234 | 131 | 0.8 |
| ministral-3-14b | medium_001 | 1 | 1 | 16 | - | - | 2360 | 399 | 2.3 |
| ministral-3-14b | medium_001 | 2 | 1 | UNSOLVABLE | Given facts @ B1, Given facts @ B2, Given facts @ B3, Given facts @ B4 (+5 more) | none | 3319 | 61 | 0.4 |
| ministral-3-14b | medium_002 | 1 | 1 | 19 | - | - | 2360 | 315 | 1.9 |
| ministral-3-14b | medium_002 | 2 | 1 | UNSOLVABLE | Given facts @ B2, Given facts @ B3, Given facts @ B5, Given facts @ B6 (+5 more) | none | 3421 | 121 | 0.7 |
| ministral-3-14b | medium_004 | 1 | 1 | 7 | - | - | 2363 | 535 | 3.0 |
| ministral-3-14b | medium_004 | 2 | 1 | 9 | Rule 3 @ S2, Rule 3 @ S4, Rule 4 @ S4 | Given facts @ -, Given facts @ B2, Given facts @ B4, Given facts @ S2 (+2 more) | 3229 | 554 | 3.1 |
| ministral-3-14b | medium_004 | 3 | 0 | 1 | Given facts @ -, Given facts @ B2, Given facts @ B4, Given facts @ S2 (+4 more) | Turtle syntax @ - | 4102 | 719 | 4.2 |
| ministral-3-14b | medium_004 | 4 | 0 | 1 | none | none | 4942 | 556 | 3.2 |
| ministral-3-14b | medium_004 | 5 | 1 | UNSOLVABLE | Turtle syntax @ - | none | 5615 | 141 | 0.9 |
| ministral-3-14b | hard_001 | 1 | 0 | 1 | - | - | 2537 | 750 | 4.2 |
| ministral-3-14b | hard_001 | 2 | 1 | 9 | Turtle syntax @ - | Given facts @ B1, Rule 3 @ S2, Rule 4 @ S5, Rule 7 @ S3 (+3 more) | 3399 | 743 | 4.3 |
| ministral-3-14b | hard_001 | 3 | 1 | 9 | Given facts @ B1, Rule 3 @ S2, Rule 7 @ S3, Rule 9 @ Biology | Rule 3 @ S1, Rule 3 @ S5 | 4541 | 820 | 4.7 |
| ministral-3-14b | hard_001 | 4 | 1 | UNSOLVABLE | Rule 3 @ S1, Rule 3 @ S5, Rule 4 @ S5, Rule 7 @ S5 (+1 more) | none | 5801 | 204 | 1.3 |
| ministral-3-14b | hard_002 | 1 | 1 | 23 | - | - | 2512 | 461 | 2.7 |
| ministral-3-14b | hard_002 | 2 | 1 | UNSOLVABLE | Given facts @ B1, Given facts @ B10, Given facts @ B3, Given facts @ B4 (+9 more) | none | 3718 | 256 | 1.5 |
| ministral-3-14b | hard_003 | 1 | 1 | 21 | - | - | 2513 | 513 | 3.0 |
| ministral-3-14b | hard_003 | 2 | 1 | 2 | Given facts @ B1, Given facts @ B10, Given facts @ B3, Given facts @ B5 (+12 more) | Rule 4 @ S2 | 3856 | 677 | 3.9 |
| ministral-3-14b | hard_003 | 3 | 1 | 2 | Rule 4 @ S1, Rule 4 @ S2 | Rule 4 @ S4, Rule 4 @ S5 | 4625 | 677 | 3.8 |
| ministral-3-14b | hard_003 | 4 | 1 | 4 | Rule 4 @ S4, Rule 4 @ S5 | Rule 3 @ S6, Rule 4 @ S6 | 5394 | 677 | 3.9 |
| ministral-3-14b | hard_003 | 5 | 1 | 1 | Rule 3 @ S6, Rule 4 @ S6 | Rule 4 @ S4 | 6279 | 677 | 3.9 |
| ministral-3-14b | hard_004 | 1 | 1 | 12 | - | - | 2497 | 721 | 4.0 |
| ministral-3-14b | hard_004 | 2 | 1 | 3 | Rule 3 @ S1, Rule 4 @ S1, Rule 9 @ Genetics, Rule 9 @ InorganicChemistry (+2 more) | Given facts @ -, Given facts @ S3, Rule 4 @ S3 | 3771 | 755 | 4.5 |
| ministral-3-14b | hard_004 | 3 | 1 | 2 | Given facts @ -, Given facts @ S3 | Given facts @ S4 | 4652 | 744 | 4.2 |
| ministral-3-14b | hard_004 | 4 | 1 | 3 | Given facts @ S4, Rule 4 @ S3 | Rule 3 @ S1 | 5484 | 744 | 4.2 |
| ministral-3-14b | hard_004 | 5 | 1 | 1 | Rule 3 @ S1 | Rule 4 @ S4 | 6400 | 744 | 4.3 |
| qwen3.5-122b | easy_001 | 1 | 1 | 0 | - | - | 2056 | 231 | 604.3 |
| qwen3.5-122b | easy_002 | 1 | 1 | 17 | - | - | 2062 | 275 | 4.3 |
| qwen3.5-122b | easy_002 | 2 | 1 | 17 | none | none | 3052 | 275 | 4.5 |
| qwen3.5-122b | easy_002 | 3 | 1 | 17 | none | none | 4042 | 275 | 4.4 |
| qwen3.5-122b | easy_002 | 4 | 1 | UNSOLVABLE | Given facts @ B1, Given facts @ B2, Given facts @ B3, Given facts @ B4 (+6 more) | none | 5032 | 238 | 4.1 |
| qwen3.5-122b | easy_003 | 1 | 1 | 3 | - | - | 2048 | 1524 | 22.4 |
| qwen3.5-122b | easy_003 | 2 | 1 | 3 | none | none | 3752 | 216 | 3.6 |
| qwen3.5-122b | easy_003 | 3 | 1 | 3 | none | none | 4148 | 216 | 3.7 |
| qwen3.5-122b | easy_003 | 4 | 1 | 4 | Rule 3 @ S2 | Rule 4 @ S3 | 4544 | 216 | 3.7 |
| qwen3.5-122b | easy_003 | 5 | 1 | UNSOLVABLE | Rule 3 @ S3, Rule 4 @ S3 | none | 4972 | 1310 | 19.5 |
| qwen3.5-122b | medium_001 | 1 | 1 | 9 | - | - | 2441 | 480 | 7.4 |
| qwen3.5-122b | medium_001 | 2 | 1 | 1 | Rule 3 @ S2, Rule 4 @ S2 | Rule 4 @ S5 | 3373 | 480 | 7.4 |
| qwen3.5-122b | medium_001 | 3 | 1 | UNSOLVABLE | Rule 4 @ S5 | none | 3921 | 2474 | 36.9 |
| qwen3.5-122b | medium_002 | 1 | 1 | 13 | - | - | 2439 | 469 | 7.3 |
| qwen3.5-122b | medium_002 | 2 | 1 | UNSOLVABLE | Rule 3 @ S3, Rule 4 @ S3, Rule 7 @ S3 | none | 3557 | 5451 | 81.3 |
| qwen3.5-122b | medium_004 | 1 | 1 | UNSOLVABLE | - | - | 2443 | 80 | 1.6 |
| qwen3.5-122b | hard_001 | 1 | 1 | UNSOLVABLE | - | - | 2615 | 7511 | 113.5 |
| qwen3.5-122b | hard_002 | 1 | 1 | UNSOLVABLE | - | - | 2592 | 4666 | 71.1 |
| qwen3.5-122b | hard_003 | 1 | 1 | UNSOLVABLE | - | - | 2593 | 6933 | 106.4 |
| qwen3.5-122b | hard_004 | 1 | 1 | UNSOLVABLE | - | - | 2577 | 9497 | 148.1 |
| qwen3.5-122b-thinking | easy_001 | 1 | 1 | 0 | - | - | 2054 | 4171 | 65.8 |
| qwen3.5-122b-thinking | easy_002 | 1 | 1 | UNSOLVABLE | - | - | 2060 | 7339 | 107.7 |
| qwen3.5-122b-thinking | easy_003 | 1 | 1 | 0 | - | - | 2046 | 3515 | 50.2 |
| qwen3.5-122b-thinking | medium_001 | 1 | 1 | 0 | - | - | 2439 | 9293 | 133.5 |
| qwen3.5-122b-thinking | medium_002 | 1 | 1 | 0 | - | - | 2437 | 11188 | 162.5 |
| qwen3.5-122b-thinking | medium_004 | 1 | 1 | UNSOLVABLE | - | - | 2441 | 4573 | 67.3 |
| qwen3.5-122b-thinking | hard_001 | 1 | 1 | 1 | - | - | 2613 | 16146 | 239.1 |
| qwen3.5-122b-thinking | hard_001 | 2 | 1 | 0 | Rule 9 @ InorganicChemistry | none | 3735 | 1898 | 28.8 |
| qwen3.5-122b-thinking | hard_002 | 1 | 1 | UNSOLVABLE | - | - | 2590 | 15710 | 236.3 |
| qwen3.5-122b-thinking | hard_003 | 1 | 1 | 0 | - | - | 2591 | 10911 | 130.7 |
| qwen3.5-122b-thinking | hard_004 | 1 | 1 | 0 | - | - | 2575 | 11630 | 141.0 |
| qwen3.6-36b | easy_001 | 1 | 1 | 2 | - | - | 2056 | 188 | 1.2 |
| qwen3.6-36b | easy_001 | 2 | 1 | 2 | none | none | 2376 | 187 | 1.2 |
| qwen3.6-36b | easy_001 | 3 | 1 | 2 | Rule 3 @ S3 | Rule 3 @ S4, Rule 4 @ S4 | 2694 | 187 | 1.1 |
| qwen3.6-36b | easy_001 | 4 | 1 | 2 | Rule 3 @ S4, Rule 4 @ S4 | Rule 3 @ S3 | 2997 | 187 | 1.1 |
| qwen3.6-36b | easy_001 | 5 | 1 | 2 | none | none | 3315 | 187 | 1.1 |
| qwen3.6-36b | easy_002 | 1 | 1 | 11 | - | - | 2062 | 316 | 1.8 |
| qwen3.6-36b | easy_002 | 2 | 1 | 3 | Given facts @ -, Given facts @ S1, Given facts @ S2, Given facts @ S3 (+2 more) | Rule 2 @ B8, Rule 3 @ S1 | 2853 | 276 | 1.6 |
| qwen3.6-36b | easy_002 | 3 | 1 | 5 | Rule 2 @ B8 | none | 3280 | 286 | 1.6 |
| qwen3.6-36b | easy_002 | 4 | 1 | 5 | none | none | 3842 | 286 | 1.7 |
| qwen3.6-36b | easy_002 | 5 | 1 | 5 | none | none | 4404 | 286 | 1.6 |
| qwen3.6-36b | easy_003 | 1 | 1 | 0 | - | - | 2048 | 175 | 1.0 |
| qwen3.6-36b | medium_001 | 1 | 1 | 0 | - | - | 2441 | 5040 | 26.4 |
| qwen3.6-36b | medium_002 | 1 | 1 | 12 | - | - | 2439 | 488 | 2.6 |
| qwen3.6-36b | medium_002 | 2 | 1 | 0 | Given facts @ B1, Given facts @ B2, Given facts @ B3, Given facts @ B4 (+7 more) | none | 3392 | 447 | 2.5 |
| qwen3.6-36b | medium_004 | 1 | 0 | 1 | - | - | 2443 | 421 | 2.3 |
| qwen3.6-36b | medium_004 | 2 | 0 | 1 | none | none | 2992 | 212 | 1.2 |
| qwen3.6-36b | medium_004 | 3 | 0 | 1 | none | none | 3333 | 184 | 1.1 |
| qwen3.6-36b | medium_004 | 4 | 0 | 1 | none | none | 3644 | 213 | 1.2 |
| qwen3.6-36b | medium_004 | 5 | 0 | 1 | none | none | 3984 | 189 | 1.1 |
| qwen3.6-36b | hard_001 | 1 | 1 | 8 | - | - | 2615 | 901 | 4.8 |
| qwen3.6-36b | hard_001 | 2 | 0 | 1 | Rule 3 @ S1, Rule 7 @ S1, Rule 7 @ S2, Rule 7 @ Series1 | Turtle syntax @ - | 3935 | 6120 | 32.4 |
| qwen3.6-36b | hard_001 | 3 | 0 | 1 | none | none | 10181 | 2696 | 14.4 |
| qwen3.6-36b | hard_001 | 4 | 0 | 1 | none | none | 13009 | 2696 | 14.6 |
| qwen3.6-36b | hard_001 | 5 | 0 | 1 | none | none | 15837 | 2696 | 14.7 |
| qwen3.6-36b | hard_002 | 1 | 1 | 9 | - | - | 2592 | 631 | 3.3 |
| qwen3.6-36b | hard_002 | 2 | 1 | 9 | Rule 3 @ S1, Rule 4 @ S1, Rule 9 @ InorganicChemistry, Rule 9 @ Optics (+1 more) | Rule 3 @ S4, Rule 4 @ S2, Rule 4 @ S4, Rule 7 @ S4 | 3654 | 684 | 3.8 |
| qwen3.6-36b | hard_002 | 3 | 1 | 9 | none | none | 4783 | 684 | 3.8 |
| qwen3.6-36b | hard_002 | 4 | 1 | 9 | none | none | 5912 | 684 | 3.7 |
| qwen3.6-36b | hard_002 | 5 | 1 | 3 | Rule 3 @ S4, Rule 4 @ S4, Rule 7 @ S4 | Rule 4 @ S1 | 7041 | 684 | 3.8 |
| qwen3.6-36b | hard_003 | 1 | 1 | 3 | - | - | 2593 | 5301 | 27.6 |
| qwen3.6-36b | hard_003 | 2 | 1 | 2 | Given facts @ S3, Rule 9 @ Genetics, Rule 9 @ MolecularBiology | Rule 9 @ Chemistry, Rule 9 @ Physics | 8036 | 829 | 4.7 |
| qwen3.6-36b | hard_003 | 3 | 1 | 0 | Rule 9 @ Chemistry, Rule 9 @ Physics | none | 8964 | 816 | 4.5 |
| qwen3.6-36b | hard_004 | 1 | 1 | 9 | - | - | 2577 | 672 | 3.6 |
| qwen3.6-36b | hard_004 | 2 | 1 | 2 | Rule 3 @ S4, Rule 4 @ S4 | Rule 3 @ S3, Rule 4 @ S5 | 3714 | 671 | 3.6 |
| qwen3.6-36b | hard_004 | 3 | 1 | 2 | none | none | 4504 | 671 | 3.7 |
| qwen3.6-36b | hard_004 | 4 | 1 | 3 | Rule 3 @ S3 | Rule 3 @ S4 | 5294 | 671 | 3.7 |
| qwen3.6-36b | hard_004 | 5 | 1 | 2 | Rule 3 @ S4 | Rule 3 @ S3 | 6133 | 671 | 3.6 |
| qwen3.6-36b-thinking | easy_001 | 1 | 1 | 0 | - | - | 2054 | 3170 | 16.6 |
| qwen3.6-36b-thinking | easy_002 | 1 | 1 | UNSOLVABLE | - | - | 2060 | 3176 | 16.6 |
| qwen3.6-36b-thinking | easy_003 | 1 | 1 | 0 | - | - | 2046 | 2555 | 13.3 |
| qwen3.6-36b-thinking | medium_001 | 1 | 0 | 1 | - | - | 2439 | 6363 | 33.2 |
| qwen3.6-36b-thinking | medium_001 | 2 | 0 | 1 | none | none | 3181 | 5442 | 28.4 |
| qwen3.6-36b-thinking | medium_001 | 3 | 1 | 0 | Turtle syntax @ - | none | 3891 | 4972 | 26.1 |
| qwen3.6-36b-thinking | medium_002 | 1 | 1 | 1 | - | - | 2437 | 7694 | 40.4 |
| qwen3.6-36b-thinking | medium_002 | 2 | 1 | 0 | Given facts @ S1 | none | 2999 | 2782 | 14.6 |
| qwen3.6-36b-thinking | medium_004 | 1 | 1 | UNSOLVABLE | - | - | 2441 | 3069 | 16.0 |
| qwen3.6-36b-thinking | hard_001 | 1 | 1 | UNSOLVABLE | - | - | 2613 | 9710 | 50.9 |
| qwen3.6-36b-thinking | hard_002 | 1 | 1 | UNSOLVABLE | - | - | 2590 | 15617 | 82.4 |
| qwen3.6-36b-thinking | hard_003 | 1 | 1 | 0 | - | - | 2591 | 10774 | 56.5 |
| qwen3.6-36b-thinking | hard_004 | 1 | 1 | 0 | - | - | 2575 | 9036 | 47.4 |
| qwen3.8-27b | easy_001 | 1 | 1 | 2 | - | - | 2056 | 260 | 0.9 |
| qwen3.8-27b | easy_001 | 2 | 1 | UNSOLVABLE | Rule 3 @ S3 | none | 2451 | 1588 | 5.6 |
| qwen3.8-27b | easy_002 | 1 | 1 | 4 | - | - | 2062 | 304 | 0.9 |
| qwen3.8-27b | easy_002 | 2 | 1 | 4 | none | none | 2597 | 304 | 0.8 |
| qwen3.8-27b | easy_002 | 3 | 1 | 4 | none | none | 3132 | 304 | 0.8 |
| qwen3.8-27b | easy_002 | 4 | 1 | 1 | Rule 3 @ S1 | none | 3667 | 304 | 0.8 |
| qwen3.8-27b | easy_002 | 5 | 1 | UNSOLVABLE | Rule 3 @ S3 | none | 4059 | 189 | 1.1 |
| qwen3.8-27b | easy_003 | 1 | 1 | 1 | - | - | 2048 | 235 | 0.7 |
| qwen3.8-27b | easy_003 | 2 | 1 | UNSOLVABLE | Rule 3 @ S2 | none | 2370 | 895 | 2.7 |
| qwen3.8-27b | medium_001 | 1 | 1 | 0 | - | - | 2441 | 2976 | 9.0 |
| qwen3.8-27b | medium_002 | 1 | 1 | UNSOLVABLE | - | - | 2439 | 6086 | 20.7 |
| qwen3.8-27b | medium_004 | 1 | 0 | 1 | - | - | 2443 | 448 | 1.5 |
| qwen3.8-27b | medium_004 | 2 | 1 | UNSOLVABLE | Turtle syntax @ - | none | 3015 | 65 | 0.4 |
| qwen3.8-27b | hard_001 | 1 | 0 | 1 | - | - | 2615 | 8949 | 28.9 |
| qwen3.8-27b | hard_001 | 2 | 0 | 1 | none | none | 11688 | 2037 | 8.3 |
| qwen3.8-27b | hard_001 | 3 | 0 | 1 | none | none | 13846 | 571 | 1.7 |
| qwen3.8-27b | hard_001 | 4 | 0 | 1 | none | none | 14539 | 30493 | 106.8 |
| qwen3.8-27b | hard_001 | 5 | 0 | 1 | none | none | 45149 | 619 | 2.9 |
| qwen3.8-27b | hard_002 | 1 | 1 | UNSOLVABLE | - | - | 2592 | 8206 | 26.9 |
| qwen3.8-27b | hard_003 | 1 | 1 | 2 | - | - | 2593 | 5209 | 15.5 |
| qwen3.8-27b | hard_003 | 2 | 1 | 0 | Rule 9 @ Genetics, Rule 9 @ MolecularBiology | none | 7919 | 796 | 1.9 |
| qwen3.8-27b | hard_004 | 1 | 1 | 0 | - | - | 2577 | 4857 | 14.2 |
| qwen3.8-27b-short | easy_001 | 1 | 1 | 2 | - | - | 2056 | 260 | 0.8 |
| qwen3.8-27b-short | easy_001 | 2 | 1 | 2 | none | none | 2453 | 260 | 0.8 |
| qwen3.8-27b-short | easy_001 | 3 | 1 | 2 | none | none | 2848 | 260 | 0.7 |
| qwen3.8-27b-short | easy_001 | 4 | 1 | 2 | Rule 3 @ S3 | Rule 4 @ S1, Rule 4 @ S2 | 3245 | 260 | 0.8 |
| qwen3.8-27b-short | easy_001 | 5 | 1 | 2 | Rule 4 @ S1, Rule 4 @ S2 | Rule 3 @ S3 | 3610 | 260 | 0.8 |
| qwen3.8-27b-short | easy_002 | 1 | 0 | 1 | - | - | 2062 | 1683 | 5.8 |
| qwen3.8-27b-short | easy_002 | 2 | 1 | UNSOLVABLE | Turtle syntax @ - | none | 3869 | 189 | 0.7 |
| qwen3.8-27b-short | easy_003 | 1 | 1 | 1 | - | - | 2048 | 235 | 0.7 |
| qwen3.8-27b-short | easy_003 | 2 | 1 | UNSOLVABLE | Rule 3 @ S2 | none | 2370 | 1003 | 3.0 |
| qwen3.8-27b-short | medium_001 | 1 | 1 | UNSOLVABLE | - | - | 2441 | 3373 | 11.9 |
| qwen3.8-27b-short | medium_002 | 1 | 1 | 0 | - | - | 2439 | 4931 | 14.7 |
| qwen3.8-27b-short | medium_004 | 1 | 1 | UNSOLVABLE | - | - | 2443 | 77 | 0.5 |
| qwen3.8-27b-short | hard_001 | 1 | 1 | 8 | - | - | 2615 | 9652 | 31.8 |
| qwen3.8-27b-short | hard_001 | 2 | 1 | 0 | Given facts @ -, Given facts @ S1, Given facts @ S2, Given facts @ S3 (+2 more) | none | 12644 | 825 | 2.0 |
| qwen3.8-27b-short | hard_002 | 1 | 0 | 1 | - | - | 2592 | 10941 | 33.9 |
| qwen3.8-27b-short | hard_002 | 2 | 1 | UNSOLVABLE | Turtle syntax @ - | none | 13657 | 205 | 0.7 |
| qwen3.8-27b-short | hard_003 | 1 | 1 | 0 | - | - | 2593 | 6079 | 19.0 |
| qwen3.8-27b-short | hard_004 | 1 | 1 | 0 | - | - | 2577 | 6191 | 18.9 |
| qwen3.8-27b-thinking | easy_001 | 1 | 1 | 0 | - | - | 2054 | 770 | 2.4 |
| qwen3.8-27b-thinking | easy_002 | 1 | 1 | UNSOLVABLE | - | - | 2060 | 2343 | 8.6 |
| qwen3.8-27b-thinking | easy_003 | 1 | 1 | 0 | - | - | 2046 | 680 | 1.9 |
| qwen3.8-27b-thinking | medium_001 | 1 | 1 | 0 | - | - | 2439 | 2283 | 6.8 |
| qwen3.8-27b-thinking | medium_002 | 1 | 1 | 0 | - | - | 2437 | 2124 | 6.4 |
| qwen3.8-27b-thinking | medium_004 | 1 | 1 | UNSOLVABLE | - | - | 2441 | 895 | 2.6 |
| qwen3.8-27b-thinking | hard_001 | 1 | 1 | 0 | - | - | 2613 | 6099 | 19.1 |
| qwen3.8-27b-thinking | hard_002 | 1 | 1 | UNSOLVABLE | - | - | 2590 | 9524 | 33.4 |
| qwen3.8-27b-thinking | hard_003 | 1 | 1 | 0 | - | - | 2591 | 4337 | 12.1 |
| qwen3.8-27b-thinking | hard_004 | 1 | 1 | 0 | - | - | 2575 | 3521 | 11.1 |
| qwen3.8-flash-next | easy_001 | 1 | 1 | 0 | - | - | 2092 | 1059 | 4.7 |
| qwen3.8-flash-next | easy_002 | 1 | 1 | UNSOLVABLE | - | - | 2098 | 1003 | 5.1 |
| qwen3.8-flash-next | easy_003 | 1 | 1 | 0 | - | - | 2084 | 926 | 4.1 |
| qwen3.8-flash-next | medium_001 | 1 | 1 | 0 | - | - | 2477 | 3327 | 14.6 |
| qwen3.8-flash-next | medium_002 | 1 | 1 | 0 | - | - | 2475 | 3854 | 17.1 |
| qwen3.8-flash-next | medium_004 | 1 | 1 | UNSOLVABLE | - | - | 2479 | 707 | 3.2 |
| qwen3.8-flash-next | hard_001 | 1 | 1 | 1 | - | - | 2651 | 4096 | 19.5 |
| qwen3.8-flash-next | hard_001 | 2 | 1 | 1 | none | none | 2726 | 4096 | 19.5 |
| qwen3.8-flash-next | hard_001 | 3 | 1 | 1 | none | none | 2801 | 4096 | 19.9 |
| qwen3.8-flash-next | hard_001 | 4 | 1 | 1 | none | none | 2876 | 4096 | 19.0 |
| qwen3.8-flash-next | hard_001 | 5 | 1 | 1 | none | none | 2951 | 4096 | 19.2 |
| qwen3.8-flash-next | hard_002 | 1 | 1 | 1 | - | - | 2628 | 4096 | 19.9 |
| qwen3.8-flash-next | hard_002 | 2 | 1 | 1 | none | none | 2703 | 4096 | 19.9 |
| qwen3.8-flash-next | hard_002 | 3 | 1 | 1 | none | none | 2778 | 4096 | 20.3 |
| qwen3.8-flash-next | hard_002 | 4 | 1 | 1 | none | none | 2853 | 4096 | 20.2 |
| qwen3.8-flash-next | hard_002 | 5 | 1 | 1 | none | none | 2928 | 4096 | 19.7 |
| qwen3.8-flash-next | hard_003 | 1 | 1 | 1 | - | - | 2629 | 4096 | 18.8 |
| qwen3.8-flash-next | hard_003 | 2 | 1 | 1 | none | none | 2704 | 4096 | 18.6 |
| qwen3.8-flash-next | hard_003 | 3 | 0 | 1 | Given facts @ - | Turtle syntax @ - | 2779 | 4096 | 17.6 |
| qwen3.8-flash-next | hard_003 | 4 | 1 | 1 | Turtle syntax @ - | Given facts @ - | 3189 | 4096 | 18.9 |
| qwen3.8-flash-next | hard_003 | 5 | 1 | 1 | none | none | 3264 | 4096 | 19.2 |
| qwen3.8-flash-next | hard_004 | 1 | 1 | 1 | - | - | 2613 | 4096 | 18.5 |
| qwen3.8-flash-next | hard_004 | 2 | 1 | 1 | none | none | 2688 | 4096 | 18.2 |
| qwen3.8-flash-next | hard_004 | 3 | 1 | 1 | none | none | 2763 | 4096 | 19.8 |
| qwen3.8-flash-next | hard_004 | 4 | 0 | 1 | Given facts @ - | Turtle syntax @ - | 2838 | 4096 | 18.3 |
| qwen3.8-flash-next | hard_004 | 5 | 1 | 1 | Turtle syntax @ - | Given facts @ - | 3226 | 4096 | 18.6 |

