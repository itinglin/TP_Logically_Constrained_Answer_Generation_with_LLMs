# Experiment 2026-11-07_1714_raw_qwen3_6-36b-thinking

- **started**: 2026-11-07T17:14:01+03:00
- **wall-clock seconds**: 287.1
- **finished**: 2026-11-07T17:18:48+03:00
- **max_rounds**: 5
- **temperature**: 0.7
- **feedback_mode**: minimal
- **precheck**: False
- **prompt_version**: final_answer_v1
- **case_ids**: ['easy_001', 'easy_002', 'easy_003', 'hard_001', 'hard_002', 'hard_003', 'hard_004', 'medium_001', 'medium_002', 'medium_004']

## 1. Outcome per case (rN = rounds used)

| model | easy_001 (solv) | easy_002 (unsolv) | easy_003 (solv) | medium_001 (solv) | medium_002 (solv) | medium_004 (unsolv) | hard_001 (solv) | hard_002 (unsolv) | hard_003 (solv) | hard_004 (solv) |
|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-27b | solved (r1) | UNSOLVABLE ok (r2) | solved (r2) | solved (r1) | solved (r1) | UNSOLVABLE ok (r2) | failed (r5) | UNSOLVABLE ok (r2) | solved (r1) | solved (r1) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-27b | 6/7 | 1 | 5 | 1.2 | 3/3 | 0 | 18/18 | 82501 | 12151 | 287 | 267 | 26.7 | 14.8 |

### Answer format and UNSOLVABLE confirmations

| model | rounds with final answer format | UNSOLVABLE confirmations asked | UNSOLVABLE withdrawn | withdrawn, then solved |
|---|---|---|---|---|
| qwen3.8-27b | 18/18 | 4 | 1 | 0 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| qwen3.8-27b | easy_001 | 0 | - |
| qwen3.8-27b | easy_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-27b | easy_003 | 3 -> 0 (-2/+0) | Rule 3 x3 |
| qwen3.8-27b | medium_001 | 0 | - |
| qwen3.8-27b | medium_002 | 0 | - |
| qwen3.8-27b | medium_004 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-27b | hard_001 | 24 -> UNSOLVABLE? (-13/+0) -> 24 (-0/+13) -> 24 (-0/+0) -> 24 (-0/+0) | Book Consistency x48, Topic Hierarchy Consistency x48 |
| qwen3.8-27b | hard_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-27b | hard_003 | 0 | - |
| qwen3.8-27b | hard_004 | 0 | - |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-27b | easy_001 | 1 | 1 | 0 | - | - | 2170 | 1557 | 5.5 |
| qwen3.8-27b | easy_002 | 1 | 1 | UNSOLVABLE? | - | - | 2176 | 4097 | 15.1 |
| qwen3.8-27b | easy_002 | 2 | 1 | UNSOLVABLE | none | none | 6334 | 2356 | 9.9 |
| qwen3.8-27b | easy_003 | 1 | 1 | 3 | - | - | 2162 | 235 | 0.9 |
| qwen3.8-27b | easy_003 | 2 | 1 | 0 | Rule 3 @ S2, Rule 3 @ S3 | none | 2468 | 571 | 1.8 |
| qwen3.8-27b | medium_001 | 1 | 1 | 0 | - | - | 2555 | 4589 | 13.4 |
| qwen3.8-27b | medium_002 | 1 | 1 | 0 | - | - | 2553 | 5025 | 15.1 |
| qwen3.8-27b | medium_004 | 1 | 1 | UNSOLVABLE? | - | - | 2557 | 1938 | 6.3 |
| qwen3.8-27b | medium_004 | 2 | 1 | UNSOLVABLE | none | none | 4556 | 372 | 1.2 |
| qwen3.8-27b | hard_001 | 1 | 1 | 24 | - | - | 2729 | 10213 | 32.3 |
| qwen3.8-27b | hard_001 | 2 | 1 | UNSOLVABLE? | Book Consistency @ B1, Book Consistency @ B10, Book Consistency @ B11, Book Consistency @ B12 (+9 more) | none | 13013 | 7176 | 24.0 |
| qwen3.8-27b | hard_001 | 3 | 1 | 24 | none | Book Consistency @ B1, Book Consistency @ B10, Book Consistency @ B11, Book Consistency @ B12 (+9 more) | 20250 | 5153 | 15.2 |
| qwen3.8-27b | hard_001 | 4 | 1 | 24 | none | none | 25474 | 1518 | 4.0 |
| qwen3.8-27b | hard_001 | 5 | 1 | 24 | none | none | 27063 | 2727 | 9.2 |
| qwen3.8-27b | hard_002 | 1 | 1 | UNSOLVABLE? | - | - | 2706 | 9292 | 31.5 |
| qwen3.8-27b | hard_002 | 2 | 1 | UNSOLVABLE | none | none | 12059 | 12067 | 41.2 |
| qwen3.8-27b | hard_003 | 1 | 1 | 0 | - | - | 2707 | 6179 | 17.9 |
| qwen3.8-27b | hard_004 | 1 | 1 | 0 | - | - | 2691 | 7436 | 22.1 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| qwen3.8-27b | easy_001 | 1 | 5.5 | 6.9 |
| qwen3.8-27b | easy_002 | 2 | 25.0 | 25.0 |
| qwen3.8-27b | easy_003 | 2 | 2.7 | 5.0 |
| qwen3.8-27b | medium_001 | 1 | 13.4 | 15.1 |
| qwen3.8-27b | medium_002 | 1 | 15.1 | 17.1 |
| qwen3.8-27b | medium_004 | 2 | 7.5 | 7.5 |
| qwen3.8-27b | hard_001 | 5 | 84.7 | 93.5 |
| qwen3.8-27b | hard_002 | 2 | 72.8 | 72.8 |
| qwen3.8-27b | hard_003 | 1 | 17.9 | 20.0 |
| qwen3.8-27b | hard_004 | 1 | 22.1 | 24.2 |
