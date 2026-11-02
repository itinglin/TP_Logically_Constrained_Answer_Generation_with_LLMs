# Experiment 2026-10-28_2123_e4_b3_reference

- **started**: 2026-10-28T21:23:33+01:00
- **wall-clock seconds**: 2631.1
- **finished**: 2026-10-28T22:07:25+01:00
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
| qwen3.5-122b-thinking | 6/6 | 0 | 6 | 1.0 | 6/6 | 0 | 12/12 | 102633 | 10924 | 872 | 868 | 72.3 | 72.3 |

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
| qwen3.5-122b-thinking | easy_005 | 1 | 1 | UNSOLVABLE | - | - | 2046 | 6730 | 56.8 |
| qwen3.5-122b-thinking | easy_009 | 1 | 1 | 0 | - | - | 2054 | 4974 | 42.0 |
| qwen3.5-122b-thinking | easy_010 | 1 | 1 | 0 | - | - | 2061 | 6345 | 53.4 |
| qwen3.5-122b-thinking | easy_020 | 1 | 1 | UNSOLVABLE | - | - | 2067 | 9313 | 78.8 |
| qwen3.5-122b-thinking | medium_009 | 1 | 1 | 0 | - | - | 2445 | 11729 | 99.3 |
| qwen3.5-122b-thinking | medium_010 | 1 | 1 | 0 | - | - | 2420 | 10580 | 89.5 |
| qwen3.5-122b-thinking | medium_016 | 1 | 1 | UNSOLVABLE | - | - | 2464 | 4275 | 36.1 |
| qwen3.5-122b-thinking | medium_020 | 1 | 1 | UNSOLVABLE | - | - | 2447 | 8090 | 68.4 |
| qwen3.5-122b-thinking | hard_016 | 1 | 1 | 0 | - | - | 2580 | 9486 | 80.2 |
| qwen3.5-122b-thinking | hard_018 | 1 | 1 | 0 | - | - | 2643 | 14046 | 119.2 |
| qwen3.5-122b-thinking | hard_019 | 1 | 1 | UNSOLVABLE | - | - | 2592 | 9163 | 77.7 |
| qwen3.5-122b-thinking | hard_020 | 1 | 1 | UNSOLVABLE | - | - | 2633 | 7902 | 66.8 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| qwen3.5-122b-thinking | easy_005 | 1 | 56.8 | 56.8 |
| qwen3.5-122b-thinking | easy_009 | 1 | 42.0 | 42.2 |
| qwen3.5-122b-thinking | easy_010 | 1 | 53.4 | 55.3 |
| qwen3.5-122b-thinking | easy_020 | 1 | 78.8 | 78.8 |
| qwen3.5-122b-thinking | medium_009 | 1 | 99.3 | 99.5 |
| qwen3.5-122b-thinking | medium_010 | 1 | 89.5 | 89.8 |
| qwen3.5-122b-thinking | medium_016 | 1 | 36.1 | 36.1 |
| qwen3.5-122b-thinking | medium_020 | 1 | 68.4 | 68.4 |
| qwen3.5-122b-thinking | hard_016 | 1 | 80.2 | 80.6 |
| qwen3.5-122b-thinking | hard_018 | 1 | 119.2 | 119.8 |
| qwen3.5-122b-thinking | hard_019 | 1 | 77.7 | 77.8 |
| qwen3.5-122b-thinking | hard_020 | 1 | 66.8 | 66.8 |
