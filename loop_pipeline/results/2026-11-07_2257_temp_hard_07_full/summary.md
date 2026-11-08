# Experiment 2026-11-07_2257_temp_hard_07_full

- **note**: Temp sensitivity hard-only T=0.7
- **wall-clock seconds**: 1250.6
- **started**: 2026-11-07T22:57:38+01:00
- **finished**: 2026-11-07T23:18:29+01:00
- **max_rounds**: 5
- **temperature**: 0.7
- **feedback_mode**: detailed
- **precheck**: False
- **case_ids**: ['hard_001', 'hard_002', 'hard_003', 'hard_004']

## 1. Outcome per case (rN = rounds used)

| model | hard_001 (solv) | hard_002 (unsolv) | hard_003 (solv) | hard_004 (solv) |
|---|---|---|---|---|
| qwen3.8-flash-next | failed (r5) | failed (r5) | failed (r5) | failed (r5) |
| qwen3.6-36b | solved (r2) | failed (r5) | solved (r2) | solved (r1) |
| minicpm5-2b | failed (r5) | UNSOLVABLE ok (r2) | solved (r3) | UNSOLVABLE wrong (r2) |
| ministral-3-14b | UNSOLVABLE wrong (r2) | UNSOLVABLE ok (r4) | solved (r1) | UNSOLVABLE wrong (r3) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-flash-next | 0/3 | 3 | 0 | - | 0/1 | 0 | 20/20 | 81920 | 7994 | 607 | 383 | 95.8 | 19.2 |
| qwen3.6-36b | 3/3 | 0 | 1 | 1.7 | 0/1 | 0 | 5/10 | 33628 | 11228 | 245 | 178 | 44.6 | 17.8 |
| minicpm5-2b | 1/3 | 2 | 0 | 3.0 | 1/1 | 1 | 6/12 | 75159 | 11447 | 270 | 243 | 60.7 | 20.2 |
| ministral-3-14b | 1/3 | 2 | 1 | 1.0 | 1/1 | 2 | 10/10 | 15745 | 6424 | 127 | 89 | 22.3 | 8.9 |

### Answer format and UNSOLVABLE confirmations

