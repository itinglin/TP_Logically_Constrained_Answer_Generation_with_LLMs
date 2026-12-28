# minicpm5-2b · December 26 pipeline plan

[Raw files](raw.zip) · [Archive checksum](raw.sha256) · [Experiment index](../../../README.md)

**minicpm5-2b produced 84 final answers in 84 cases with the shared Qwen3.8-27B-Thinking validator.** 43 were correct. 59 were UNSOLVABLE claims, of which 27 were right and 32 were wrong. 19 were RDF answers, of which 16 passed Gold. Six had no usable answer. No case had a technical failure.

minicpm5-2b has no validator of its own. None of its five Test 1 runs passed the self gate, so Test 8 contains only first replies.

## Final results

| Setup | Correct | Solved (S) | Unsolvable detected (U) | H | Technical failures |
|---|---:|---:|---:|---:|---:|
| Test 5 · Shared Qwen3.8-27B-Thinking | 43/84 | 16/56 | 27/28 | **44.1%** | 0 |
| Test 8 · First replies only | 28/84 | 6/56 | 22/28 | **18.9%** | 0 |

Test 5 led by 25.2 percentage points in H using unrounded scores. The 84 cases are the same in both rows. Test 8 is the first reply of the Test 5 episode for each case, so the difference measures what the loop added.

| Cases (Test 5 against its own first reply) | Count |
|---|---:|
| Wrong first reply, right final answer | 16 |
| Right first reply, wrong final answer | 1 |
| Right in both | 27 |
| Wrong in both | 40 |

[Summary by tier and wording](test5_8_summary.csv) · [First and final answers](test5_8_cases.csv) · [Rounds in completed episodes](generated_rounds.csv) · [Tier and wording, long form](main_by_tier_wording.csv) · [First to final](main_first_to_final.csv)

## What changed

