# Experiment 2026-11-07_2301_baseline_shacl

- **started**: 2026-11-07T23:01:01+01:00
- **wall-clock seconds**: 188.7
- **finished**: 2026-11-07T23:04:10+01:00
- **max_rounds**: 3
- **temperature**: 0.7
- **feedback_mode**: detailed
- **precheck**: False
- **prompt_version**: final_answer_v1
- **case_ids**: ['hard_005', 'hard_006', 'hard_007', 'hard_008', 'hard_012']

## 1. Outcome per case (rN = rounds used)

| model | hard_005 (solv) | hard_006 (solv) | hard_007 (unsolv) | hard_008 (unsolv) | hard_012 (solv) |
|---|---|---|---|---|---|
| maki-chat | solved (r1) | UNSOLVABLE wrong (r3) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r2) | solved (r1) |
| qwen3.8-27b | solved (r1) | solved (r1) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r3) | solved (r1) |
| qwen3.6-36b | solved (r2) | solved (r1) | failed (r3) | failed (r3) | solved (r2) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| maki-chat | 2/3 | 1 | 2 | 1.0 | 2/2 | 1 | 9/9 | 30651 | 7864 | 105 | 100 | 20.1 | 11.2 |
| qwen3.8-27b | 3/3 | 0 | 3 | 1.0 | 2/2 | 0 | 8/8 | 25278 | 7638 | 88 | 82 | 16.4 | 10.2 |
| qwen3.6-36b | 3/3 | 0 | 1 | 1.7 | 0/2 | 0 | 5/11 | 33883 | 8679 | 189 | 182 | 36.4 | 16.5 |

### Answer format and UNSOLVABLE confirmations

