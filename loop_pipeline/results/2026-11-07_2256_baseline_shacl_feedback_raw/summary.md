# Experiment 2026-11-07_2256_baseline_shacl

- **started**: 2026-11-07T22:56:37+01:00
- **wall-clock seconds**: 239.4
- **finished**: 2026-11-07T23:00:37+01:00
- **max_rounds**: 3
- **temperature**: 0.7
- **feedback_mode**: raw
- **precheck**: False
- **prompt_version**: final_answer_v1
- **case_ids**: ['hard_005', 'hard_006', 'hard_007', 'hard_008', 'hard_012']

## 1. Outcome per case (rN = rounds used)

| model | hard_005 (solv) | hard_006 (solv) | hard_007 (unsolv) | hard_008 (unsolv) | hard_012 (solv) |
|---|---|---|---|---|---|
| maki-chat | solved (r1) | solved (r1) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r2) | solved (r1) |
| qwen3.8-27b | solved (r1) | solved (r3) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r2) | solved (r2) |
| qwen3.6-36b | solved (r1) | failed (r3) | failed (r3) | UNSOLVABLE ok (r3) | solved (r2) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| maki-chat | 3/3 | 0 | 3 | 1.0 | 2/2 | 0 | 7/7 | 27851 | 7992 | 94 | 90 | 18.0 | 12.8 |
| qwen3.8-27b | 3/3 | 0 | 1 | 2.0 | 2/2 | 0 | 10/10 | 36309 | 8534 | 122 | 115 | 23.1 | 11.5 |
| qwen3.6-36b | 2/3 | 1 | 1 | 1.5 | 1/2 | 0 | 5/12 | 44289 | 10841 | 239 | 235 | 47.1 | 19.6 |

### Answer format and UNSOLVABLE confirmations

