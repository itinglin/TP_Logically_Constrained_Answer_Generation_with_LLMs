# Exploratory comparison · minicpm5-2b with a flawed validator (proxy)

[Raw files](raw.zip) · [Archive checksum](raw.sha256) · [Experiment index](../../../README.md)

**minicpm5-2b solved 16 of 56 solvable cases with the shared Qwen3.8-27B-Thinking bundle and 6 of 56 with a flawed bundle.** With the flawed bundle it called all 28 unsolvable cases unsolvable, but it also called 39 of the 56 solvable cases unsolvable. Eight of the ten solved cases that separate the two cells are on the Hard tier (14/20 against 6/20). This experiment is separate from the [official Tests 5 and 8](../plan_d4256deb/REPORT.md).

**Proxy caveat.** minicpm5-2b has no validator of its own, so there is no "best failed attempt" of its own to fix, as in the Gemma4-12B experiment. We used the bundle of **maki-chat Test 1 run 2** instead. It is a different model's validator. It differs from Gemma's flawed bundle in two ways. Gemma's bundle passed its self gate and scored 5/8 rules in the Gold audit. The proxy failed its self gate after 8 rounds and scored 6/8 rules and 232/329 checks. The result shows the effect of a weaker validator of this kind on minicpm5-2b. It is not the identical experiment.

## Matched comparison

Both cells have results for all 84 cases (no technical failures), so the comparison uses all 84 cases.

| Final results | Shared Qwen3.8-27B-Thinking run 1 | Flawed maki-chat run 2 |
|---|---:|---:|
| Correct | 43/84 | 34/84 |
| Solvable success (S) | 16/56 | 6/56 |
| Unsolvable detection (U) | 27/28 | 28/28 |
| Harmonic mean (H) | 44.1% | 19.4% |
| False UNSOLVABLE claims | 32/56 | 39/56 |
| Hard correct | 24/30 | 16/30 |
| Hardest correct | 19/54 | 18/54 |
| Hard solvable solved | 14/20 | 6/20 |
| Hardest solvable solved | 2/36 | 0/36 |
| Mean rounds | 2.92 | 3.23 |
| Answer tokens (84 completed episodes) | 5,249,433 | 6,128,561 |

Of the 84 cases, 31 were correct in both cells, 12 only with the shared bundle, 3 only with the flawed bundle and 38 in neither. The flawed bundle used 16.7% more answer tokens. The shared bundle used 14.3% fewer. This excludes the cost of generating either validator.

| Exact two-sided McNemar test, shared against flawed | Only shared | Only flawed | p |
|---|---:|---:|---:|
| All 84 cases | 12 | 3 | 0.035 |
| Solvable cases (56) | 12 | 2 | 0.013 |
| Unsolvable cases (28) | 0 | 1 | 1.0 |
| Hard (30) | 10 | 2 | 0.039 |
| Hardest (54) | 2 | 1 | 1.0 |

A sign test over 42 problems (ties dropped) gives 9 against 2 and p = 0.065. The two wordings of one problem are related observations, so the case-level p-values are optimistic. Each cell is one run at temperature 0.7 with one bundle. Treat the tests as descriptive.

A second comparison uses the maki-chat run 1 bundle, which passed both gates (8/8 rules, 329/329 checks). Its cell is the [extra maki-chat run 1 cell](../extra_makichat_run1/REPORT.md), with four cases missing that count as wrong. Against the flawed bundle it scored 39/84 and 34/84 (9 only maki, 4 only flawed, p = 0.267). On solvable cases the difference was 15 against 6 (9 against 0, p = 0.004). The shared Qwen bundle and the maki-chat run 1 bundle are not distinguishable (43 against 39 correct, 8 against 4, p = 0.388).

## All scheduled cases

