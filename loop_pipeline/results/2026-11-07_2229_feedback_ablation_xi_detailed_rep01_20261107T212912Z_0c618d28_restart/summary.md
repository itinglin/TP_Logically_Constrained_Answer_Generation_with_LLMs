# Experiment 2026-11-07_2229_feedback_ablation_xi_detailed_rep01_20261107T212912Z_0c618d28_restart

- **note**: Xi feedback ablation; repetition 1/1; fresh attempt 2 replacing incomplete attempt 1; study 20261107T212912Z_0c618d28
- **wall-clock seconds**: 599.1
- **started**: 2026-11-07T22:29:30+01:00
- **finished**: 2026-11-07T22:39:29+01:00
- **max_rounds**: 3
- **temperature**: 0.7
- **feedback_mode**: detailed
- **precheck**: False
- **prompt_version**: final_answer_v1
- **case_ids**: ['hard_005', 'hard_006', 'hard_007', 'hard_008', 'hard_012']

## 1. Outcome per case (rN = rounds used)

| model | hard_005 (solv) | hard_006 (solv) | hard_007 (unsolv) | hard_008 (unsolv) | hard_012 (solv) |
|---|---|---|---|---|---|
| gemma4-12b | solved (r1) | solved (r1) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r2) | solved (r2) |
| qwen3.5-122b | solved (r1) | UNSOLVABLE wrong (r2) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r3) | solved (r2) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| gemma4-12b | 3/3 | 0 | 2 | 1.3 | 2/2 | 0 | 8/8 | 19259 | 6228 | 221 | 211 | 42.3 | 26.4 |
| qwen3.5-122b | 2/3 | 1 | 1 | 1.5 | 2/2 | 1 | 9/10 | 56180 | 14438 | 599 | 588 | 117.7 | 58.9 |

### Answer format and UNSOLVABLE confirmations

| model | rounds with final answer format | UNSOLVABLE confirmations asked | UNSOLVABLE withdrawn | withdrawn, then solved |
|---|---|---|---|---|
| gemma4-12b | 8/8 | 2 | 0 | 0 |
| qwen3.5-122b | 10/10 | 3 | 0 | 0 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| gemma4-12b | hard_005 | 0 | - |
| gemma4-12b | hard_006 | 0 | - |
| gemma4-12b | hard_007 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| gemma4-12b | hard_008 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| gemma4-12b | hard_012 | 1 -> 0 (-1/+0) | Shelf Consistency x1 |
| qwen3.5-122b | hard_005 | 0 | - |
| qwen3.5-122b | hard_006 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.5-122b | hard_007 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.5-122b | hard_008 | 1 -> UNSOLVABLE? (-1/+0) -> UNSOLVABLE (-0/+0) | Turtle syntax x1 |
| qwen3.5-122b | hard_012 | 2 -> 0 (-1/+0) | Topic Hierarchy Consistency x2 |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| gemma4-12b | hard_005 | 1 | 1 | 0 | - | - | 2704 | 1872 | 19.7 |
| gemma4-12b | hard_006 | 1 | 1 | 0 | - | - | 2736 | 6450 | 72.6 |
| gemma4-12b | hard_007 | 1 | 1 | UNSOLVABLE? | - | - | 2740 | 1804 | 19.7 |
| gemma4-12b | hard_007 | 2 | 1 | UNSOLVABLE | none | none | 4601 | 474 | 5.4 |
| gemma4-12b | hard_008 | 1 | 1 | UNSOLVABLE? | - | - | 2728 | 2591 | 28.0 |
| gemma4-12b | hard_008 | 2 | 1 | UNSOLVABLE | none | none | 5376 | 271 | 3.2 |
| gemma4-12b | hard_012 | 1 | 1 | 1 | - | - | 2759 | 4058 | 43.2 |
| gemma4-12b | hard_012 | 2 | 1 | 0 | Shelf Consistency @ S1 | none | 6922 | 1739 | 19.6 |
| qwen3.5-122b | hard_005 | 1 | 1 | 0 | - | - | 2720 | 8577 | 96.2 |
| qwen3.5-122b | hard_006 | 1 | 1 | UNSOLVABLE? | - | - | 2754 | 9276 | 103.3 |
| qwen3.5-122b | hard_006 | 2 | 1 | UNSOLVABLE | none | none | 12087 | 1365 | 16.3 |
| qwen3.5-122b | hard_007 | 1 | 1 | UNSOLVABLE? | - | - | 2759 | 9379 | 106.8 |
| qwen3.5-122b | hard_007 | 2 | 1 | UNSOLVABLE | none | none | 12195 | 560 | 7.2 |
| qwen3.5-122b | hard_008 | 1 | 0 | 1 | - | - | 2748 | 16384 | 165.9 |
| qwen3.5-122b | hard_008 | 2 | 1 | UNSOLVABLE? | Turtle syntax @ - | none | 19290 | 317 | 4.2 |
| qwen3.5-122b | hard_008 | 3 | 1 | UNSOLVABLE | none | none | 19664 | 703 | 6.4 |
| qwen3.5-122b | hard_012 | 1 | 1 | 2 | - | - | 2775 | 8258 | 69.8 |
| qwen3.5-122b | hard_012 | 2 | 1 | 0 | Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 11212 | 1361 | 12.4 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| gemma4-12b | hard_005 | 1 | 19.7 | 22.1 |
| gemma4-12b | hard_006 | 1 | 72.6 | 75.1 |
| gemma4-12b | hard_007 | 2 | 25.1 | 25.1 |
| gemma4-12b | hard_008 | 2 | 31.1 | 31.1 |
| gemma4-12b | hard_012 | 2 | 62.8 | 67.8 |
| qwen3.5-122b | hard_005 | 1 | 96.2 | 99.4 |
| qwen3.5-122b | hard_006 | 2 | 119.6 | 121.9 |
| qwen3.5-122b | hard_007 | 2 | 114.0 | 114.0 |
| qwen3.5-122b | hard_008 | 3 | 176.5 | 176.5 |
| qwen3.5-122b | hard_012 | 2 | 82.2 | 87.2 |
