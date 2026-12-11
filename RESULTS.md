# Results index (OWL -> SHACL validator, December 2026)

Where the results of the owl2shacl Loop 1 and the Loop 2 runs on top of it live.
Folders stay at the paths the run scripts write to; this file only says what each one holds.
Older results (A/C, self gate, stress test) are described in `HANDOFF_loop2_self_gate.md`.

## Setting

- Loop 1: self-test gate, free naming, Hard. The LLM writes OWL axioms; `Shape synthesis loop/owl2shacl.py`
  turns them into SHACL and the LLM adds SPARQL constraints (`shacl_from = "owl"`).
  `_int` = runs with the integer subtype fix in owl2shacl (tag `owl_free_1209_int`).
- Loop 2: C = generated SHACL, no revision; C+R = generated SHACL with revision requests.
  Gold was computed after all answers were written and never fed back into a loop.

## Where to look

| Path | What it holds |
|---|---|
| `Shape synthesis loop/Loop1_output_self/<model>/free/Hard/2026-12-09_2339_owl_free_1209_int_r1/` | Loop 1 output per model (ontology, SHACL, self tests, status) |
| `Shape synthesis loop/Loop1_output_self/<model>/free/Hard/2026-12-09_2339_owl_free_1209_r1/` | The LLM Loop 1 runs the `_int` folders were regenerated from (`regenerate_owl_shacl.py`, no LLM call) |
| `Shape synthesis loop/results/2026-12-09_2339_owl_free_1209/` | Loop 1 experiment summary for the four models (rounds, tokens) |
| `Shape synthesis loop/results/2026-12-07_*`, `2026-12-08_*` | Earlier Loop 1 runs with LLM-written SHACL (self gate, fixed and free naming) |
| `loop_pipeline/results_owl_int_free/` | Loop 2 C and C+R for models whose Loop 1 passed its own tests (maki-chat, qwen3.8-27b-thinking) |
| `loop_pipeline/results_owl_int_stress_free/` | Loop 2 for qwen3.8-27b, whose Loop 1 did not pass its own tests (stress test) |
| `loop_pipeline/results_cross_validator/` | Cross-validator Loop 2 C: maki-chat answers checked by the thinking model's shapes (`llm_shacl` vs `owl_int`) |
| `analysis_owl_int_free/`, `analysis_owl_int_stress_free/` | `summarize_loop2_self.py` tables (per run, per case, summary) |
| `analysis_owl_int_gold/summary.md` | Gold evaluation of C vs C+R (main result table and findings) |
| `provisional_eval/RESULTS_2026-12-11.md` | Validator comparison: LLM-written SHACL vs owl2shacl (shape quality and cross-validator run) |
| `logs/owl/`, `logs/cross/` | Launcher scripts (raw logs are not committed) |

## How to rerun

```bash
bash run_owl_free.sh                 # Loop 1 + Loop 2 C and C+R for four models
bash logs/cross/cross_one.sh owl_int # one arm of the cross-validator run
python summarize_loop2_self.py --root loop_pipeline/results_owl_int_free --out analysis_owl_int_free
```

All numbers are provisional (2026-12-11): the official Call C mappings of the evaluation pipeline may change them.
