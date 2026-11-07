# Experiment 2026-11-07_1719_raw_qwen3_6-36b-thinking

- **started**: 2026-11-07T17:19:01+03:00
- **wall-clock seconds**: 275.2
- **finished**: 2026-11-07T17:23:36+03:00
- **max_rounds**: 5
- **temperature**: 0.7
- **feedback_mode**: minimal
- **precheck**: False
- **prompt_version**: final_answer_v1
- **case_ids**: ['easy_001', 'easy_002', 'easy_003', 'hard_001', 'hard_002', 'hard_003', 'hard_004', 'medium_001', 'medium_002', 'medium_004']

## 1. Outcome per case (rN = rounds used)

| model | easy_001 (solv) | easy_002 (unsolv) | easy_003 (solv) | medium_001 (solv) | medium_002 (solv) | medium_004 (unsolv) | hard_001 (solv) | hard_002 (unsolv) | hard_003 (solv) | hard_004 (solv) |
|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-27b | solved (r1) | UNSOLVABLE ok (r4) | solved (r1) | solved (r1) | solved (r1) | failed (r5) | failed (r5) | UNSOLVABLE ok (r4) | solved (r1) | UNSOLVABLE wrong (r4) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-27b | 5/7 | 2 | 5 | 1.0 | 2/3 | 1 | 19/27 | 76832 | 10056 | 275 | 255 | 25.5 | 9.4 |

### Answer format and UNSOLVABLE confirmations