| model | rounds with final answer format | UNSOLVABLE confirmations asked | UNSOLVABLE withdrawn | withdrawn, then solved |
|---|---|---|---|---|
| maki-chat | 7/7 | 2 | 0 | 0 |
| qwen3.8-27b | 10/10 | 3 | 1 | 1 |
| qwen3.6-36b | 5/12 | 1 | 0 | 0 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| maki-chat | hard_005 | 0 | - |
| maki-chat | hard_006 | 0 | - |
| maki-chat | hard_007 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| maki-chat | hard_008 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| maki-chat | hard_012 | 0 | - |
| qwen3.8-27b | hard_005 | 0 | - |
| qwen3.8-27b | hard_006 | 2 -> UNSOLVABLE? (-2/+0) -> 0 (-0/+0) | Rule 4 x2 |
| qwen3.8-27b | hard_007 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-27b | hard_008 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-27b | hard_012 | 2 -> 0 (-1/+0) | Topic Hierarchy Consistency x2 |
| qwen3.6-36b | hard_005 | 0 | - |
| qwen3.6-36b | hard_006 | 1 -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x3 |
| qwen3.6-36b | hard_007 | 1 -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x3 |
| qwen3.6-36b | hard_008 | 1 -> UNSOLVABLE? (-1/+0) -> UNSOLVABLE (-0/+0) | Turtle syntax x1 |
| qwen3.6-36b | hard_012 | 2 -> 0 (-1/+0) | Topic Hierarchy Consistency x2 |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| maki-chat | hard_005 | 1 | 1 | 0 | - | - | 2720 | 5251 | 16.3 |
| maki-chat | hard_006 | 1 | 1 | 0 | - | - | 2754 | 5320 | 15.6 |
| maki-chat | hard_007 | 1 | 1 | UNSOLVABLE? | - | - | 2759 | 4255 | 14.7 |
| maki-chat | hard_007 | 2 | 1 | UNSOLVABLE | none | none | 7075 | 1406 | 5.3 |
| maki-chat | hard_008 | 1 | 1 | UNSOLVABLE? | - | - | 2748 | 4456 | 14.9 |
| maki-chat | hard_008 | 2 | 1 | UNSOLVABLE | none | none | 7265 | 520 | 2.1 |
| maki-chat | hard_012 | 1 | 1 | 0 | - | - | 2775 | 6643 | 20.9 |
| qwen3.8-27b | hard_005 | 1 | 1 | 0 | - | - | 2720 | 5847 | 18.3 |
| qwen3.8-27b | hard_006 | 1 | 1 | 2 | - | - | 2754 | 1049 | 2.6 |
| qwen3.8-27b | hard_006 | 2 | 1 | UNSOLVABLE? | Rule 4 @ S1, Rule 4 @ S3 | none | 4351 | 5586 | 18.7 |
| qwen3.8-27b | hard_006 | 3 | 1 | 0 | none | none | 9998 | 8359 | 27.5 |
| qwen3.8-27b | hard_007 | 1 | 1 | UNSOLVABLE? | - | - | 2759 | 3544 | 11.3 |
| qwen3.8-27b | hard_007 | 2 | 1 | UNSOLVABLE | none | none | 6364 | 1530 | 5.3 |
| qwen3.8-27b | hard_008 | 1 | 1 | UNSOLVABLE? | - | - | 2748 | 2780 | 9.4 |
| qwen3.8-27b | hard_008 | 2 | 1 | UNSOLVABLE | none | none | 5589 | 1213 | 4.0 |
| qwen3.8-27b | hard_012 | 1 | 1 | 2 | - | - | 2775 | 5465 | 16.0 |
| qwen3.8-27b | hard_012 | 2 | 1 | 0 | Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 8971 | 936 | 2.2 |
| qwen3.6-36b | hard_005 | 1 | 1 | 0 | - | - | 2720 | 5706 | 30.1 |
| qwen3.6-36b | hard_006 | 1 | 0 | 1 | - | - | 2754 | 9141 | 48.0 |
| qwen3.6-36b | hard_006 | 2 | 0 | 1 | none | none | 12085 | 2940 | 16.1 |
| qwen3.6-36b | hard_006 | 3 | 0 | 1 | none | none | 15215 | 2943 | 16.0 |
| qwen3.6-36b | hard_007 | 1 | 0 | 1 | - | - | 2759 | 5354 | 28.0 |
| qwen3.6-36b | hard_007 | 2 | 0 | 1 | none | none | 8308 | 1185 | 6.5 |
| qwen3.6-36b | hard_007 | 3 | 0 | 1 | none | none | 9682 | 994 | 5.5 |
| qwen3.6-36b | hard_008 | 1 | 0 | 1 | - | - | 2748 | 4150 | 21.8 |
| qwen3.6-36b | hard_008 | 2 | 1 | UNSOLVABLE? | Turtle syntax @ - | none | 7087 | 997 | 5.5 |
| qwen3.6-36b | hard_008 | 3 | 1 | UNSOLVABLE | none | none | 8141 | 997 | 5.5 |
| qwen3.6-36b | hard_012 | 1 | 1 | 2 | - | - | 2775 | 8026 | 42.4 |
| qwen3.6-36b | hard_012 | 2 | 1 | 0 | Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 11528 | 1856 | 10.2 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| maki-chat | hard_005 | 1 | 16.3 | 17.6 |
| maki-chat | hard_006 | 1 | 15.6 | 16.9 |
| maki-chat | hard_007 | 2 | 20.1 | 20.1 |
| maki-chat | hard_008 | 2 | 17.0 | 17.0 |
| maki-chat | hard_012 | 1 | 20.9 | 22.2 |
| qwen3.8-27b | hard_005 | 1 | 18.3 | 19.6 |
| qwen3.8-27b | hard_006 | 3 | 48.8 | 51.4 |
| qwen3.8-27b | hard_007 | 2 | 16.6 | 16.6 |
| qwen3.8-27b | hard_008 | 2 | 13.4 | 13.4 |
| qwen3.8-27b | hard_012 | 2 | 18.2 | 20.9 |
| qwen3.6-36b | hard_005 | 1 | 30.1 | 31.3 |
| qwen3.6-36b | hard_006 | 3 | 80.1 | 80.1 |
| qwen3.6-36b | hard_007 | 3 | 40.0 | 40.1 |
| qwen3.6-36b | hard_008 | 3 | 32.8 | 32.8 |
| qwen3.6-36b | hard_012 | 2 | 52.5 | 55.2 |
