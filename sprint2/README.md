# Sprint 2: two loops, no gold knowledge in the loop

**Question:** can an LLM write its own ontology and SHACL (Loop 1) that then check and improve another
LLM's answers (Loop 2), with the gold SHACL used only to score the final answers?

## Gemma experiments

[Gemma4-12B results, key insights and TOML files](gemma/README.md) cover the A–J sweep, the shared Qwen validator and the fixed Gemma validator. The [technical recovery](gemma/results/gemma4-12b/test5_recovery/REPORT.md) keeps the original scores separate from the reruns.

## Flow

```
Loop 1 (call A)   rules ──► LLM ──► ontology + SHACL (+ own tests) ──► self-test gate ──► decision point
                              ▲                                            │ fail
                              └──────────────── feedback ◄─────────────────┘
Loop 2 (call B)   problem ──► LLM ──► ### MAPPING + placements (storedOn) | UNSOLVABLE
                              ▲                    │
                              │       mapping check ──► problem facts + placements in the model's names
                              │                    │                         ──► Loop 1 SHACL
                              └── feedback ◄── fail (up to 5 rounds)
Evaluation        final answer ──► Call C mapping ──► Gold SHACL / exact solver ──► one score
```

- **Variants:** A (Loop 1 SHACL checks, not shown in the prompt), C (shown), C+R (C + the model may ask
  Loop 1 to revise its SHACL).
- **Free naming, mapping-first** (default since 2026-12-13): the answer gives only a mapping and its
  placements; the loop adds the problem facts itself, so a fact cannot be miscopied.
- **Method J** for Loop 1 SHACL: OWL ontology + owl2shacl + clause examples. How to run J and D (the two
  strongest of the ten methods compared), their configs and results: [LOOP1_METHODS.md](LOOP1_METHODS.md).

Code: `Shape synthesis loop/` (Loop 1), `loop1_decision.py`, `loop_pipeline/answer_loop/` (Loop 2),
`evaluation/` (scoring), `run_pipeline.py`, `run_loop2_self.sh`, `rescore_loop2.py`.

## Conclusions so far (20 Hard problems, used to choose the Loop 1 method)

1. **Showing the SHACL does not matter much (A vs C).** Gold-gate shapes, 4 models × 6 wordings: success
   92–100% in both arms, McNemar p ≥ 0.55.
2. **Passing its own tests does not mean the SHACL is right.** 4 of 8 self-gate Loop 1 runs pass, but
   against gold they get only 1–3 of 8 rules right. Every gap is too lenient (Rule 9 always missing).
3. **C+R rarely helps.** On verified shapes every revision request was unneeded; on broken shapes
   (stress test) 4 of 57 requests were accepted and success did not change.
4. **owl2shacl shapes work as a validator** (assignment score, H): maki-chat C 89.9%, C+R 95.2%;
   qwen3.8-27b-thinking C 95.7%, C+R 97.1%; stress qwen3.8-27b C+R 91.8%.
5. **Restated facts were the weak point of free naming.** Under the old check the loop could not tell
   miscopied facts; replaying 220 saved answers, mapping-first had 0 false accepts and 0 false alarms
   (old check: 8 false alarms). This is why Loop 2 is now mapping-first with one score.

## Held-out step 2 (50 problems × PV1/PV2a/PV3b, 2026-12-16)

6. **The verbalizer helps the weak model a little, not significantly.** maki-chat: A 97.3% → A+V 98.6%, C 96.6% → C+V 99.3% (McNemar p = 0.69 / 0.22), mostly fewer false UNSOLVABLE on Harder problems. qwen3.8-27b +0.7 pp, thinking unchanged (already 99-100%). A vs C still makes no difference.
7. **A stronger model's SHACL does not help (step 3).** With thinking's J instead of their own, maki-chat drops to A+V 95.1% / C+V 96.6% (own J 98.6% / 99.3%, p = 0.18 / 0.12) and qwen3.8-27b to 95.8% / 95.1% (own 96.6% / 97.3%); qwen3.8-27b-short (no own J) gets 93.6% / 97.3%. Every remaining error is a false UNSOLVABLE, not a rule violation left in an answer. All three J runs are 8/8 Gold-equivalent, and 58 of 68 Harder false UNSOLVABLE never reached the SHACL ([Harder only and why](../evaluation/results/heldout_step3_thinkingJ_2026-12-16/HARDER_AND_WHY.md)).
8. **Hardest tier (26 problems, 28-32 books; step 1 arms).** Scores leave the ceiling: maki-chat A / C / C+R 76.2% / 81.8% / 74.2% (Gold placements-only 78.1%), qwen3.8-27b 74.2% / 75.4% / 76.2% (Gold 87.0%), thinking 97.4% / 100% / 94.9%. The loop lifts round 1 (26-50%) to 74-82%; A, C and C+R still do not differ significantly, and errors are again almost all false UNSOLVABLE ([Hardest step 1](../evaluation/results/heldout_hardest_step1_2026-12-16/README.md); size chosen by a [pilot](../evaluation/results/pilot_hardest_2026-12-16/README.md)).
9. **Verbalizer and 27b-short on Hardest.** The verbalizer does not help: maki-chat A+V / C+V 74.2% / 78.1%, 27b 70.0% / 83.6%, thinking 97.4% / 94.9% (all p ≥ 0.12). Exploratory 27b-short with its passing J run3: A / C / C+R 83.6% / 78.1% / 65.5% (Gold placements-only 81.8%). Step 3 is not run on Hardest: all J runs are Gold-equivalent, so a stronger validator cannot change the verdicts ([Hardest step 2](../evaluation/results/heldout_hardest_step2_2026-12-16/README.md)).

