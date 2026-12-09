# Call C v2: connect mapping to Eden's offline evaluation

Start with [the pipeline guide](PIPELINE.md) for the reviewed saved-data commands
and [the real mapping review](reviews/eden_pilot_2026-12-09/REPORT.md) for the
placement-only scope and remaining semantic issues.
The subsequent [connected runner](CONNECTED_EVALUATION.md) now performs batch
trusted-fact Gold scoring without changing the saved pilot results below.

This is a new protocol. The original mapping generator, prompt, expectations,
model comparison, reliability scores and pipelines are unchanged. No Loop 1,
Loop 2 or Gold Checker code is edited. Call C is different from answer Variant C.

## Changes based on the pilot

- Explain `uncertain` (insufficient evidence) versus `unmapped` (known meaning,
  no reference equivalent), with examples and explicit null requirements.
- Require direction on every property and add a final consistency checklist.
- Ask for bare JSON. Accept exactly one enclosing JSON fence as a transport
  variation. Do not repair fields, extract arbitrary JSON from prose or remove
  thinking text. Duplicate keys, NaN and extra output remain invalid.
- Add `individual_mappings` for size and collection values. Each entry has
  source_uri, target_uri, status and reason. Classes/properties retain their
  original entry contracts. All decisions use full URIs and complete source
  coverage. Validation does not establish semantic truth.
- Include source SHACL as context. Index explicit named-shape Rule annotations
  separately in `shape_rule_index.json`; these are declarations, not proof of
  correct rule implementation. Unannotated/ambiguous shapes need review. Blank
  property shapes are not assigned invented URIs or Rule IDs. Rule 8 is not an
  ordinary RDF-shape rule.

`mapping.json` keeps the rich three-array result. `mapping_eden.json` is an
additional namespace/terms/missing export for the existing `Vocabulary` reader.
It is a limited rename format: inverse properties, multiple namespaces and
many-to-one correspondences cannot be exported. Unresolved local names that
would silently become reference terms through Eden's fallback are also blocked.
Book, Shelf and storedOn must be mapped. A valid export may still be partial;
inspect `missing` and semantic decisions before scoring. A successful export is
not a validated mapping or complete SHACL evaluation in the semantic sense.

## Prepare or run on saved Eden inputs

Python 3.11+ and the existing requirements are sufficient. This command reads
four initial free-naming bundles from local commit `03384098`, without checking
out/merging a branch or rerunning the experiments:

```bash
python -m evaluation.call_c_review --output /tmp/call-c-prepared
```

It saves exact prompts, input hashes, shape annotations and a format-only replay
of all 63 historical replies. Prepared bundles have unknown validity, not zero
scores. Their expected mappings remain unknown pending semantic review.

For a small live pilot, set MAKI_API_KEY in the environment, then:

```bash
python -m evaluation.call_c_review --live --cases thinking maki \
  --config evaluation/configs/mapping.toml --output /tmp/call-c-live-pilot
```

This requests exactly one completion per selected bundle (two planned requests
above), with SDK retries and repair calls disabled. It uses the configured model
and temperature; it does not claim that the historical model ranking transfers
to v2. The current config requests qwen3.5-122b at temperature 0. Request failures
are retained. Runtime/tokens come from saved API statistics; no per-token tariff
is known. Use a new output directory. Do not put keys in code, prompts or reports.

To map any initial or revised ontology directly:

```bash
python -m evaluation.call_c /path/to/bundle/Ontology.ttl \
  loop_pipeline/pipeline_input/Ontology.ttl \
  --shacl /path/to/bundle/SHACL.ttl \
  --config evaluation/configs/mapping.toml --output /tmp/call-c-new-bundle
```

Use `--mock-response /path/to/predefined-v2-response.json` instead of `--config`
for offline orchestration. `--prepare-only` with `--config` saves inputs without
a request. Accepted revisions need a mapping matched to their ontology/SHACL
version; do not silently reuse the initial mapping after renaming.

## What needs mapping before it can run?

Eden's latest `run_loop2_self.sh` runs free naming with `--loop-mapping none`
and `--defer-gold`: C/C+R answers are written first, Call C and Gold scoring
come afterwards. These saved answers need no new Loop 2 run. Mapping is needed
for offline answer scoring, request grading and free-naming shape evaluation.
Fixed naming does not require vocabulary mapping.

Older/default mapping modes can use `--mapping` during generation. With
`--loop-mapping none`, a supplied `--mapping` is for scoring only. These conditions
must be reported separately.
`rescore_loop2.py` writes into result.json. To preserve original data, score a
copied result tree or write separate derived evaluation records. Reuse its
checker logic; do not rerun `run_loop2_self.sh` merely to add Gold scores.

## RDFLib and SPARQL CONSTRUCT

This approach is suitable for a deterministic evaluation adapter. For a known
same-direction placement property, the basic query is:

```sparql
CONSTRUCT { ?book ?referencePlacement ?shelf }
WHERE { ?book ?sourcePlacement ?shelf }
```

Bind predicates as RDFLib URIRef values, rather than interpolating model text.
For inverse direction, reverse the source subject/object. Keep instance identity
alignment separate from schema mapping. Never invent placements, choose a shelf,
fill missing decisions or resolve an uncertain mapping. Add trusted facts from
the problem after conversion and then use Gold SHACL. UNSOLVABLE uses the solver.
`evaluation/rdf_placements.py::construct_placements` implements this limited
adapter, including inverse direction and explicit book/shelf identity maps from
the problem. Unknown identities fail instead of being silently dropped. Multiple
placements remain multiple, so conversion cannot hide a Rule 2 violation. Missing
placements are not filled. A complete RDF normalization/evaluation pipeline is
not implemented here.

## Offline checks

```bash
python -m pytest -q tests/test_call_c.py tests/test_rdf_placements.py
```

The historical transport replay changes only format parsing and retains the old
two-array contract. It is not a test of the new prompt or individual mapping.
Full-v2 trials require new responses. Never replace the original benchmark scores
with the replay scores or interpret prepared/manual fixtures as LLM performance.

## First v2 pilot

Two real Eden bundles and the two previously failing synthetic cases were each
tested once with the same v2 prompt/configuration. See
[the pilot report](results/call_c_v2_eden_pilot_2026-12-08/REPORT.md).
These are four development observations, not a repeated reliability benchmark.
The saved real-case outputs also pass Eden's actual Vocabulary loader and a
CONSTRUCT smoke test on saved answers. Gold rescoring is not run in this pilot.
