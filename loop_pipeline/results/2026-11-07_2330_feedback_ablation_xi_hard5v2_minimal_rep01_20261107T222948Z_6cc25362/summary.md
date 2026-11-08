# Experiment 2026-11-07_2330_feedback_ablation_xi_hard5v2_minimal_rep01_20261107T222948Z_6cc25362

- **note**: Xi additional Hard-5 v2; repetition 1/1; study 20261107T222948Z_6cc25362; preserve original complete v1 batch separately
- **wall-clock seconds**: 599.7
- **started**: 2026-11-07T23:30:15+01:00
- **finished**: 2026-11-07T23:40:14+01:00
- **max_rounds**: 3
- **temperature**: 0.7
- **feedback_mode**: minimal
- **precheck**: False
- **prompt_version**: final_answer_v1
- **case_ids**: ['hard_009', 'hard_010', 'hard_014', 'hard_016', 'hard_017']

## 1. Outcome per case (rN = rounds used)

| model | hard_009 (unsolv) | hard_010 (unsolv) | hard_014 (solv) | hard_016 (solv) | hard_017 (solv) |
|---|---|---|---|---|---|
| gemma4-12b | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r2) | failed (r3) | solved (r2) | failed (r3) |
| qwen3.5-122b | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r3) | failed (r3) | solved (r1) | solved (r1) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| gemma4-12b | 1/3 | 2 | 0 | 2.0 | 2/2 | 0 | 12/12 | 16804 | 5529 | 200 | 184 | 36.7 | 15.3 |
| qwen3.5-122b | 2/3 | 1 | 2 | 1.0 | 2/2 | 0 | 9/10 | 55046 | 13933 | 600 | 588 | 117.6 | 58.8 |

### Answer format and UNSOLVABLE confirmations

| model | rounds with final answer format | UNSOLVABLE confirmations asked | UNSOLVABLE withdrawn | withdrawn, then solved |
|---|---|---|---|---|
| gemma4-12b | 12/12 | 3 | 1 | 1 |
| qwen3.5-122b | 10/10 | 2 | 0 | 0 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| gemma4-12b | hard_009 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| gemma4-12b | hard_010 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| gemma4-12b | hard_014 | 1 -> 1 (-0/+0) -> 1 (-0/+0) | Topic Hierarchy Consistency x3 |
| gemma4-12b | hard_016 | UNSOLVABLE? -> 0 (-0/+0) | - |
| gemma4-12b | hard_017 | 2 -> 2 (-0/+0) -> 2 (-0/+0) | Topic Hierarchy Consistency x6 |
| qwen3.5-122b | hard_009 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.5-122b | hard_010 | 1 -> UNSOLVABLE? (-1/+0) -> UNSOLVABLE (-0/+0) | Turtle syntax x1 |
| qwen3.5-122b | hard_014 | 1 -> 1 (-0/+0) -> 1 (-0/+0) | Topic Hierarchy Consistency x3 |
| qwen3.5-122b | hard_016 | 0 | - |
| qwen3.5-122b | hard_017 | 0 | - |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| gemma4-12b | hard_009 | 1 | 1 | UNSOLVABLE? | - | - | 2714 | 791 | 8.5 |
| gemma4-12b | hard_009 | 2 | 1 | UNSOLVABLE | none | none | 3562 | 431 | 5.4 |
| gemma4-12b | hard_010 | 1 | 1 | UNSOLVABLE? | - | - | 2731 | 1136 | 12.1 |
| gemma4-12b | hard_010 | 2 | 1 | UNSOLVABLE | none | none | 3924 | 788 | 8.6 |
| gemma4-12b | hard_014 | 1 | 1 | 1 | - | - | 2732 | 2306 | 25.0 |
| gemma4-12b | hard_014 | 2 | 1 | 1 | none | none | 5105 | 1263 | 14.6 |
| gemma4-12b | hard_014 | 3 | 1 | 1 | none | none | 6435 | 1065 | 12.5 |
| gemma4-12b | hard_016 | 1 | 1 | UNSOLVABLE? | - | - | 2675 | 1616 | 17.4 |
| gemma4-12b | hard_016 | 2 | 1 | 0 | none | none | 4348 | 1783 | 19.2 |
| gemma4-12b | hard_017 | 1 | 1 | 2 | - | - | 2712 | 2757 | 28.5 |
| gemma4-12b | hard_017 | 2 | 1 | 2 | none | none | 5536 | 1467 | 15.9 |
| gemma4-12b | hard_017 | 3 | 1 | 2 | none | none | 7070 | 1401 | 15.9 |
| qwen3.5-122b | hard_009 | 1 | 1 | UNSOLVABLE? | - | - | 2730 | 1148 | 13.9 |
| qwen3.5-122b | hard_009 | 2 | 1 | UNSOLVABLE | none | none | 3934 | 585 | 6.9 |
| qwen3.5-122b | hard_010 | 1 | 0 | 1 | - | - | 2742 | 16384 | 186.0 |
| qwen3.5-122b | hard_010 | 2 | 1 | UNSOLVABLE? | Turtle syntax @ - | none | 19193 | 1031 | 13.3 |
| qwen3.5-122b | hard_010 | 3 | 1 | UNSOLVABLE | none | none | 20281 | 771 | 9.5 |
| qwen3.5-122b | hard_014 | 1 | 1 | 1 | - | - | 2749 | 5774 | 65.8 |
| qwen3.5-122b | hard_014 | 2 | 1 | 1 | none | none | 8590 | 9989 | 103.2 |
| qwen3.5-122b | hard_014 | 3 | 1 | 1 | none | none | 18646 | 5401 | 53.7 |
| qwen3.5-122b | hard_016 | 1 | 1 | 0 | - | - | 2696 | 5579 | 53.3 |
| qwen3.5-122b | hard_017 | 1 | 1 | 0 | - | - | 2724 | 8384 | 82.4 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| gemma4-12b | hard_009 | 2 | 13.9 | 14.0 |
| gemma4-12b | hard_010 | 2 | 20.7 | 20.7 |
| gemma4-12b | hard_014 | 3 | 52.1 | 59.3 |
| gemma4-12b | hard_016 | 2 | 36.7 | 38.8 |
| gemma4-12b | hard_017 | 3 | 60.3 | 67.1 |
| qwen3.5-122b | hard_009 | 2 | 20.8 | 20.9 |
| qwen3.5-122b | hard_010 | 3 | 208.8 | 208.9 |
| qwen3.5-122b | hard_014 | 3 | 222.8 | 229.9 |
| qwen3.5-122b | hard_016 | 1 | 53.3 | 55.3 |
| qwen3.5-122b | hard_017 | 1 | 82.4 | 84.7 |
