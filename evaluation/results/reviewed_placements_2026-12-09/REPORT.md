# Reviewed placement conversion: offline results

Two saved real examples were converted on 9 December 2026 using the existing
Call C v2 outputs and the placement-scoped evidence reviews. Zero API calls,
no changes to original answers/mappings, no Gold validation and no new scores.

| Pilot | Problem | Placement triples | Status |
|---|---|---:|---|
| thinking free/Hard | hard_001 | 12 | converted |
| maki free/Hard (stress) | hard_003 | 11 | converted |

The RDF triple sets match the earlier CONSTRUCT smoke outputs. Each manifest
records source commit, answer, review, mapping, ontology, SHACL, reference and
trusted-instance CSV hashes. These are converted decisions, not complete Gold
graphs or evidence that either answer is correct.

Reproduce without a key or network request:

```bash
python -m evaluation.placement_pipeline --pilot thinking --output /tmp/thinking-placements
python -m evaluation.placement_pipeline --pilot maki --output /tmp/maki-placements
```

See [the evaluation README](../../README.md) and
[the scoped review](../../reviews/eden_pilot_2026-12-09/REPORT.md).
