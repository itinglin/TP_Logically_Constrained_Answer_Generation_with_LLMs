# Sprint 2 · Llama-3.3-70B

**Llama solved 1 of 84 cases with the gold-confirmed Qwen validator and 0 of 84 with its own flawed validator.** Both runs used Llama for answers. Each case is one of 42 problems in one of two wordings.

The only difference in the paired standard runs was `fi_040_pv1`. Llama got it right with Qwen's validator after an incorrect first reply. It missed the other 83 cases with both validators. Changing the feedback format did not increase the number solved. Hiding the SHACL produced the highest observed score, still only 4/84 (4.76%).

For these tasks, Llama struggled to produce correct answers even with a verified validator. The small gains suggest that improving the validator alone was insufficient. A single paired difference cannot establish a general effect of validator quality or isolate reasoning ability as the cause.

## Loop 2 results

| Test and condition | Correct / scored | Technical losses | Correct / planned |
|---|---:|---:|---:|
| 5 · Standard, original | 1/72 | 12 | 1/84 |
| 6 · Raw report | 1/84 | 0 | 1/84 |
| 6 · Plain English | 1/84 | 0 | 1/84 |
| 7 · Hidden SHACL | 4/84 | 0 | 4/84 |
| 7 · Mapping | 2/83 | 1 | 2/84 |
| 7 · Revision | 2/84 | 0 | 2/84 |
| 8 · First-reply fallback | 0/72 | 12 | 0/84 |

The planned denominator counts technical losses as incorrect. Test 8 uses Test 5's first replies because all five Llama Test 1 runs failed the self gate. Its 12 missing cases are the same 12 as in Test 5. The mapping condition lost `fi_021_pv3b`.

## Supplementary comparison

We reran only the 12 Test 5 cases lost to API errors, using the same Qwen bundle. All 12 were scored and all were incorrect, including their first replies. The [paired table](paired.csv) marks these rows as `supplement` and keeps the original 72 as `original`. The combined first-reply score was 0/84. First replies are a pre-feedback baseline and may already include SHACL in the prompt.

The exploratory arm used the Test 5 settings with Llama's own Test 1 JS run 1 and `--allow-unverified`. We ranked scorable failed candidates by fully correct rules, then agreement with gold tests. Runs 1 and 2 each got 4 rules right. Run 1 agreed on 298/329 tests versus 292/329 for run 2. This deliberately selected candidate is separate from official Test 8. The comparison changes the ontology and SHACL together.

## Loop 1 and provenance

Llama completed 30 generation runs across Tests 1–3. None passed both checks. Four Test 2 JN runs passed syntax only. Of 24 available gold evaluations, none passed. Six are marked NA because Test 1 run 5 had invalid Turtle and the five Test 2 J runs lacked final TTL files.

All five Qwen3.8-27B-Thinking Test 1 runs passed both checks. The model-filtered pick selected JS run 1 for Tests 5–7. The experiments used [run_test_plan.py at d4256deb8](https://github.com/itinglin/TP_Logically_Constrained_Answer_Generation_with_LLMs/blob/d4256deb82ffb2a98bd43c23915ad9ab7eaa2741/run_test_plan.py) from commit `d4256deb82ffb2a98bd43c23915ad9ab7eaa2741`, with `qwen3.8-27b-thinking` for Call C mapping and the repository's gold checker for scoring. Loop 2 allowed up to five rounds and 32,768 tokens per call.

- [Loop 1 run-level checks](loop1.csv)
- [Loop 2 scored cases](loop2.csv), including separate recovery and exploratory rows
- [Original missing cases](missing.csv)
- [Validator files and selected gold evaluation fields](validators/)
