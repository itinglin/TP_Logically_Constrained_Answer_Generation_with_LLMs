# Component Ablation: 30 October 2026

Start with [the full English summary](analysis/summary.md). It includes all five models,
three independent repetitions, accuracy gains, and the execution-error sensitivity check.

All **2,250** planned trajectories were attempted: **2,233** completed normally and
**17** ended in execution errors. No tasks are pending and no failed tasks were rerun.
The final session ended on 30 October 2026 at 22:37 Europe/Berlin.

## Files

| Location | Contents |
|---|---|
| `raw/xi/` | Original Llama/Gemma session ZIP and per-file checksums; 900 trajectories, 17 errors |
| `raw/zheng/` | Original three Qwen ZIPs and shared `run.json` / `finished.json`; 1,350 trajectories, no execution errors |
| `raw/archive_checksums.json` | SHA-256 checksums for every original raw export |
| `analysis/` | English summary, primary/per-repetition metrics, accuracy gains, diagnostics, offline scripts and checksums |

Raw archives are preserved byte-for-byte. ZIP restoration drops macOS resource files from
Zheng's archives and reconstructs the original session/model structure. It does not change
answers, manifests, stats, labels, or scores. Controller logs, credentials, and local execution
configuration are excluded.

## Study and provenance

- Actual experiment commit: `db151fd343db4e5315e5f6e93a20306d3ad0d37d`.
- Dataset: `component_ablation_v1`; 30 new held-out problems, 15 solvable and 15 unsolvable.
- Difficulty composition: Easy 4S/5U; Medium 5S/4U; Hard 6S/6U.
- Temperature 0.7; three independent repetitions with submitted seeds `null`.
- B1: one generation; S1/Minimal/Raw/Detailed: at most five generations.
- Strict leading `UNSOLVABLE` always terminates; S1 receives no checker signals during generation.
- No trajectory time budgets. The request timeout is 900 seconds.
- Primary metrics use planned denominators; execution errors are separately labeled.
- UDR-R remains pending: no validated ground-truth reason taxonomy/scorer is available.

The commit that publishes these results is not the commit used for inference. Original
`run.json` contracts and source hashes retain that distinction. Analysis and publication
do not make model calls.

## Reproduce the analysis offline

From the repository root with Python 3.11+ and `requirements.txt` installed:

```bash
python loop_pipeline/results/2026-10-30_component_ablation/analysis/prepare_sessions.py
python loop_pipeline/results/2026-10-30_component_ablation/analysis/build_report.py loop_pipeline/results/2026-10-30_component_ablation/.sessions --out loop_pipeline/results/2026-10-30_component_ablation/.rebuilt
```

Both destinations must be new. Restored/rebuilt working directories are gitignored.
The collector checks shared provenance, job identities, prompt consistency, and stats
checksums before scoring. The raw archive checksums are checked before restoration.
See [reproduce.md](analysis/reproduce.md) for the standard merge/report commands and tests.

The source code/config/data are in `loop_pipeline/experiments/`, `loop_pipeline/configs/`,
and `loop_pipeline/datasets/component_ablation_v1/`. New inference is a separate action;
none is required to inspect or reproduce this report.
