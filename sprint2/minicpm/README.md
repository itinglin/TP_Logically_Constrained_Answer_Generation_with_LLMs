# Sprint 2 · minicpm5-2b experiments

minicpm5-2b (a 2B model) answered every problem in three Loop 2 settings, and it has no usable validator of its own. **With the shared Qwen3.8-27B-Thinking validator it scored 43/84 (S 16/56, U 27/28, H 44.1%). Its first replies alone scored 28/84 (H 18.9%). With a flawed validator it scored 34/84 (H 19.4%). The loop added 15 correct cases with the good validator. With the flawed validator it rejected all 26 valid replies. As for Gemma4-12B, the main error was calling solvable problems unsolvable: 32 of 56.**

## Key insights

All cells use the same 84 cases (42 problems, pv1 and pv3b; 56 solvable, 28 unsolvable) and the same commit. Each case is one problem and wording. Test 8 consists only of first replies, because no minicpm5-2b validator passed its gate.

| Measure | Test 5 · Qwen3.8-27B-Thinking SHACL | Extra · maki-chat run 1 SHACL | Extra · flawed maki-chat run 2 SHACL | Test 8 · first replies |
|---|---:|---:|---:|---:|
| Total correct | **43/84** | 39/84 | 34/84 | 28/84 |
| Solvable cases solved (S) | **16/56** | 15/56 | 6/56 | 6/56 |
| Hard · solvable cases solved | **14/20** | 15/20 | 6/20 | 6/20 |
| Hardest · solvable cases solved | **2/36** | 0/36 | 0/36 | 0/36 |
| Correct UNSOLVABLE decisions on impossible cases (U) | 27/28 | 24/28 | **28/28** | 22/28 |
| Solvable cases incorrectly called UNSOLVABLE | 32/56 | 34/56 | 39/56 | 34/56 |
| H score | **44.1%** | 40.8% | 19.4% | 18.9% |
| Mean rounds | 2.92 | 3.01 (80 episodes) | 3.23 | 1 |
| Answer tokens per case | 62,493 | 63,500 (80 episodes) | 72,959 | 23,409 |

The maki-chat run 1 cell has four cases without a result. They count as wrong in the totals, S, U and H, and are left out of the rounds and token means. A rerun of those four cases solved none and changed no score ([report](results/minicpm5-2b/extra_makichat_run1/REPORT.md)). Test 8 tokens are those of the first replies of the Test 5 episodes.

1. **The main error was giving up on solvable problems.** In the Test 5 cell, 32 of 56 solvable cases ended with an UNSOLVABLE claim. On Hardest the figure was 29 of 36, and only 2 of 36 were solved. On Hard the loop raised solved cases from 6/20 to 14/20. The 15 first replies that hit the 32,768-token limit had no usable answer, and so did every one of the 33 capped replies.
2. **A flawed validator cost solved cases on Hard.** With the flawed bundle, 6/20 Hard solvable cases were solved instead of 14/20. Hardest stayed near zero in both (0/36 and 2/36). Exact McNemar tests on 84 paired cases give p = 0.035 for all cases and p = 0.039 for Hard. One run per cell makes these descriptive. In the flawed cell the loop rejected all 26 replies that Gold judged valid, and all six solved cases used the full five rounds. The Gold audit of that bundle shows 6/8 rules and 232/329 matching checks.
3. **The loop gave the Test 5 cell most of its score.** Against its own first replies, the loop turned 16 wrong cases right and one right case wrong. First replies scored H 18.9%, final answers 44.1%. With the flawed bundle false UNSOLVABLE claims rose from 29 to 39. With the shared bundle they fell from 34 to 32.
4. **minicpm5-2b could not write a validator.** All five Test 1 runs used all 8 rounds and none passed the self gate. 28 of 40 replies were cut by the 32,768-token limit. See the validator status below.

[Test 5 and 8 report](results/minicpm5-2b/plan_d4256deb/REPORT.md) · [Results by tier and wording](results/minicpm5-2b/plan_d4256deb/test5_8_summary.csv) · [First and final cases](results/minicpm5-2b/plan_d4256deb/test5_8_cases.csv) · [Flawed validator report](results/minicpm5-2b/extra_flawed_validator/REPORT.md) · [maki-chat run 1 cell](results/minicpm5-2b/extra_makichat_run1/REPORT.md)

## Results by tier and wording

Final answers. S is solvable cases solved, U is unsolvable cases detected.

