# Experiment 2026-10-28_2137_qwen3_8-flash-next_temp1_0

- **note**: Testing temperature 1.0
- **wall-clock seconds**: 509.6
- **started**: 2026-10-28T21:37:07+01:00
- **finished**: 2026-10-28T21:45:36+01:00
- **max_rounds**: 5
- **temperature**: 1.0
- **feedback_mode**: detailed
- **precheck**: False
- **case_ids**: ['easy_001', 'easy_002', 'easy_003', 'medium_001', 'medium_002', 'medium_004', 'hard_001', 'hard_002', 'hard_003', 'hard_004']

## 1. Outcome per case (rN = rounds used)

| model | easy_001 (solv) | easy_002 (unsolv) | easy_003 (solv) | medium_001 (solv) | medium_002 (solv) | medium_004 (unsolv) | hard_001 (solv) | hard_002 (unsolv) | hard_003 (solv) | hard_004 (solv) |
|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-flash-next | solved (r1) | UNSOLVABLE ok (r1) | solved (r1) | solved (r1) | solved (r2) | UNSOLVABLE ok (r1) | failed (r5) | failed (r5) | solved (r5) | failed (r5) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-flash-next | 5/7 | 2 | 3 | 2.0 | 2/3 | 0 | 24/27 | 95632 | 6249 | 510 | 508 | 50.8 | 18.8 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| qwen3.8-flash-next | easy_001 | 0 | - |
| qwen3.8-flash-next | easy_002 | UNSOLVABLE | - |
| qwen3.8-flash-next | easy_003 | 0 | - |
| qwen3.8-flash-next | medium_001 | 0 | - |
| qwen3.8-flash-next | medium_002 | 1 -> 0 (-1/+0) | Turtle syntax x1 |
| qwen3.8-flash-next | medium_004 | UNSOLVABLE | - |
| qwen3.8-flash-next | hard_001 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Given facts x5 |
| qwen3.8-flash-next | hard_002 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Given facts x5 |
| qwen3.8-flash-next | hard_003 | 1 -> 1 (-0/+0) -> 1 (-1/+1) -> 1 (-1/+1) -> 0 (-1/+0) | Given facts x3, Turtle syntax x1 |
| qwen3.8-flash-next | hard_004 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-1/+1) | Given facts x4, Turtle syntax x1 |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-flash-next | easy_001 | 1 | 1 | 0 | - | - | 2092 | 1548 | 7.7 |
| qwen3.8-flash-next | easy_002 | 1 | 1 | UNSOLVABLE | - | - | 2098 | 1449 | 8.5 |
| qwen3.8-flash-next | easy_003 | 1 | 1 | 0 | - | - | 2084 | 777 | 4.0 |
| qwen3.8-flash-next | medium_001 | 1 | 1 | 0 | - | - | 2477 | 3461 | 17.8 |
| qwen3.8-flash-next | medium_002 | 1 | 0 | 1 | - | - | 2475 | 4096 | 20.8 |
| qwen3.8-flash-next | medium_002 | 2 | 1 | 0 | Turtle syntax @ - | none | 2976 | 2729 | 13.3 |
| qwen3.8-flash-next | medium_004 | 1 | 1 | UNSOLVABLE | - | - | 2479 | 606 | 3.1 |
| qwen3.8-flash-next | hard_001 | 1 | 1 | 1 | - | - | 2651 | 4096 | 20.6 |
| qwen3.8-flash-next | hard_001 | 2 | 1 | 1 | none | none | 2726 | 4096 | 20.9 |
| qwen3.8-flash-next | hard_001 | 3 | 1 | 1 | none | none | 2801 | 4096 | 22.7 |
| qwen3.8-flash-next | hard_001 | 4 | 1 | 1 | none | none | 2876 | 4096 | 21.3 |
| qwen3.8-flash-next | hard_001 | 5 | 1 | 1 | none | none | 2951 | 4096 | 23.8 |
| qwen3.8-flash-next | hard_002 | 1 | 1 | 1 | - | - | 2628 | 4096 | 22.8 |
| qwen3.8-flash-next | hard_002 | 2 | 1 | 1 | none | none | 2703 | 4096 | 23.4 |
| qwen3.8-flash-next | hard_002 | 3 | 1 | 1 | none | none | 2778 | 4096 | 24.7 |
| qwen3.8-flash-next | hard_002 | 4 | 1 | 1 | none | none | 2853 | 4096 | 22.4 |
| qwen3.8-flash-next | hard_002 | 5 | 1 | 1 | none | none | 2928 | 4096 | 22.7 |
| qwen3.8-flash-next | hard_003 | 1 | 1 | 1 | - | - | 2629 | 4096 | 22.5 |
| qwen3.8-flash-next | hard_003 | 2 | 1 | 1 | none | none | 2704 | 4096 | 21.5 |
| qwen3.8-flash-next | hard_003 | 3 | 0 | 1 | Given facts @ - | Turtle syntax @ - | 2779 | 4096 | 21.8 |
| qwen3.8-flash-next | hard_003 | 4 | 1 | 1 | Turtle syntax @ - | Given facts @ - | 3257 | 4096 | 20.8 |
| qwen3.8-flash-next | hard_003 | 5 | 1 | 0 | Given facts @ - | none | 3332 | 3142 | 14.6 |
| qwen3.8-flash-next | hard_004 | 1 | 1 | 1 | - | - | 2613 | 4096 | 20.3 |
| qwen3.8-flash-next | hard_004 | 2 | 1 | 1 | none | none | 2688 | 4096 | 20.4 |
| qwen3.8-flash-next | hard_004 | 3 | 1 | 1 | none | none | 2763 | 4096 | 21.6 |
| qwen3.8-flash-next | hard_004 | 4 | 1 | 1 | none | none | 2838 | 4096 | 22.3 |
| qwen3.8-flash-next | hard_004 | 5 | 0 | 1 | Given facts @ - | Turtle syntax @ - | 2913 | 4096 | 22.1 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| qwen3.8-flash-next | easy_001 | 1 | 7.7 | 7.9 |
| qwen3.8-flash-next | easy_002 | 1 | 8.5 | 8.5 |
| qwen3.8-flash-next | easy_003 | 1 | 4.0 | 4.1 |
| qwen3.8-flash-next | medium_001 | 1 | 17.8 | 17.9 |
| qwen3.8-flash-next | medium_002 | 2 | 34.2 | 34.3 |
| qwen3.8-flash-next | medium_004 | 1 | 3.1 | 3.1 |
| qwen3.8-flash-next | hard_001 | 5 | 109.3 | 109.4 |
| qwen3.8-flash-next | hard_002 | 5 | 116.0 | 116.1 |
| qwen3.8-flash-next | hard_003 | 5 | 101.2 | 101.4 |
| qwen3.8-flash-next | hard_004 | 5 | 106.6 | 106.8 |
