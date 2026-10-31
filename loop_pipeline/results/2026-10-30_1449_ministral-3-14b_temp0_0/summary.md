# Experiment 2026-10-30_1449_ministral-3-14b_temp0_0

- **note**: Temperature sensitivity: ministral-3-14b temp 0.0
- **wall-clock seconds**: 194.0
- **started**: 2026-10-30T14:49:18+01:00
- **finished**: 2026-10-30T14:52:31+01:00
- **max_rounds**: 5
- **temperature**: 0.0
- **feedback_mode**: detailed
- **precheck**: False
- **case_ids**: ['easy_001', 'easy_002', 'easy_003', 'medium_001', 'medium_002', 'medium_004', 'hard_001', 'hard_002', 'hard_003', 'hard_004']
- **error** ministral-3-14b: BadRequestError: Error code: 400 - {'error': {'message': 'litellm.ContextWindowExceededError: litellm.BadRequestError: ContextWindowExceededError: Hosted_vllmException - {"error":{"message":"This model\'s maximum context length is 32768 tokens. However, you requested 0 output tokens and your prompt contains 32891 input tokens, for a total of 32891 tokens. Please reduce the length of the input prompt or the number of requested output tokens. (parameter=input_tokens, value=32891)","type":"BadRequestError","param":"input_tokens","code":400}}\nmodel=ministral-3-14b. context_window_fallbacks=None. fallbacks=None.\n\nSet \'context_window_fallback\' - https://docs.litellm.ai/docs/routing#fallbacks. Received Model Group=ministral-3-14b\nAvailable Model Group Fallbacks=None', 'type': None, 'param': None, 'code': '400'}}

## 1. Outcome per case (rN = rounds used)

| model | easy_001 (solv) | easy_002 (unsolv) | easy_003 (solv) | medium_001 (solv) |
|---|---|---|---|---|
| ministral-3-14b | UNSOLVABLE wrong (r2) | UNSOLVABLE ok (r3) | UNSOLVABLE wrong (r3) | incomplete (r4) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ministral-3-14b | 0/3 | 3 | 0 | - | 1/1 | 2 | 11/12 | 31304 | 5275 | 193 | 188 | 46.9 | 15.6 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| ministral-3-14b | easy_001 | 1 -> UNSOLVABLE (-1/+0) | Turtle syntax x1 |
| ministral-3-14b | easy_002 | 5 -> 3 (-0/+1) -> UNSOLVABLE (-2/+0) | Rule 3 x7, Rule 4 x1 |
| ministral-3-14b | easy_003 | 3 -> 1 (-2/+1) -> UNSOLVABLE (-1/+0) | Rule 3 x3, Given facts x1 |
| ministral-3-14b | medium_001 | 13 -> 2 (-9/+1) -> 1 (-1/+1) -> 2 (-1/+1) | Given facts x12, Rule 3 x4, Rule 4 x2 |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| ministral-3-14b | easy_001 | 1 | 0 | 1 | - | - | 2002 | 165 | 1.5 |
| ministral-3-14b | easy_001 | 2 | 1 | UNSOLVABLE | Turtle syntax @ - | none | 2288 | 53 | 0.5 |
| ministral-3-14b | easy_002 | 1 | 1 | 5 | - | - | 2008 | 267 | 1.7 |
| ministral-3-14b | easy_002 | 2 | 1 | 3 | none | Rule 4 @ S3 | 2539 | 267 | 1.8 |
| ministral-3-14b | easy_002 | 3 | 1 | UNSOLVABLE | Rule 3 @ S1, Rule 4 @ S3 | none | 2960 | 179 | 1.1 |
| ministral-3-14b | easy_003 | 1 | 1 | 3 | - | - | 1994 | 222 | 1.4 |
| ministral-3-14b | easy_003 | 2 | 1 | 1 | Rule 3 @ S2, Rule 3 @ S3 | Given facts @ - | 2386 | 252 | 1.6 |
| ministral-3-14b | easy_003 | 3 | 1 | UNSOLVABLE | Given facts @ - | none | 2698 | 74 | 0.5 |
| ministral-3-14b | medium_001 | 1 | 1 | 13 | - | - | 2360 | 303 | 2.1 |
| ministral-3-14b | medium_001 | 2 | 1 | 2 | Given facts @ B1, Given facts @ B2, Given facts @ B3, Given facts @ B4 (+5 more) | Rule 3 @ S2 | 3064 | 422 | 2.4 |
| ministral-3-14b | medium_001 | 3 | 1 | 1 | Rule 3 @ S2 | Rule 4 @ S4 | 3608 | 422 | 2.4 |
| ministral-3-14b | medium_001 | 4 | 1 | 2 | Rule 4 @ S4 | Rule 3 @ S2 | 4090 | 28678 | 170.7 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| ministral-3-14b | easy_001 | 2 | 2.0 | 3.0 |
| ministral-3-14b | easy_002 | 3 | 4.5 | 5.6 |
| ministral-3-14b | easy_003 | 3 | 3.4 | 4.4 |
| ministral-3-14b | medium_001 | 4 | 177.7 | - |
