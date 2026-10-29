# Experiment 2026-10-28_1926_e4_b1_reference

- **started**: 2026-10-28T19:26:07+01:00
- **wall-clock seconds**: 3261.3
- **finished**: 2026-10-28T20:20:28+01:00
- **max_rounds**: 1
- **temperature**: 0.7
- **precheck**: False
- **case_ids**: ['easy_009', 'easy_010', 'easy_005', 'easy_020', 'medium_009', 'medium_010', 'medium_016', 'medium_020', 'hard_016', 'hard_018', 'hard_019', 'hard_020']

## 1. Outcome per case (rN = rounds used)

| model | easy_005 (unsolv) | easy_009 (solv) | easy_010 (solv) | easy_020 (unsolv) | medium_009 (solv) | medium_010 (solv) | medium_016 (unsolv) | medium_020 (unsolv) | hard_016 (solv) | hard_018 (solv) | hard_019 (unsolv) | hard_020 (unsolv) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.5-122b-thinking | UNSOLVABLE ok (r1) | solved (r1) | failed (r1) | UNSOLVABLE ok (r1) | solved (r1) | solved (r1) | UNSOLVABLE ok (r1) | UNSOLVABLE ok (r1) | failed (r1) | solved (r1) | UNSOLVABLE ok (r1) | UNSOLVABLE ok (r1) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.5-122b-thinking | 4/6 | 2 | 4 | 1.0 | 6/6 | 0 | 12/12 | 96172 | 10385 | 817 | 813 | 67.8 | 67.8 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| qwen3.5-122b-thinking | easy_005 | UNSOLVABLE | - |
| qwen3.5-122b-thinking | easy_009 | 0 | - |
| qwen3.5-122b-thinking | easy_010 | 11 | Given facts x7, Rule 4 x4 |
| qwen3.5-122b-thinking | easy_020 | UNSOLVABLE | - |
| qwen3.5-122b-thinking | medium_009 | 0 | - |
| qwen3.5-122b-thinking | medium_010 | 0 | - |
| qwen3.5-122b-thinking | medium_016 | UNSOLVABLE | - |
| qwen3.5-122b-thinking | medium_020 | UNSOLVABLE | - |
| qwen3.5-122b-thinking | hard_016 | 1 | Given facts x1 |
| qwen3.5-122b-thinking | hard_018 | 0 | - |
| qwen3.5-122b-thinking | hard_019 | UNSOLVABLE | - |
| qwen3.5-122b-thinking | hard_020 | UNSOLVABLE | - |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| qwen3.5-122b-thinking | easy_005 | 1 | 1 | UNSOLVABLE | - | - | 2046 | 7573 | 64.0 |
| qwen3.5-122b-thinking | easy_009 | 1 | 1 | 0 | - | - | 2054 | 4985 | 42.1 |
| qwen3.5-122b-thinking | easy_010 | 1 | 1 | 11 | - | - | 2061 | 944 | 8.2 |
| qwen3.5-122b-thinking | easy_020 | 1 | 1 | UNSOLVABLE | - | - | 2067 | 9017 | 76.1 |
| qwen3.5-122b-thinking | medium_009 | 1 | 1 | 0 | - | - | 2445 | 8899 | 75.2 |
| qwen3.5-122b-thinking | medium_010 | 1 | 1 | 0 | - | - | 2420 | 10431 | 88.2 |
| qwen3.5-122b-thinking | medium_016 | 1 | 1 | UNSOLVABLE | - | - | 2464 | 10670 | 90.1 |
| qwen3.5-122b-thinking | medium_020 | 1 | 1 | UNSOLVABLE | - | - | 2447 | 4573 | 38.5 |
| qwen3.5-122b-thinking | hard_016 | 1 | 1 | 1 | - | - | 2580 | 13582 | 115.2 |
| qwen3.5-122b-thinking | hard_018 | 1 | 1 | 0 | - | - | 2643 | 11312 | 95.7 |
| qwen3.5-122b-thinking | hard_019 | 1 | 1 | UNSOLVABLE | - | - | 2592 | 7441 | 62.8 |
| qwen3.5-122b-thinking | hard_020 | 1 | 1 | UNSOLVABLE | - | - | 2633 | 6745 | 56.9 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| qwen3.5-122b-thinking | easy_005 | 1 | 64.0 | 64.0 |
| qwen3.5-122b-thinking | easy_009 | 1 | 42.1 | 44.3 |
| qwen3.5-122b-thinking | easy_010 | 1 | 8.2 | 8.6 |
| qwen3.5-122b-thinking | easy_020 | 1 | 76.1 | 76.1 |
| qwen3.5-122b-thinking | medium_009 | 1 | 75.2 | 75.5 |
| qwen3.5-122b-thinking | medium_010 | 1 | 88.2 | 88.6 |
| qwen3.5-122b-thinking | medium_016 | 1 | 90.1 | 90.1 |
| qwen3.5-122b-thinking | medium_020 | 1 | 38.5 | 38.5 |
| qwen3.5-122b-thinking | hard_016 | 1 | 115.2 | 115.6 |
| qwen3.5-122b-thinking | hard_018 | 1 | 95.7 | 96.3 |
| qwen3.5-122b-thinking | hard_019 | 1 | 62.8 | 62.8 |
| qwen3.5-122b-thinking | hard_020 | 1 | 56.9 | 57.0 |
