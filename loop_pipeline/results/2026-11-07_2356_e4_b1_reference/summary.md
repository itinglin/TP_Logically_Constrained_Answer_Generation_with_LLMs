# Experiment 2026-11-07_2356_e4_b1_reference

- **started**: 2026-11-07T23:56:04+01:00
- **wall-clock seconds**: 6766.2
- **finished**: 2026-11-08T01:48:51+01:00
- **max_rounds**: 1
- **temperature**: 0.7
- **precheck**: False
- **case_ids**: ['easy_009', 'easy_010', 'easy_005', 'easy_020', 'medium_009', 'medium_010', 'medium_016', 'medium_020', 'hard_016', 'hard_018', 'hard_019', 'hard_020']

## 1. Outcome per case (rN = rounds used)

| model | easy_005 (unsolv) | easy_009 (solv) | easy_010 (solv) | easy_020 (unsolv) | medium_009 (solv) | medium_010 (solv) | medium_016 (unsolv) | medium_020 (unsolv) | hard_016 (solv) | hard_018 (solv) | hard_019 (unsolv) | hard_020 (unsolv) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.5-122b-thinking | UNSOLVABLE ok (r1) | solved (r1) | solved (r1) | UNSOLVABLE ok (r1) | solved (r1) | solved (r1) | UNSOLVABLE ok (r1) | UNSOLVABLE ok (r1) | solved (r1) | solved (r1) | failed (r1) | UNSOLVABLE ok (r1) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.5-122b-thinking | 6/6 | 0 | 6 | 1.0 | 5/6 | 0 | 11/12 | 90593 | 10034 | 802 | 771 | 64.2 | 64.2 |

### Answer format and UNSOLVABLE confirmations

| model | rounds with final answer format | UNSOLVABLE confirmations asked | UNSOLVABLE withdrawn | withdrawn, then solved |
|---|---|---|---|---|
| qwen3.5-122b-thinking | 11/12 | 0 | 0 | 0 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| qwen3.5-122b-thinking | easy_005 | UNSOLVABLE | - |
| qwen3.5-122b-thinking | easy_009 | 0 | - |
| qwen3.5-122b-thinking | easy_010 | 0 | - |
| qwen3.5-122b-thinking | easy_020 | UNSOLVABLE | - |
| qwen3.5-122b-thinking | medium_009 | 0 | - |
| qwen3.5-122b-thinking | medium_010 | 0 | - |
| qwen3.5-122b-thinking | medium_016 | UNSOLVABLE | - |
| qwen3.5-122b-thinking | medium_020 | UNSOLVABLE | - |
| qwen3.5-122b-thinking | hard_016 | 0 | - |
| qwen3.5-122b-thinking | hard_018 | 0 | - |
| qwen3.5-122b-thinking | hard_019 | 1 | Turtle syntax x1 |
| qwen3.5-122b-thinking | hard_020 | UNSOLVABLE | - |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| qwen3.5-122b-thinking | easy_005 | 1 | 1 | UNSOLVABLE | - | - | 2160 | 6847 | 58.2 |
| qwen3.5-122b-thinking | easy_009 | 1 | 1 | 0 | - | - | 2168 | 2461 | 21.4 |
| qwen3.5-122b-thinking | easy_010 | 1 | 1 | 0 | - | - | 2175 | 5473 | 46.9 |
| qwen3.5-122b-thinking | easy_020 | 1 | 1 | UNSOLVABLE | - | - | 2181 | 8069 | 68.5 |
| qwen3.5-122b-thinking | medium_009 | 1 | 1 | 0 | - | - | 2559 | 9513 | 80.8 |
| qwen3.5-122b-thinking | medium_010 | 1 | 1 | 0 | - | - | 2534 | 11182 | 94.9 |
| qwen3.5-122b-thinking | medium_016 | 1 | 1 | UNSOLVABLE | - | - | 2578 | 1660 | 14.4 |
| qwen3.5-122b-thinking | medium_020 | 1 | 1 | UNSOLVABLE | - | - | 2561 | 6378 | 54.1 |
| qwen3.5-122b-thinking | hard_016 | 1 | 1 | 0 | - | - | 2694 | 13798 | 117.4 |
| qwen3.5-122b-thinking | hard_018 | 1 | 1 | 0 | - | - | 2757 | 8812 | 75.4 |
| qwen3.5-122b-thinking | hard_019 | 1 | 0 | 1 | - | - | 2706 | 7045 | 59.8 |
| qwen3.5-122b-thinking | hard_020 | 1 | 1 | UNSOLVABLE | - | - | 2747 | 9355 | 79.2 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| qwen3.5-122b-thinking | easy_005 | 1 | 58.2 | 58.2 |
| qwen3.5-122b-thinking | easy_009 | 1 | 21.4 | 24.5 |
| qwen3.5-122b-thinking | easy_010 | 1 | 46.9 | 51.1 |
| qwen3.5-122b-thinking | easy_020 | 1 | 68.5 | 68.5 |
| qwen3.5-122b-thinking | medium_009 | 1 | 80.8 | 87.5 |
| qwen3.5-122b-thinking | medium_010 | 1 | 94.9 | 100.6 |
| qwen3.5-122b-thinking | medium_016 | 1 | 14.4 | 14.4 |
| qwen3.5-122b-thinking | medium_020 | 1 | 54.1 | 54.1 |
| qwen3.5-122b-thinking | hard_016 | 1 | 117.4 | 122.6 |
| qwen3.5-122b-thinking | hard_018 | 1 | 75.4 | 81.7 |
| qwen3.5-122b-thinking | hard_019 | 1 | 59.8 | 59.8 |
| qwen3.5-122b-thinking | hard_020 | 1 | 79.2 | 79.2 |
