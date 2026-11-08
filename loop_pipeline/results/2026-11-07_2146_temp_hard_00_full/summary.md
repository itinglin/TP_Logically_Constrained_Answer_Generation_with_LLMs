# Experiment 2026-11-07_2146_temp_hard_00_full

- **note**: Temp sensitivity hard-only T=0.0
- **wall-clock seconds**: 1288.9
- **started**: 2026-11-07T21:46:22+01:00
- **finished**: 2026-11-07T22:07:51+01:00
- **max_rounds**: 5
- **temperature**: 0.0
- **feedback_mode**: detailed
- **precheck**: False
- **case_ids**: ['hard_001', 'hard_002', 'hard_003', 'hard_004']
- **error** ministral-3-14b: BadRequestError: Error code: 400 - {'error': {'message': 'litellm.ContextWindowExceededError: litellm.BadRequestError: ContextWindowExceededError: Hosted_vllmException - {"error":{"message":"This model\'s maximum context length is 32768 tokens. However, you requested 0 output tokens and your prompt contains 32869 input tokens, for a total of 32869 tokens. Please reduce the length of the input prompt or the number of requested output tokens. (parameter=input_tokens, value=32869)","type":"BadRequestError","param":"input_tokens","code":400}}\nmodel=ministral-3-14b. context_window_fallbacks=None. fallbacks=None.\n\nSet \'context_window_fallback\' - https://docs.litellm.ai/docs/routing#fallbacks. Received Model Group=ministral-3-14b\nAvailable Model Group Fallbacks=None', 'type': None, 'param': None, 'code': '400'}}

## 1. Outcome per case (rN = rounds used)

| model | hard_001 (solv) | hard_002 (unsolv) | hard_003 (solv) | hard_004 (solv) |
|---|---|---|---|---|
| qwen3.8-flash-next | failed (r5) | failed (r5) | failed (r5) | failed (r5) |
| qwen3.6-36b | failed (r5) | failed (r5) | solved (r1) | solved (r2) |
| minicpm5-2b | failed (r5) | UNSOLVABLE ok (r2) | solved (r1) | failed (r5) |
| ministral-3-14b | UNSOLVABLE wrong (r4) | UNSOLVABLE ok (r2) | incomplete (r2) | - |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-flash-next | 0/3 | 3 | 0 | - | 0/1 | 0 | 20/20 | 81920 | 7994 | 502 | 341 | 85.2 | 17.0 |
| qwen3.6-36b | 2/3 | 1 | 1 | 1.5 | 0/1 | 0 | 3/13 | 49373 | 15126 | 283 | 245 | 61.3 | 18.9 |
| minicpm5-2b | 1/3 | 2 | 1 | 1.0 | 1/1 | 0 | 5/13 | 65992 | 9171 | 238 | 210 | 52.5 | 16.2 |
| ministral-3-14b | 0/2 | 2 | 0 | - | 1/1 | 1 | 8/8 | 40550 | 9904 | 264 | 237 | 79.1 | 29.7 |

### Answer format and UNSOLVABLE confirmations