| Condition | Correct | S | U | H | Technical failures |
|---|---:|---:|---:|---:|---:|
| Test 5 · Shared Qwen3.8-27B-Thinking | 43/84 | 16/56 | 27/28 | 44.1% | 0 |
| Extra · Flawed maki-chat run 2 | 34/84 | 6/56 | 28/28 | 19.4% | 0 |
| Extra · Flawed maki-chat run 2, first replies | 27/84 | 4/56 | 23/28 | 13.1% | 0 |

H is 2SU/(S+U). No first replies were substituted.

Of the 50 flawed-bundle errors, 39 were false UNSOLVABLE claims. The other 11 were solvable cases with a final answer that was not accepted: seven invalid solutions and four with no usable answer. The remaining outcome counts are in [cases.csv](cases.csv). From first reply to final answer, false UNSOLVABLE claims rose from 29 to 39. Nine cases changed from wrong to right and two from right to wrong.

## Why the loop did not accept good answers

Gold found 26 valid replies among the 271 replies of the flawed cell. The loop rejected all 26. They fall in 12 episodes. In 10 of those episodes a Gold-valid reply came before the last round, and the loop kept going. All six solved cases used the full five rounds, and none stopped early. In the shared cell, by contrast, the loop rejected 3 of 19 Gold-valid replies, and 16 final answers were accepted by both.

The loop's feedback names Rule3Shape in 26 of the rejected replies, the problem-values check in 6, Rule 5 in 3 and Rule7Clause2Shape in 2 (a reply can fail several). The loop never accepted a reply that Gold rejected (0 of 35 Gold-violating replies, 0 of 21 and 0 of 21 in the other two cells). We did not analyse why Rule3Shape rejects valid replies. The Gold audit marks Rule 3 incomplete in this bundle.

Gold-checked replies were 61 of 271 (22.5%). Among them R4 failed in 19 replies, R3 in 16, R7 in 12 and R2 in 8. 43 replies reached the length limit, 41 of them with no usable answer.

## Selection and execution

The bundle is `Shape synthesis loop/results/2026-12-26_2103_tp1_JS_maki-chat/maki-chat/Hard/run2/final`. Its [status](../validators/maki-chat_run2/status.json) shows `verified: false` after 8 rounds. Its [Gold audit](../validators/maki-chat_run2/evaluation.json) shows 6/8 rules and 232/329 matching checks. R3 and R9 are incomplete. Gold scoring used the bundle's own saved Call C mapping (3,224 tokens).

minicpm5-2b answered all 84 cases with the Test 5 settings: 42 problems, pv1 and pv3b, visible SHACL, full graphs, detailed feedback, temperature 0.7, up to five rounds and 32,768 tokens per reply, 4 cases at a time, at most 2 attempts per case. The command is identical to Test 5 flag by flag except for `--bundle`, the output folder and `--allow-unverified`. The loader refuses a bundle that failed its gate unless this existing flag is given. The first start (28 December 08:58) stopped with 0 model calls for that reason. The run restarted at 09:02, finished with 84 result files and an empty `failed.json`, and was scored at 10:19.

43 replies reached the length limit across 271 replies. The cell used 6,128,561 answer tokens, 72,959 per episode. No attempt was interrupted.

[Experiment settings](../plan_d4256deb/plan.toml) · [Results by tier, wording and stage](summary.csv) · [Tier and wording, long form](flawed_by_tier_wording.csv) · [Cases](cases.csv) · [Rounds](rounds.csv) · [Attempts](attempts.csv) · [Original file digests](original.sha256)

## Reproduction

Restore the archive at the repository root of commit d4256deb, as described in the [run instructions](../../../README.md). Place the bundle files under `validators/maki-chat_run2/` at the bundle path above. The scoring step reads saved results only and makes no model calls.

```bash
PYTHONUTF8=1 PYTHONPATH=. python scripts/cell_tables.py --cell loop_pipeline/results_test_plan/x5_flawed_makichat_run2/minicpm5-2b/shared --bundle "Shape synthesis loop/results/2026-12-26_2103_tp1_JS_maki-chat/maki-chat/Hard/run2/final" --label x5_flawed_makichat_run2
```
