# Experiment 2026-11-08_2205_hard_repeat_07_run3

- **note**: Hard repeat T=0.7 run 3 of 5
- **wall-clock seconds**: 1372.7
- **started**: 2026-11-08T22:05:48+01:00
- **finished**: 2026-11-08T22:28:41+01:00
- **max_rounds**: 5
- **temperature**: 0.7
- **feedback_mode**: detailed
- **precheck**: False
- **case_ids**: ['hard_001', 'hard_002', 'hard_003', 'hard_004']

## 1. Outcome per case (rN = rounds used)

| model | hard_001 (solv) | hard_002 (unsolv) | hard_003 (solv) | hard_004 (solv) |
|---|---|---|---|---|
| qwen3.8-flash-next | failed (r5) | failed (r5) | failed (r5) | failed (r5) |
| qwen3.6-36b | failed (r5) | UNSOLVABLE ok (r2) | failed (r5) | solved (r2) |
| minicpm5-2b | UNSOLVABLE wrong (r2) | UNSOLVABLE ok (r2) | solved (r3) | UNSOLVABLE wrong (r2) |
| ministral-3-14b | UNSOLVABLE wrong (r2) | UNSOLVABLE ok (r2) | UNSOLVABLE wrong (r5) | UNSOLVABLE wrong (r2) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-flash-next | 0/3 | 3 | 0 | - | 0/1 | 0 | 20/20 | 81920 | 7994 | 504 | 383 | 95.7 | 19.1 |
| qwen3.6-36b | 1/3 | 2 | 0 | 2.0 | 1/1 | 0 | 14/14 | 77407 | 20544 | 495 | 422 | 105.4 | 30.1 |
| minicpm5-2b | 1/3 | 2 | 0 | 3.0 | 1/1 | 2 | 8/9 | 69731 | 10539 | 230 | 224 | 56.0 | 24.9 |
| ministral-3-14b | 0/3 | 3 | 0 | - | 1/1 | 3 | 11/11 | 22890 | 8088 | 143 | 131 | 32.7 | 11.9 |

### Answer format and UNSOLVABLE confirmations

