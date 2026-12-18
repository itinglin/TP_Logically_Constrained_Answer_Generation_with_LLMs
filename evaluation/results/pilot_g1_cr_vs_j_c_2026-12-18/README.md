# Pilot: G1 + C+R vs J + C (dev set, 2026-12-18)

**Question (reworded RQ4):** with a cheaper Loop 1 (gate G1, syntax only), can Loop 2 revision (C+R) reach the
same H as J + C, counting Loop 1 + Loop 2 tokens and time?

- 10 dev problems (old Hard set, hard_001-hard_010, 5 solvable / 5 unsolvable), PV1, maki-chat, qwen3.8-27b,
  qwen3.8-27b-thinking; max 5 rounds. G1 SHACL = run1 of each model (`Loop1_output_G1/`), J SHACL = J run1
  (`Loop1_output_J/`). Gold only for scoring (call C mapping qwen3.5-122b).
- Loop 2 code from main bf77bd44: a SHACL that pySHACL cannot run is reported to the answering model as a SHACL
  error (with a hint to request a revision) instead of stopping the run.
- Launcher: `logs/pilot_g1cr/run_pilot.sh`; answers: `loop_pipeline/results_pilot_g1cr/{G1_CR_selfgate_revision,G1_CR_syntaxgate_revision,J_C}/`.

## First run: revisions checked with the self-test gate (setup error)

Eden pointed out that a revision of a G1 bundle must be checked with G1's own gate (syntax only), not the
self-test gate with examples. The rerun below fixes this (main d5c0131a); this first run is kept for the record.

| Model | Arm | Correct (gold) | Revision requests | Accepted | Loop 2 tokens / case | Loop 1 revision tokens / case | Time / case |
|---|---|---|---|---|---|---|---|
| maki-chat | G1 + C+R | 9/10 | 10 | 1 | 36.8k | 76.4k | 104 s |
| maki-chat | J + C | 9/10 | - | - | 21.4k | - | 26 s |
| qwen3.8-27b | G1 + C+R | 10/10 | 9 | 3 | 35.1k | 63.8k | 103 s |
| qwen3.8-27b | J + C | 9/10 | - | - | 21.0k | - | 27 s |
| thinking | G1 + C+R | 9/9 (1 not scored) | 7 | 6 | 34.7k | 41.5k | 107 s |
| thinking | J + C | 10/10 | - | - | 17.0k | - | 24 s |

Total per case: G1 + C+R about 96k tokens and 105 s; J + C about 20k tokens and 26 s. The one-off Loop 1 cost
(G1 about 15k, J about 111k per model, from the 2026-12-17 runs) does not change this: G1 saves about 96k once,
and G1 + C+R spends about 76k more on every case, so it costs more after the second problem.

## What the first run showed

1. **Revision can repair a broken SHACL**, mostly for the stronger model: 10 of 26 requests accepted
   (maki-chat 1/10, qwen3.8-27b 3/9, thinking 6/7). A revision holds for its own problem only, so each case
   repairs the same error again.
2. **H is the same (28 of 29 scored vs 28/30), but not because of the validator.** In 5 of the 13 solvable cases G1 + C+R got right,
   every revision was rejected, so the loop never had a working SHACL; the answering model solved them
   alone. These 10 dev problems are too easy to separate the arms on H.
3. **On cost the answer is already no:** G1 + C+R uses about 5 times J + C's tokens and 4 times its time per case.
   Following the plan agreed with Eden, the full held-out run is not proposed.

## Rerun: revisions checked with the syntax gate, as G1 (main d5c0131a)

Launcher `logs/pilot_g1cr/run_pilot_syntaxgate.sh`; J + C is the same run as above.

| Model | Arm | Correct (gold) | Requests | Accepted | Kept | Loop 2 tokens / case | Loop 1 revision tokens / case | Time / case |
|---|---|---|---|---|---|---|---|---|
| maki-chat | G1 + C+R | 8/10 | 8 | 4 | 4 | 40.2k | 12.0k | 47 s |
| maki-chat | J + C | 9/10 | - | - | - | 21.4k | - | 26 s |
| qwen3.8-27b | G1 + C+R | 9/10 | 5 | 5 | 0 | 27.1k | 6.7k | 32 s |
| qwen3.8-27b | J + C | 9/10 | - | - | - | 21.0k | - | 27 s |
| thinking | G1 + C+R | 10/10 | 7 | 7 | 0 | 46.5k | 11.5k | 86 s |
| thinking | J + C | 10/10 | - | - | - | 17.0k | - | 24 s |

8. **With the syntax gate every revision request is accepted or kept (16 of 20 accepted, 0 rejected),** and a
   revision costs 6-12k tokens per case instead of 40-76k.
9. **But an accepted revision is not a working validator.** The syntax gate does not run the SHACL, so 2 accepted
   revisions still crash at the end, and in 8 of 12 solvable cases G1 + C+R got right the loop itself never
   accepted the answer (thinking: 5 of 5). Only qwen3.8-27b's revisions led to answers the loop accepted (4 of 4).
10. **Cost:** G1 + C+R about 48k tokens and 55 s per case, J + C about 20k and 26 s. G1 saves about 96k tokens once
    in Loop 1; the extra 28k per case uses that up after 3-4 problems. Correct: 27/30 vs 28/30.
    So G1 + C+R does not reach J + C's cost on any realistic number of problems, and the full held-out run is
    still not proposed.
