# Experiment 2026-11-08_0148_e4_b2_reference

- **started**: 2026-11-08T01:48:52+01:00
- **wall-clock seconds**: 6331.9
- **finished**: 2026-11-08T03:34:23+01:00
- **max_rounds**: 1
- **temperature**: 0.7
- **precheck**: False
- **case_ids**: ['easy_009', 'easy_010', 'easy_005', 'easy_020', 'medium_009', 'medium_010', 'medium_016', 'medium_020', 'hard_016', 'hard_018', 'hard_019', 'hard_020']

## 1. Outcome per case (rN = rounds used)

| model | easy_005 (unsolv) | easy_009 (solv) | easy_010 (solv) | easy_020 (unsolv) | medium_009 (solv) | medium_010 (solv) | medium_016 (unsolv) | medium_020 (unsolv) | hard_016 (solv) | hard_018 (solv) | hard_019 (unsolv) | hard_020 (unsolv) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.5-122b-thinking | UNSOLVABLE ok (r1) | solved (r1) | solved (r1) | UNSOLVABLE ok (r1) | solved (r1) | solved (r1) | failed (r1) | UNSOLVABLE ok (r1) | solved (r1) | solved (r1) | UNSOLVABLE ok (r1) | UNSOLVABLE ok (r1) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.5-122b-thinking | 6/6 | 0 | 6 | 1.0 | 5/6 | 0 | 11/12 | 97590 | 10618 | 839 | 827 | 68.9 | 68.9 |

### Answer format and UNSOLVABLE confirmations

| model | rounds with final answer format | UNSOLVABLE confirmations asked | UNSOLVABLE withdrawn | withdrawn, then solved |
|---|---|---|---|---|
| qwen3.5-122b-thinking | 12/12 | 0 | 0 | 0 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| qwen3.5-122b-thinking | easy_005 | UNSOLVABLE | - |
| qwen3.5-122b-thinking | easy_009 | 0 | - |
| qwen3.5-122b-thinking | easy_010 | 0 | - |
| qwen3.5-122b-thinking | easy_020 | UNSOLVABLE | - |
| qwen3.5-122b-thinking | medium_009 | 0 | - |
| qwen3.5-122b-thinking | medium_010 | 0 | - |
| qwen3.5-122b-thinking | medium_016 | 1 | Turtle syntax x1 |
| qwen3.5-122b-thinking | medium_020 | UNSOLVABLE | - |
| qwen3.5-122b-thinking | hard_016 | 0 | - |
| qwen3.5-122b-thinking | hard_018 | 0 | - |
| qwen3.5-122b-thinking | hard_019 | UNSOLVABLE | - |
| qwen3.5-122b-thinking | hard_020 | UNSOLVABLE | - |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| qwen3.5-122b-thinking | easy_005 | 1 | 1 | UNSOLVABLE | - | - | 2160 | 5152 | 43.8 |
| qwen3.5-122b-thinking | easy_009 | 1 | 1 | 0 | - | - | 2168 | 2136 | 18.5 |
| qwen3.5-122b-thinking | easy_010 | 1 | 1 | 0 | - | - | 2175 | 5802 | 49.1 |
| qwen3.5-122b-thinking | easy_020 | 1 | 1 | UNSOLVABLE | - | - | 2181 | 6642 | 56.3 |
| qwen3.5-122b-thinking | medium_009 | 1 | 1 | 0 | - | - | 2559 | 10823 | 91.5 |
| qwen3.5-122b-thinking | medium_010 | 1 | 1 | 0 | - | - | 2534 | 2981 | 25.2 |
| qwen3.5-122b-thinking | medium_016 | 1 | 0 | 1 | - | - | 2578 | 16384 | 139.1 |
| qwen3.5-122b-thinking | medium_020 | 1 | 1 | UNSOLVABLE | - | - | 2561 | 7525 | 63.5 |
| qwen3.5-122b-thinking | hard_016 | 1 | 1 | 0 | - | - | 2694 | 11790 | 99.9 |
| qwen3.5-122b-thinking | hard_018 | 1 | 1 | 0 | - | - | 2757 | 10213 | 86.7 |
| qwen3.5-122b-thinking | hard_019 | 1 | 1 | UNSOLVABLE | - | - | 2706 | 9423 | 79.6 |
| qwen3.5-122b-thinking | hard_020 | 1 | 1 | UNSOLVABLE | - | - | 2747 | 8719 | 73.6 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| qwen3.5-122b-thinking | easy_005 | 1 | 43.8 | 43.8 |
| qwen3.5-122b-thinking | easy_009 | 1 | 18.5 | 19.9 |
| qwen3.5-122b-thinking | easy_010 | 1 | 49.1 | 50.6 |
| qwen3.5-122b-thinking | easy_020 | 1 | 56.3 | 56.3 |
| qwen3.5-122b-thinking | medium_009 | 1 | 91.5 | 93.5 |
| qwen3.5-122b-thinking | medium_010 | 1 | 25.2 | 27.0 |
| qwen3.5-122b-thinking | medium_016 | 1 | 139.1 | 139.1 |
| qwen3.5-122b-thinking | medium_020 | 1 | 63.5 | 63.5 |
| qwen3.5-122b-thinking | hard_016 | 1 | 99.9 | 102.2 |
| qwen3.5-122b-thinking | hard_018 | 1 | 86.7 | 89.4 |
| qwen3.5-122b-thinking | hard_019 | 1 | 79.6 | 79.7 |
| qwen3.5-122b-thinking | hard_020 | 1 | 73.6 | 73.6 |
