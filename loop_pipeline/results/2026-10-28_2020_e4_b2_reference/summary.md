# Experiment 2026-10-28_2020_e4_b2_reference

- **started**: 2026-10-28T20:20:29+01:00
- **wall-clock seconds**: 3784.8
- **finished**: 2026-10-28T21:23:33+01:00
- **max_rounds**: 1
- **temperature**: 0.7
- **precheck**: False
- **case_ids**: ['easy_009', 'easy_010', 'easy_005', 'easy_020', 'medium_009', 'medium_010', 'medium_016', 'medium_020', 'hard_016', 'hard_018', 'hard_019', 'hard_020']

## 1. Outcome per case (rN = rounds used)

| model | easy_005 (unsolv) | easy_009 (solv) | easy_010 (solv) | easy_020 (unsolv) | medium_009 (solv) | medium_010 (solv) | medium_016 (unsolv) | medium_020 (unsolv) | hard_016 (solv) | hard_018 (solv) | hard_019 (unsolv) | hard_020 (unsolv) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.5-122b-thinking | LLM timeout (r1) | solved (r1) | solved (r1) | UNSOLVABLE ok (r1) | solved (r1) | failed (r1) | UNSOLVABLE ok (r1) | UNSOLVABLE ok (r1) | solved (r1) | failed (r1) | UNSOLVABLE ok (r1) | UNSOLVABLE ok (r1) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.5-122b-thinking | 4/6 | 2 | 4 | 1.0 | 5/6 | 0 | 11/11 | 76617 | 9366 | 1760 | 1757 | 146.4 | 146.4 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| qwen3.5-122b-thinking | easy_005 | None | - |
| qwen3.5-122b-thinking | easy_009 | 0 | - |
| qwen3.5-122b-thinking | easy_010 | 0 | - |
| qwen3.5-122b-thinking | easy_020 | UNSOLVABLE | - |
| qwen3.5-122b-thinking | medium_009 | 0 | - |
| qwen3.5-122b-thinking | medium_010 | 13 | Given facts x13 |
| qwen3.5-122b-thinking | medium_016 | UNSOLVABLE | - |
| qwen3.5-122b-thinking | medium_020 | UNSOLVABLE | - |
| qwen3.5-122b-thinking | hard_016 | 0 | - |
| qwen3.5-122b-thinking | hard_018 | 1 | Given facts x1 |
| qwen3.5-122b-thinking | hard_019 | UNSOLVABLE | - |
| qwen3.5-122b-thinking | hard_020 | UNSOLVABLE | - |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| qwen3.5-122b-thinking | easy_005 | 1 | - | - | - | - | - | - | 900.1 |
| qwen3.5-122b-thinking | easy_009 | 1 | 1 | 0 | - | - | 2054 | 1143 | 9.8 |
| qwen3.5-122b-thinking | easy_010 | 1 | 1 | 0 | - | - | 2061 | 3895 | 32.8 |
| qwen3.5-122b-thinking | easy_020 | 1 | 1 | UNSOLVABLE | - | - | 2067 | 1334 | 15.2 |
| qwen3.5-122b-thinking | medium_009 | 1 | 1 | 0 | - | - | 2445 | 9314 | 106.2 |
| qwen3.5-122b-thinking | medium_010 | 1 | 1 | 13 | - | - | 2420 | 9772 | 114.9 |
| qwen3.5-122b-thinking | medium_016 | 1 | 1 | UNSOLVABLE | - | - | 2464 | 6052 | 73.0 |
| qwen3.5-122b-thinking | medium_020 | 1 | 1 | UNSOLVABLE | - | - | 2447 | 6520 | 80.2 |
| qwen3.5-122b-thinking | hard_016 | 1 | 1 | 0 | - | - | 2580 | 11873 | 148.3 |
| qwen3.5-122b-thinking | hard_018 | 1 | 1 | 1 | - | - | 2643 | 10544 | 139.8 |
| qwen3.5-122b-thinking | hard_019 | 1 | 1 | UNSOLVABLE | - | - | 2592 | 7720 | 65.1 |
| qwen3.5-122b-thinking | hard_020 | 1 | 1 | UNSOLVABLE | - | - | 2633 | 8450 | 71.4 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| qwen3.5-122b-thinking | easy_005 | 1 | 900.1 | 900.1 |
| qwen3.5-122b-thinking | easy_009 | 1 | 9.8 | 10.1 |
| qwen3.5-122b-thinking | easy_010 | 1 | 32.8 | 33.4 |
| qwen3.5-122b-thinking | easy_020 | 1 | 15.2 | 15.2 |
| qwen3.5-122b-thinking | medium_009 | 1 | 106.2 | 106.7 |
| qwen3.5-122b-thinking | medium_010 | 1 | 114.9 | 115.2 |
| qwen3.5-122b-thinking | medium_016 | 1 | 73.0 | 73.0 |
| qwen3.5-122b-thinking | medium_020 | 1 | 80.2 | 80.2 |
| qwen3.5-122b-thinking | hard_016 | 1 | 148.3 | 148.6 |
| qwen3.5-122b-thinking | hard_018 | 1 | 139.8 | 140.7 |
| qwen3.5-122b-thinking | hard_019 | 1 | 65.1 | 65.1 |
| qwen3.5-122b-thinking | hard_020 | 1 | 71.4 | 71.5 |