## Evidence

| Topic | Results |
|---|---|
| Held-out step 3: thinking's J, A+V and C+V (900 runs) | [STEP3_ANALYSIS](../evaluation/results/heldout_step3_thinkingJ_2026-12-16/STEP3_ANALYSIS.md), [reproduce](../evaluation/results/heldout_step3_thinkingJ_2026-12-16/REPRODUCE.md) |
| Hardest tier, step 1 arms (1,014 runs) | [README](../evaluation/results/heldout_hardest_step1_2026-12-16/README.md), [STEP1_ANALYSIS](../evaluation/results/heldout_hardest_step1_2026-12-16/STEP1_ANALYSIS.md) |
| Hardest tier, step 2 verbalizer + 27b-short exploratory (702 runs) | [README](../evaluation/results/heldout_hardest_step2_2026-12-16/README.md), [STEP2_ANALYSIS](../evaluation/results/heldout_hardest_step2_2026-12-16/STEP2_ANALYSIS.md) |
| Held-out step 2: verbalizer on own J, A and C (900 runs) | [STEP2_ANALYSIS](../evaluation/results/heldout_step2_verbalizer_2026-12-16/STEP2_ANALYSIS.md), [reproduce](../evaluation/results/heldout_step2_verbalizer_2026-12-16/REPRODUCE.md) |
| Held-out mapping-first: independent replay of 720 cases | [REPORT](../evaluation/results/heldout_mapping_first_2026-12-14/REPORT.md), [scoring commands](../evaluation/MAPPING_FIRST.md) |
| Latest integrated evaluation (1,731 runs) | [REPORT](../evaluation/results/evaluation_2026-12-13_latest/REPORT.md) |
| A vs C, gold-gate shapes | [analysis/ac](../analysis/ac/summary.md) |
| C+R, self-gate shapes, fixed naming | [analysis/self](../analysis/self/summary.md) |
| Free naming and stress test | [self_free](../analysis/self_free/summary.md), [stress_free](../analysis/stress_free/summary.md) |
| owl2shacl shapes | [owl_int_free](../analysis/owl_int_free/summary.md), [owl_int_stress_free](../analysis/owl_int_stress_free/summary.md), [index](notes/RESULTS_owl.md) |
| Loop 1 runs | `Shape synthesis loop/results/`, outputs in `Shape synthesis loop/Loop1_output_self/` |
| Rule violations in Loop 2 | [REPORT](../evaluation/results/loop2_rule_violations_6e973a4/REPORT.md) |
| Hand-off notes | [HANDOFF_loop2_self_gate.md](notes/HANDOFF_loop2_self_gate.md) |

## Next: team runs on the held-out set (updated 2026-12-13)

- Held-out problems only (`Problem Sets Heldout/`), PV1, PV2a, PV3b; maki-chat answers; Loop 1 = setting J, run1.
- Order: maki's own J A / C / C+R, gold upper bound, best + verbalizer, thinking's J with the best pipeline.
- No separate baseline: round 1 of variant A is the no-loop answer.
- Commands, Loop 1 folders and what is not ready yet: [RUN_PLAN.md](RUN_PLAN.md).

## Run

```bash
python run_pipeline.py configs/pipeline.toml --dry-run                 # Loop 1, Loop 2 or both from one TOML
cd "Shape synthesis loop" && python shape_loop.py configs/plan_J_owl2shacl_clauses.toml --tag my_j; cd ..   # Loop 1, method J
python loop1_decision.py --naming free                                 # which Loop 1 runs go to Loop 2
NAMING=free WORDINGS="pv1 pv2a pv3b" bash run_loop2_self.sh maki-chat  # Loop 2 C, C+R (mapping-first)
python rescore_loop2.py --results <results folder> --mapping <mapping.json>
python summarize_loop2_self.py --root <results folder> --out analysis/<name>
```

Details: [Loop 1](../Shape%20synthesis%20loop/README.md), [Loop 2](../loop_pipeline/answer_loop/README.md),
[evaluation](../evaluation/README.md).
