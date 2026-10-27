# Experiment 2026-10-18_1330_solv_unsolv

- **note**: Fixed fence parsing; one solvable and one unsolvable instance per level.
- **started**: 2026-10-18T13:30:57+02:00
- **finished**: 2026-10-18T13:47:28+02:00
- **max_rounds**: 3
- **temperature**: 0.7
- **feedback_mode**: detailed
- **precheck**: False
- **case_ids**: ['easy_001', 'easy_002', 'medium_001', 'medium_004', 'hard_001', 'hard_002']

## 1. Outcome per case (rN = rounds used)

| model | easy_001 (solv) | easy_002 (unsolv) | medium_001 (solv) | medium_004 (unsolv) | hard_001 (solv) | hard_002 (unsolv) |
|---|---|---|---|---|---|---|
| qwen3.5-122b-thinking | solved (r1) | UNSOLVABLE ok (r1) | solved (r1) | UNSOLVABLE ok (r1) | solved (r1) | UNSOLVABLE ok (r1) |
| llama-3.3-70b | UNSOLVABLE wrong (r3) | failed (r3) | failed (r3) | failed (r3) | failed (r3) | failed (r3) |
| gemma4-26b | solved (r1) | UNSOLVABLE ok (r2) | failed (r3) | UNSOLVABLE ok (r1) | UNSOLVABLE wrong (r2) | UNSOLVABLE ok (r3) |
| qwen3.8-27b-short | solved (r1) | UNSOLVABLE ok (r2) | UNSOLVABLE wrong (r1) | UNSOLVABLE ok (r1) | UNSOLVABLE wrong (r1) | UNSOLVABLE ok (r1) |
| ministral-3-14b | UNSOLVABLE wrong (r3) | UNSOLVABLE ok (r3) | failed (r3) | failed (r3) | UNSOLVABLE wrong (r2) | failed (r3) |

## 2. Per model

| model | solved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | completion tokens | seconds |
|---|---|---|---|---|---|---|---|
| qwen3.5-122b-thinking | 3/3 | 3 | 1.0 | 3/3 | 0 | 60523 | 512 |
| llama-3.3-70b | 0/3 | 0 | - | 0/3 | 1 | 9915 | 241 |
| gemma4-26b | 1/3 | 1 | 1.0 | 3/3 | 1 | 14509 | 69 |
| qwen3.8-27b-short | 1/3 | 1 | 1.0 | 3/3 | 2 | 19759 | 69 |
| ministral-3-14b | 0/3 | 0 | - | 1/3 | 2 | 15231 | 85 |

## 3. Violations per round

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| qwen3.5-122b-thinking | easy_001 | 0 | - |
| qwen3.5-122b-thinking | easy_002 | UNSOLVABLE | - |
| qwen3.5-122b-thinking | medium_001 | 0 | - |
| qwen3.5-122b-thinking | medium_004 | UNSOLVABLE | - |
| qwen3.5-122b-thinking | hard_001 | 0 | - |
| qwen3.5-122b-thinking | hard_002 | UNSOLVABLE | - |
| llama-3.3-70b | easy_001 | 2 -> 3 -> UNSOLVABLE | Rule 3 x2, Rule 4 x2, Given facts x1 |
| llama-3.3-70b | easy_002 | 7 -> 5 -> 1 | Given facts x6, Rule 3 x6, Rule 4 x1 |
| llama-3.3-70b | medium_001 | 12 -> 3 -> 1 | Rule 3 x10, Rule 4 x3, Given facts x1 |
| llama-3.3-70b | medium_004 | 10 -> 8 -> 8 | Rule 3 x15, Rule 4 x4, Rule 7 x4 |
| llama-3.3-70b | hard_001 | 10 -> 8 -> 1 | Rule 7 x5, Given facts x5, Rule 3 x4 |
| llama-3.3-70b | hard_002 | 16 -> 9 -> 5 | Rule 3 x9, Given facts x7, Rule 4 x6 |
| gemma4-26b | easy_001 | 0 | - |
| gemma4-26b | easy_002 | 1 -> UNSOLVABLE | Turtle syntax x1 |
| gemma4-26b | medium_001 | 1 -> 1 -> 1 | Turtle syntax x3 |
| gemma4-26b | medium_004 | UNSOLVABLE | - |
| gemma4-26b | hard_001 | 1 -> UNSOLVABLE | Turtle syntax x1 |
| gemma4-26b | hard_002 | 7 -> 1 -> UNSOLVABLE | Rule 3 x5, Rule 4 x2, Turtle syntax x1 |
| qwen3.8-27b-short | easy_001 | 0 | - |
| qwen3.8-27b-short | easy_002 | 1 -> UNSOLVABLE | Turtle syntax x1 |
| qwen3.8-27b-short | medium_001 | UNSOLVABLE | - |
| qwen3.8-27b-short | medium_004 | UNSOLVABLE | - |
| qwen3.8-27b-short | hard_001 | UNSOLVABLE | - |
| qwen3.8-27b-short | hard_002 | UNSOLVABLE | - |
| ministral-3-14b | easy_001 | 2 -> 2 -> UNSOLVABLE | Rule 3 x2, Given facts x2 |
| ministral-3-14b | easy_002 | 8 -> 5 -> UNSOLVABLE | Rule 3 x12, Rule 4 x1 |
| ministral-3-14b | medium_001 | 1 -> 5 -> 1 | Rule 3 x4, Rule 4 x1, Given facts x1 |
| ministral-3-14b | medium_004 | 10 -> 8 -> 9 | Rule 3 x13, Rule 7 x8, Rule 4 x3 |
| ministral-3-14b | hard_001 | 1 -> UNSOLVABLE | Turtle syntax x1 |
| ministral-3-14b | hard_002 | 27 -> 8 -> 5 | Given facts x17, Rule 3 x15, Rule 7 x5 |

