# Experiment 2026-11-07_2251_baseline_shacl

- **started**: 2026-11-07T22:51:18+01:00
- **wall-clock seconds**: 289.3
- **finished**: 2026-11-07T22:56:07+01:00
- **max_rounds**: 3
- **temperature**: 0.7
- **feedback_mode**: minimal
- **precheck**: False
- **prompt_version**: final_answer_v1
- **case_ids**: ['hard_005', 'hard_006', 'hard_007', 'hard_008', 'hard_012']

## 1. Outcome per case (rN = rounds used)

| model | hard_005 (solv) | hard_006 (solv) | hard_007 (unsolv) | hard_008 (unsolv) | hard_012 (solv) |
|---|---|---|---|---|---|
| maki-chat | solved (r1) | UNSOLVABLE wrong (r2) | failed (r3) | UNSOLVABLE ok (r2) | solved (r1) |
| qwen3.8-27b | solved (r1) | UNSOLVABLE wrong (r3) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r2) | failed (r3) |
| qwen3.6-36b | solved (r1) | failed (r3) | failed (r3) | failed (r3) | failed (r3) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| maki-chat | 2/3 | 1 | 2 | 1.0 | 1/2 | 1 | 9/9 | 27410 | 7248 | 97 | 92 | 18.4 | 10.2 |
| qwen3.8-27b | 1/3 | 2 | 1 | 1.0 | 2/2 | 1 | 11/11 | 35257 | 9468 | 119 | 113 | 22.5 | 10.2 |
| qwen3.6-36b | 1/3 | 2 | 1 | 1.0 | 0/2 | 0 | 4/13 | 52592 | 12917 | 289 | 283 | 56.6 | 21.8 |

### Answer format and UNSOLVABLE confirmations