| model | rounds with final answer format | UNSOLVABLE confirmations asked | UNSOLVABLE withdrawn | withdrawn, then solved |
|---|---|---|---|---|
| qwen3.8-flash-next | 0/20 | 0 | 0 | 0 |
| qwen3.6-36b | 14/14 | 1 | 0 | 0 |
| minicpm5-2b | 9/9 | 4 | 1 | 1 |
| ministral-3-14b | 11/11 | 5 | 1 | 0 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| qwen3.8-flash-next | hard_001 | 8 -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) | Topic Hierarchy Consistency x30, Book Consistency x5, Shelf Consistency x5 |
| qwen3.8-flash-next | hard_002 | 8 -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) | Topic Hierarchy Consistency x30, Book Consistency x5, Shelf Consistency x5 |
| qwen3.8-flash-next | hard_003 | 8 -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) | Topic Hierarchy Consistency x30, Book Consistency x5, Shelf Consistency x5 |
| qwen3.8-flash-next | hard_004 | 8 -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) | Topic Hierarchy Consistency x30, Book Consistency x5, Shelf Consistency x5 |
| qwen3.6-36b | hard_001 | 15 -> 15 (-0/+0) -> 15 (-0/+0) -> 15 (-0/+0) -> 15 (-0/+0) | Rule 3 x45, Topic Hierarchy Consistency x30 |
| qwen3.6-36b | hard_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.6-36b | hard_003 | 11 -> 11 (-0/+0) -> 13 (-0/+0) -> 11 (-1/+0) -> 11 (-0/+1) | Topic Hierarchy Consistency x30, Rule 3 x27 |
| qwen3.6-36b | hard_004 | 10 -> 0 (-3/+0) | Topic Hierarchy Consistency x6, Rule 3 x4 |
| minicpm5-2b | hard_001 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| minicpm5-2b | hard_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| minicpm5-2b | hard_003 | UNSOLVABLE? -> 1 (-0/+1) -> 0 (-1/+0) | Turtle syntax x1 |
| minicpm5-2b | hard_004 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | hard_001 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | hard_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | hard_003 | 4 -> UNSOLVABLE? (-2/+0) -> 1 (-0/+1) -> UNSOLVABLE? (-1/+0) -> UNSOLVABLE (-0/+0) | Topic Hierarchy Consistency x3, Rule 2 x1, Rule 4 x1 |
| ministral-3-14b | hard_004 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-flash-next | hard_001 | 1 | 1 | 8 | - | - | 2765 | 4096 | 19.3 |
| qwen3.8-flash-next | hard_001 | 2 | 1 | 8 | none | none | 3344 | 4096 | 17.9 |
| qwen3.8-flash-next | hard_001 | 3 | 1 | 8 | none | none | 3923 | 4096 | 19.2 |
| qwen3.8-flash-next | hard_001 | 4 | 1 | 8 | none | none | 4502 | 4096 | 19.8 |
| qwen3.8-flash-next | hard_001 | 5 | 1 | 8 | none | none | 5081 | 4096 | 19.9 |
| qwen3.8-flash-next | hard_002 | 1 | 1 | 8 | - | - | 2742 | 4096 | 20.2 |
| qwen3.8-flash-next | hard_002 | 2 | 1 | 8 | none | none | 3317 | 4096 | 20.0 |
| qwen3.8-flash-next | hard_002 | 3 | 1 | 8 | none | none | 3892 | 4096 | 20.3 |
| qwen3.8-flash-next | hard_002 | 4 | 1 | 8 | none | none | 4467 | 4096 | 20.9 |
| qwen3.8-flash-next | hard_002 | 5 | 1 | 8 | none | none | 5042 | 4096 | 20.1 |
| qwen3.8-flash-next | hard_003 | 1 | 1 | 8 | - | - | 2743 | 4096 | 18.7 |
| qwen3.8-flash-next | hard_003 | 2 | 1 | 8 | none | none | 3321 | 4096 | 18.7 |
| qwen3.8-flash-next | hard_003 | 3 | 1 | 8 | none | none | 3899 | 4096 | 18.0 |
| qwen3.8-flash-next | hard_003 | 4 | 1 | 8 | none | none | 4477 | 4096 | 18.5 |
| qwen3.8-flash-next | hard_003 | 5 | 1 | 8 | none | none | 5055 | 4096 | 18.1 |
| qwen3.8-flash-next | hard_004 | 1 | 1 | 8 | - | - | 2727 | 4096 | 19.0 |
| qwen3.8-flash-next | hard_004 | 2 | 1 | 8 | none | none | 3302 | 4096 | 18.4 |
| qwen3.8-flash-next | hard_004 | 3 | 1 | 8 | none | none | 3877 | 4096 | 18.7 |
| qwen3.8-flash-next | hard_004 | 4 | 1 | 8 | none | none | 4452 | 4096 | 18.8 |
| qwen3.8-flash-next | hard_004 | 5 | 1 | 8 | none | none | 5027 | 4096 | 18.5 |
| qwen3.6-36b | hard_001 | 1 | 1 | 15 | - | - | 2729 | 11835 | 62.3 |
| qwen3.6-36b | hard_001 | 2 | 1 | 15 | none | none | 15413 | 6426 | 37.7 |
| qwen3.6-36b | hard_001 | 3 | 1 | 15 | none | none | 22688 | 2301 | 13.0 |
| qwen3.6-36b | hard_001 | 4 | 1 | 15 | none | none | 25838 | 4409 | 24.7 |
| qwen3.6-36b | hard_001 | 5 | 1 | 15 | none | none | 31096 | 3925 | 22.5 |
| qwen3.6-36b | hard_002 | 1 | 1 | UNSOLVABLE? | - | - | 2706 | 10266 | 54.0 |
| qwen3.6-36b | hard_002 | 2 | 1 | UNSOLVABLE | none | none | 13028 | 4038 | 21.9 |
| qwen3.6-36b | hard_003 | 1 | 1 | 11 | - | - | 2707 | 9805 | 51.4 |
| qwen3.6-36b | hard_003 | 2 | 1 | 11 | none | none | 13166 | 4576 | 24.9 |
| qwen3.6-36b | hard_003 | 3 | 1 | 13 | none | none | 18396 | 4609 | 25.4 |
| qwen3.6-36b | hard_003 | 4 | 1 | 11 | Rule 3 @ S1 | none | 23760 | 4822 | 26.9 |
| qwen3.6-36b | hard_003 | 5 | 1 | 11 | none | Rule 3 @ S1 | 29233 | 4627 | 26.2 |
| qwen3.6-36b | hard_004 | 1 | 1 | 10 | - | - | 2691 | 3468 | 18.3 |
| qwen3.6-36b | hard_004 | 2 | 1 | 0 | Rule 3 @ S1, Rule 3 @ S3, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 6752 | 2300 | 12.4 |
| minicpm5-2b | hard_001 | 1 | 1 | UNSOLVABLE? | - | - | 2653 | 5440 | 17.5 |
| minicpm5-2b | hard_001 | 2 | 1 | UNSOLVABLE | none | none | 2903 | 2886 | 9.2 |
| minicpm5-2b | hard_002 | 1 | 1 | UNSOLVABLE? | - | - | 2634 | 11361 | 36.5 |
| minicpm5-2b | hard_002 | 2 | 1 | UNSOLVABLE | none | none | 2702 | 2687 | 8.6 |
| minicpm5-2b | hard_003 | 1 | 1 | UNSOLVABLE? | - | - | 2629 | 9901 | 31.9 |
| minicpm5-2b | hard_003 | 2 | 0 | 1 | none | Turtle syntax @ - | 2697 | 11110 | 35.7 |
| minicpm5-2b | hard_003 | 3 | 1 | 0 | Turtle syntax @ - | none | 3601 | 6070 | 19.5 |
| minicpm5-2b | hard_004 | 1 | 1 | UNSOLVABLE? | - | - | 2618 | 10019 | 32.1 |
| minicpm5-2b | hard_004 | 2 | 1 | UNSOLVABLE | none | none | 2686 | 10257 | 32.9 |
| ministral-3-14b | hard_001 | 1 | 1 | UNSOLVABLE? | - | - | 2644 | 1476 | 8.4 |
| ministral-3-14b | hard_001 | 2 | 1 | UNSOLVABLE | none | none | 4172 | 1627 | 9.1 |
| ministral-3-14b | hard_002 | 1 | 1 | UNSOLVABLE? | - | - | 2619 | 1924 | 10.8 |
| ministral-3-14b | hard_002 | 2 | 1 | UNSOLVABLE | none | none | 4595 | 1620 | 9.2 |
| ministral-3-14b | hard_003 | 1 | 1 | 4 | - | - | 2620 | 3130 | 17.4 |
| ministral-3-14b | hard_003 | 2 | 1 | UNSOLVABLE? | Rule 2 @ B10, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 6000 | 3719 | 21.3 |
| ministral-3-14b | hard_003 | 3 | 1 | 1 | none | Rule 4 @ S6 | 9771 | 1717 | 10.1 |
| ministral-3-14b | hard_003 | 4 | 1 | UNSOLVABLE? | Rule 4 @ S6 | none | 11588 | 3464 | 20.6 |
| ministral-3-14b | hard_003 | 5 | 1 | UNSOLVABLE | none | none | 15104 | 1221 | 7.3 |
| ministral-3-14b | hard_004 | 1 | 1 | UNSOLVABLE? | - | - | 2604 | 1701 | 9.4 |
| ministral-3-14b | hard_004 | 2 | 1 | UNSOLVABLE | none | none | 4357 | 1291 | 7.2 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| qwen3.8-flash-next | hard_001 | 5 | 96.1 | 123.0 |
| qwen3.8-flash-next | hard_002 | 5 | 101.4 | 137.9 |
| qwen3.8-flash-next | hard_003 | 5 | 92.0 | 122.5 |
| qwen3.8-flash-next | hard_004 | 5 | 93.3 | 120.5 |
| qwen3.6-36b | hard_001 | 5 | 160.2 | 191.4 |
| qwen3.6-36b | hard_002 | 2 | 75.9 | 75.9 |
| qwen3.6-36b | hard_003 | 5 | 154.8 | 184.7 |
| qwen3.6-36b | hard_004 | 2 | 30.7 | 43.1 |
| minicpm5-2b | hard_001 | 2 | 26.7 | 26.7 |
| minicpm5-2b | hard_002 | 2 | 45.1 | 45.1 |
| minicpm5-2b | hard_003 | 3 | 87.1 | 93.0 |
| minicpm5-2b | hard_004 | 2 | 65.0 | 65.0 |
| ministral-3-14b | hard_001 | 2 | 17.5 | 17.6 |
| ministral-3-14b | hard_002 | 2 | 20.0 | 20.0 |
| ministral-3-14b | hard_003 | 5 | 76.7 | 88.7 |
| ministral-3-14b | hard_004 | 2 | 16.7 | 16.7 |
