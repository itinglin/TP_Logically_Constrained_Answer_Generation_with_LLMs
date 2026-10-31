# Experiment 2026-10-28_2116_qwen3_8-flash-next_temp0_0

- **note**: Testing temperature 0.0
- **wall-clock seconds**: 378.5
- **started**: 2026-10-28T21:16:53+01:00
- **finished**: 2026-10-28T21:23:11+01:00
- **max_rounds**: 5
- **temperature**: 0.0
- **feedback_mode**: detailed
- **precheck**: False
- **case_ids**: ['easy_001', 'easy_002', 'easy_003', 'medium_001', 'medium_002', 'medium_004', 'hard_001', 'hard_002', 'hard_003', 'hard_004']

## 1. Outcome per case (rN = rounds used)

| model | easy_001 (solv) | easy_002 (unsolv) | easy_003 (solv) | medium_001 (solv) | medium_002 (solv) | medium_004 (unsolv) | hard_001 (solv) | hard_002 (unsolv) | hard_003 (solv) | hard_004 (solv) |
|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-flash-next | solved (r1) | UNSOLVABLE ok (r1) | solved (r1) | solved (r2) | solved (r1) | UNSOLVABLE ok (r1) | failed (r5) | failed (r5) | failed (r5) | solved (r4) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-flash-next | 5/7 | 2 | 3 | 1.8 | 2/3 | 0 | 23/26 | 90711 | 6179 | 378 | 377 | 37.7 | 14.5 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| qwen3.8-flash-next | easy_001 | 0 | - |
| qwen3.8-flash-next | easy_002 | UNSOLVABLE | - |
| qwen3.8-flash-next | easy_003 | 0 | - |
| qwen3.8-flash-next | medium_001 | 1 -> 0 (-1/+0) | Turtle syntax x1 |
| qwen3.8-flash-next | medium_002 | 0 | - |
| qwen3.8-flash-next | medium_004 | UNSOLVABLE | - |
| qwen3.8-flash-next | hard_001 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Given facts x5 |
| qwen3.8-flash-next | hard_002 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Given facts x5 |
| qwen3.8-flash-next | hard_003 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-1/+1) | Given facts x4, Turtle syntax x1 |
| qwen3.8-flash-next | hard_004 | 1 -> 1 (-1/+1) -> 2 (-1/+2) -> 0 (-2/+0) | Given facts x3, Turtle syntax x1 |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-flash-next | easy_001 | 1 | 1 | 0 | - | - | 2092 | 928 | 4.2 |
| qwen3.8-flash-next | easy_002 | 1 | 1 | UNSOLVABLE | - | - | 2098 | 751 | 4.1 |
| qwen3.8-flash-next | easy_003 | 1 | 1 | 0 | - | - | 2084 | 793 | 3.7 |
| qwen3.8-flash-next | medium_001 | 1 | 0 | 1 | - | - | 2477 | 4096 | 16.6 |
| qwen3.8-flash-next | medium_001 | 2 | 1 | 0 | Turtle syntax @ - | none | 2800 | 2348 | 9.2 |
| qwen3.8-flash-next | medium_002 | 1 | 1 | 0 | - | - | 2475 | 3712 | 14.1 |
| qwen3.8-flash-next | medium_004 | 1 | 1 | UNSOLVABLE | - | - | 2479 | 676 | 2.9 |
| qwen3.8-flash-next | hard_001 | 1 | 1 | 1 | - | - | 2651 | 4096 | 19.4 |
| qwen3.8-flash-next | hard_001 | 2 | 1 | 1 | none | none | 2726 | 4096 | 16.9 |
| qwen3.8-flash-next | hard_001 | 3 | 1 | 1 | none | none | 2801 | 4096 | 15.8 |
| qwen3.8-flash-next | hard_001 | 4 | 1 | 1 | none | none | 2876 | 4096 | 17.4 |
| qwen3.8-flash-next | hard_001 | 5 | 1 | 1 | none | none | 2951 | 4096 | 16.7 |
| qwen3.8-flash-next | hard_002 | 1 | 1 | 1 | - | - | 2628 | 4096 | 17.9 |
| qwen3.8-flash-next | hard_002 | 2 | 1 | 1 | none | none | 2703 | 4096 | 18.7 |
| qwen3.8-flash-next | hard_002 | 3 | 1 | 1 | none | none | 2778 | 4096 | 20.2 |
| qwen3.8-flash-next | hard_002 | 4 | 1 | 1 | none | none | 2853 | 4096 | 17.6 |
| qwen3.8-flash-next | hard_002 | 5 | 1 | 1 | none | none | 2928 | 4096 | 17.8 |
| qwen3.8-flash-next | hard_003 | 1 | 1 | 1 | - | - | 2629 | 4096 | 15.9 |
| qwen3.8-flash-next | hard_003 | 2 | 1 | 1 | none | none | 2704 | 4096 | 14.1 |
| qwen3.8-flash-next | hard_003 | 3 | 1 | 1 | none | none | 2779 | 4096 | 17.6 |
| qwen3.8-flash-next | hard_003 | 4 | 1 | 1 | none | none | 2854 | 4096 | 15.5 |
| qwen3.8-flash-next | hard_003 | 5 | 0 | 1 | Given facts @ - | Turtle syntax @ - | 2929 | 4096 | 15.9 |
| qwen3.8-flash-next | hard_004 | 1 | 1 | 1 | - | - | 2613 | 4096 | 16.8 |
| qwen3.8-flash-next | hard_004 | 2 | 0 | 1 | Given facts @ - | Turtle syntax @ - | 2688 | 4096 | 16.6 |
| qwen3.8-flash-next | hard_004 | 3 | 1 | 2 | Turtle syntax @ - | Given facts @ -, Given facts @ S5 | 2981 | 4096 | 17.0 |
| qwen3.8-flash-next | hard_004 | 4 | 1 | 0 | Given facts @ -, Given facts @ S5 | none | 3358 | 3679 | 14.6 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| qwen3.8-flash-next | easy_001 | 1 | 4.2 | 4.4 |
| qwen3.8-flash-next | easy_002 | 1 | 4.1 | 4.1 |
| qwen3.8-flash-next | easy_003 | 1 | 3.7 | 3.8 |
| qwen3.8-flash-next | medium_001 | 2 | 25.8 | 25.9 |
| qwen3.8-flash-next | medium_002 | 1 | 14.1 | 14.3 |
| qwen3.8-flash-next | medium_004 | 1 | 2.9 | 2.9 |
| qwen3.8-flash-next | hard_001 | 5 | 86.1 | 86.3 |
| qwen3.8-flash-next | hard_002 | 5 | 92.1 | 92.3 |
| qwen3.8-flash-next | hard_003 | 5 | 79.1 | 79.2 |
| qwen3.8-flash-next | hard_004 | 4 | 65.0 | 65.3 |
