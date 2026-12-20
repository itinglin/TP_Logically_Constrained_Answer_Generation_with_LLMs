# Evaluation (Sprint 2)

For the new J mapping-first/held-out results, use the
[independent scoring guide](MAPPING_FIRST.md) and
[6,516-case audit and rule breakdown](results/heldout_audit_2026-12-17/REPORT.md).

Scores saved Loop 2 answers after all answers are written. Generated-SHACL conditions
use Gold only for evaluation; explicitly labelled Gold upper-bound controls use it inside Loop 2.

```
saved answer ──► Call C mapping (model's terms -> reference terms) ──► placements (RDFLib + SPARQL CONSTRUCT)
             ──► + trusted problem facts ──► Gold SHACL / exact solver (UNSOLVABLE) ──► one score
```

- **One score** (since 2026-12-13): an answer is correct if its mapped placements plus the problem facts
  pass the Gold SHACL, or if it says UNSOLVABLE for an unsolvable problem (exact solver). Facts an answer
  restates are not scored. The earlier strict restated-fact score was removed.
- **Call C:** qwen3.5-122b. The [v2 protocol](CALL_C_METHOD.md) uses temperature 0; the held-out J runs use
  [separate saved mappings](MAPPING_FIRST.md) whose logs do not establish temperature. A missing required mapping leaves the score pending.
- **Metrics:** As (solvable accuracy), Au (unsolvable accuracy), H (their harmonic mean), with checked
  denominators and coverage. Protocol: [EVALUATION_PROTOCOL.md](EVALUATION_PROTOCOL.md).

## Evidence

| Report | What it shows |
|---|---|
| [Call C model selection](results/call_c_sprint1_models_2026-12-19/REPORT.md) | Early pilots, six-model comparison, token efficiency and why Sprint 2 kept 122B |
| [Held-out audit](results/heldout_audit_2026-12-17/REPORT.md) | Scores, failures and Gold rules across 6,516 held-out runs, with historical results separate |
| [evaluation_2026-12-13_latest](results/evaluation_2026-12-13_latest/REPORT.md) | Earlier 1,731 Loop 2 problem-runs, incl. owl2shacl and cross-validator ([reproduce](results/evaluation_2026-12-13_latest/REPRODUCE.md)) |
| [evaluation_2026-12-11_17e5621b_pv2c](results/evaluation_2026-12-11_17e5621b_pv2c/README.md) | Q1–Q5 analysis: fixed vs free naming, A vs C, C+R |
| [connected_evaluation_2026-12-09](results/connected_evaluation_2026-12-09/REPORT.md) | First 220-case connected evaluation |
| [loop2_rule_violations_6e973a4](results/loop2_rule_violations_6e973a4/REPORT.md) | Which rules Loop 2 answers break, per round |
| [reliability_qwen3.5-122b_2026-12-07](results/reliability_qwen3.5-122b_2026-12-07/REPORT.md), [mapping_model_comparison_2026-12-08](results/mapping_model_comparison_2026-12-08/REPORT.md) | Call C reliability and model choice |

## Run

```bash
# Score saved results (no API calls without --generate-missing)
python -m evaluation.evaluation_pipeline --source-root . \
  --results loop_pipeline/results_self_free \
  --mapping-cache evaluation/results/connected_evaluation_2026-12-09/mapping_cache \
  --output /tmp/evaluation   # add --generate-missing (needs MAKI_API_KEY) for new Call C mappings

# One mapping for one Loop 1 ontology
python -m evaluation.call_c "<Loop 1 run>/Ontology.ttl" loop_pipeline/pipeline_input/Ontology.ttl \
  --config evaluation/configs/mapping.toml --output /tmp/mapping.json

# Rule violation analysis
python -m evaluation.rule_violation_analysis --source-root . --output /tmp/loop2-rule-analysis

# Tests (offline)
python -m pytest -q tests/test_evaluation_pipeline.py tests/test_call_c.py tests/test_rule_violation_analysis.py
```

Every output directory must be new or empty. Original experiment files are never changed.