| Cell | Hard (30 cases) S · U · H | Hardest (54 cases) S · U · H | pv1 correct (H) | pv3b correct (H) |
|---|---|---|---|---|
| Test 5 · Qwen3.8-27B-Thinking | 14/20 · 10/10 · 82.4% | 2/36 · 17/18 · 10.5% | 21/42 (40.0%) | 22/42 (47.8%) |
| Extra · maki-chat run 1 | 15/20 · 10/10 · 85.7% | 0/36 · 14/18 · 0.0% | 17/42 (37.0%) | 22/42 (44.4%) |
| Extra · flawed maki-chat run 2 | 6/20 · 10/10 · 46.2% | 0/36 · 18/18 · 0.0% | 18/42 (25.0%) | 16/42 (13.3%) |
| Test 8 · first replies | 6/20 · 10/10 · 46.2% | 0/36 · 12/18 · 0.0% | 11/42 (12.9%) | 17/42 (24.8%) |

The maki-chat run 1 row counts the four missing cases (two Hard, two Hardest) as wrong.

## Repeats and thinking-off ablation

Added after the first version of this folder. Both are outside the plan (commit d4256deb). Same 84 cases and settings as Test 5, unless stated.

**Repeats (n = 2 runs per cell; both values are shown, no confidence interval is claimed).** [Report](results/minicpm5-2b/extra_repeats/REPORT.md) · [Summary per cell](results/minicpm5-2b/extra_repeats/summary_per_cell.csv)

| Cell | Run 1 | Run 2 |
|---|---|---|
| Test 5 · Qwen3.8-27B-Thinking SHACL | S 16/56 · U 27/28 · H 44.1% | S 14/56 · U 28/28 · H 40.0% |
| Flawed maki-chat run 2 SHACL | S 6/56 · U 28/28 · H 19.4% | S 8/56 · U 28/28 · H 25.0% |

The H score moves by about 0.04 (main) and 0.06 (flawed) between runs. The flawed validator is worse in both runs, but the evidence is weaker than run 1 alone suggested: run 1 gave p = 0.035, run 2 alone gives p = 0.109, and both runs paired by case give p = 0.027 (exact McNemar). The effect sits in Hard solvable cases only. Hardest stays near zero. Run 2 was restarted at 18:04 with a driver that waits for DNS and allows up to 8 attempts per case, because laptop sleeps broke the network after each wake-up. Only completed attempts count.

**Thinking-off ablation.** [Report](results/minicpm5-2b/extra_nothink_ablation/REPORT.md) · [Loop 1 comparison](results/minicpm5-2b/extra_nothink_ablation/loop1_plan_vs_nothink.csv) · [Tables](results/minicpm5-2b/extra_nothink_ablation/tables_main_maki_flawed_own.md) · [Patch](results/minicpm5-2b/extra_nothink_ablation/ablation_nothink.patch)

The chat-template parameter `enable_thinking=False` was used in Loop 1 only, through a three-line patch that is not part of the plan. Test 1 still gives 0 of 5 runs through the self gate and 0 of 5 through the gold check. Replies cut by the token limit fall from 28 of 40 (70%) to 8 of 40 (20%), all 8 in one run, and completion tokens per reply fall from 25.3k to 12.5k. The runs now fail on format, Turtle syntax and SPARQL errors. Only one run produced parseable files ([validator](results/minicpm5-2b/validators/minicpm5-2b_nothink_1801_run1/)). It fails its gold check at the SPARQL stage and its ontology does not declare Book, Shelf, Topic or Series. Loop 2 with this validator (`--allow-unverified`): S 10/56, U 28/28, H 30.3%, 40 solvable cases called UNSOLVABLE. No difference from the other cells is significant (exact McNemar p = 0.23 against the Qwen cell, 1.0 against maki-chat run 1, 0.29 against the flawed cell). The validator rests on one weak run and one sample of Loop 2. A sixth, unscored Loop 1 run exists because two restarts overlapped. It is not used. Interrupted jobs were repeated with extra attempts (3, 4 or 6), not the plan's 2.

The recovery of the four missing maki-chat cases is in this folder's report as well (all four are wrong, the cell stays at H 40.8%).

## Comparison with Gemma4-12B

