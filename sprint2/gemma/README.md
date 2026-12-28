# Sprint 2 · Gemma4-12B experiments

Gemma4-12B answered every problem. In the fixed-validator comparison, we changed which model generated the ontology and SHACL. **Gemma scored 48/84 with Qwen’s validator and 40/84 with its own. The entire net gain came from eight Hard cases where Gemma had incorrectly declared the problem unsolvable.**

## Key insights

The [supplementary comparison](results/gemma4-12b/test5_recovery/REPORT.md) covers 42 problems with two wordings each. It includes 13 recovered service failures. Each case is one problem and wording.

| Measure | Qwen JS run 1 | Gemma JS run 2 |
|---|---:|---:|
| Hard · solvable cases solved | **17/20** | 9/20 |
| Hardest · solvable cases solved | 3/36 | 3/36 |
| Correct UNSOLVABLE decisions on impossible cases | 28/28 | 28/28 |
| Solvable cases incorrectly called UNSOLVABLE | **31/56** | 39/56 |
| Total correct | **48/84** | 40/84 |
| H score | **52.6%** | 35.3% |
| Mean rounds | **2.38** | 2.94 |
| Answer tokens in completed episodes | **2,789,058** | 3,458,346 |

1. **The main error was giving up on solvable problems.** On Hard, changing to the shared Qwen setup turned eight false UNSOLVABLE claims into valid placements. On Hardest, each setup solved three cases that the other missed, giving a tie at 3/36. Both called 28 of those 36 cases impossible. A useful next test would ask Gemma to check its reason before accepting an UNSOLVABLE claim.
2. **Passing self-tests left gaps in the validator.** Gemma JS run 2 passed its own tests but covered only 5/8 audited rules fully. The loop rejected 11 of the 12 final placements that passed Gold. Eight rejections came from the shelf-size check in [Rule 5](results/gemma4-12b/validators/gemma/SHACL.ttl#L58-L74), and three from checking restated problem values. Gold uses the original problem facts. Review these two sources of disagreement separately.
3. **The shared setup took fewer rounds and used 19.4% fewer answer tokens.** This compares completed episodes only. It excludes validator generation and interrupted attempts. The sample covers one validator from each model. The ontology and feedback changed too, so we cannot attribute the difference to SHACL quality alone.
4. **Showing SHACL gave no clear advantage in the earlier A–J study.** With the same selected E validator, hiding SHACL scored H 37.5% and showing it scored 26.6%. Allowing revision scored 26.7%, with zero revision requests in 78 cases. This leaves the effect of an actual revision unknown. That study used a different dataset and answer format.

[Paired final answers](results/gemma4-12b/test5_recovery/final_cases.csv) · [Results by difficulty and wording](results/gemma4-12b/test5_recovery/summary.csv) · [Original A–J results](results/gemma4-12b/formal_2026-12-25/REPORT.md)

**For comparisons with other teams**, keep the original two-attempt result for Test 5, H 47.8% with 13 technical failures. The table above uses the recovery supplement. Before recovery, Qwen also led on the [71 pairs completed on both sides](results/gemma4-12b/extra_best_failed_js/REPORT.md), 44 correct versus 37. Repeated wordings are related observations.

## Experiment files

| Experiment | Validator in Loop 2 | Evidence | Settings |
|---|---|---|---|
| 1 · Original A–J | [Gemma E, run 3](results/gemma4-12b/validators/legacy_E3/) selected from 30 runs | [Report](results/gemma4-12b/formal_2026-12-25/REPORT.md) · [A, C and C+R scores](results/gemma4-12b/formal_2026-12-25/loop2_summary.csv) | [Experiment TOML](results/gemma4-12b/formal_2026-12-25/experiment.toml) · [10 method TOMLs](results/gemma4-12b/formal_2026-12-25/configs/) |
| 2 · Shared validator | [Qwen3.8-27B-Thinking JS, run 1](results/gemma4-12b/validators/qwen/) passed both gates | [Team report](results/gemma4-12b/plan_d4256deb/REPORT.md) · [Tests 5 and 8](results/gemma4-12b/plan_d4256deb/test5_8_summary.csv) | [Plan TOML](results/gemma4-12b/plan_d4256deb/plan.toml) · [Effective JS](results/gemma4-12b/plan_d4256deb/effective_JS.toml) |
| 3 · Fixed own validator | [Gemma JS, run 2](results/gemma4-12b/validators/gemma/) passed self checks but failed the Gold audit | [Exploratory report](results/gemma4-12b/extra_best_failed_js/REPORT.md) · [Matched scores](results/gemma4-12b/extra_best_failed_js/summary.csv) | [Experiment TOML](results/gemma4-12b/extra_best_failed_js/experiment.toml) |

## Technical recovery

[Supplementary report](results/gemma4-12b/test5_recovery/REPORT.md) · [Scores](results/gemma4-12b/test5_recovery/summary.csv) · [Individual reruns](results/gemma4-12b/test5_recovery/recovered_cases.csv) · [Recovery TOML](results/gemma4-12b/test5_recovery/recovery.toml)

The original Test 5 counted 13 service failures as wrong. The supplement reruns only those cases. All model errors remain in the comparison. The team Test 8 result uses 17 direct Gemma episodes and 67 assigned first replies from Test 5. Ten first replies depend on the recovery. Experiment 3 reuses those 17 direct episodes and runs Gemma JS on the other 67, with no first-reply fallback.

S measures success on solvable cases. U measures correct UNSOLVABLE decisions on unsolvable cases. H is the harmonic mean of S and U. Each wording counts as one case. A different ontology and different feedback accompany each validator, so these results cannot isolate the effect of SHACL alone.

## Reproduce the tables offline

Use a fresh checkout with Python 3.11+ and the project dependencies. Each report links a ZIP with repository-relative paths. The archives keep experimental records out of the default runner directories until explicitly restored. Each contains the raw files for its stage. Restore all four for the comparison. The first command checks the archives. The second writes missing files and refuses conflicting files.

```bash
python -m sprint2.gemma.restore_gemma
python -m sprint2.gemma.restore_gemma --extract
python -m sprint2.gemma.outcomes --out sprint2/gemma/results/gemma4-12b/formal_2026-12-25
python -m sprint2.gemma.best_failed check
python -m sprint2.gemma.best_failed_report
python -m sprint2.gemma.recovery check
python -m sprint2.gemma.recovery_report
```

For the slower independent replay of team results, run `python -m sprint2.gemma.plan_tables --loop2` and `python -m sprint2.gemma.plan_audit`. These commands score saved replies locally. The tables and snapshots exclude pilot runs. Machine-specific checkout and environment paths were normalized in the published files. Checksums cover the published copies.

## Configuration history

- The A–J sweep used [488464639](https://github.com/itinglin/TP_Logically_Constrained_Answer_Generation_with_LLMs/tree/4884646393dfb60bd278be40add5f6edd52d10d2). The ten TOMLs reconstruct the original templates plus the overrides in [gemma.py](gemma.py). The Loop 2 arms used mapping and placements on 26 Hardest problems with three wordings.
- The JS experiments used [d4256deb](https://github.com/itinglin/TP_Logically_Constrained_Answer_Generation_with_LLMs/tree/d4256deb82ffb2a98bd43c23915ad9ab7eaa2741). They used full graphs and visible SHACL. The archived Call C mapping is from Qwen3.8-27B-Thinking. For new generations use the pinned code and a separate output directory. Changing only a TOML cannot restore the old prompts.
- The plan, experiment and recovery TOMLs record run settings. The team runner reads its own configuration and command-line overrides. The offline commands above require no API key.
