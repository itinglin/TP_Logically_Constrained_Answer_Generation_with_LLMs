# Experiment 2026-11-07_2229_feedback_ablation_xi_minimal_rep01_20261107T212912Z_0c618d28_restart

- **note**: Xi feedback ablation; repetition 1/1; fresh attempt 2 replacing incomplete attempt 1; study 20261107T212912Z_0c618d28
- **wall-clock seconds**: 412.9
- **started**: 2026-11-07T22:29:30+01:00
- **finished**: 2026-11-07T22:36:23+01:00
- **max_rounds**: 3
- **temperature**: 0.7
- **feedback_mode**: minimal
- **precheck**: False
- **prompt_version**: final_answer_v1
- **case_ids**: ['hard_005', 'hard_006', 'hard_007', 'hard_008', 'hard_012']

## 1. Outcome per case (rN = rounds used)

| model | hard_005 (solv) | hard_006 (solv) | hard_007 (unsolv) | hard_008 (unsolv) | hard_012 (solv) |
|---|---|---|---|---|---|
| gemma4-12b | solved (r1) | solved (r1) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r2) | UNSOLVABLE wrong (r2) |
| qwen3.5-122b | solved (r1) | solved (r1) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r2) | solved (r1) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| gemma4-12b | 2/3 | 1 | 2 | 1.0 | 2/2 | 1 | 8/8 | 14194 | 5382 | 162 | 157 | 31.4 | 19.6 |
| qwen3.5-122b | 3/3 | 0 | 3 | 1.0 | 2/2 | 0 | 7/7 | 35884 | 9155 | 413 | 405 | 81.1 | 57.9 |

### Answer format and UNSOLVABLE confirmations

| model | rounds with final answer format | UNSOLVABLE confirmations asked | UNSOLVABLE withdrawn | withdrawn, then solved |
|---|---|---|---|---|
| gemma4-12b | 8/8 | 3 | 0 | 0 |
| qwen3.5-122b | 7/7 | 2 | 0 | 0 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| gemma4-12b | hard_005 | 0 | - |
| gemma4-12b | hard_006 | 0 | - |
| gemma4-12b | hard_007 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| gemma4-12b | hard_008 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| gemma4-12b | hard_012 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.5-122b | hard_005 | 0 | - |
| qwen3.5-122b | hard_006 | 0 | - |
| qwen3.5-122b | hard_007 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.5-122b | hard_008 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.5-122b | hard_012 | 0 | - |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| gemma4-12b | hard_005 | 1 | 1 | 0 | - | - | 2704 | 2206 | 23.4 |
| gemma4-12b | hard_006 | 1 | 1 | 0 | - | - | 2736 | 1773 | 18.7 |
| gemma4-12b | hard_007 | 1 | 1 | UNSOLVABLE? | - | - | 2740 | 2303 | 26.4 |
| gemma4-12b | hard_007 | 2 | 1 | UNSOLVABLE | none | none | 5100 | 1133 | 13.6 |
| gemma4-12b | hard_008 | 1 | 1 | UNSOLVABLE? | - | - | 2728 | 1886 | 21.1 |
| gemma4-12b | hard_008 | 2 | 1 | UNSOLVABLE | none | none | 4671 | 723 | 8.1 |
| gemma4-12b | hard_012 | 1 | 1 | UNSOLVABLE? | - | - | 2759 | 2606 | 28.1 |
| gemma4-12b | hard_012 | 2 | 1 | UNSOLVABLE | none | none | 5422 | 1564 | 17.8 |
| qwen3.5-122b | hard_005 | 1 | 1 | 0 | - | - | 2720 | 5382 | 60.4 |
| qwen3.5-122b | hard_006 | 1 | 1 | 0 | - | - | 2754 | 10351 | 115.3 |
| qwen3.5-122b | hard_007 | 1 | 1 | UNSOLVABLE? | - | - | 2759 | 3608 | 41.2 |
| qwen3.5-122b | hard_007 | 2 | 1 | UNSOLVABLE | none | none | 6424 | 949 | 11.1 |
| qwen3.5-122b | hard_008 | 1 | 1 | UNSOLVABLE? | - | - | 2748 | 5217 | 59.1 |
| qwen3.5-122b | hard_008 | 2 | 1 | UNSOLVABLE | none | none | 8021 | 818 | 9.8 |
| qwen3.5-122b | hard_012 | 1 | 1 | 0 | - | - | 2775 | 9559 | 108.5 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| gemma4-12b | hard_005 | 1 | 23.4 | 25.8 |
| gemma4-12b | hard_006 | 1 | 18.7 | 21.2 |
| gemma4-12b | hard_007 | 2 | 40.0 | 40.0 |
| gemma4-12b | hard_008 | 2 | 29.2 | 29.2 |
| gemma4-12b | hard_012 | 2 | 46.0 | 46.0 |
| qwen3.5-122b | hard_005 | 1 | 60.4 | 62.8 |
| qwen3.5-122b | hard_006 | 1 | 115.3 | 117.9 |
| qwen3.5-122b | hard_007 | 2 | 52.2 | 52.2 |
| qwen3.5-122b | hard_008 | 2 | 68.9 | 68.9 |
| qwen3.5-122b | hard_012 | 1 | 108.5 | 111.0 |
