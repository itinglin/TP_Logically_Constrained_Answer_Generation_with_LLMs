# Reproduce the analysis offline

From the repository root with Python 3.11+ and requirements installed:

```bash
python loop_pipeline/results/2026-10-30_component_ablation/analysis/prepare_sessions.py
python loop_pipeline/results/2026-10-30_component_ablation/analysis/build_report.py loop_pipeline/results/2026-10-30_component_ablation/.sessions --out loop_pipeline/results/2026-10-30_component_ablation/.rebuilt
```

Destinations must be new. Restored working sessions are ignored by Git. Original source archives are in `../raw/xi/` and `../raw/zheng/`; restoration verifies their hashes. The report verifies original contract identities and stats checksums. No API key or inference is needed.

The current publishing checkout is sufficient for analysis. For exact historical code, add `--code-root /path/to/a/checkout/of/db151fd`. The recorded inference commit remains db151fd. The local keyword-sensitivity helper copies Eden's E4 functions unchanged, without requiring unrelated baseline results.

To merge the two restored sessions and run only the standard report:

```bash
python loop_pipeline/experiments/component_ablation_analysis.py merge loop_pipeline/results/2026-10-30_component_ablation/.sessions/xi loop_pipeline/results/2026-10-30_component_ablation/.sessions/zheng --out component_ablation_results/merged_publication
python loop_pipeline/experiments/component_ablation_analysis.py report component_ablation_results/merged_publication --out component_ablation_results/standard_rebuilt --allow-incomplete
```

`--allow-incomplete` explicitly permits the 17 recorded execution errors; there are zero missing jobs. Errors stay in planned denominators. Full source messages remain in the restored stats logs; the CSV contains violation counts.

Focused offline checks:

```bash
python -m pytest -q tests/test_component_ablation.py tests/test_tiered_pipeline.py
python -m unittest discover -s loop_pipeline/results/2026-10-30_component_ablation/analysis -p test_feedback_gain.py
```
