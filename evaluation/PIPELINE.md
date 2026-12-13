# Evaluation mapping and placement pipeline

This release connects Call C to deterministic placement conversion. It uses
saved experiments and leaves Loop 1, Loop 2 and the Gold Checker unchanged.
The original mapping benchmark remains available with its original scores.

The complete assignment-scoring path is now connected: start with
[the unified evaluation entry point](CONNECTED_EVALUATION.md) for batch Gold
scoring and the optional experiment-then-evaluate hook. The two examples below
remain useful as conversion-only smoke tests.

```mermaid
flowchart TD
  A[Saved Loop 1 ontology and SHACL] --> B[Call C v2: one configured LLM call]
  R[Reference ontology] --> B
  B --> C[Validate JSON, URIs, coverage and term kinds]
  C --> D[Version-bound review of placement correspondence]
  E[Saved Loop 2 RDF answer] --> F[RDFLib: parse the answer]
  D --> G[SPARQL CONSTRUCT: same or inverse placement]
  F --> G
  I[Trusted problem book and shelf IDs] --> G
  G --> O[placements.ttl and provenance manifest]
  O --> H[Add trusted facts and use existing Gold SHACL]
  U[UNSOLVABLE response] --> S[Existing Exact Solver or verified label]
```

## 1. Mapping Generator: Call C v2

`call_c.py` reuses the MAKI wrapper and configured model/temperature. A live run
makes one completion request, with no SDK retries or repair calls. It saves the
exact prompt, raw reply, hashes, usage and assessment, including failures.

The rich mapping has full-URI class, property and individual decisions. Properties
include same/inverse direction. Uncertain/unmapped entries have null targets and
directions. Structural/URI validity does not establish semantic truth.

```bash
python -m evaluation.call_c /path/to/bundle/Ontology.ttl \
  loop_pipeline/pipeline_input/Ontology.ttl \
  --shacl /path/to/bundle/SHACL.ttl \
  --config evaluation/configs/mapping.toml --output /tmp/new-call-c
```

MAKI_API_KEY is needed only for a live call. Use `--prepare-only` to save inputs
without calling the API, or replace `--config` with `--mock-response` to replay
predefined v2 JSON. Use new output directories.

`mapping_eden.json` is an optional partial export for Eden's rename-only reader.
It cannot represent inverse or many-to-one mappings and blocks unsafe local-name
fallbacks. The CONSTRUCT component uses the rich mapping directly. Declared
shape-to-rule annotations are indexed separately; they do not prove rule quality.

## 2. Review and version matching

[The real mapping review](reviews/eden_pilot_2026-12-09/REPORT.md) supports both
storedOn mappings for placement conversion. Full ontology alignment remains
unapproved: parent-topic equivalence is unresolved and maki Size needs a status
refinement. Raw outputs and scores are preserved.

The saved-data entry point checks mapping, ontology, SHACL and reference hashes,
the actual placement correspondence, answer provenance and the trusted CSV hash.
An accepted revision needs a review matched to its version. The narrow review
records are evidence annotations, not human sign-off or complete gold mappings.

## 3. RDFLib + SPARQL CONSTRUCT

`rdf_placements.construct_placements(graph, mapping, book_ids, shelf_ids)` converts
the observed placement property to reference storedOn. RDFLib binds predicate
URIs directly. Inverse mapping swaps the source subject/object. Identity maps are
explicit and come from the trusted problem.

The component preserves multiple placements and does not fill missing ones. It
rejects unknown IDs or an unresolved/ambiguous placement predicate. It does not
rewrite every RDF predicate, infer ontology equivalence, or generate a solution.
Anonymous-book cases need the existing attribute-based identity matching before
this component; the saved examples use explicit IDs (pv1).

For new callers, first run `call_c.validate_response` against the actual source
and reference inventories, review the placement relation, parse the selected
answer Turtle with RDFLib, and supply identity maps from the problem. Keep raw
answers and any extraction/parse failures in the evaluation records.

## Run the two complete saved-data examples: no API calls

```bash
python -m evaluation.placement_pipeline --pilot thinking --output /tmp/thinking-placements
python -m evaluation.placement_pipeline --pilot maki --output /tmp/maki-placements
```

This entry point reads the exact source files/results from locally available Git
commit `03384098`. It does not fetch, switch branches, rerun models or modify the
source results. It validates the saved mapping and scoped review, extracts the
single explicit Turtle block in each known example, parses it and converts its
placements. An input/review failure is retained in manifest.json; no RDF output
is produced on a failed conversion.

| Example | Source problem | Converted placement triples |
|---|---|---:|
| thinking free/Hard | hard_001 | 12 |
| maki free/Hard, stress | hard_003 | 11 |

Each output folder contains `placements.ttl` and `manifest.json`. These are
converted decisions, not a complete Gold data graph or a correctness score.
The entry point demonstrates these two saved cases; it is not a batch evaluator.

## Evaluation boundary

Latest own-vocabulary C/C+R results were generated before mapping, using
`--loop-mapping none --defer-gold`. Mapping enables their offline Gold scoring;
Loop 2 need not be rerun. With `--loop-mapping none`, even a supplied `--mapping`
is for scoring only. The older/default mapping mode can use mapping during
generation and must be treated as a different condition.

`evaluation.evaluation_pipeline` combines converted placements with trusted
problem facts and Rule 9 hierarchy, reusing the existing checker helpers. Do not
run Gold SHACL on placements.ttl alone, or use generated facts as trusted inputs.
UNSOLVABLE/solver correctness, parse failure, mapping failure and RDF violations
remain separate. Batch assignment scoring is connected; CQA, full-answer
diagnostics and a full Q1-Q5 study are not implemented by this adapter.

## Checks and existing results

```bash
python -m pytest -q tests/test_call_c.py tests/test_rdf_placements.py \
  tests/test_placement_pipeline.py tests/test_mapping_generator.py \
  tests/test_mapping_reliability.py tests/test_mapping_model_comparison.py
```

- [Call C v2 guide](CALL_C_README.md)
- [Four-call development pilot](results/call_c_v2_eden_pilot_2026-12-08/REPORT.md)
- [Historical format-only replay](results/call_c_v2_offline_review_2026-12-08/REPORT.md)
- [Original mapping/reliability guide](README.md)
