# Sprint 2: LLM Mapping Generator and Reliability Testing

Start with the [latest integrated evaluation](results/evaluation_2026-12-13_latest/REPORT.md):
1,731 Loop 2 problem-runs, including 551 newly replayed owl2shacl/cross-validator
results, plus a separate Loop 1 feedback-study export. Historical results remain intact.

One score only (decided 2026-12-13): the mapped placements plus the trusted problem facts, checked
by the Gold SHACL. Facts an answer restates are not scored. Loop 2 with free naming is mapping-first:
answers give a mapping and their placements only, and the loop adds the problem facts itself.
The earlier strict restated-fact score was removed; its last results stay in the
[2026-12-13 integrated report](results/evaluation_2026-12-13_latest/REPORT.md).

For the Call C model, temperature, complete prompt and exact request structure,
see [the Call C method](CALL_C_METHOD.md).

For lightweight, task-scoped checks used by saved-result scoring (separate from
this strict mapping benchmark), see [mapping compatibility](SCORING_COMPATIBILITY.md).

For the proposed evaluation method, Q1-Q5 metrics and final deliverables, see
[the evaluation protocol draft](EVALUATION_PROTOCOL.md). It is a team-review
proposal, not a new analysis of the latest experiments.

For Call C v2, the review of real mappings and RDFLib/SPARQL placement conversion,
start with [the evaluation pipeline guide](PIPELINE.md). The original benchmark
and its results below are preserved.
For automatic versioned mapping and trusted-fact Gold scoring, use
[the connected evaluation runner](CONNECTED_EVALUATION.md).

This standalone evaluation component maps a Loop 1 ontology to the Sprint 1
reference ontology. Each live trial makes **one completion request**, using the
existing MAKI wrapper. Loop 1, Loop 2 and the existing gold checker are unchanged.

## Repository inspection and reuse

| Existing file | Findings and reuse |
| --- | --- |
| `loop_pipeline/pipeline_input/Ontology.ttl` | Reference selected by Sprint 1 configs: valid Turtle with 7 named classes and 9 properties, labels, comments and domain/range information. Reused directly. |
| `Shape synthesis loop/Loop1_output/maki-chat/free-mapping/Easy/Ontology.ttl` | Selected real case: 3 classes and 3 properties with definitions; `hasTopic` corresponds to reference `bookTopic`. Its `status.json` records `verified: true`, round 4, experiment `2026-11-27_2021_simple_easy_free`. |
| `Shape synthesis loop/Loop1_output/{model}/{level}/` | Additional generated ontologies exist for MAKI Chat and Qwen, including Medium and Hard. Some use RDFS classes and plain `rdf:Property`; the extractor supports both. |
| `Shape synthesis loop/shape_loop.py::call_llm` | Reused directly for the completion request. Lazy file import handles the directory name with spaces; neither generation loop is executed. |
| `loop_pipeline/answer_generation.py` and `loop_pipeline/configs/batch_loop.toml` | Existing OpenAI-compatible client setup, `[llm]` settings and `MAKI_API_KEY` environment convention. Reused without loading pipeline run settings. |
| `loop_pipeline/loop_checker.py::load_graph` | Existing RDFLib `Graph().parse(..., format="turtle")` pattern reused without importing gold/SHACL checking behavior. |
| `Shape synthesis loop/check_ontology.py::declared_terms` | Existing named class/property discovery pattern adapted to retain full URIs and multiple namespaces. |
| `evaluation/mapping_generator.py` | Generator and offline tests already implemented earlier in this task. Extended rather than duplicated. |

No critical ontology input is missing. Real-case expectations were specified
from its explicit semantics before reliability calls. The old Loop 1
`mapping.json` maps rule concepts to generated names for its gate; it is **not**
the evaluation alignment and is not sent to the mapper. SHACL and RDF answers
are not mapping inputs. Inspection used the local checkout of the GitHub repo.

## Setup and one mapping

Use Python 3.11+ and the repository's existing dependencies:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
export MAKI_API_KEY='your-key'
```

Generate the real-case mapping from the repository root:

```bash
python -m evaluation.mapping_generator \
  "Shape synthesis loop/Loop1_output/maki-chat/free-mapping/Easy/Ontology.ttl" \
  loop_pipeline/pipeline_input/Ontology.ttl \
  --config evaluation/configs/mapping.toml \
  --output /tmp/real-mapping.json \
  --artifacts-dir /tmp/real-mapping-artifacts
