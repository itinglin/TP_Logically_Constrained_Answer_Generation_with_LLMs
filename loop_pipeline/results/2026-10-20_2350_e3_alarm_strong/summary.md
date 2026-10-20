# Experiment 2026-10-20_2350_e3_alarm_strong

- **started**: 2026-10-20T23:50:05
- **finished**: 2026-10-20T23:54:12
- **max_rounds**: 2
- **temperature**: 0.7
- **feedback_mode**: detailed
- **precheck**: False
- **case_ids**: ['easy_001', 'easy_003', 'medium_001', 'medium_002', 'hard_001', 'hard_003']

## 1. Outcome per case (rN = rounds used)

| model | easy_001 (solv) | easy_003 (solv) | medium_001 (solv) | medium_002 (solv) | hard_001 (solv) |
|---|---|---|---|---|---|
| qwen3.5-122b-thinking | UNSOLVABLE wrong (r2) | failed (r2) | failed (r2) | failed (r2) | failed (r2) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | seconds | avg response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.5-122b-thinking | 0/5 | 5 | 0 | - | 0/0 | 1 | 8/10 | 19688 | 7067 | 242 | 48.5 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| qwen3.5-122b-thinking | easy_001 | 0 -> UNSOLVABLE (-0/+0) | - |
| qwen3.5-122b-thinking | easy_003 | 0 -> 1 (-0/+1) | Turtle syntax x1 |
| qwen3.5-122b-thinking | medium_001 | 0 -> 1 (-0/+1) | Given facts x1 |
| qwen3.5-122b-thinking | medium_002 | 0 -> 3 (-0/+2) | Rule 7 x2, Given facts x1 |
| qwen3.5-122b-thinking | hard_001 | 0 -> 1 (-0/+1) | Turtle syntax x1 |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | response s |
|---|---|---|---|---|---|---|---|---|---|
| qwen3.5-122b-thinking | easy_001 | 1 | 1 | 0 | - | - | - | - | - |
| qwen3.5-122b-thinking | easy_001 | 2 | 1 | UNSOLVABLE | none | none | 2351 | 1939 | 23.7 |
| qwen3.5-122b-thinking | easy_003 | 1 | 1 | 0 | - | - | - | - | - |
| qwen3.5-122b-thinking | easy_003 | 2 | 0 | 1 | none | Turtle syntax @ - | 2379 | 1969 | 24.1 |
| qwen3.5-122b-thinking | medium_001 | 1 | 1 | 0 | - | - | - | - | - |
| qwen3.5-122b-thinking | medium_001 | 2 | 1 | 1 | none | Given facts @ S2 | 4328 | 2673 | 33.0 |
| qwen3.5-122b-thinking | medium_002 | 1 | 1 | 0 | - | - | - | - | - |
| qwen3.5-122b-thinking | medium_002 | 2 | 1 | 3 | none | Given facts @ S2, Rule 7 @ S3 | 3005 | 2857 | 35.1 |
| qwen3.5-122b-thinking | hard_001 | 1 | 1 | 0 | - | - | - | - | - |
| qwen3.5-122b-thinking | hard_001 | 2 | 0 | 1 | none | Turtle syntax @ - | 3582 | 10250 | 126.5 |

