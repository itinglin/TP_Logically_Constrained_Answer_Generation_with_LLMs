# Offline reproduction

Use Python 3.11+ with the repository requirements, from the repository root.
Fetch remote branches first so both pinned data commits are available.
Use new/empty output directories.

```bash
git fetch origin

python -m evaluation.evaluation_pipeline \
  --source-ref ce2540f3216287788af7a3fc76bfc3ee5b03ad85 \
  --results loop_pipeline/results_owl_int_free \
    loop_pipeline/results_owl_int_stress_free loop_pipeline/results_cross_validator \
  --mapping-cache evaluation/results/evaluation_2026-12-13_latest/mapping_cache \
  --reuse-equivalent-ontology-mappings \
  --output /tmp/latest-connected

python -m evaluation.analyze_saved_evaluation \
  --connected /tmp/latest-connected --output /tmp/latest-tables --tables-only

python -m evaluation.integrate_experiments \
  --previous evaluation/results/strict_facts_2026-12-13 \
  --connected /tmp/latest-connected --tables /tmp/latest-tables \
  --loop1-ref 435a3fb7ba749ed41b59ca71683a083fd2ee27f5 \
  --output /tmp/latest-integrated
```

These commands make no LLM calls and do not rerun answer generation. Do not add
`--generate-missing` or `--run-loop2-model`. Gold checking may take several minutes.
The published run reused identical previously checked trusted Gold graphs as a
runtime optimization; the commands above recompute those checks.

## Mapping recovery and revision reuse

Three original Call C caches were recovered byte-for-byte from
`694e778d` (`origin/loop1-owl2shacl`), under
`analysis_owl_int_gold/mapping_cache/`. Other donor caches come from the earlier
published evaluation. `cache_recovery.json` records exact Git paths and hashes.
Raw responses, original failed assessments, prompts and token/runtime statistics
are preserved in `mapping_cache/`. No automatic or human-edited replacement of
maki's response was used in this replay.

One PV2c final originates from an accepted revision:
`results_owl_int_stress_free/qwen3.8-27b/2026-12-11_103813_revision_shacl_j1si4rvk/hard_004_pv2c`.
Its ontology is RDF-isomorphic to the initial ontology (94 triples each), while
its SHACL differs. The opt-in flag transfers **only** the previously resolved
class/property/value scoring correspondences. Shape-to-rule mappings and full
bundle validation do not transfer. The registry records the donor key, current
input hashes, graph-equivalence result and unreviewed status. Genuinely changed
ontology graphs remain pending. This reuse resolves the last initially pending
final without an additional LLM call or a guessed mapping.

## Published scope

The combined ledger has 1,180 frozen prior finals plus 551 new finals. Every new
final has an independently determined assignment and strict outcome. The 15
historical unknown strict outcomes remain unknown. There is no single pooled H
across different conditions. Complete-panel paired comparisons contain 60 pairs
per model for C/C+R and 60 cross-validator pairs; 11 cases from three partial run
folders remain in descriptive tables and are excluded only from pairing.

The 721 Loop 1 export rows are a separate study and do not enter Loop 2 scoring
denominators. The older 960 gold-gate A/C upper-bound cases remain separately
reported. New prompt-v3 code and held-out problem files are not completed runs
in the selected result roots.

This publication includes all derived CSVs, complete new Gold/fact diagnostic
JSONL, recovered mapping evidence, hashes and source IDs. `artifact_path` refers
to the full local replay, not an included `answers/` directory. Full raw RDF,
profile alignment, restated facts, placements and Gold input graphs are generated
under `/tmp/latest-connected/answers/`. Original model replies remain available
at the pinned experimental commit. The combined ledger is not itself a full
connected-run directory; use the replay output for further round-level analysis.
