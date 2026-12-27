# Gemma4-12B experiments

Gemma4-12B answered the problems in all three experiments. The first experiment used an earlier dataset and answer format. Compare the shared and own validators using experiments 2 and 3, which used the same 42 problems with two wordings each.

| Experiment | Validator in Loop 2 | Evidence | Settings |
|---|---|---|---|
| 1 · Original A–J | [Gemma E, run 3](results/gemma4-12b/validators/legacy_E3/) selected from 30 runs | [Report](results/gemma4-12b/formal_2026-12-25/REPORT.md) · [A, C and C+R scores](results/gemma4-12b/formal_2026-12-25/loop2_summary.csv) | [Experiment TOML](results/gemma4-12b/formal_2026-12-25/experiment.toml) · [10 method TOMLs](results/gemma4-12b/formal_2026-12-25/configs/) |
| 2 · Shared validator | [Qwen3.8-27B-Thinking JS, run 1](results/gemma4-12b/validators/qwen/) passed both gates | [Team report](results/gemma4-12b/plan_d4256deb/REPORT.md) · [Tests 5 and 8](results/gemma4-12b/plan_d4256deb/test5_8_summary.csv) | [Plan TOML](results/gemma4-12b/plan_d4256deb/plan.toml) · [Effective JS](results/gemma4-12b/plan_d4256deb/effective_JS.toml) |
| 3 · Fixed own validator | [Gemma JS, run 2](results/gemma4-12b/validators/gemma/) passed self checks but failed the Gold audit | [Exploratory report](results/gemma4-12b/extra_best_failed_js/REPORT.md) · [Matched scores](results/gemma4-12b/extra_best_failed_js/summary.csv) | [Experiment TOML](results/gemma4-12b/extra_best_failed_js/experiment.toml) |

## Results at a glance

| Comparison | Correct | H | Scope |
|---|---:|---:|---|
| Original A / C / C+R | 48 / 44 / 45 of 78 each | 37.5% / 26.6% / 26.7% | Earlier Hardest dataset |
| Shared Qwen · Test 5 | 44/84 | 47.8% | Original two-attempt protocol, 13 technical failures |
| Shared Qwen · Supplement | 48/84 | 52.6% | All 13 technical failures recovered |
| Fixed Gemma JS run 2 | 40/84 | 35.3% | Full own-validator experiment |

On the full set after recovery, the shared bundle solved eight more cases. The advantage was confined to the Hard tier. Both bundles solved only 3 of 36 solvable Hardest cases. Treat the recovery as a sensitivity check when comparing against other models.

## Technical recovery

[Supplementary report](results/gemma4-12b/test5_recovery/REPORT.md) · [Scores](results/gemma4-12b/test5_recovery/summary.csv) · [Individual reruns](results/gemma4-12b/test5_recovery/recovered_cases.csv) · [Recovery TOML](results/gemma4-12b/test5_recovery/recovery.toml)

The original Test 5 counted 13 service failures as wrong. The supplement reruns only those cases. All model errors remain in the comparison. The team Test 8 result uses 17 direct Gemma episodes and 67 assigned first replies from Test 5. Ten first replies depend on the recovery. Experiment 3 reuses those 17 direct episodes and runs Gemma JS on the other 67, with no first-reply fallback.

S measures success on solvable cases. U measures correct UNSOLVABLE decisions on unsolvable cases. H is the harmonic mean of S and U. Each wording counts as one case. A different ontology and different feedback accompany each validator, so these results cannot isolate the effect of SHACL alone.

## Reproduce the tables offline

Use a fresh checkout with Python 3.11+ and the project dependencies. Each report links a ZIP with repository-relative paths. The archives keep experimental records out of the default runner directories until explicitly restored. Each contains the raw files for its stage. Restore all four for the comparison. The first command checks the archives. The second writes missing files and refuses conflicting files.

```bash
python -m sprint3.restore_gemma
python -m sprint3.restore_gemma --extract
python -m sprint3.outcomes --out sprint3/results/gemma4-12b/formal_2026-12-25
python -m sprint3.best_failed check
python -m sprint3.best_failed_report
python -m sprint3.recovery check
python -m sprint3.recovery_report
```

For the slower independent replay of team results, run `python -m sprint3.plan_tables --loop2` and `python -m sprint3.plan_audit`. These commands score saved replies locally. The tables and snapshots exclude pilot runs. Machine-specific checkout and environment paths were normalized in the published files. Checksums cover the published copies.

## Configuration history

- The A–J sweep used [488464639](https://github.com/itinglin/TP_Logically_Constrained_Answer_Generation_with_LLMs/tree/4884646393dfb60bd278be40add5f6edd52d10d2). The ten TOMLs reconstruct the original templates plus the overrides in [gemma.py](gemma.py). The Loop 2 arms used mapping and placements on 26 Hardest problems with three wordings.
- The JS experiments used [d4256deb](https://github.com/itinglin/TP_Logically_Constrained_Answer_Generation_with_LLMs/tree/d4256deb82ffb2a98bd43c23915ad9ab7eaa2741). They used full graphs and visible SHACL. The archived Call C mapping is from Qwen3.8-27B-Thinking. For new generations use the pinned code and a separate output directory. Changing only a TOML cannot restore the old prompts.
- The plan, experiment and recovery TOMLs record run settings. The team runner reads its own configuration and command-line overrides. The offline commands above require no API key.
