# Experiment 2026-11-07_2330_feedback_ablation_xi_hard5v2_detailed_rep01_20261107T222948Z_6cc25362

- **note**: Xi additional Hard-5 v2; repetition 1/1; study 20261107T222948Z_6cc25362; preserve original complete v1 batch separately
- **wall-clock seconds**: 327.4
- **started**: 2026-11-07T23:30:15+01:00
- **finished**: 2026-11-07T23:35:42+01:00
- **max_rounds**: 3
- **temperature**: 0.7
- **feedback_mode**: detailed
- **precheck**: False
- **prompt_version**: final_answer_v1
- **case_ids**: ['hard_009', 'hard_010', 'hard_014', 'hard_016', 'hard_017']

## 1. Outcome per case (rN = rounds used)

| model | hard_009 (unsolv) | hard_010 (unsolv) | hard_014 (solv) | hard_016 (solv) | hard_017 (solv) |
|---|---|---|---|---|---|
| gemma4-12b | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r2) | solved (r2) | solved (r1) | solved (r2) |
| qwen3.5-122b | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r2) | solved (r2) | solved (r2) | solved (r1) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| gemma4-12b | 3/3 | 0 | 1 | 1.7 | 2/2 | 0 | 9/9 | 10432 | 4521 | 127 | 115 | 23.0 | 12.8 |
| qwen3.5-122b | 3/3 | 0 | 1 | 1.7 | 2/2 | 0 | 9/9 | 27364 | 7585 | 327 | 316 | 63.3 | 35.1 |

### Answer format and UNSOLVABLE confirmations

| model | rounds with final answer format | UNSOLVABLE confirmations asked | UNSOLVABLE withdrawn | withdrawn, then solved |
|---|---|---|---|---|
| gemma4-12b | 9/9 | 2 | 0 | 0 |
| qwen3.5-122b | 9/9 | 2 | 0 | 0 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| gemma4-12b | hard_009 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| gemma4-12b | hard_010 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| gemma4-12b | hard_014 | 3 -> 0 (-2/+0) | Rule 7 x2, Topic Hierarchy Consistency x1 |
| gemma4-12b | hard_016 | 0 | - |
| gemma4-12b | hard_017 | 2 -> 0 (-1/+0) | Topic Hierarchy Consistency x2 |
| qwen3.5-122b | hard_009 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.5-122b | hard_010 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.5-122b | hard_014 | 1 -> 0 (-1/+0) | Rule 4 x1 |
| qwen3.5-122b | hard_016 | 3 -> 0 (-1/+0) | Topic Hierarchy Consistency x3 |
| qwen3.5-122b | hard_017 | 0 | - |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| gemma4-12b | hard_009 | 1 | 1 | UNSOLVABLE? | - | - | 2714 | 508 | 5.5 |
| gemma4-12b | hard_009 | 2 | 1 | UNSOLVABLE | none | none | 3279 | 365 | 4.0 |
| gemma4-12b | hard_010 | 1 | 1 | UNSOLVABLE? | - | - | 2731 | 995 | 11.2 |
| gemma4-12b | hard_010 | 2 | 1 | UNSOLVABLE | none | none | 3783 | 438 | 4.8 |
| gemma4-12b | hard_014 | 1 | 1 | 3 | - | - | 2732 | 1861 | 19.8 |
| gemma4-12b | hard_014 | 2 | 1 | 0 | Rule 7 @ S4, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 4818 | 1695 | 19.1 |
| gemma4-12b | hard_016 | 1 | 1 | 0 | - | - | 2675 | 1540 | 17.6 |
| gemma4-12b | hard_017 | 1 | 1 | 2 | - | - | 2712 | 1915 | 20.8 |
| gemma4-12b | hard_017 | 2 | 1 | 0 | Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 4810 | 1115 | 12.2 |
| qwen3.5-122b | hard_009 | 1 | 1 | UNSOLVABLE? | - | - | 2730 | 908 | 10.8 |
| qwen3.5-122b | hard_009 | 2 | 1 | UNSOLVABLE | none | none | 3695 | 284 | 4.0 |
| qwen3.5-122b | hard_010 | 1 | 1 | UNSOLVABLE? | - | - | 2742 | 1768 | 19.9 |
| qwen3.5-122b | hard_010 | 2 | 1 | UNSOLVABLE | none | none | 4566 | 770 | 9.0 |
| qwen3.5-122b | hard_014 | 1 | 1 | 1 | - | - | 2749 | 7700 | 86.4 |
| qwen3.5-122b | hard_014 | 2 | 1 | 0 | Rule 4 @ S6 | none | 10556 | 1696 | 20.0 |
| qwen3.5-122b | hard_016 | 1 | 1 | 3 | - | - | 2696 | 5509 | 65.4 |
| qwen3.5-122b | hard_016 | 2 | 1 | 0 | Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 8439 | 1301 | 15.6 |
| qwen3.5-122b | hard_017 | 1 | 1 | 0 | - | - | 2724 | 7428 | 85.3 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| gemma4-12b | hard_009 | 2 | 9.5 | 9.6 |
| gemma4-12b | hard_010 | 2 | 16.0 | 16.0 |
| gemma4-12b | hard_014 | 2 | 38.8 | 43.7 |
| gemma4-12b | hard_016 | 1 | 17.6 | 19.6 |
| gemma4-12b | hard_017 | 2 | 33.0 | 37.9 |
| qwen3.5-122b | hard_009 | 2 | 14.7 | 14.8 |
| qwen3.5-122b | hard_010 | 2 | 28.9 | 28.9 |
| qwen3.5-122b | hard_014 | 2 | 106.4 | 111.1 |
| qwen3.5-122b | hard_016 | 2 | 81.0 | 85.0 |
| qwen3.5-122b | hard_017 | 1 | 85.3 | 87.6 |