| model | rounds with final answer format | UNSOLVABLE confirmations asked | UNSOLVABLE withdrawn | withdrawn, then solved |
|---|---|---|---|---|
| qwen3.8-27b | 19/27 | 4 | 1 | 0 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| qwen3.8-27b | easy_001 | 0 | - |
| qwen3.8-27b | easy_002 | 15 -> 13 (-2/+0) -> UNSOLVABLE? (-9/+0) -> UNSOLVABLE (-0/+0) | Book Consistency x16, Rule 3 x12 |
| qwen3.8-27b | easy_003 | 0 | - |
| qwen3.8-27b | medium_001 | 0 | - |
| qwen3.8-27b | medium_002 | 0 | - |
| qwen3.8-27b | medium_004 | 2 -> 1 (-2/+1) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x4, Book Consistency x1, Shelf Consistency x1 |
| qwen3.8-27b | hard_001 | 16 -> 1 (-14/+1) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Rule 2 x12, Turtle syntax x4, Book Consistency x2 |
| qwen3.8-27b | hard_002 | UNSOLVABLE? -> 1 (-0/+1) -> UNSOLVABLE? (-1/+0) -> UNSOLVABLE (-0/+0) | Rule 4 x1 |
| qwen3.8-27b | hard_003 | 0 | - |
| qwen3.8-27b | hard_004 | 24 -> 24 (-0/+0) -> UNSOLVABLE? (-13/+0) -> UNSOLVABLE (-0/+0) | Topic Hierarchy Consistency x24, Book Consistency x22, Rule 4 x2 |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-27b | easy_001 | 1 | 1 | 0 | - | - | 2170 | 1541 | 4.8 |
| qwen3.8-27b | easy_002 | 1 | 1 | 15 | - | - | 2176 | 311 | 1.0 |
| qwen3.8-27b | easy_002 | 2 | 1 | 13 | Rule 3 @ S2, Rule 3 @ S3 | none | 2558 | 303 | 1.1 |
| qwen3.8-27b | easy_002 | 3 | 1 | UNSOLVABLE? | Book Consistency @ B1, Book Consistency @ B2, Book Consistency @ B3, Book Consistency @ B4 (+5 more) | none | 2932 | 1170 | 4.5 |
| qwen3.8-27b | easy_002 | 4 | 1 | UNSOLVABLE | none | none | 4163 | 1970 | 7.5 |
| qwen3.8-27b | easy_003 | 1 | 1 | 0 | - | - | 2162 | 2759 | 9.3 |
| qwen3.8-27b | medium_001 | 1 | 1 | 0 | - | - | 2555 | 3478 | 10.5 |
| qwen3.8-27b | medium_002 | 1 | 1 | 0 | - | - | 2553 | 5646 | 17.1 |
| qwen3.8-27b | medium_004 | 1 | 1 | 2 | - | - | 2557 | 2771 | 8.8 |
| qwen3.8-27b | medium_004 | 2 | 0 | 1 | Book Consistency @ http://example.org/problem#BookPresenceCheck, Shelf Consistency @ http://example.org/problem#ShelfPresenceCheck | Turtle syntax @ - | 5399 | 544 | 2.0 |
| qwen3.8-27b | medium_004 | 3 | 0 | 1 | none | none | 6060 | 540 | 1.4 |
| qwen3.8-27b | medium_004 | 4 | 0 | 1 | none | none | 6717 | 545 | 1.4 |
| qwen3.8-27b | medium_004 | 5 | 0 | 1 | none | none | 7379 | 3519 | 7.7 |
| qwen3.8-27b | hard_001 | 1 | 1 | 16 | - | - | 2729 | 12023 | 38.8 |
| qwen3.8-27b | hard_001 | 2 | 0 | 1 | Book Consistency @ http://example.org/problem#BookPresenceCheck, Rule 2 @ Book1, Rule 2 @ Book10, Rule 2 @ Book11 (+10 more) | Turtle syntax @ - | 14823 | 3447 | 13.2 |
| qwen3.8-27b | hard_001 | 3 | 0 | 1 | none | none | 18387 | 1936 | 7.6 |
| qwen3.8-27b | hard_001 | 4 | 0 | 1 | none | none | 20440 | 2186 | 8.8 |
| qwen3.8-27b | hard_001 | 5 | 0 | 1 | none | none | 22743 | 2025 | 6.6 |
| qwen3.8-27b | hard_002 | 1 | 1 | UNSOLVABLE? | - | - | 2706 | 9996 | 30.8 |
| qwen3.8-27b | hard_002 | 2 | 1 | 1 | none | Rule 4 @ S2 | 12763 | 1053 | 3.3 |
| qwen3.8-27b | hard_002 | 3 | 1 | UNSOLVABLE? | Rule 4 @ S2 | none | 13887 | 4254 | 17.5 |
| qwen3.8-27b | hard_002 | 4 | 1 | UNSOLVABLE | none | none | 18202 | 5947 | 22.9 |
| qwen3.8-27b | hard_003 | 1 | 1 | 0 | - | - | 2707 | 5599 | 17.1 |
| qwen3.8-27b | hard_004 | 1 | 1 | 24 | - | - | 2691 | 723 | 1.8 |
| qwen3.8-27b | hard_004 | 2 | 1 | 24 | none | none | 3485 | 723 | 1.8 |
| qwen3.8-27b | hard_004 | 3 | 1 | UNSOLVABLE? | Book Consistency @ B1, Book Consistency @ B10, Book Consistency @ B11, Book Consistency @ B2 (+9 more) | none | 4279 | 1121 | 4.5 |
| qwen3.8-27b | hard_004 | 4 | 1 | UNSOLVABLE | none | none | 5461 | 702 | 3.0 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| qwen3.8-27b | easy_001 | 1 | 4.8 | 6.2 |
| qwen3.8-27b | easy_002 | 4 | 14.0 | 16.9 |
| qwen3.8-27b | easy_003 | 1 | 9.3 | 10.5 |
| qwen3.8-27b | medium_001 | 1 | 10.5 | 12.2 |
| qwen3.8-27b | medium_002 | 1 | 17.1 | 18.8 |
| qwen3.8-27b | medium_004 | 5 | 21.4 | 22.8 |
| qwen3.8-27b | hard_001 | 5 | 75.0 | 77.3 |
| qwen3.8-27b | hard_002 | 4 | 74.4 | 76.4 |
| qwen3.8-27b | hard_003 | 1 | 17.1 | 19.2 |
| qwen3.8-27b | hard_004 | 4 | 11.1 | 15.0 |
