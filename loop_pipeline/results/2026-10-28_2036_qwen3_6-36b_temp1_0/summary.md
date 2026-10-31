# Experiment 2026-10-28_2036_qwen3_6-36b_temp1_0

- **note**: Testing temperature 1.0
- **wall-clock seconds**: 199.2
- **started**: 2026-10-28T20:36:55+01:00
- **finished**: 2026-10-28T20:40:15+01:00
- **max_rounds**: 5
- **temperature**: 1.0
- **feedback_mode**: detailed
- **precheck**: False
- **case_ids**: ['easy_001', 'easy_002', 'easy_003', 'medium_001', 'medium_002', 'medium_004', 'hard_001', 'hard_002', 'hard_003', 'hard_004']

## 1. Outcome per case (rN = rounds used)

| model | easy_001 (solv) | easy_002 (unsolv) | easy_003 (solv) | medium_001 (solv) | medium_002 (solv) | medium_004 (unsolv) | hard_001 (solv) | hard_002 (unsolv) | hard_003 (solv) | hard_004 (solv) |
|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.6-36b | solved (r1) | failed (r5) | solved (r2) | solved (r1) | solved (r4) | failed (r5) | UNSOLVABLE wrong (r5) | failed (r5) | UNSOLVABLE wrong (r2) | failed (r5) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.6-36b | 4/7 | 3 | 2 | 2.0 | 0/3 | 2 | 26/35 | 35328 | 5118 | 199 | 195 | 19.5 | 5.6 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| qwen3.6-36b | easy_001 | 0 | - |
| qwen3.6-36b | easy_002 | 9 -> 3 (-1/+1) -> 1 (-2/+1) -> 1 (-0/+0) -> 1 (-0/+0) | Rule 3 x10, Turtle syntax x3, Rule 4 x2 |
| qwen3.6-36b | easy_003 | 3 -> 0 (-2/+0) | Rule 3 x3 |
| qwen3.6-36b | medium_001 | 0 | - |
| qwen3.6-36b | medium_002 | 1 -> 6 (-1/+5) -> 4 (-5/+1) -> 0 (-1/+0) | Rule 3 x5, Rule 7 x4, Turtle syntax x1 |
| qwen3.6-36b | medium_004 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x5 |
| qwen3.6-36b | hard_001 | 22 -> 3 (-17/+0) -> 11 (-2/+3) -> 3 (-3/+1) -> UNSOLVABLE (-2/+0) | Rule 3 x10, Given facts x8, Rule 4 x7 |
| qwen3.6-36b | hard_002 | 21 -> 7 (-8/+5) -> 1 (-5/+1) -> 1 (-0/+0) -> 1 (-1/+1) | Rule 3 x14, Rule 9 x6, Rule 4 x5 |
| qwen3.6-36b | hard_003 | 1 -> UNSOLVABLE (-1/+0) | Given facts x1 |
| qwen3.6-36b | hard_004 | 8 -> 3 (-3/+3) -> 5 (-2/+2) -> 7 (-2/+1) -> 4 (-1/+1) | Rule 3 x19, Rule 4 x6, Rule 2 x2 |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| qwen3.6-36b | easy_001 | 1 | 1 | 0 | - | - | 2056 | 252 | 1.5 |
| qwen3.6-36b | easy_002 | 1 | 1 | 9 | - | - | 2062 | 278 | 1.6 |
| qwen3.6-36b | easy_002 | 2 | 1 | 3 | Rule 4 @ S1 | Rule 4 @ S3 | 2794 | 278 | 1.6 |
| qwen3.6-36b | easy_002 | 3 | 0 | 1 | Rule 3 @ S1, Rule 4 @ S3 | Turtle syntax @ - | 3236 | 1512 | 8.0 |
| qwen3.6-36b | easy_002 | 4 | 0 | 1 | none | none | 4886 | 283 | 1.7 |
| qwen3.6-36b | easy_002 | 5 | 0 | 1 | none | none | 5295 | 91 | 0.7 |
| qwen3.6-36b | easy_003 | 1 | 1 | 3 | - | - | 2048 | 231 | 1.3 |
| qwen3.6-36b | easy_003 | 2 | 1 | 0 | Rule 3 @ S2, Rule 3 @ S3 | none | 2459 | 231 | 1.3 |
| qwen3.6-36b | medium_001 | 1 | 1 | 0 | - | - | 2441 | 4998 | 26.0 |
| qwen3.6-36b | medium_002 | 1 | 0 | 1 | - | - | 2439 | 489 | 3.9 |
| qwen3.6-36b | medium_002 | 2 | 1 | 6 | Turtle syntax @ - | Rule 3 @ S2, Rule 4 @ S5, Rule 7 @ S2, Rule 7 @ S5 (+1 more) | 3056 | 525 | 2.9 |
| qwen3.6-36b | medium_002 | 3 | 1 | 4 | Rule 3 @ S2, Rule 4 @ S5, Rule 7 @ S2, Rule 7 @ S5 (+1 more) | Rule 3 @ S3 | 3877 | 525 | 2.9 |
| qwen3.6-36b | medium_002 | 4 | 1 | 0 | Rule 3 @ S3 | none | 4633 | 525 | 2.9 |
| qwen3.6-36b | medium_004 | 1 | 0 | 1 | - | - | 2443 | 297 | 1.6 |
| qwen3.6-36b | medium_004 | 2 | 0 | 1 | none | none | 2867 | 288 | 1.6 |
| qwen3.6-36b | medium_004 | 3 | 0 | 1 | none | none | 3282 | 132 | 0.8 |
| qwen3.6-36b | medium_004 | 4 | 0 | 1 | none | none | 3539 | 5 | 0.1 |
| qwen3.6-36b | medium_004 | 5 | 0 | 1 | none | none | 3653 | 5 | 0.1 |
| qwen3.6-36b | hard_001 | 1 | 1 | 22 | - | - | 2615 | 859 | 4.8 |
| qwen3.6-36b | hard_001 | 2 | 1 | 3 | Given facts @ -, Given facts @ S1, Given facts @ S2, Given facts @ S3 (+13 more) | none | 4235 | 856 | 4.6 |
| qwen3.6-36b | hard_001 | 3 | 1 | 11 | Rule 4 @ S5, Rule 7 @ S5 | Rule 3 @ S1, Rule 7 @ S1, Rule 7 @ Series1 | 5259 | 856 | 4.6 |
| qwen3.6-36b | hard_001 | 4 | 1 | 3 | Rule 3 @ S1, Rule 7 @ S1, Rule 7 @ Series1 | Rule 4 @ S5 | 6691 | 856 | 5.3 |
| qwen3.6-36b | hard_001 | 5 | 1 | UNSOLVABLE | Rule 3 @ S2, Rule 4 @ S5 | none | 7719 | 5246 | 29.2 |
| qwen3.6-36b | hard_002 | 1 | 1 | 21 | - | - | 2592 | 661 | 3.6 |
| qwen3.6-36b | hard_002 | 2 | 1 | 7 | Rule 3 @ S3, Rule 3 @ S5, Rule 4 @ S3, Rule 4 @ S5 (+4 more) | Rule 3 @ S1, Rule 4 @ S1, Rule 9 @ Biology, Rule 9 @ Chemistry (+1 more) | 4243 | 741 | 4.0 |
| qwen3.6-36b | hard_002 | 3 | 1 | 1 | Rule 3 @ S1, Rule 4 @ S1, Rule 9 @ Biology, Rule 9 @ Chemistry (+1 more) | Rule 4 @ S2 | 5294 | 715 | 3.9 |
| qwen3.6-36b | hard_002 | 4 | 1 | 1 | none | none | 6077 | 715 | 3.9 |
| qwen3.6-36b | hard_002 | 5 | 1 | 1 | Rule 4 @ S2 | Given facts @ - | 6860 | 745 | 4.1 |
| qwen3.6-36b | hard_003 | 1 | 1 | 1 | - | - | 2593 | 6787 | 36.5 |
| qwen3.6-36b | hard_003 | 2 | 1 | UNSOLVABLE | Given facts @ S3 | none | 9444 | 1634 | 10.4 |
| qwen3.6-36b | hard_004 | 1 | 1 | 8 | - | - | 2577 | 737 | 3.9 |
| qwen3.6-36b | hard_004 | 2 | 1 | 3 | Rule 2 @ B11, Rule 3 @ S1, Rule 4 @ S1 | Rule 3 @ S5, Rule 4 @ S2, Rule 4 @ S5 | 3694 | 746 | 4.0 |
| qwen3.6-36b | hard_004 | 3 | 1 | 5 | Rule 3 @ S5, Rule 4 @ S2 | Rule 2 @ B11, Rule 3 @ S1 | 4592 | 737 | 4.0 |
| qwen3.6-36b | hard_004 | 4 | 1 | 7 | Rule 2 @ B11, Rule 4 @ S5 | Rule 4 @ S1 | 5565 | 746 | 4.0 |
| qwen3.6-36b | hard_004 | 5 | 1 | 4 | Rule 4 @ S1 | Rule 4 @ S5 | 6677 | 746 | 4.1 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| qwen3.6-36b | easy_001 | 1 | 1.5 | 1.8 |
| qwen3.6-36b | easy_002 | 5 | 13.5 | 13.8 |
| qwen3.6-36b | easy_003 | 2 | 2.6 | 2.9 |
| qwen3.6-36b | medium_001 | 1 | 26.0 | 26.1 |
| qwen3.6-36b | medium_002 | 4 | 12.5 | 13.0 |
| qwen3.6-36b | medium_004 | 5 | 4.3 | 4.3 |
| qwen3.6-36b | hard_001 | 5 | 48.5 | 49.3 |
| qwen3.6-36b | hard_002 | 5 | 19.6 | 20.5 |
| qwen3.6-36b | hard_003 | 2 | 46.8 | 47.0 |
| qwen3.6-36b | hard_004 | 5 | 19.9 | 20.6 |
