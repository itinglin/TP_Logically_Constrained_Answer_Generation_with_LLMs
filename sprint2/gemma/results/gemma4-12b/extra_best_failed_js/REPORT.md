# Exploratory comparison · Gemma4-12B with its best failed JS validator

[Raw files](raw.zip) · [Archive checksum](raw.sha256) · [Experiment index](../../../README.md)

**Gemma4-12B solved 18 of 45 solvable cases with the shared Qwen bundle and 11 of 45 with its own bundle.** Both identified all 26 unsolvable cases in the matched set. The seven-answer difference came from the Hard tier. This experiment is separate from the [official Tests 5 and 8](../plan_d4256deb/REPORT.md).

[Supplementary comparison after recovery](../test5_recovery/REPORT.md)

## Matched comparison

Test 5 had 13 technical failures. We compared the 71 completed problem–wording pairs common to both conditions. They represent 37 problems, some with two wordings.

| Final results | Shared Qwen JS run 1 | Own Gemma JS run 2 |
|---|---:|---:|
| Correct | 44/71 | 37/71 |
| Solvable success (S) | 18/45 | 11/45 |
| Unsolvable detection (U) | 26/26 | 26/26 |
| Harmonic mean (H) | 57.1% | 39.3% |
| False UNSOLVABLE claims | 25/45 | 30/45 |
| Hard correct | 24/27 | 17/27 |
| Hardest correct | 20/44 | 20/44 |
| Mean rounds | 2.30 | 2.96 |
| Answer tokens | 2,227,022 | 2,881,168 |

Nine cases were correct only with Qwen and two only with Gemma. In the Hardest tier, both solved only 2/26 solvable cases. Each also identified all 18 unsolvable cases. On the 57 matched pairs with newly generated Gemma answers, Qwen led 34 to 30. On the other 14, Qwen led 10 to 7.

The Qwen setup used 22.7% fewer answer tokens on matched cases. This excludes interrupted attempts and the cost of generating either validator. The comparison changes the ontology, SHACL and feedback together. A single bundle per condition, stochastic replies and uneven service failures limit generalization. Longer feedback loops and false UNSOLVABLE decisions warrant separate study.

## All scheduled cases

| Condition | Correct | S | U | H | Technical failures |
|---|---:|---:|---:|---:|---:|
| Test 5 · Shared Qwen | 44/84 | 18/56 | 26/28 | 47.8% | 13 |
| Extra · Own Gemma run 2 | 40/84 | 12/56 | 28/28 | 35.3% | 0 |

H is 2SU/(S+U). The full comparison counts technical failures as wrong under the team rule. No shared first replies were substituted in the extra condition.

Of the 44 own-bundle errors, 39 were false UNSOLVABLE claims. Two final answers failed parsing, one used an unknown vocabulary, one failed the identity check and one violated R7. The loop rejected 11 of the 12 final placements that passed Gold. Eight rejections came from [Rule 5](../validators/gemma/SHACL.ttl), which tests for shelf size `:Large` while its message says “Oversized”. Three came from the problem-value consistency check. Gold reads placements against trusted facts, while the loop also checks the facts in the answer.

## Selection and execution

The [five Gemma Test 1 runs](../plan_d4256deb/test1_runs.csv) had no double pass. We selected run 2 because it alone passed the self gate and completed the Gold behaviour check. It matched 297/329 checks with 5/8 rules OK. R4, R5 and R6 were incomplete. Run 1 had an undefined term and runs 3–5 had SPARQL syntax errors. Selection used Loop 1 evidence only. This is a retrospective experiment.

The answer model was Gemma4-12B in both arms. We used the Test 5 settings with 42 problems, pv1 and pv3b, visible SHACL, full graphs, detailed feedback, temperature 0.7, up to five rounds and 32,768 tokens per reply. Gold scoring used each bundle's saved Call C mapping. We reused the 17 direct Test 8 episodes generated with run 2 and generated the other 67 under a separate output path. The earlier Test 8 fallback policy does not apply here.

The 67 new cases used 2,749,514 tokens in 194 replies. Thirteen replies across ten cases reached the length limit. Two of those ten cases still finished correctly. Including the 17 reused episodes gives 3,458,346 tokens across 247 replies. Reused tokens incurred no new calls.

[Experiment settings](experiment.toml) · [Results by tier, wording and source](summary.csv) · [Paired cases](final_cases.csv) · [New attempts](new_attempts.csv) · [New raw results](raw.zip) · [Original file digests](original.sha256)

## Reproduction

Restore the archives as described in the [run instructions](../../../README.md). Run from the repository root. Only the run step needs MAKI credentials. It skips completed episodes. The score step reads the saved mapping and writes Gold results only to new episodes.

```bash
python -m sprint2.gemma.best_failed check
python -m sprint2.gemma.best_failed_report
```
