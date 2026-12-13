# Sprint 2: two loops, no gold knowledge in the loop

**Question:** can an LLM write its own ontology and SHACL (Loop 1) that then check and improve another
LLM's answers (Loop 2), with the gold SHACL used only to score the final answers?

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
- **Method J** for Loop 1 SHACL: OWL ontology + owl2shacl + clause examples (code on branch `loop1-owl2shacl`).

Code: `Shape synthesis loop/` (Loop 1), `loop1_decision.py`, `loop_pipeline/answer_loop/` (Loop 2),
`evaluation/` (scoring), `run_pipeline.py`, `run_loop2_self.sh`, `rescore_loop2.py`.

## Conclusions so far (20 Hard problems = dev set)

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

## Evidence

| Topic | Results |
|---|---|
| Latest integrated evaluation (1,731 runs) | [REPORT](../evaluation/results/evaluation_2026-12-13_latest/REPORT.md) |
| A vs C, gold-gate shapes | [analysis/ac](../analysis/ac/summary.md) |
| C+R, self-gate shapes, fixed naming | [analysis/self](../analysis/self/summary.md) |
| Free naming and stress test | [self_free](../analysis/self_free/summary.md), [stress_free](../analysis/stress_free/summary.md) |
| owl2shacl shapes | [owl_int_free](../analysis/owl_int_free/summary.md), [owl_int_stress_free](../analysis/owl_int_stress_free/summary.md), [index](notes/RESULTS_owl.md) |
| Loop 1 runs | `Shape synthesis loop/results/`, outputs in `Shape synthesis loop/Loop1_output_self/` |
| Rule violations in Loop 2 | [REPORT](../evaluation/results/loop2_rule_violations_6e973a4/REPORT.md) |
| Hand-off notes | [HANDOFF_loop2_self_gate.md](notes/HANDOFF_loop2_self_gate.md) |

## Next: held-out experiment (agreed 2026-12-13)

- Wordings PV1, PV2a, PV3b only. Dev set = the 20 Hard problems (choose settings only); held-out set =
  50 new problems in `Problem Sets Heldout/`, run once, used for reporting.
- Answering model maki-chat; SHACL generator qwen3.8-27b-thinking, method J, run once per model
  (a failed self gate counts as a failure, no rerun).
- Phase 1 (dev): A / C / C+R, then raw SHACL report vs verbalized feedback; pick one and freeze.
- Phase 2 (held-out): SHACL source none (baseline) / maki's own J / thinking's J / gold (upper bound).
- Gold checks are frozen before the held-out run and used only for scoring.

## Run

```bash
python run_pipeline.py configs/pipeline.toml --dry-run                 # Loop 1, Loop 2 or both from one TOML
python loop1_decision.py --naming free                                 # which Loop 1 runs go to Loop 2
NAMING=free WORDINGS="pv1 pv2a pv3b" bash run_loop2_self.sh maki-chat  # Loop 2 C, C+R (mapping-first)
python rescore_loop2.py --results <results folder> --mapping <mapping.json>
python summarize_loop2_self.py --root <results folder> --out analysis/<name>
```

Details: [Loop 1](../Shape%20synthesis%20loop/README.md), [Loop 2](../loop_pipeline/answer_loop/README.md),
[evaluation](../evaluation/README.md).
