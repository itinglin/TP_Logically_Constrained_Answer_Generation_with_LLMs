# Experiment 2026-11-08_0334_e4_b3_reference

- **started**: 2026-11-08T03:34:23+01:00
- **wall-clock seconds**: 6053.8
- **finished**: 2026-11-08T05:15:17+01:00
- **max_rounds**: 1
- **temperature**: 0.7
- **precheck**: False
- **case_ids**: ['easy_009', 'easy_010', 'easy_005', 'easy_020', 'medium_009', 'medium_010', 'medium_016', 'medium_020', 'hard_016', 'hard_018', 'hard_019', 'hard_020']

## 1. Outcome per case (rN = rounds used)

| model | easy_005 (unsolv) | easy_009 (solv) | easy_010 (solv) | easy_020 (unsolv) | medium_009 (solv) | medium_010 (solv) | medium_016 (unsolv) | medium_020 (unsolv) | hard_016 (solv) | hard_018 (solv) | hard_019 (unsolv) | hard_020 (unsolv) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.5-122b-thinking | UNSOLVABLE ok (r1) | solved (r1) | solved (r1) | UNSOLVABLE ok (r1) | solved (r1) | solved (r1) | UNSOLVABLE ok (r1) | UNSOLVABLE ok (r1) | solved (r1) | solved (r1) | UNSOLVABLE ok (r1) | UNSOLVABLE ok (r1) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.5-122b-thinking | 6/6 | 0 | 6 | 1.0 | 6/6 | 0 | 12/12 | 97123 | 10579 | 832 | 820 | 68.4 | 68.4 |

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
| qwen3.5-122b-thinking | medium_016 | UNSOLVABLE | - |
| qwen3.5-122b-thinking | medium_020 | UNSOLVABLE | - |
| qwen3.5-122b-thinking | hard_016 | 0 | - |
| qwen3.5-122b-thinking | hard_018 | 0 | - |
| qwen3.5-122b-thinking | hard_019 | UNSOLVABLE | - |
| qwen3.5-122b-thinking | hard_020 | UNSOLVABLE | - |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| qwen3.5-122b-thinking | easy_005 | 1 | 1 | UNSOLVABLE | - | - | 2160 | 8265 | 69.7 |
| qwen3.5-122b-thinking | easy_009 | 1 | 1 | 0 | - | - | 2168 | 7111 | 59.9 |
| qwen3.5-122b-thinking | easy_010 | 1 | 1 | 0 | - | - | 2175 | 7163 | 60.4 |
| qwen3.5-122b-thinking | easy_020 | 1 | 1 | UNSOLVABLE | - | - | 2181 | 4404 | 37.1 |
| qwen3.5-122b-thinking | medium_009 | 1 | 1 | 0 | - | - | 2559 | 7598 | 64.3 |
| qwen3.5-122b-thinking | medium_010 | 1 | 1 | 0 | - | - | 2534 | 10705 | 90.5 |
| qwen3.5-122b-thinking | medium_016 | 1 | 1 | UNSOLVABLE | - | - | 2578 | 8666 | 73.2 |
| qwen3.5-122b-thinking | medium_020 | 1 | 1 | UNSOLVABLE | - | - | 2561 | 6556 | 55.3 |
| qwen3.5-122b-thinking | hard_016 | 1 | 1 | 0 | - | - | 2694 | 7296 | 61.6 |
| qwen3.5-122b-thinking | hard_018 | 1 | 1 | 0 | - | - | 2757 | 8865 | 75.0 |
| qwen3.5-122b-thinking | hard_019 | 1 | 1 | UNSOLVABLE | - | - | 2706 | 9919 | 83.9 |
| qwen3.5-122b-thinking | hard_020 | 1 | 1 | UNSOLVABLE | - | - | 2747 | 10575 | 89.4 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| qwen3.5-122b-thinking | easy_005 | 1 | 69.7 | 69.7 |
| qwen3.5-122b-thinking | easy_009 | 1 | 59.9 | 61.4 |
| qwen3.5-122b-thinking | easy_010 | 1 | 60.4 | 62.1 |
| qwen3.5-122b-thinking | easy_020 | 1 | 37.1 | 37.1 |
| qwen3.5-122b-thinking | medium_009 | 1 | 64.3 | 66.3 |
| qwen3.5-122b-thinking | medium_010 | 1 | 90.5 | 92.3 |
| qwen3.5-122b-thinking | medium_016 | 1 | 73.2 | 73.2 |
| qwen3.5-122b-thinking | medium_020 | 1 | 55.3 | 55.3 |
| qwen3.5-122b-thinking | hard_016 | 1 | 61.6 | 63.9 |
| qwen3.5-122b-thinking | hard_018 | 1 | 75.0 | 77.6 |
| qwen3.5-122b-thinking | hard_019 | 1 | 83.9 | 83.9 |
| qwen3.5-122b-thinking | hard_020 | 1 | 89.4 | 89.4 |