| model | rounds with final answer format | UNSOLVABLE confirmations asked | UNSOLVABLE withdrawn | withdrawn, then solved |
|---|---|---|---|---|
| maki-chat | 9/9 | 3 | 0 | 0 |
| qwen3.8-27b | 8/8 | 2 | 1 | 0 |
| qwen3.6-36b | 6/11 | 0 | 0 | 0 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| maki-chat | hard_005 | 0 | - |
| maki-chat | hard_006 | 3 -> UNSOLVABLE? (-3/+0) -> UNSOLVABLE (-0/+0) | Rule 4 x3 |
| maki-chat | hard_007 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| maki-chat | hard_008 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| maki-chat | hard_012 | 0 | - |
| qwen3.8-27b | hard_005 | 0 | - |
| qwen3.8-27b | hard_006 | 0 | - |
| qwen3.8-27b | hard_007 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-27b | hard_008 | UNSOLVABLE? -> 3 (-0/+2) -> UNSOLVABLE (-2/+0) | Rule 3 x2, Rule 4 x1 |
| qwen3.8-27b | hard_012 | 0 | - |
| qwen3.6-36b | hard_005 | 3 -> 0 (-1/+0) | Topic Hierarchy Consistency x3 |
| qwen3.6-36b | hard_006 | 0 | - |
| qwen3.6-36b | hard_007 | 1 -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x3 |
| qwen3.6-36b | hard_008 | 1 -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x3 |
| qwen3.6-36b | hard_012 | 3 -> 0 (-2/+0) | Topic Hierarchy Consistency x2, Shelf Consistency x1 |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| maki-chat | hard_005 | 1 | 1 | 0 | - | - | 2720 | 3639 | 11.7 |
| maki-chat | hard_006 | 1 | 1 | 3 | - | - | 2754 | 911 | 2.4 |
| maki-chat | hard_006 | 2 | 1 | UNSOLVABLE? | Rule 4 @ S1, Rule 4 @ S5, Rule 4 @ S6 | none | 3842 | 6842 | 23.9 |
| maki-chat | hard_006 | 3 | 1 | UNSOLVABLE | none | none | 10745 | 2169 | 8.3 |
| maki-chat | hard_007 | 1 | 1 | UNSOLVABLE? | - | - | 2759 | 3262 | 10.4 |
| maki-chat | hard_007 | 2 | 1 | UNSOLVABLE | none | none | 6082 | 2086 | 7.1 |
| maki-chat | hard_008 | 1 | 1 | UNSOLVABLE? | - | - | 2748 | 2888 | 9.4 |
| maki-chat | hard_008 | 2 | 1 | UNSOLVABLE | none | none | 5697 | 2048 | 8.0 |
| maki-chat | hard_012 | 1 | 1 | 0 | - | - | 2775 | 6806 | 19.3 |
| qwen3.8-27b | hard_005 | 1 | 1 | 0 | - | - | 2720 | 4637 | 14.1 |
| qwen3.8-27b | hard_006 | 1 | 1 | 0 | - | - | 2754 | 5712 | 17.7 |
| qwen3.8-27b | hard_007 | 1 | 1 | UNSOLVABLE? | - | - | 2759 | 3969 | 13.8 |
| qwen3.8-27b | hard_007 | 2 | 1 | UNSOLVABLE | none | none | 6789 | 466 | 2.0 |
| qwen3.8-27b | hard_008 | 1 | 1 | UNSOLVABLE? | - | - | 2748 | 4289 | 14.4 |
| qwen3.8-27b | hard_008 | 2 | 1 | 3 | none | Rule 3 @ S2, Rule 4 @ S4 | 7098 | 871 | 2.2 |
| qwen3.8-27b | hard_008 | 3 | 1 | UNSOLVABLE | Rule 3 @ S2, Rule 4 @ S4 | none | 8181 | 389 | 1.7 |
| qwen3.8-27b | hard_012 | 1 | 1 | 0 | - | - | 2775 | 4945 | 15.7 |
| qwen3.6-36b | hard_005 | 1 | 1 | 3 | - | - | 2720 | 5112 | 26.9 |
| qwen3.6-36b | hard_005 | 2 | 1 | 0 | Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 8134 | 1744 | 9.5 |
| qwen3.6-36b | hard_006 | 1 | 1 | 0 | - | - | 2754 | 5354 | 28.0 |
| qwen3.6-36b | hard_007 | 1 | 0 | 1 | - | - | 2759 | 2432 | 12.8 |
| qwen3.6-36b | hard_007 | 2 | 0 | 1 | none | none | 5397 | 484 | 2.7 |
| qwen3.6-36b | hard_007 | 3 | 0 | 1 | none | none | 6083 | 5 | 0.2 |
| qwen3.6-36b | hard_008 | 1 | 0 | 1 | - | - | 2748 | 4871 | 26.7 |
| qwen3.6-36b | hard_008 | 2 | 0 | 1 | none | none | 7767 | 1281 | 7.9 |
| qwen3.6-36b | hard_008 | 3 | 0 | 1 | none | none | 9252 | 1281 | 7.3 |
| qwen3.6-36b | hard_012 | 1 | 1 | 3 | - | - | 2775 | 8213 | 43.0 |
| qwen3.6-36b | hard_012 | 2 | 1 | 0 | Shelf Consistency @ S1, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 11199 | 3106 | 16.8 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| maki-chat | hard_005 | 1 | 11.7 | 13.0 |
| maki-chat | hard_006 | 3 | 34.5 | 36.0 |
| maki-chat | hard_007 | 2 | 17.5 | 17.5 |
| maki-chat | hard_008 | 2 | 17.4 | 17.4 |
| maki-chat | hard_012 | 1 | 19.3 | 20.7 |
| qwen3.8-27b | hard_005 | 1 | 14.1 | 15.4 |
| qwen3.8-27b | hard_006 | 1 | 17.7 | 19.1 |
| qwen3.8-27b | hard_007 | 2 | 15.9 | 15.9 |
| qwen3.8-27b | hard_008 | 3 | 18.3 | 20.9 |
| qwen3.8-27b | hard_012 | 1 | 15.7 | 17.1 |
| qwen3.6-36b | hard_005 | 2 | 36.4 | 39.0 |
| qwen3.6-36b | hard_006 | 1 | 28.0 | 29.4 |
| qwen3.6-36b | hard_007 | 3 | 15.7 | 15.8 |
| qwen3.6-36b | hard_008 | 3 | 41.9 | 41.9 |
| qwen3.6-36b | hard_012 | 2 | 59.8 | 62.6 |