| model | rounds with final answer format | UNSOLVABLE confirmations asked | UNSOLVABLE withdrawn | withdrawn, then solved |
|---|---|---|---|---|
| qwen3.8-flash-next | 0/20 | 0 | 0 | 0 |
| qwen3.6-36b | 4/13 | 0 | 0 | 0 |
| minicpm5-2b | 13/13 | 2 | 1 | 0 |
| ministral-3-14b | 8/8 | 4 | 2 | 0 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| qwen3.8-flash-next | hard_001 | 8 -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) | Topic Hierarchy Consistency x30, Book Consistency x5, Shelf Consistency x5 |
| qwen3.8-flash-next | hard_002 | 8 -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) | Topic Hierarchy Consistency x30, Book Consistency x5, Shelf Consistency x5 |
| qwen3.8-flash-next | hard_003 | 8 -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) | Topic Hierarchy Consistency x30, Book Consistency x5, Shelf Consistency x5 |
| qwen3.8-flash-next | hard_004 | 8 -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) | Topic Hierarchy Consistency x30, Book Consistency x5, Shelf Consistency x5 |
| qwen3.6-36b | hard_001 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x5 |
| qwen3.6-36b | hard_002 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x5 |
| qwen3.6-36b | hard_003 | 0 | - |
| qwen3.6-36b | hard_004 | 4 -> 0 (-1/+0) | Topic Hierarchy Consistency x4 |
| minicpm5-2b | hard_001 | 37 -> 1 (-24/+1) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Rule 4 x12, Rule 3 x8, Topic Hierarchy Consistency x6 |
| minicpm5-2b | hard_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| minicpm5-2b | hard_003 | 0 | - |
| minicpm5-2b | hard_004 | 1 -> UNSOLVABLE? (-1/+0) -> 1 (-0/+1) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x4 |
| ministral-3-14b | hard_001 | UNSOLVABLE? -> 6 (-0/+4) -> UNSOLVABLE? (-4/+0) -> UNSOLVABLE (-0/+0) | Rule 3 x3, Rule 4 x1, Rule 7 x1 |
| ministral-3-14b | hard_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | hard_003 | UNSOLVABLE? -> 1 (-0/+1) | Rule 4 x1 |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-flash-next | hard_001 | 1 | 1 | 8 | - | - | 2765 | 4096 | 17.4 |
| qwen3.8-flash-next | hard_001 | 2 | 1 | 8 | none | none | 3344 | 4096 | 17.2 |
| qwen3.8-flash-next | hard_001 | 3 | 1 | 8 | none | none | 3923 | 4096 | 17.6 |
| qwen3.8-flash-next | hard_001 | 4 | 1 | 8 | none | none | 4502 | 4096 | 17.8 |
| qwen3.8-flash-next | hard_001 | 5 | 1 | 8 | none | none | 5081 | 4096 | 17.2 |
| qwen3.8-flash-next | hard_002 | 1 | 1 | 8 | - | - | 2742 | 4096 | 17.9 |
| qwen3.8-flash-next | hard_002 | 2 | 1 | 8 | none | none | 3317 | 4096 | 17.8 |
| qwen3.8-flash-next | hard_002 | 3 | 1 | 8 | none | none | 3892 | 4096 | 17.2 |
| qwen3.8-flash-next | hard_002 | 4 | 1 | 8 | none | none | 4467 | 4096 | 17.6 |
| qwen3.8-flash-next | hard_002 | 5 | 1 | 8 | none | none | 5042 | 4096 | 17.9 |
| qwen3.8-flash-next | hard_003 | 1 | 1 | 8 | - | - | 2743 | 4096 | 16.5 |
| qwen3.8-flash-next | hard_003 | 2 | 1 | 8 | none | none | 3321 | 4096 | 16.1 |
| qwen3.8-flash-next | hard_003 | 3 | 1 | 8 | none | none | 3899 | 4096 | 16.5 |
| qwen3.8-flash-next | hard_003 | 4 | 1 | 8 | none | none | 4477 | 4096 | 16.0 |
| qwen3.8-flash-next | hard_003 | 5 | 1 | 8 | none | none | 5055 | 4096 | 16.4 |
| qwen3.8-flash-next | hard_004 | 1 | 1 | 8 | - | - | 2727 | 4096 | 16.7 |
| qwen3.8-flash-next | hard_004 | 2 | 1 | 8 | none | none | 3302 | 4096 | 16.1 |
| qwen3.8-flash-next | hard_004 | 3 | 1 | 8 | none | none | 3877 | 4096 | 17.0 |
| qwen3.8-flash-next | hard_004 | 4 | 1 | 8 | none | none | 4452 | 4096 | 17.3 |
| qwen3.8-flash-next | hard_004 | 5 | 1 | 8 | none | none | 5027 | 4096 | 16.4 |
| qwen3.6-36b | hard_001 | 1 | 0 | 1 | - | - | 2729 | 9779 | 47.9 |
| qwen3.6-36b | hard_001 | 2 | 0 | 1 | none | none | 12656 | 2523 | 12.6 |
| qwen3.6-36b | hard_001 | 3 | 0 | 1 | none | none | 15382 | 2483 | 12.6 |
| qwen3.6-36b | hard_001 | 4 | 0 | 1 | none | none | 18068 | 2483 | 12.7 |
| qwen3.6-36b | hard_001 | 5 | 0 | 1 | none | none | 20754 | 2483 | 12.8 |
| qwen3.6-36b | hard_002 | 1 | 0 | 1 | - | - | 2706 | 8639 | 42.0 |
| qwen3.6-36b | hard_002 | 2 | 0 | 1 | none | none | 11554 | 2218 | 11.2 |
| qwen3.6-36b | hard_002 | 3 | 0 | 1 | none | none | 13976 | 2218 | 11.2 |
| qwen3.6-36b | hard_002 | 4 | 0 | 1 | none | none | 16398 | 2218 | 11.3 |
| qwen3.6-36b | hard_002 | 5 | 0 | 1 | none | none | 18820 | 2218 | 11.4 |
| qwen3.6-36b | hard_003 | 1 | 1 | 0 | - | - | 2707 | 5337 | 25.9 |
| qwen3.6-36b | hard_004 | 1 | 1 | 4 | - | - | 2691 | 5851 | 28.6 |
| qwen3.6-36b | hard_004 | 2 | 1 | 0 | Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 8829 | 923 | 4.9 |
| minicpm5-2b | hard_001 | 1 | 1 | 37 | - | - | 2653 | 8052 | 25.5 |
| minicpm5-2b | hard_001 | 2 | 0 | 1 | Book Consistency @ http://example.org/problem#BookPresenceCheck, Rule 1 @ S1, Rule 1 @ S2, Rule 1 @ S3 (+20 more) | Turtle syntax @ - | 4302 | 10655 | 34.3 |
| minicpm5-2b | hard_001 | 3 | 0 | 1 | none | none | 5283 | 4987 | 15.9 |
| minicpm5-2b | hard_001 | 4 | 0 | 1 | none | none | 6241 | 806 | 2.6 |
| minicpm5-2b | hard_001 | 5 | 0 | 1 | none | none | 7199 | 806 | 2.6 |
| minicpm5-2b | hard_002 | 1 | 1 | UNSOLVABLE? | - | - | 2634 | 6912 | 21.8 |
| minicpm5-2b | hard_002 | 2 | 1 | UNSOLVABLE | none | none | 2825 | 3155 | 9.9 |
| minicpm5-2b | hard_003 | 1 | 1 | 0 | - | - | 2629 | 7260 | 22.9 |
| minicpm5-2b | hard_004 | 1 | 0 | 1 | - | - | 2618 | 7208 | 22.8 |
| minicpm5-2b | hard_004 | 2 | 1 | UNSOLVABLE? | Turtle syntax @ - | none | 3453 | 14147 | 45.4 |
| minicpm5-2b | hard_004 | 3 | 0 | 1 | none | Turtle syntax @ - | 3630 | 668 | 2.1 |
| minicpm5-2b | hard_004 | 4 | 0 | 1 | none | none | 4466 | 668 | 2.1 |
| minicpm5-2b | hard_004 | 5 | 0 | 1 | none | none | 5302 | 668 | 2.2 |
| ministral-3-14b | hard_001 | 1 | 1 | UNSOLVABLE? | - | - | 2644 | 2372 | 13.2 |
| ministral-3-14b | hard_001 | 2 | 1 | 6 | none | Rule 3 @ S2, Rule 4 @ S2, Rule 7 @ S1, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | 5068 | 2553 | 14.3 |
| ministral-3-14b | hard_001 | 3 | 1 | UNSOLVABLE? | Rule 3 @ S2, Rule 4 @ S2, Rule 7 @ S1, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 7979 | 1635 | 9.5 |
| ministral-3-14b | hard_001 | 4 | 1 | UNSOLVABLE | none | none | 9666 | 1158 | 6.7 |
| ministral-3-14b | hard_002 | 1 | 1 | UNSOLVABLE? | - | - | 2619 | 1606 | 8.8 |
| ministral-3-14b | hard_002 | 2 | 1 | UNSOLVABLE | none | none | 4277 | 1130 | 6.3 |
| ministral-3-14b | hard_003 | 1 | 1 | UNSOLVABLE? | - | - | 2620 | 1138 | 6.3 |
| ministral-3-14b | hard_003 | 2 | 1 | 1 | none | Rule 4 @ S4 | 3810 | 28958 | 172.2 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| qwen3.8-flash-next | hard_001 | 5 | 87.1 | 111.2 |
| qwen3.8-flash-next | hard_002 | 5 | 88.5 | 119.4 |
| qwen3.8-flash-next | hard_003 | 5 | 81.5 | 133.1 |
| qwen3.8-flash-next | hard_004 | 5 | 83.5 | 138.2 |
| qwen3.6-36b | hard_001 | 5 | 98.6 | 98.7 |
| qwen3.6-36b | hard_002 | 5 | 87.2 | 87.3 |
| qwen3.6-36b | hard_003 | 1 | 25.9 | 39.2 |
| qwen3.6-36b | hard_004 | 2 | 33.4 | 57.7 |
| minicpm5-2b | hard_001 | 5 | 81.0 | 96.2 |
| minicpm5-2b | hard_002 | 2 | 31.6 | 31.7 |
| minicpm5-2b | hard_003 | 1 | 22.9 | 35.6 |
| minicpm5-2b | hard_004 | 5 | 74.6 | 74.8 |
| ministral-3-14b | hard_001 | 4 | 43.6 | 56.9 |
| ministral-3-14b | hard_002 | 2 | 15.1 | 15.2 |
| ministral-3-14b | hard_003 | 2 | 178.5 | - |