Gemma4-12B ran on the same commit, dataset and Loop 2 settings. The numbers in the first two columns come from the [Gemma README](https://github.com/itinglin/TP_Logically_Constrained_Answer_Generation_with_LLMs/tree/main/sprint2/gemma). They use her **recovery supplement**, which replaces 13 service failures with rerun results. The original two-attempt Test 5 scored 44/84 and H 47.8% with 13 technical failures. minicpm5-2b had no technical failures in its Test 5 cell, so no recovery applies to it.

| Measure | Gemma · Qwen JS run 1 | Gemma · own JS run 2 | minicpm · Qwen3.8-27B-Thinking | minicpm · flawed maki-chat run 2 |
|---|---:|---:|---:|---:|
| Hard · solvable solved | 17/20 | 9/20 | 14/20 | 6/20 |
| Hardest · solvable solved | 3/36 | 3/36 | 2/36 | 0/36 |
| Correct UNSOLVABLE on impossible cases | 28/28 | 28/28 | 27/28 | 28/28 |
| Solvable called UNSOLVABLE | 31/56 | 39/56 | 32/56 | 39/56 |
| Total correct | 48/84 | 40/84 | 43/84 | 34/84 |
| H score | 52.6% | 35.3% | 44.1% | 19.4% |
| Mean rounds | 2.38 | 2.94 | 2.92 | 3.23 |
| Answer tokens in completed episodes | 2,789,058 | 3,458,346 | 5,249,433 | 6,128,561 |

What agrees: false UNSOLVABLE claims are the largest error for both models, a weaker validator lowers Hard performance by 8 solved cases in both (17 to 9, 14 to 6), and Hardest stays almost unsolved. What does not match: the validators differ. Gemma's own validator passed its self gate and scored 5/8 rules in the Gold audit. The minicpm5-2b proxy is a maki-chat bundle that failed its self gate and scored 6/8 rules. Her Qwen bundle (SHACL digest 0f1947d4...) and ours (94816acf...) are different generations of the same method and model. The models also differ in the loop's effect. For Gemma the loop changed four cases from wrong to right and none the other way. False UNSOLVABLE claims rose from 15 to 25 in her original Test 5. For minicpm5-2b the loop changed 16 cases to right and one to wrong. Token counts follow different reply lengths and are not a ranking of the models.

## Experiment files

minicpm5-2b has **no usable own validator**. None of the five Test 1 runs passed the self gate (0 of 5 verified). Run 3's SHACL parses, but its ontology uses an unbound `owl:` prefix. Run 5's files do not parse. Runs 1, 2 and 4 published no files. Nothing was corrected by hand. Test 8 therefore consists only of first replies, and the flawed-validator cell uses the maki-chat run 2 bundle as a proxy for Gemma's "best failed attempt" experiment.

| Experiment | Validator in Loop 2 | Evidence | Settings |
|---|---|---|---|
| 1 · Test 1 own validator | [minicpm5-2b JS runs 1-5](results/minicpm5-2b/validators/): none passed | [Test 1 table](results/minicpm5-2b/plan_d4256deb/REPORT.md#test-1--generating-and-checking-the-validator) · [Runs](results/minicpm5-2b/plan_d4256deb/test1_runs.csv) · [Rounds](results/minicpm5-2b/plan_d4256deb/test1_rounds.csv) · [Raw](results/minicpm5-2b/plan_d4256deb/loop1_raw.zip) | [Loop 1 experiment.json](results/minicpm5-2b/plan_d4256deb/loop1_experiment.json) · [Source config](results/minicpm5-2b/plan_d4256deb/source_config_plan_JS_self_owl2shacl_clauses.toml) |
| 2 · Shared validator (Tests 5 and 8) | [Qwen3.8-27B-Thinking JS, run 1](results/minicpm5-2b/validators/qwen3.8-27b-thinking_run1/) passed both gates | [Report](results/minicpm5-2b/plan_d4256deb/REPORT.md) · [Tests 5 and 8](results/minicpm5-2b/plan_d4256deb/test5_8_summary.csv) | [Plan manifest](results/minicpm5-2b/plan_d4256deb/plan.toml) |
| 3 · maki-chat run 1 validator | [maki-chat JS, run 1](results/minicpm5-2b/validators/maki-chat_run1/) passed both gates | [Report](results/minicpm5-2b/extra_makichat_run1/REPORT.md) · [Scores](results/minicpm5-2b/extra_makichat_run1/summary.csv) | [Plan manifest](results/minicpm5-2b/plan_d4256deb/plan.toml) (same settings as Test 5) |
| 4 · Flawed validator (proxy) | [maki-chat JS, run 2](results/minicpm5-2b/validators/maki-chat_run2/) failed its self gate and scored 6/8 in the Gold audit | [Report](results/minicpm5-2b/extra_flawed_validator/REPORT.md) · [Scores](results/minicpm5-2b/extra_flawed_validator/summary.csv) | [Plan manifest](results/minicpm5-2b/plan_d4256deb/plan.toml) plus `--allow-unverified` |

Experiments 3 and 4 are outside the plan. Tests 2, 3, 6 and 7 do not apply to minicpm5-2b, which is a WIDER model like Gemma4-12B.

Each result folder has a `raw.zip` with repository-relative paths (result.json, stats.jsonl, answer round files, problem.txt, run.log) and a `raw.sha256` file. All archives are under 2 MB. The archives of the repeats and the thinking-off ablation only had the user name replaced by `<user>` and have no `original.sha256`. In the archives, the local checkout path and user name were replaced by `<repo>` and `<user>`. Each folder has an `original.sha256` with the digests of the files before this replacement. S, U and H are as defined in the Gemma README: H is the harmonic mean of S and U, and each wording counts as one case. A different ontology and different feedback accompany each validator, so these results cannot isolate the effect of SHACL alone.

## Reproduce the tables offline

Use a checkout of commit d4256deb with Python 3.11+ and the project dependencies, on Windows (the saved paths use backslashes). The scripts read only saved files and make no model calls. They write to hard-coded folders, `~/tp_minicpm_results/analysis` and `~/tp_minicpm_results/analysis_extra`, and need the Gold evaluator and `run_test_plan.py` from the checkout.

1. Extract the archives at the repository root, for example `python -m zipfile -e results/minicpm5-2b/plan_d4256deb/raw.zip <repo>`. Do the same for the other `raw.zip` files and `loop1_raw.zip`.
2. Copy each folder in `results/minicpm5-2b/validators/` to its original bundle path under `Shape synthesis loop/results/`: `2026-12-27_2228_tp1_JS_qwen3.8-27b-thinking/qwen3.8-27b-thinking/Hard/run1/final`, `2026-12-26_2103_tp1_JS_maki-chat/maki-chat/Hard/run1/final` and `.../run2/final`. Put `evaluation.json` in the `evaluation` subfolder.
3. From the repository root, run the following (`scripts/` is the folder of this package):

```bash
PYTHONUTF8=1 PYTHONPATH=. python scripts/minicpm_plan_tables.py --loop2
PYTHONUTF8=1 PYTHONPATH=. python scripts/cell_tables.py --cell loop_pipeline/results_test_plan/t5_standard_makichat_shacl/minicpm5-2b/shared --bundle "Shape synthesis loop/results/2026-12-26_2103_tp1_JS_maki-chat/maki-chat/Hard/run1/final" --label t5_makichat_run1_shacl
PYTHONUTF8=1 PYTHONPATH=. python scripts/cell_tables.py --cell loop_pipeline/results_test_plan/x5_flawed_makichat_run2/minicpm5-2b/shared --bundle "Shape synthesis loop/results/2026-12-26_2103_tp1_JS_maki-chat/maki-chat/Hard/run2/final" --label x5_flawed_makichat_run2
PYTHONUTF8=1 PYTHONPATH=. python scripts/extras.py --cells main,maki,flawed --compare main:maki,main:flawed,maki:flawed
```

The first command writes the Test 1, 5 and 8 tables. The next two score every round of the extra cells. The last writes the tier, rule, token and McNemar tables. `scripts/run_flawed.py` and `scripts/job1.sh` started the flawed cell and need a MAKI key, so they are not part of the offline path. `scripts/check_tp1.py` and `scripts/check_loop2.py` only show progress. This package was not run again from a clean checkout. See `CHECKLIST.md`.

## Configuration history

- All Test 1 and Loop 2 runs used [d4256deb](https://github.com/itinglin/TP_Logically_Constrained_Answer_Generation_with_LLMs/tree/d4256deb82ffb2a98bd43c23915ad9ab7eaa2741), 32,768 tokens per reply, JS (method J with the self gate), free naming, and the scoring mapping written by Qwen3.8-27B-Thinking. The runs took place from 26 to 28 December 2026. Test 1 of minicpm5-2b ran on 26 December, Test 5 with the shared bundle from 27 December 23:51 to 28 December 02:30, and the flawed cell on 28 December.
- The maki-chat run 1 cell ran before the shared bundle was picked and before supervision. Its output folder was renamed afterwards. It used the same Test 5 settings.
- The plan manifest records run settings extracted from `run_test_plan.py` and the saved result files. The runner reads its own configuration and command-line options, not this manifest.
- An earlier minicpm5-2b family run (commit 4884646, 16,384 tokens per reply) is **not comparable**. None of its Loop 1 runs was verified, and its Loop 2 H was 0 on a different problem set. It is not part of this package.
