# Experiment 2026-10-18_1257_first_run

- **note**: First test of the 5 MAKI models, one solvable instance per difficulty. Run with the OLD extract_turtle(): an answer with only a closing ``` fence was marked as a Turtle syntax error. This affected qwen3.5-122b-thinking medium_001 round 1 (it parses with the fixed checker); the other two syntax errors are real.
- **started**: 2026-10-18T12:57:03+02:00
- **finished**: 2026-10-18T13:06:00+02:00
- **max_rounds**: 3
- **temperature**: 0.7
- **feedback_mode**: detailed
- **precheck**: False

## 1. Outcome per case (rN = rounds used)

| model | easy_001 (solv) | medium_001 (solv) | hard_001 (solv) |
|---|---|---|---|
| qwen3.5-122b-thinking | solved (r1) | solved (r2) | solved (r1) |
| llama-3.3-70b | failed (r3) | failed (r3) | failed (r3) |
| gemma4-26b | solved (r1) | UNSOLVABLE wrong (r3) | solved (r2) |
| qwen3.8-27b-short | solved (r1) | UNSOLVABLE wrong (r2) | UNSOLVABLE wrong (r1) |
| ministral-3-14b | failed (r3) | failed (r3) | failed (r3) |

## 2. Per model

| model | solved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | completion tokens | seconds |
|---|---|---|---|---|---|---|---|
| qwen3.5-122b-thinking | 3/3 | 2 | 1.3 | 0/0 | 0 | 33070 | 281 |
| llama-3.3-70b | 0/3 | 0 | - | 0/0 | 0 | 3931 | 97 |
| gemma4-26b | 2/3 | 1 | 1.5 | 0/0 | 1 | 6419 | 28 |
| qwen3.8-27b-short | 1/3 | 1 | 1.0 | 0/0 | 2 | 19374 | 61 |
| ministral-3-14b | 0/3 | 0 | - | 0/0 | 0 | 6989 | 39 |

## 3. Violations per round

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| qwen3.5-122b-thinking | easy_001 | 0 | - |
| qwen3.5-122b-thinking | medium_001 | 1 -> 0 | Turtle syntax x1 |
| qwen3.5-122b-thinking | hard_001 | 0 | - |
| llama-3.3-70b | easy_001 | 2 -> 4 -> 2 | Rule 3 x4, Given facts x2, Rule 4 x2 |
| llama-3.3-70b | medium_001 | 12 -> 3 -> 1 | Rule 3 x10, Rule 4 x3, Given facts x1 |
| llama-3.3-70b | hard_001 | 33 -> 12 -> 8 | Rule 3 x22, Given facts x15, Rule 7 x11 |
| gemma4-26b | easy_001 | 0 | - |
| gemma4-26b | medium_001 | 9 -> 1 -> UNSOLVABLE | Rule 3 x8, Rule 4 x1, Turtle syntax x1 |
| gemma4-26b | hard_001 | 36 -> 0 | Rule 3 x16, Rule 2 x9, Rule 7 x7 |
| qwen3.8-27b-short | easy_001 | 0 | - |
| qwen3.8-27b-short | medium_001 | 8 -> UNSOLVABLE | Given facts x8 |
| qwen3.8-27b-short | hard_001 | UNSOLVABLE | - |
| ministral-3-14b | easy_001 | 2 -> 2 -> 2 | Rule 4 x4, Rule 3 x2 |
| ministral-3-14b | medium_001 | 1 -> 4 -> 2 | Rule 3 x6, Rule 4 x1 |
| ministral-3-14b | hard_001 | 1 -> 9 -> 5 | Rule 4 x4, Rule 7 x4, Rule 3 x3 |

