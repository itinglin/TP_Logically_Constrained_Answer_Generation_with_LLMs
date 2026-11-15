# Experiment 2026-11-07_2229_feedback_ablation_xi_raw_rep01_20261107T212912Z_0c618d28_restart

- **note**: Xi feedback ablation; repetition 1/1; fresh attempt 2 replacing incomplete attempt 1; study 20261107T212912Z_0c618d28
- **wall-clock seconds**: 460.4
- **started**: 2026-11-07T22:29:30+01:00
- **finished**: 2026-11-07T22:37:11+01:00
- **max_rounds**: 3
- **temperature**: 0.7
- **feedback_mode**: raw
- **precheck**: False
- **prompt_version**: final_answer_v1
- **case_ids**: ['hard_005', 'hard_006', 'hard_007', 'hard_008', 'hard_012']

## 1. Outcome per case (rN = rounds used)

| model | hard_005 (solv) | hard_006 (solv) | hard_007 (unsolv) | hard_008 (unsolv) | hard_012 (solv) |
|---|---|---|---|---|---|
| gemma4-12b | solved (r1) | solved (r1) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r2) | UNSOLVABLE wrong (r2) |
| qwen3.5-122b | solved (r1) | solved (r1) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r3) | UNSOLVABLE wrong (r2) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| gemma4-12b | 2/3 | 1 | 2 | 1.0 | 2/2 | 1 | 8/8 | 12977 | 4953 | 148 | 143 | 28.6 | 17.9 |
| qwen3.5-122b | 2/3 | 1 | 2 | 1.0 | 2/2 | 1 | 8/9 | 40775 | 12200 | 460 | 455 | 91.1 | 50.6 |

### Answer format and UNSOLVABLE confirmations

| model | rounds with final answer format | UNSOLVABLE confirmations asked | UNSOLVABLE withdrawn | withdrawn, then solved |
|---|---|---|---|---|
| gemma4-12b | 8/8 | 3 | 0 | 0 |
| qwen3.5-122b | 9/9 | 3 | 0 | 0 |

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
| qwen3.5-122b | hard_008 | 1 -> UNSOLVABLE? (-1/+0) -> UNSOLVABLE (-0/+0) | Turtle syntax x1 |
| qwen3.5-122b | hard_012 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| gemma4-12b | hard_005 | 1 | 1 | 0 | - | - | 2704 | 1818 | 19.2 |
| gemma4-12b | hard_006 | 1 | 1 | 0 | - | - | 2736 | 4455 | 48.9 |
| gemma4-12b | hard_007 | 1 | 1 | UNSOLVABLE? | - | - | 2740 | 1110 | 13.2 |
| gemma4-12b | hard_007 | 2 | 1 | UNSOLVABLE | none | none | 3907 | 558 | 6.9 |
| gemma4-12b | hard_008 | 1 | 1 | UNSOLVABLE? | - | - | 2728 | 1350 | 14.5 |
| gemma4-12b | hard_008 | 2 | 1 | UNSOLVABLE | none | none | 4135 | 604 | 6.9 |
| gemma4-12b | hard_012 | 1 | 1 | UNSOLVABLE? | - | - | 2759 | 2120 | 22.9 |
| gemma4-12b | hard_012 | 2 | 1 | UNSOLVABLE | none | none | 4936 | 962 | 10.8 |
| qwen3.5-122b | hard_005 | 1 | 1 | 0 | - | - | 2720 | 5281 | 59.4 |
| qwen3.5-122b | hard_006 | 1 | 1 | 0 | - | - | 2754 | 6112 | 68.3 |
| qwen3.5-122b | hard_007 | 1 | 1 | UNSOLVABLE? | - | - | 2759 | 8869 | 100.2 |
| qwen3.5-122b | hard_007 | 2 | 1 | UNSOLVABLE | none | none | 11683 | 685 | 8.7 |
| qwen3.5-122b | hard_008 | 1 | 0 | 1 | - | - | 2748 | 16384 | 182.8 |
| qwen3.5-122b | hard_008 | 2 | 1 | UNSOLVABLE? | Turtle syntax @ - | none | 19275 | 794 | 9.2 |
| qwen3.5-122b | hard_008 | 3 | 1 | UNSOLVABLE | none | none | 20126 | 784 | 8.1 |
| qwen3.5-122b | hard_012 | 1 | 1 | UNSOLVABLE? | - | - | 2775 | 1350 | 13.3 |
| qwen3.5-122b | hard_012 | 2 | 1 | UNSOLVABLE | none | none | 4181 | 516 | 5.3 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| gemma4-12b | hard_005 | 1 | 19.2 | 21.6 |
| gemma4-12b | hard_006 | 1 | 48.9 | 51.4 |
| gemma4-12b | hard_007 | 2 | 20.1 | 20.1 |
| gemma4-12b | hard_008 | 2 | 21.4 | 21.4 |
| gemma4-12b | hard_012 | 2 | 33.6 | 33.6 |
| qwen3.5-122b | hard_005 | 1 | 59.4 | 61.8 |
| qwen3.5-122b | hard_006 | 1 | 68.3 | 70.9 |
| qwen3.5-122b | hard_007 | 2 | 108.9 | 108.9 |
| qwen3.5-122b | hard_008 | 3 | 200.1 | 200.2 |
| qwen3.5-122b | hard_012 | 2 | 18.6 | 18.7 |