| model | rounds with final answer format | UNSOLVABLE confirmations asked | UNSOLVABLE withdrawn | withdrawn, then solved |
|---|---|---|---|---|
| qwen3.8-flash-next | 0/20 | 0 | 0 | 0 |
| qwen3.6-36b | 5/10 | 0 | 0 | 0 |
| minicpm5-2b | 12/12 | 2 | 0 | 0 |
| ministral-3-14b | 10/10 | 4 | 1 | 0 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| qwen3.8-flash-next | hard_001 | 8 -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) | Topic Hierarchy Consistency x30, Book Consistency x5, Shelf Consistency x5 |
| qwen3.8-flash-next | hard_002 | 8 -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) | Topic Hierarchy Consistency x30, Book Consistency x5, Shelf Consistency x5 |
| qwen3.8-flash-next | hard_003 | 8 -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) | Topic Hierarchy Consistency x30, Book Consistency x5, Shelf Consistency x5 |
| qwen3.8-flash-next | hard_004 | 8 -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) | Topic Hierarchy Consistency x30, Book Consistency x5, Shelf Consistency x5 |
| qwen3.6-36b | hard_001 | 1 -> 0 (-1/+0) | Topic Hierarchy Consistency x1 |
| qwen3.6-36b | hard_002 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x5 |
| qwen3.6-36b | hard_003 | 2 -> 0 (-1/+0) | Topic Hierarchy Consistency x2 |
| qwen3.6-36b | hard_004 | 0 | - |
| minicpm5-2b | hard_001 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x5 |
| minicpm5-2b | hard_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| minicpm5-2b | hard_003 | 1 -> 1 (-1/+1) -> 0 (-1/+0) | Turtle syntax x1, Topic Hierarchy Consistency x1 |
| minicpm5-2b | hard_004 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | hard_001 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | hard_002 | UNSOLVABLE? -> 15 (-0/+5) -> UNSOLVABLE? (-5/+0) -> UNSOLVABLE (-0/+0) | Rule 3 x9, Topic Hierarchy Consistency x3, Rule 7 x2 |
| ministral-3-14b | hard_003 | 0 | - |
| ministral-3-14b | hard_004 | 4 -> UNSOLVABLE? (-1/+0) -> UNSOLVABLE (-0/+0) | Topic Hierarchy Consistency x4 |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-flash-next | hard_001 | 1 | 1 | 8 | - | - | 2765 | 4096 | 19.6 |
| qwen3.8-flash-next | hard_001 | 2 | 1 | 8 | none | none | 3344 | 4096 | 20.1 |
| qwen3.8-flash-next | hard_001 | 3 | 1 | 8 | none | none | 3923 | 4096 | 19.6 |
| qwen3.8-flash-next | hard_001 | 4 | 1 | 8 | none | none | 4502 | 4096 | 17.7 |
| qwen3.8-flash-next | hard_001 | 5 | 1 | 8 | none | none | 5081 | 4096 | 19.8 |
| qwen3.8-flash-next | hard_002 | 1 | 1 | 8 | - | - | 2742 | 4096 | 20.6 |
| qwen3.8-flash-next | hard_002 | 2 | 1 | 8 | none | none | 3317 | 4096 | 20.2 |
| qwen3.8-flash-next | hard_002 | 3 | 1 | 8 | none | none | 3892 | 4096 | 20.3 |
| qwen3.8-flash-next | hard_002 | 4 | 1 | 8 | none | none | 4467 | 4096 | 20.2 |
| qwen3.8-flash-next | hard_002 | 5 | 1 | 8 | none | none | 5042 | 4096 | 19.3 |
| qwen3.8-flash-next | hard_003 | 1 | 1 | 8 | - | - | 2743 | 4096 | 18.1 |
| qwen3.8-flash-next | hard_003 | 2 | 1 | 8 | none | none | 3321 | 4096 | 18.8 |
| qwen3.8-flash-next | hard_003 | 3 | 1 | 8 | none | none | 3899 | 4096 | 18.7 |
| qwen3.8-flash-next | hard_003 | 4 | 1 | 8 | none | none | 4477 | 4096 | 18.4 |
| qwen3.8-flash-next | hard_003 | 5 | 1 | 8 | none | none | 5055 | 4096 | 18.0 |
| qwen3.8-flash-next | hard_004 | 1 | 1 | 8 | - | - | 2727 | 4096 | 18.2 |
| qwen3.8-flash-next | hard_004 | 2 | 1 | 8 | none | none | 3302 | 4096 | 19.5 |
| qwen3.8-flash-next | hard_004 | 3 | 1 | 8 | none | none | 3877 | 4096 | 19.3 |
| qwen3.8-flash-next | hard_004 | 4 | 1 | 8 | none | none | 4452 | 4096 | 18.4 |
| qwen3.8-flash-next | hard_004 | 5 | 1 | 8 | none | none | 5027 | 4096 | 18.3 |
| qwen3.6-36b | hard_001 | 1 | 1 | 1 | - | - | 2729 | 7409 | 38.9 |
| qwen3.6-36b | hard_001 | 2 | 1 | 0 | Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 10267 | 1963 | 10.8 |
| qwen3.6-36b | hard_002 | 1 | 0 | 1 | - | - | 2706 | 8844 | 46.5 |
| qwen3.6-36b | hard_002 | 2 | 0 | 1 | none | none | 11759 | 5 | 0.4 |
| qwen3.6-36b | hard_002 | 3 | 0 | 1 | none | none | 11958 | 5 | 0.2 |
| qwen3.6-36b | hard_002 | 4 | 0 | 1 | none | none | 12157 | 5 | 0.2 |
| qwen3.6-36b | hard_002 | 5 | 0 | 1 | none | none | 12356 | 5 | 0.2 |
| qwen3.6-36b | hard_003 | 1 | 1 | 2 | - | - | 2707 | 6436 | 33.7 |
| qwen3.6-36b | hard_003 | 2 | 1 | 0 | Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 9323 | 2547 | 13.8 |
| qwen3.6-36b | hard_004 | 1 | 1 | 0 | - | - | 2691 | 6409 | 33.7 |
| minicpm5-2b | hard_001 | 1 | 0 | 1 | - | - | 2653 | 8113 | 26.1 |
| minicpm5-2b | hard_001 | 2 | 0 | 1 | none | none | 5028 | 7683 | 24.9 |
| minicpm5-2b | hard_001 | 3 | 0 | 1 | none | none | 7353 | 5238 | 17.1 |
| minicpm5-2b | hard_001 | 4 | 0 | 1 | none | none | 9678 | 2178 | 7.2 |
| minicpm5-2b | hard_001 | 5 | 0 | 1 | none | none | 12003 | 2178 | 7.3 |
| minicpm5-2b | hard_002 | 1 | 1 | UNSOLVABLE? | - | - | 2634 | 10472 | 33.6 |
| minicpm5-2b | hard_002 | 2 | 1 | UNSOLVABLE | none | none | 2858 | 8910 | 28.9 |
| minicpm5-2b | hard_003 | 1 | 0 | 1 | - | - | 2629 | 8959 | 28.7 |
| minicpm5-2b | hard_003 | 2 | 1 | 1 | Turtle syntax @ - | Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | 4845 | 5871 | 18.9 |
| minicpm5-2b | hard_003 | 3 | 1 | 0 | Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 6993 | 2020 | 6.8 |
| minicpm5-2b | hard_004 | 1 | 1 | UNSOLVABLE? | - | - | 2618 | 6088 | 19.5 |
| minicpm5-2b | hard_004 | 2 | 1 | UNSOLVABLE | none | none | 2913 | 7449 | 23.9 |
| ministral-3-14b | hard_001 | 1 | 1 | UNSOLVABLE? | - | - | 2644 | 2509 | 14.2 |
| ministral-3-14b | hard_001 | 2 | 1 | UNSOLVABLE | none | none | 5205 | 911 | 5.2 |
| ministral-3-14b | hard_002 | 1 | 1 | UNSOLVABLE? | - | - | 2619 | 2763 | 15.3 |
| ministral-3-14b | hard_002 | 2 | 1 | 15 | none | Rule 3 @ S4, Rule 3 @ S5, Rule 4 @ S4, Rule 7 @ S5 (+1 more) | 5434 | 1169 | 6.6 |
| ministral-3-14b | hard_002 | 3 | 1 | UNSOLVABLE? | Rule 3 @ S4, Rule 3 @ S5, Rule 4 @ S4, Rule 7 @ S5 (+1 more) | none | 7404 | 1070 | 6.3 |
| ministral-3-14b | hard_002 | 4 | 1 | UNSOLVABLE | none | none | 8526 | 1660 | 9.6 |
| ministral-3-14b | hard_003 | 1 | 1 | 0 | - | - | 2620 | 2043 | 11.3 |
| ministral-3-14b | hard_004 | 1 | 1 | 4 | - | - | 2604 | 2217 | 12.4 |
| ministral-3-14b | hard_004 | 2 | 1 | UNSOLVABLE? | Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 5106 | 1180 | 6.8 |
| ministral-3-14b | hard_004 | 3 | 1 | UNSOLVABLE | none | none | 6338 | 223 | 1.3 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| qwen3.8-flash-next | hard_001 | 5 | 96.9 | 155.5 |
| qwen3.8-flash-next | hard_002 | 5 | 100.6 | 154.1 |
| qwen3.8-flash-next | hard_003 | 5 | 92.0 | 148.8 |
| qwen3.8-flash-next | hard_004 | 5 | 93.8 | 148.8 |
| qwen3.6-36b | hard_001 | 2 | 49.7 | 77.0 |
| qwen3.6-36b | hard_002 | 5 | 47.6 | 47.7 |
| qwen3.6-36b | hard_003 | 2 | 47.5 | 73.5 |
| qwen3.6-36b | hard_004 | 1 | 33.7 | 46.6 |
| minicpm5-2b | hard_001 | 5 | 82.7 | 82.9 |
| minicpm5-2b | hard_002 | 2 | 62.5 | 62.5 |
| minicpm5-2b | hard_003 | 3 | 54.4 | 81.3 |
| minicpm5-2b | hard_004 | 2 | 43.4 | 43.5 |
| ministral-3-14b | hard_001 | 2 | 19.3 | 19.4 |
| ministral-3-14b | hard_002 | 4 | 37.9 | 50.3 |
| ministral-3-14b | hard_003 | 1 | 11.3 | 24.8 |
| ministral-3-14b | hard_004 | 3 | 20.6 | 32.8 |
