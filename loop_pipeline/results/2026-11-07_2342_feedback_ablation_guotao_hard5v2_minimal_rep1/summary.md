# Experiment 2026-11-07_2342_feedback_ablation_qutao_hard5v2_minimal_rep1

- **started**: 2026-11-07T23:42:03+01:00
- **wall-clock seconds**: 189.9
- **finished**: 2026-11-07T23:45:13+01:00
- **max_rounds**: 3
- **temperature**: 0.7
- **feedback_mode**: minimal
- **precheck**: False
- **prompt_version**: final_answer_v1
- **case_ids**: ['hard_009', 'hard_010', 'hard_014', 'hard_016', 'hard_017']

## 1. Outcome per case (rN = rounds used)

| model | hard_009 (unsolv) | hard_010 (unsolv) | hard_014 (solv) | hard_016 (solv) | hard_017 (solv) |
|---|---|---|---|---|---|
| maki-chat | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r2) | solved (r1) | solved (r1) | solved (r1) |
| qwen3.8-27b | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r2) | failed (r3) | solved (r1) | solved (r1) |
| qwen3.6-36b | failed (r3) | failed (r3) | failed (r3) | solved (r1) | solved (r1) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| maki-chat | 3/3 | 0 | 3 | 1.0 | 2/2 | 0 | 7/7 | 26005 | 7350 | 86 | 82 | 16.4 | 11.7 |
| qwen3.8-27b | 2/3 | 1 | 2 | 1.0 | 2/2 | 0 | 9/9 | 26643 | 7347 | 88 | 82 | 16.3 | 9.1 |
| qwen3.6-36b | 2/3 | 1 | 2 | 1.0 | 0/2 | 0 | 5/11 | 32169 | 7920 | 190 | 183 | 36.7 | 16.7 |

### Answer format and UNSOLVABLE confirmations

