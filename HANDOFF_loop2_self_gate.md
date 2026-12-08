# Hand-off: Loop 1 self-gate and Loop 2 C / C+R (state of 2026-12-08)

Branch `loop2-self-gate-cr`. Two readers: the Loop 1 team (better self-checks) and the mapping team
(gold evaluation of the free-naming results). Rule for both: **no gold knowledge inside any loop**;
gold is used only after all answers are written.

## Where things are

| Path | What |
|---|---|
| `Shape synthesis loop/shape_loop.py`, `self_gate.py`, `prompts.py` | Loop 1 (call A) and its self-test gate |
| `Shape synthesis loop/configs/self_gate_hard_4models.toml` | Loop 1 config used for all runs below (Hard, 4 models) |
| `Shape synthesis loop/Loop1_output_self/<model>/<fixed\|free>/Hard/<run>/` | Loop 1 results: `Ontology.ttl`, `SHACL.ttl`, `Tests.md`, `status.json`, `decision.json`, `evaluation/` (gold check, fixed naming only) |
| `loop1_decision.py` | Decision point 1: only runs that pass their own self-tests go to Loop 2 |
| `loop_pipeline/answer_loop/` | Loop 2: `runner.py` (C), `revision.py` (C+R), `checking.py`, `vocabulary.py`, `mapping_call.py` (call C) |
| `run_loop2_self.sh` | Whole pipeline for one model: decision, Loop 2, then all gold steps |
| `rescore_loop2.py` | Gold score after the run (needs a mapping for free naming) |
| `summarize_loop2_self.py` | Tables per results folder (`analysis_*/summary.md`) |
| `loop_pipeline/results_self/` | Fixed naming, verified shapes, C+R (3 models) |
| `loop_pipeline/results_self_free/` | Free naming, verified shapes, C and C+R (qwen3.8-27b-thinking) |
| `loop_pipeline/results_stress_free/` | Stress test: free naming, shapes that FAILED their own tests, C and C+R (3 models) |
| `logs/` | Console logs of the runs |

## For the Loop 1 team: improving the self-check

Run Loop 1 with the self-test gate (from the repo root):

```bash
python "Shape synthesis loop/shape_loop.py" "Shape synthesis loop/configs/self_gate_hard_4models.toml" \
    --gate self --naming free --max-rounds 15 --tag selffree_v2
python loop1_decision.py --naming free                      # which runs may go to Loop 2
python "Shape synthesis loop/evaluate_shapes.py" --bundle <run folder> --mapping <mapping.json>   # gold check, offline only
```

The gate (`self_gate.py`) checks, in order: Turtle syntax, terms, SPARQL, meta-SHACL, one shape per rule
(`sh:description "Rule N"`), and the model's own valid and invalid example per rule (`Tests.md`).
The best round is published, not the last.

What the results show about the current self-check:
- 4 of 8 Loop 1 runs pass (fixed naming 3 of 4, free naming 1 of 4: only qwen3.8-27b-thinking).
- Passing does not mean correct: the verified fixed-naming SHACL covers only 1–3 of 8 rules against gold.
  All gaps are too lenient (Rule 9 missing in all), none too strict. The self-tests only check the rules
  the model wrote, not the ones it left out.
- Free naming fails differently: qwen3.8-27b-short has 7 rules too strict, maki-chat Rule 7 too strict and
  Rule 9 missing, qwen3.8-27b Rule 9 missing.
- Reruns with a 15-round cap did not help (short: SHACL syntax error; 27b: every rule errors; maki: 5 rules missing).

## For the mapping team: gold evaluation of the free-naming results

Free-naming runs used each model's own vocabulary (`--loop-mapping none`): no standard names in the loop,
so their gold score is pending (`result.json`: `"gold_pending": true`). Each Loop 1 ontology needs one mapping:

| Loop 1 ontology (bundle) | Used by Loop 2 results in |
|---|---|
| `Loop1_output_self/qwen3.8-27b-thinking/free/Hard/2026-12-07_2350_selffree_thinking_r1` | `loop_pipeline/results_self_free/qwen3.8-27b-thinking` (main) |
| `Loop1_output_self/qwen3.8-27b-short/free/Hard/2026-12-07_2349_selffree_short_r1` | `loop_pipeline/results_stress_free/qwen3.8-27b-short` (stress) |
| `Loop1_output_self/qwen3.8-27b/free/Hard/2026-12-07_2349_selffree_27b_r1` | `loop_pipeline/results_stress_free/qwen3.8-27b` (stress) |
| `Loop1_output_self/maki-chat/free/Hard/2026-12-07_2350_selffree_maki_r1` | `loop_pipeline/results_stress_free/maki-chat` (stress) |

Mapping format (same as `mapping_call.py` writes): `{"namespace": "<the ontology's namespace>", "terms":
{"<standard term>": "<own term>", ...}}`. Standard terms are listed in `Shape synthesis loop/concepts_hard.json`;
leave out a concept the ontology does not model. Every own term must be unique. Save it in the bundle folder,
e.g. `mapping_<your model>.json`.

Then score (from the repo root):

```bash
python rescore_loop2.py --results loop_pipeline/results_self_free/qwen3.8-27b-thinking --mapping <bundle>/mapping_<model>.json
python summarize_loop2_self.py --root loop_pipeline/results_self_free --out analysis_self_free
python "Shape synthesis loop/evaluate_shapes.py" --bundle <bundle> --mapping <bundle>/mapping_<model>.json
```

`rescore_loop2.py` adds the gold score of every final answer, loop vs gold (false alarm / false accept)
and the grading of every C+R request; the old values stay under `gold_before_rescore`. Caveat: an accepted
C+R revision may rename terms; the Loop 1 mapping may then not cover the revised ontology
(`revisions/rev<n>/` in the case folder).

## Results so far (loop verdicts; free naming gold pending)

- Verified shapes: C+R had nothing to repair (fixed naming: 0 false alarms, 0 false accepts, 0 needed requests).
- Stress test (unverified shapes): the SHACL blocks correct work in C (4 / 3 / 7 solvable problems need extra
  rounds), but C+R does not repair it: 57 requests, 4 accepted, 39 KEEP, 14 rejected; success unchanged.
- Next: C+R v2 prompts (already in `revision.py`): the author sees the answer graph and every violation, adds
  a correct answer to its tests, and must name the rule sentence for a KEEP; call B may request only with
  evidence. Runs above used the v1 prompts.
