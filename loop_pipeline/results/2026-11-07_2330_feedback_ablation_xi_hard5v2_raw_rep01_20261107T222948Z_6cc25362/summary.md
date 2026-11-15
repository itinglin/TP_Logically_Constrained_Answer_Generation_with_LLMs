# Experiment 2026-11-07_2330_feedback_ablation_xi_hard5v2_raw_rep01_20261107T222948Z_6cc25362

- **note**: Xi additional Hard-5 v2; repetition 1/1; study 20261107T222948Z_6cc25362; preserve original complete v1 batch separately
- **wall-clock seconds**: 649.1
- **started**: 2026-11-07T23:30:15+01:00
- **finished**: 2026-11-07T23:41:04+01:00
- **max_rounds**: 3
- **temperature**: 0.7
- **feedback_mode**: raw
- **precheck**: False
- **prompt_version**: final_answer_v1
- **case_ids**: ['hard_009', 'hard_010', 'hard_014', 'hard_016', 'hard_017']

## 1. Outcome per case (rN = rounds used)

| model | hard_009 (unsolv) | hard_010 (unsolv) | hard_014 (solv) | hard_016 (solv) | hard_017 (solv) |
|---|---|---|---|---|---|
| gemma4-12b | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r2) | solved (r2) | solved (r1) | solved (r2) |
| qwen3.5-122b | failed (r3) | UNSOLVABLE ok (r2) | solved (r1) | solved (r1) | solved (r2) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| gemma4-12b | 3/3 | 0 | 1 | 1.7 | 2/2 | 0 | 9/9 | 9637 | 4477 | 119 | 107 | 21.4 | 11.9 |
| qwen3.5-122b | 3/3 | 0 | 2 | 1.3 | 1/2 | 0 | 7/9 | 61041 | 12503 | 649 | 640 | 128.0 | 71.1 |

### Answer format and UNSOLVABLE confirmations

| model | rounds with final answer format | UNSOLVABLE confirmations asked | UNSOLVABLE withdrawn | withdrawn, then solved |
|---|---|---|---|---|
| gemma4-12b | 9/9 | 2 | 0 | 0 |
| qwen3.5-122b | 7/9 | 2 | 1 | 0 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| gemma4-12b | hard_009 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| gemma4-12b | hard_010 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| gemma4-12b | hard_014 | 1 -> 0 (-1/+0) | Topic Hierarchy Consistency x1 |
| gemma4-12b | hard_016 | 0 | - |
| gemma4-12b | hard_017 | 2 -> 0 (-1/+0) | Topic Hierarchy Consistency x2 |
| qwen3.5-122b | hard_009 | UNSOLVABLE? -> 1 (-0/+1) -> 1 (-0/+0) | Turtle syntax x2 |
| qwen3.5-122b | hard_010 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.5-122b | hard_014 | 0 | - |
| qwen3.5-122b | hard_016 | 0 | - |
| qwen3.5-122b | hard_017 | 2 -> 0 (-1/+0) | Topic Hierarchy Consistency x2 |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| gemma4-12b | hard_009 | 1 | 1 | UNSOLVABLE? | - | - | 2714 | 481 | 5.2 |
| gemma4-12b | hard_009 | 2 | 1 | UNSOLVABLE | none | none | 3252 | 409 | 4.5 |
| gemma4-12b | hard_010 | 1 | 1 | UNSOLVABLE? | - | - | 2731 | 811 | 9.2 |
| gemma4-12b | hard_010 | 2 | 1 | UNSOLVABLE | none | none | 3599 | 463 | 5.0 |
| gemma4-12b | hard_014 | 1 | 1 | 1 | - | - | 2732 | 1869 | 20.0 |
| gemma4-12b | hard_014 | 2 | 1 | 0 | Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 5024 | 1079 | 12.1 |
| gemma4-12b | hard_016 | 1 | 1 | 0 | - | - | 2675 | 1777 | 20.4 |
| gemma4-12b | hard_017 | 1 | 1 | 2 | - | - | 2712 | 1738 | 19.2 |
| gemma4-12b | hard_017 | 2 | 1 | 0 | Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 5216 | 1010 | 11.6 |
| qwen3.5-122b | hard_009 | 1 | 1 | UNSOLVABLE? | - | - | 2730 | 1077 | 12.8 |
| qwen3.5-122b | hard_009 | 2 | 0 | 1 | none | Turtle syntax @ - | 3863 | 16384 | 185.1 |
| qwen3.5-122b | hard_009 | 3 | 0 | 1 | none | none | 20439 | 16384 | 182.5 |
| qwen3.5-122b | hard_010 | 1 | 1 | UNSOLVABLE? | - | - | 2742 | 2249 | 21.9 |
| qwen3.5-122b | hard_010 | 2 | 1 | UNSOLVABLE | none | none | 5048 | 920 | 10.0 |
| qwen3.5-122b | hard_014 | 1 | 1 | 0 | - | - | 2749 | 8616 | 83.3 |
| qwen3.5-122b | hard_016 | 1 | 1 | 0 | - | - | 2696 | 8918 | 87.5 |
| qwen3.5-122b | hard_017 | 1 | 1 | 2 | - | - | 2724 | 5043 | 43.8 |
| qwen3.5-122b | hard_017 | 2 | 1 | 0 | Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 8498 | 1450 | 12.9 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| gemma4-12b | hard_009 | 2 | 9.6 | 9.8 |
| gemma4-12b | hard_010 | 2 | 14.2 | 14.2 |
| gemma4-12b | hard_014 | 2 | 32.1 | 37.0 |
| gemma4-12b | hard_016 | 1 | 20.4 | 22.4 |
| gemma4-12b | hard_017 | 2 | 30.7 | 35.4 |
| qwen3.5-122b | hard_009 | 3 | 380.4 | 380.6 |
| qwen3.5-122b | hard_010 | 2 | 32.0 | 32.0 |
| qwen3.5-122b | hard_014 | 1 | 83.3 | 85.6 |
| qwen3.5-122b | hard_016 | 1 | 87.5 | 89.6 |
| qwen3.5-122b | hard_017 | 2 | 56.7 | 61.2 |