| model | rounds with final answer format | UNSOLVABLE confirmations asked | UNSOLVABLE withdrawn | withdrawn, then solved |
|---|---|---|---|---|
| maki-chat | 9/9 | 3 | 1 | 0 |
| qwen3.8-27b | 11/11 | 3 | 1 | 0 |
| qwen3.6-36b | 4/13 | 0 | 0 | 0 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| maki-chat | hard_005 | 0 | - |
| maki-chat | hard_006 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| maki-chat | hard_007 | 9 -> UNSOLVABLE? (-4/+0) -> 9 (-0/+4) | Rule 3 x12, Rule 4 x2, Rule 5 x2 |
| maki-chat | hard_008 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| maki-chat | hard_012 | 0 | - |
| qwen3.8-27b | hard_005 | 0 | - |
| qwen3.8-27b | hard_006 | UNSOLVABLE? -> 2 (-0/+2) -> UNSOLVABLE (-2/+0) | Rule 3 x1, Rule 4 x1 |
| qwen3.8-27b | hard_007 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-27b | hard_008 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-27b | hard_012 | 2 -> 2 (-0/+0) -> 2 (-0/+0) | Topic Hierarchy Consistency x6 |
| qwen3.6-36b | hard_005 | 0 | - |
| qwen3.6-36b | hard_006 | 1 -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x3 |
| qwen3.6-36b | hard_007 | 1 -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x3 |
| qwen3.6-36b | hard_008 | 1 -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x3 |
| qwen3.6-36b | hard_012 | 2 -> 2 (-0/+0) -> 2 (-0/+0) | Topic Hierarchy Consistency x6 |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| maki-chat | hard_005 | 1 | 1 | 0 | - | - | 2720 | 4578 | 14.2 |
| maki-chat | hard_006 | 1 | 1 | UNSOLVABLE? | - | - | 2754 | 6246 | 22.3 |
| maki-chat | hard_006 | 2 | 1 | UNSOLVABLE | none | none | 9061 | 2932 | 11.3 |
| maki-chat | hard_007 | 1 | 1 | 9 | - | - | 2759 | 863 | 2.3 |
| maki-chat | hard_007 | 2 | 1 | UNSOLVABLE? | Rule 3 @ S2, Rule 4 @ S4, Rule 5 @ B14, Rule 6 @ B12 | none | 3693 | 1436 | 5.1 |
| maki-chat | hard_007 | 3 | 1 | 9 | none | Rule 3 @ S2, Rule 4 @ S4, Rule 5 @ B14, Rule 6 @ B12 | 5190 | 856 | 2.3 |
| maki-chat | hard_008 | 1 | 1 | UNSOLVABLE? | - | - | 2748 | 3312 | 11.1 |
| maki-chat | hard_008 | 2 | 1 | UNSOLVABLE | none | none | 6121 | 630 | 2.2 |
| maki-chat | hard_012 | 1 | 1 | 0 | - | - | 2775 | 6557 | 21.1 |
| qwen3.8-27b | hard_005 | 1 | 1 | 0 | - | - | 2720 | 5759 | 18.2 |
| qwen3.8-27b | hard_006 | 1 | 1 | UNSOLVABLE? | - | - | 2754 | 7521 | 24.9 |
| qwen3.8-27b | hard_006 | 2 | 1 | 2 | none | Rule 3 @ S1, Rule 4 @ S1 | 10336 | 3800 | 12.2 |
| qwen3.8-27b | hard_006 | 3 | 1 | UNSOLVABLE | Rule 3 @ S1, Rule 4 @ S1 | none | 14207 | 1514 | 5.7 |
| qwen3.8-27b | hard_007 | 1 | 1 | UNSOLVABLE? | - | - | 2759 | 2024 | 6.9 |
| qwen3.8-27b | hard_007 | 2 | 1 | UNSOLVABLE | none | none | 4844 | 666 | 2.4 |
| qwen3.8-27b | hard_008 | 1 | 1 | UNSOLVABLE? | - | - | 2748 | 3968 | 13.3 |
| qwen3.8-27b | hard_008 | 2 | 1 | UNSOLVABLE | none | none | 6777 | 1234 | 4.4 |
| qwen3.8-27b | hard_012 | 1 | 1 | 2 | - | - | 2775 | 5337 | 15.3 |
| qwen3.8-27b | hard_012 | 2 | 1 | 2 | none | none | 8183 | 2536 | 7.1 |
| qwen3.8-27b | hard_012 | 3 | 1 | 2 | none | none | 10790 | 898 | 2.2 |
| qwen3.6-36b | hard_005 | 1 | 1 | 0 | - | - | 2720 | 4546 | 24.0 |
| qwen3.6-36b | hard_006 | 1 | 0 | 1 | - | - | 2754 | 9586 | 52.6 |
| qwen3.6-36b | hard_006 | 2 | 0 | 1 | none | none | 12453 | 1311 | 8.0 |
| qwen3.6-36b | hard_006 | 3 | 0 | 1 | none | none | 13877 | 1378 | 7.7 |
| qwen3.6-36b | hard_007 | 1 | 0 | 1 | - | - | 2759 | 2204 | 11.6 |
| qwen3.6-36b | hard_007 | 2 | 0 | 1 | none | none | 5076 | 718 | 4.0 |
| qwen3.6-36b | hard_007 | 3 | 0 | 1 | none | none | 5907 | 1047 | 5.7 |
| qwen3.6-36b | hard_008 | 1 | 0 | 1 | - | - | 2748 | 16384 | 86.8 |
| qwen3.6-36b | hard_008 | 2 | 0 | 1 | none | none | 19246 | 945 | 5.6 |
| qwen3.6-36b | hard_008 | 3 | 0 | 1 | none | none | 20304 | 939 | 5.3 |
| qwen3.6-36b | hard_012 | 1 | 1 | 2 | - | - | 2775 | 8008 | 41.9 |
| qwen3.6-36b | hard_012 | 2 | 1 | 2 | none | none | 10850 | 2938 | 15.9 |
| qwen3.6-36b | hard_012 | 3 | 1 | 2 | none | none | 13855 | 2588 | 14.1 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| maki-chat | hard_005 | 1 | 14.2 | 15.4 |
| maki-chat | hard_006 | 2 | 33.6 | 33.6 |
| maki-chat | hard_007 | 3 | 9.7 | 12.4 |
| maki-chat | hard_008 | 2 | 13.3 | 13.3 |
| maki-chat | hard_012 | 1 | 21.1 | 22.5 |
| qwen3.8-27b | hard_005 | 1 | 18.2 | 19.4 |
| qwen3.8-27b | hard_006 | 3 | 42.9 | 44.2 |
| qwen3.8-27b | hard_007 | 2 | 9.3 | 9.3 |
| qwen3.8-27b | hard_008 | 2 | 17.7 | 17.7 |
| qwen3.8-27b | hard_012 | 3 | 24.6 | 28.6 |
| qwen3.6-36b | hard_005 | 1 | 24.0 | 25.2 |
| qwen3.6-36b | hard_006 | 3 | 68.3 | 68.3 |
| qwen3.6-36b | hard_007 | 3 | 21.3 | 22.2 |
| qwen3.6-36b | hard_008 | 3 | 97.7 | 97.7 |
| qwen3.6-36b | hard_012 | 3 | 71.9 | 75.9 |