| model | rounds with final answer format | UNSOLVABLE confirmations asked | UNSOLVABLE withdrawn | withdrawn, then solved |
|---|---|---|---|---|
| maki-chat | 7/7 | 2 | 0 | 0 |
| qwen3.8-27b | 9/9 | 2 | 0 | 0 |
| qwen3.6-36b | 5/11 | 0 | 0 | 0 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| maki-chat | hard_009 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| maki-chat | hard_010 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| maki-chat | hard_014 | 0 | - |
| maki-chat | hard_016 | 0 | - |
| maki-chat | hard_017 | 0 | - |
| qwen3.8-27b | hard_009 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-27b | hard_010 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-27b | hard_014 | 4 -> 2 (-1/+0) -> 2 (-0/+0) | Shelf Consistency x6, Book Consistency x2 |
| qwen3.8-27b | hard_016 | 0 | - |
| qwen3.8-27b | hard_017 | 0 | - |
| qwen3.6-36b | hard_009 | 1 -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x3 |
| qwen3.6-36b | hard_010 | 1 -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x3 |
| qwen3.6-36b | hard_014 | 4 -> 1 (-0/+0) -> 1 (-0/+0) | Topic Hierarchy Consistency x6 |
| qwen3.6-36b | hard_016 | 0 | - |
| qwen3.6-36b | hard_017 | 0 | - |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| maki-chat | hard_009 | 1 | 1 | UNSOLVABLE? | - | - | 2730 | 2153 | 6.8 |
| maki-chat | hard_009 | 2 | 1 | UNSOLVABLE | none | none | 4944 | 822 | 2.1 |
| maki-chat | hard_010 | 1 | 1 | UNSOLVABLE? | - | - | 2742 | 4056 | 14.5 |
| maki-chat | hard_010 | 2 | 1 | UNSOLVABLE | none | none | 6859 | 430 | 1.7 |
| maki-chat | hard_014 | 1 | 1 | 0 | - | - | 2749 | 7167 | 21.9 |
| maki-chat | hard_016 | 1 | 1 | 0 | - | - | 2696 | 5357 | 16.8 |
| maki-chat | hard_017 | 1 | 1 | 0 | - | - | 2724 | 6020 | 18.3 |
| qwen3.8-27b | hard_009 | 1 | 1 | UNSOLVABLE? | - | - | 2730 | 2430 | 8.1 |
| qwen3.8-27b | hard_009 | 2 | 1 | UNSOLVABLE | none | none | 5221 | 788 | 2.5 |
| qwen3.8-27b | hard_010 | 1 | 1 | UNSOLVABLE? | - | - | 2742 | 2706 | 8.0 |
| qwen3.8-27b | hard_010 | 2 | 1 | UNSOLVABLE | none | none | 5509 | 1075 | 3.6 |
| qwen3.8-27b | hard_014 | 1 | 1 | 4 | - | - | 2749 | 3853 | 11.8 |
| qwen3.8-27b | hard_014 | 2 | 1 | 2 | Book Consistency @ http://example.org/problem#BookPresenceCheck | none | 6673 | 1694 | 4.6 |
| qwen3.8-27b | hard_014 | 3 | 1 | 2 | none | none | 8438 | 1277 | 3.5 |
| qwen3.8-27b | hard_016 | 1 | 1 | 0 | - | - | 2696 | 6393 | 20.4 |
| qwen3.8-27b | hard_017 | 1 | 1 | 0 | - | - | 2724 | 6427 | 19.3 |
| qwen3.6-36b | hard_009 | 1 | 0 | 1 | - | - | 2730 | 1402 | 8.2 |
| qwen3.6-36b | hard_009 | 2 | 0 | 1 | none | none | 4245 | 473 | 3.0 |
| qwen3.6-36b | hard_009 | 3 | 0 | 1 | none | none | 4831 | 473 | 3.1 |
| qwen3.6-36b | hard_010 | 1 | 0 | 1 | - | - | 2742 | 1697 | 10.2 |
| qwen3.6-36b | hard_010 | 2 | 0 | 1 | none | none | 4552 | 669 | 3.9 |
| qwen3.6-36b | hard_010 | 3 | 0 | 1 | none | none | 5334 | 586 | 3.3 |
| qwen3.6-36b | hard_014 | 1 | 1 | 4 | - | - | 2749 | 6428 | 35.0 |
| qwen3.6-36b | hard_014 | 2 | 1 | 1 | none | none | 9244 | 3793 | 20.6 |
| qwen3.6-36b | hard_014 | 3 | 1 | 1 | none | none | 13104 | 3785 | 22.5 |
| qwen3.6-36b | hard_016 | 1 | 1 | 0 | - | - | 2696 | 5955 | 32.3 |
| qwen3.6-36b | hard_017 | 1 | 1 | 0 | - | - | 2724 | 6908 | 41.1 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| maki-chat | hard_009 | 2 | 8.9 | 9.1 |
| maki-chat | hard_010 | 2 | 16.2 | 16.2 |
| maki-chat | hard_014 | 1 | 21.9 | 23.2 |
| maki-chat | hard_016 | 1 | 16.8 | 17.9 |
| maki-chat | hard_017 | 1 | 18.3 | 19.5 |
| qwen3.8-27b | hard_009 | 2 | 10.6 | 10.7 |
| qwen3.8-27b | hard_010 | 2 | 11.6 | 11.6 |
| qwen3.8-27b | hard_014 | 3 | 19.9 | 23.7 |
| qwen3.8-27b | hard_016 | 1 | 20.4 | 21.4 |
| qwen3.8-27b | hard_017 | 1 | 19.3 | 20.5 |
| qwen3.6-36b | hard_009 | 3 | 14.3 | 14.4 |
| qwen3.6-36b | hard_010 | 3 | 17.4 | 17.4 |
| qwen3.6-36b | hard_014 | 3 | 78.2 | 82.5 |
| qwen3.6-36b | hard_016 | 1 | 32.3 | 33.3 |
| qwen3.6-36b | hard_017 | 1 | 41.1 | 42.3 |
