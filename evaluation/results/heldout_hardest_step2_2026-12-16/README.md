# Held-out step 2 on the Hardest tier (ho_067-ho_092): verbalizer

Step 2 = own J (run1) A and C with the verbalizer (qwen3.8-27b-thinking rewrites the raw SHACL report as plain repair
instructions after every failed round; `--verbalizer-model qwen3.8-27b-thinking --feedback-mode raw`). Compared with
the step 1 A and C cells of `../heldout_hardest_step1_2026-12-16`. Step 3 (thinking's J for the other models) is not run
on Hardest: every J run passes every Gold rule test, so a stronger model's SHACL cannot give different verdicts.

26 Hardest problems × PV1 / PV2a / PV3b = 78 cases per cell; free naming, mapping-first, at most 5 rounds, T = 0.7,
`--defer-gold`. 6 cells (A+V, C+V × maki-chat, qwen3.8-27b, qwen3.8-27b-thinking) plus the 3 exploratory
qwen3.8-27b-short cells (see the step 1 folder), run 2026-12-16 18:15-19:34 (CET), all 9 at once, no crashes.
Raw runs: `loop_pipeline/results_bundle/<model>_run1/<model>_verbalizer/2026-12-16_18*`; launcher output
`logs/hardest_step2/`. Full tables: `STEP2_ANALYSIS.md`.

## Result (H, 78 cases)

| Model | A | A+V | C | C+V | p (A vs A+V / C vs C+V) |
|---|---|---|---|---|---|
| maki-chat | 76.2% | 74.2% | 81.8% | 78.1% | 1.00 / 0.81 |
| qwen3.8-27b | 74.2% | 70.0% | 75.4% | 83.6% | 0.79 / 0.23 |
| qwen3.8-27b-thinking | 97.4% | 97.4% | 100% | 94.9% | 1.00 / 0.12 |

1. The verbalizer does not help consistently: 5 of 6 comparisons are equal or lower; only 27b C+V is higher
   (+8 pp, 8 vs 3 cases, p = 0.23). None is significant.
2. It is cheap (under 1k extra tokens per case, 13-30 rewritten reports per cell), because most failed rounds end with
   a false UNSOLVABLE, which gets no SHACL report to rewrite.
3. Errors stay false UNSOLVABLE (maki 12-16, 27b 11-17 of 39 solvable); the verbalizer cannot address them.

## Reproduce

    xargs -P 9 -L 1 bash evaluation/results/heldout_hardest_step2_2026-12-16/run_cell.sh \
        < evaluation/results/heldout_hardest_step2_2026-12-16/cells.txt     # needs MAKI_API_KEY

Scoring as in the step 1 folder (one `evaluation_pipeline` per model on its 2026-12-16_18* folders), the outputs merged
with the step 1 Hardest outputs, then

    python -m evaluation.heldout_step2_tables --connected <merged> --output STEP2_ANALYSIS.md --min-case 67 --max-case 92
