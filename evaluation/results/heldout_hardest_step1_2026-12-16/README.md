# Held-out step 1 on the Hardest tier (ho_067-ho_092)

Same arms and settings as step 1 on ho_001-050 (`heldout_gold_placements_2026-12-15`), on the 26 Hardest problems
(28-32 books, 10-12 shelves, 3-4 series; 13 solvable, 13 unsolvable) × PV1 / PV2a / PV3b = 78 cases per arm.

- Own J (Loop 1 method J, run1), free naming, mapping-first, placements only: A / C / C+R × maki-chat, qwen3.8-27b,
  qwen3.8-27b-thinking (27b-short has no own J).
- Gold placements-only (upper bound) × the same three models + qwen3.8-27b-short. Gold full-graph (reference) not run.
- At most 5 rounds, T = 0.7, `--defer-gold`. 13 cells, 1,014 case-runs, run 2026-12-16 14:24-16:57 (CET), 7 at a time,
  no crashes. Raw runs in the usual `loop_pipeline/results_bundle/` folders (2026-12-16_14* to 16*), launcher output in
  `logs/hardest_step1/`. Full tables: `STEP1_ANALYSIS.md`.

## Result (H = harmonic mean of solvable and unsolvable accuracy, 78 cases)

| Model | A | C | C+R | Gold placements-only |
|---|---|---|---|---|
| maki-chat | 76.2% | 81.8% | 74.2% | 78.1% |
| qwen3.8-27b | 74.2% | 75.4% | 76.2% | 87.0% |
| qwen3.8-27b-thinking | 97.4% | 100.0% | 94.9% | 97.4% |
| qwen3.8-27b-short* | 83.6% | 78.1% | 65.5% | 81.8% |

\* Exploratory (added 2026-12-16 evening, `qwen3.8-27b-short-run3/`): short's own J uses J run3, the J run that passed
its self gate (run1 and run2 failed it, so short has no protocol own-J cells). Run with
`../heldout_hardest_step2_2026-12-16/run_cell.sh` (A / C / CR with the run3 bundle). Its Call C mapping binding came
from branch loop2-short-ownj, merged into main for this. short: A vs C p = 0.55, C vs C+R p = 0.24, C+R vs Gold
placements-only p = 0.06 (C+R lowest: 20 false UNSOLVABLE).

1. The tier is no longer at the ceiling for the weaker models (Harder: 91-99%), so differences become visible.
2. The loop matters a lot: round 1 → final is 44-50% → 74-82% for maki-chat and 26-49% → 74-76% for 27b.
3. A vs C vs C+R: no significant difference for any model (all McNemar p ≥ 0.12). C is the best own-J arm for
   maki-chat and thinking.
4. Own J vs Gold placements-only: equal for maki-chat and thinking; for 27b Gold is higher (87.0% vs 74-76%,
   p = 0.07-0.15, not significant). Own J SHACL is Gold-equivalent (Loop 1 tests), so the remaining gap is naming /
   mapping, not the rules.
5. Errors are almost all false UNSOLVABLE on solvable problems (maki 12-14, 27b 14-16 of 39); rule violations left in
   a submitted assignment are rare (0-2) and UNSOLVABLE problems are nearly always detected.

## Reproduce

    xargs -P 7 -L 1 bash evaluation/results/heldout_hardest_step1_2026-12-16/run_cell.sh \
        < evaluation/results/heldout_hardest_step1_2026-12-16/cells.txt     # needs MAKI_API_KEY

Scoring (no LLM calls; Windows: `PYTHONUTF8=1`), one scorer per model on that model's 2026-12-16_14-16 run folders
(`gold_placements/<model>/` and `<model>_run1/<model>/`):

    python -m evaluation.evaluation_pipeline --source-root . --results <run folders> \
        --reuse-equivalent-ontology-mappings --output /tmp/h-<model>

The four per-model outputs (copied here) were concatenated into one per_final / per_answer table, then

    python -m evaluation.heldout_step1_tables --connected <merged> --output STEP1_ANALYSIS.md --min-case 67 --max-case 92