The plan pins [d4256deb](https://github.com/itinglin/TP_Logically_Constrained_Answer_Generation_with_LLMs/tree/d4256deb82ffb2a98bd43c23915ad9ab7eaa2741), the same commit as the Gemma4-12B report. minicpm5-2b belongs to the WIDER models, like Gemma4-12B. It runs Tests 1, 5 and 8 only. Tests 2, 3, 6 and 7 cover core models only.

| Setting | December 26 plan, minicpm5-2b |
|---|---|
| Loop 1 | JS, five runs, self gate, free naming, up to 8 rounds, temperature 0.2 |
| Answer limit | 32,768 tokens per reply |
| Independent mapping | Qwen3.8-27B-Thinking writes the scoring mapping after answer generation |
| Loop 2 | Full graph, visible SHACL, detailed feedback, no in-loop mapping, no revisions, temperature 0.7, up to 5 rounds |
| Dataset | 15 Hard + 27 Hardest problems, each in pv1 and pv3b (84 cases, 56 solvable, 28 unsolvable) |

Settings: [plan.toml](plan.toml) (extracted by hand, not executable) · [Loop 1 experiment.json](loop1_experiment.json) · [source config](source_config_plan_JS_self_owl2shacl_clauses.toml).

## Test 1 · Generating and checking the validator

| Run | Rounds | Self gate | Failed stage in the 8 rounds | Replies cut at 32,768 tokens | Gold result | minicpm5-2b tokens | Test 8 cases |
|---|---:|---|---|---:|---|---:|---:|
| 1 | 8 | Fail | format 8 | 7 | Not scored | 280,417 | 17 first replies |
| 2 | 8 | Fail | format 8 | 5 | Not scored | 196,881 | 17 first replies |
| 3 | 8 | Fail | format 5, ontology 1, ontology_syntax 2 | 8 | Not scored | 432,494 | 17 first replies |
| 4 | 8 | Fail | format 8 | 4 | Not scored | 184,531 | 17 first replies |
| 5 | 8 | Fail | format 5, ontology 1, ontology_syntax 2 | 4 | Not scored | 222,630 | 16 first replies |

**0 of 5 runs passed the self gate.** All five used all 8 rounds. Of 40 replies, 28 were cut by the 32,768-token limit. The runs used 1,316,953 tokens in 7,594 seconds.

Gold scoring needs a run that passed the self gate and a scoring mapping. Neither exists, so the Gold column is empty. Only runs 3 and 5 published files. We checked them with rdflib and corrected nothing:

- Run 3: `SHACL.ttl` parses (120 triples). `Ontology.ttl` does not parse. It uses `owl:` without a `@prefix owl:` line.
- Run 5: neither `Ontology.ttl` nor `SHACL.ttl` parses (syntax error at line 2).
- Runs 1, 2 and 4 published no files.

[Run-level results](test1_runs.csv) · [Round history](test1_rounds.csv) · [Assignment](test8_assignment.csv) · [Test 1 summary of the experiment](loop1_summary.md) · [Published files of runs 3 and 5](../validators/)

## How to interpret Tests 5 and 8

Test 5 measures answering with one shared validator that passed both checks. Test 8 spreads the 84 cases over the five own Test 1 runs. A run that fails the self gate falls back to the first Test 5 reply for that exact problem and wording. All five runs failed, so all 84 cases use the fallback. [first_reply_t8.json](first_reply_t8.json) lists them. The first reply saw the shared SHACL in its prompt. It measures performance before feedback, not performance without SHACL.

S is the share of 56 solvable cases solved. U is the share of 28 unsolvable cases detected. H is 2SU/(S+U). A case counts as correct when its outcome is solved or unsolvable_correct. The 84 cases repeat 42 problems.

## Test 5 · Shared validator

The shared [Test 1 selection](../validators/shared_shapes.json) is Qwen3.8-27B-Thinking, JS, Hard, free, run 1. Its self gate passed in 3 rounds. The [Gold audit](../validators/qwen3.8-27b-thinking_run1/evaluation.json) reports 8/8 rules and 329/329 matching checks. Its ontology check was not run (`ontology_checked` is false). Gold scoring used [the Call C mapping](../validators/qwen3.8-27b-thinking_run1/mapping_qwen3.8-27b-thinking.json), which used 2,913 tokens.

| Tier | Cases | Correct | S | U | H | False UNSOLVABLE |
|---|---:|---:|---:|---:|---:|---:|
| Hard · first reply | 30 | 16 | 6/20 | 10/10 | 46.2% | 8 |
| Hard · final | 30 | 24 | 14/20 | 10/10 | 82.4% | 3 |
| Hardest · first reply | 54 | 12 | 0/36 | 12/18 | 0.0% | 26 |
| Hardest · final | 54 | 19 | 2/36 | 17/18 | 10.5% | 29 |

The loop added eight solved Hard cases (6 to 14) and two solved Hardest cases (0 to 2). On Hardest, 29 of 36 solvable cases still ended with an UNSOLVABLE claim. By wording, pv1 scored 21/42 (H 40.0%) and pv3b 22/42 (H 47.8%).

The 59 final UNSOLVABLE claims included 27 correct and 32 incorrect decisions. Of the 19 final RDF answers, 16 passed Gold. One violated rules and two failed the identity check. Six cases ended with no usable answer: five solvable cases with no answer in the reply and one unsolvable case that failed parsing.

Across 245 replies in completed episodes, 40 reached the Gold SHACL. Among these, R3 failed in 12 replies, R4 in 11, R7 in 10, R5 in 4, R6 in 3 and R2 in 2. Each rule counts once per reply. Of the 245 replies, 33 reached the length limit, and all 33 had no usable answer. 15 of the 33 were first replies. 22 episodes had at least one capped reply, and 8 of them still finished correct.

From first reply to final answer, 34 solvable cases began with a false UNSOLVABLE claim. 6 of them ended as valid solutions, 24 stayed UNSOLVABLE, and four ended invalid or without an answer. Overall false UNSOLVABLE claims moved from 34 to 32.

For the 25 final answers that were not UNSOLVABLE claims (the final report calls them solutions), the loop's own check and Gold agreed every time: 16 passed both and 9 failed both. In three episodes (fi_015 pv1, fi_018 pv3b, fi_039 pv1) a Gold-valid reply came before the last round, and the loop rejected it on the problem-values check. [Rules per reply](main_rule_violations.csv) · [Loop against Gold](main_loop_vs_gold.csv) · [Problem level](main_problem_level.csv)

## Test 8 · First replies

The [assignment](test8_assignment.csv) allocated 17, 17, 17, 17 and 16 cases to runs 1 to 5. Each is a first reply from the matching Test 5 episode. No case ran on a minicpm5-2b validator. Of the 84 first replies:

| First reply | Solvable (56) | Unsolvable (28) |
|---|---:|---:|
| Claims UNSOLVABLE | 34 (all wrong) | 22 (right) |
| Valid solution (Gold) | 6 | 0 |
| Invalid solution | 6 (4 Gold violations, 2 identity failures) | 0 |
| No usable answer | 10 (9 no answer, 1 parse failure) | 6 |

15 of the 84 first replies hit the length limit. Gold scoring of the first replies uses the same mapping as Test 5. This subset has no counterpart to Gemma's 17 direct cases, because no minicpm5-2b validator passed its gate.

## Execution and token use

Test 5 ran from 27 December 23:51 to 28 December 02:30 with 4 workers. `failed.json` is empty. Three cases (fi_005 pv3b, fi_006 pv1, fi_007 pv1) needed a second attempt folder. Interrupted attempts used 60,514 tokens in those three cases.

Completed episodes used 5,249,433 answer tokens in 245 replies, 62,493 per episode. Mean rounds were 2.92. Including interrupted attempts the total is 5,309,947. First replies alone used 1,966,363 tokens, 23,409 per case. Time in the CSV files sums measured episode times, including server waits.

[Token table](main_tokens.csv) · [Raw archive](raw.zip) · [Original file digests](original.sha256)

The archive holds the result folders as run. Machine-specific paths (the local checkout and user name) were replaced by `<repo>` and `<user>`. `original.sha256` lists the digests of the files before this replacement.
