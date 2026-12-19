# G1 + C vs J + C on the Hardest held-out tier (2026-12-19): the Loop 1 gate alone

**Question (RQ3):** does the Loop 1 gate matter for the final answers? G1 (syntax-only gate) and J (self-test gate with
examples) are compared with the same Loop 2 variant C, so the gate is the only difference. The G1 + C+R run of the
same day (`../heldout_hardest_g1cr_2026-12-19/`) also changed the Loop 2 variant (revision).

## Setup

- Problems: Hardest tier ho_067-ho_092 × PV1 / PV2a / PV3b = 78 cases per model (39 solvable + 39 unsolvable).
- G1 + C (new): Loop 1 SHACL = G1 run1 of the same model (2026-12-17, the same files as the G1 + C+R run), no
  revision. Free naming, mapping-first, placements only, at most 5 rounds, T = 0.7, `--defer-gold`.
- J + C (reference, not rerun): C arm of held-out step 1 (`../heldout_hardest_step1_2026-12-16/`).
- Gold only for scoring, after all answers were written (same scorer and Call C mapping as step 1; no new Call C was
  needed). Run 2026-12-19 17:48-18:18 (CET), 234 case-runs in 30 minutes, 12 jobs in parallel, no crashes.
  Launcher `run_job.sh` + `jobs.txt`; raw runs `loop_pipeline/results_g1c_hardest/<model>/`, logs `logs/g1c_hardest/`.

## Result (78 cases per model)

| Model | Arm | H | Accuracy | Solvable | Unsolvable | False UNSOLVABLE | Violations left | Tokens / case | Time / case |
|---|---|---|---|---|---|---|---|---|---|
| maki-chat | G1 + C | 73.5% | 78.2% | 23/39 | 38/39 | 14 | 2 | 48.2k | 67 s |
| maki-chat | J + C | 81.8% | 84.6% | 27/39 | 39/39 | 12 | 0 | 31.5k | 47 s |
| qwen3.8-27b | G1 + C | 76.2% | 80.8% | 24/39 | 39/39 | 14 | 1 | 46.0k | 66 s |
| qwen3.8-27b | J + C | 75.4% | 79.5% | 24/39 | 38/39 | 15 | 0 | 33.9k | 53 s |
| qwen3.8-27b-thinking | G1 + C | 97.4% | 97.4% | 38/39 | 38/39 | 0 | 0 | 51.3k | 111 s |
| qwen3.8-27b-thinking | J + C | 100.0% | 100.0% | 39/39 | 39/39 | 0 | 0 | 25.1k | 52 s |

McNemar (exact, 78 matched cases): maki-chat 6 vs 11 cases right only in one arm, p = 0.33; qwen3.8-27b 8 vs 7,
p = 1.00; thinking 0 vs 2, p = 0.50. thinking's two misses: one parse failure and one empty answer.

For reference, G1 + C+R (same day): 58.2% / 78.1% / 98.7%.

## What the loop did with the G1 SHACL

Every reply the loop could check got "the SHACL could not be run" (`LOOP_VERDICTS.md`): 121 (maki-chat), 115 (27b) and
175 (thinking) checked replies, 0 accepted, 0 rejected for a rule. So in G1 + C the validator never gave a verdict.
The loop still ran: the model was told the SHACL itself failed ("not a rule your answer breaks"), answered again, and
the run stopped after 3.1-3.6 rounds on average.

First reply → final answer (H):

| Model | G1 + C (no working validator) | J + C (working validator) |
|---|---|---|
| maki-chat | 33.0% → 73.5% (+40.5 pp) | 49.7% → 81.8% (+32.1 pp) |
| qwen3.8-27b | 43.5% → 76.2% (+32.7 pp) | 45.5% → 75.4% (+29.9 pp) |
| qwen3.8-27b-thinking | 80.8% → 97.4% (+16.6 pp) | 86.9% → 100.0% (+13.1 pp) |

## Findings

1. **The gate alone makes no significant difference on Hardest** (G1 + C vs J + C: −8.3, +0.8 and −2.6 pp;
   p = 0.33 / 1.00 / 0.50). J + C is higher for maki-chat and thinking, but not significantly with 78 cases.
2. **The first reply → final gain does not come from the validator's verdicts.** With a SHACL that never ran, the
   models still gained +17 to +41 pp from round 1 to the final answer, about as much as with J's working SHACL. The
   extra rounds (answer again, check your own work) give most of the gain on this tier.
3. **Revision made the broken validator worse for maki-chat:** G1 + C 73.5% vs G1 + C+R 58.2%. With a crashing SHACL
   maki-chat only re-checks its answer; with a revised but wrong SHACL it is told that correct answers are wrong
   (26 times) and drops them (see the G1 + C+R breakdown).
4. **J is cheaper per case:** G1 + C uses 1.4-2.0 times J + C's tokens (48k vs 32k, 46k vs 34k, 51k vs 25k), because
   the loop never accepts an answer and runs more rounds.

Caveat: round 1 of the two arms differs although the prompt only differs in the SHACL shown (maki-chat 33.0% vs
49.7%); with one run per arm this is within run-to-run noise or an effect of showing a broken SHACL. Time per case is
wall-clock under 12 parallel jobs (step 1: 7).

## Reproduce

    xargs -P 12 -L 1 bash evaluation/results/heldout_hardest_g1c_2026-12-19/run_job.sh \
        < evaluation/results/heldout_hardest_g1c_2026-12-19/jobs.txt                 # needs MAKI_API_KEY
    python -m evaluation.evaluation_pipeline --source-root . --results loop_pipeline/results_g1c_hardest/<model> \
        --reuse-equivalent-ontology-mappings --generate-missing --output evaluation/results/heldout_hardest_g1c_2026-12-19/scored/<model>
    python evaluation/results/heldout_hardest_g1c_2026-12-19/compare_g1c_vs_jc.py \
        --g1 evaluation/results/heldout_hardest_g1c_2026-12-19/scored --jc evaluation/results/heldout_hardest_step1_2026-12-16 --root .
    python evaluation/results/heldout_hardest_g1c_2026-12-19/trace_loop_verdicts.py > .../LOOP_VERDICTS.md

The G1 bundles are bound to `loop_pipeline/results_g1c_hardest/` in `evaluation/configs/bundle_manifest.json`.