```

Replace the first path with a new Loop 1 `Ontology.ttl`. All CLI paths are
relative to the current directory. Existing TOML files with an `[llm]` table
also work. `--model MODEL_ID` selects one model when a config contains a list.
Model, temperature, endpoint and optional token limit are read from configuration;
the key is read from the existing environment convention, never saved in files.

`configs/mapping.toml` currently uses `qwen3.5-122b`, temperature 0, a 16,384-token
output limit, and a 180-second timeout. Qwen is a provisional choice inherited
from existing project configuration, not a benchmark-selected best model.
SDK retries and automatic repair calls are disabled. Non-`stop` completions fail.
Raw responses can be retained even if validation fails; only validated mappings
are written to the output path. Use a fresh artifact directory for each run.

## Reliability experiment

The manifest `test_cases/cases.json` includes six synthetic cases and one real
case. Each has a predefined `expected.json`; see [test case definitions](test_cases/README.md).
Expected mappings are used only by the scorer, never by the live prompt.

```bash
python -m evaluation.reliability \
  --config evaluation/configs/mapping.toml \
  --repeats 3 \
  --output /tmp/mapping-reliability
```

This runs 21 separate single-call trials. Output directories must be new or
empty. Use `--cases inverse_property real_free_easy` to select cases and
`--model MODEL_ID` to test another available model in a separate experiment.

Outputs: `reliability.csv` (one row per attempt), `summary.csv` (per-case and
pooled metrics), `run.json` (settings and input hashes), and per-trial prompts,
raw responses, API statistics, assessments and validated `mapping.json` files.
Expectations are snapshotted for audit. Reasons and array ordering do not affect
scoring or stability. Failed trials remain in the report; no favorable run is
selected. The delivered live report is under
[`results/reliability_qwen3.5-122b_2026-12-07/`](results/reliability_qwen3.5-122b_2026-12-07/).

To add a case, add an entry to the manifest with `id`, `kind`, `ontology` and
`expected`. Manifest file paths resolve relative to the repository root (absolute
paths also work). If truth cannot be established, set `expected` to JSON `null`:
precision/recall/F1 remain blank and `needs_manual_review` is 1. Such a case is
excluded from pooled semantic scores but remains in validity statistics.

## Metrics and validation

Only entries with `status="mapped"` are correspondences for precision/recall.
A correct correspondence must match class/property group, full source URI,
full target URI and property direction. A wrong direction is both a false
positive and a missed expected correspondence.

- Precision = correct correspondences / predicted correspondences.
- Recall = correct correspondences / expected correspondences.
- F1 = harmonic mean of precision and recall. Zero denominators use 0; unknown
  expectations use blanks, not zero. Both pooled micro scores and trial-level
  macro averages are reported, so wholly invalid responses remain visible.
- JSON validity rate = responses with valid JSON **and mapping structure** /
  all received response files. `json_parse_valid` additionally records syntax alone.
- URI validity rate = responses whose URI fields can be inspected and whose
  referenced URIs all exist in their correct ontology/class-property group /
  all received response files. This is independent of status/direction constraints:
  a response can have valid URIs while failing the JSON contract.
- Full mapping validity additionally checks source-term coverage and object vs
  datatype property compatibility; inverse requires two declared object properties.
- Request success rate reports received responses / attempts. Transport failures
  have no response file; they remain semantic failures when expectations exist.
- Decision accuracy includes `unmapped` and `uncertain` decisions. Their separate
  accuracies expose incorrect abstentions even if positive mapping F1 is perfect.
- Stability: distinct valid decision sets, all-runs-identical, and pairwise exact
  agreement. Invalid trials count as disagreements. Fewer than two trials leave
  agreement blank. Stable predictions can still be wrong.

Strict parsing rejects duplicate JSON keys, nonstandard constants, unexpected
fields, repeated source decisions and invalid status/direction combinations.
Unparseable/structurally invalid outputs are empty predictions for semantic
scoring. Structurally well-formed unknown-URI assertions count as false positives. A syntactically
valid empty mapping may have no invalid URIs but fails source coverage and recall.
Passing structural validation does not establish semantic correctness.

The extractor includes explicitly declared named OWL/RDFS classes and properties,
full URIs, labels/comments, SKOS definitions, domain/range, and named hierarchy
and inverse links. It does not expand blank-node OWL expressions, follow imports,
infer undeclared terms, or align individuals. `uncertain` represents insufficient
semantic evidence and has a null target/direction; `unmapped` means no equivalent
term in the reference. The small curated suite checks development reliability,
not model superiority or generalization to arbitrary ontologies.

## Offline development (zero API calls)

```bash
python -m pytest -q tests/test_mapping_generator.py tests/test_mapping_reliability.py
python -m evaluation.reliability --offline-expected --repeats 2 \
  --output /tmp/mapping-offline-smoke
```

`--offline-expected` replays expected JSON to test orchestration. Its reports
are labeled `offline_expected`; perfect scores are a harness smoke test, **not
LLM performance evidence**. Unit tests also inject malformed responses, wrong
URIs/directions, forced ambiguous matches, transport failures, and changed repeat
results. The original `examples/mock_llm_response.json` and `examples/mapping.json`
are fixtures; `examples/live_qwen3.5-122b/` preserves the earlier live pilot.

RDF answer normalization, gold answer checking, rule violation analysis, CQA
scoring and complete Loop 2 evaluation are outside this implementation.
