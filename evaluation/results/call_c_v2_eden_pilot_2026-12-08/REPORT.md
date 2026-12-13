# Call C v2: focused pilot on saved Eden ontologies

Four new completion requests, one per case, no retries or repair calls. Model:
qwen3.5-122b, temperature 0, max_tokens 16384, timeout 180 seconds, existing MAKI
wrapper. Every response finished with `stop` and was bare JSON. No experiment was
rerun. Original prompts, expected mappings, results and reports remain unchanged.

Follow-up, 9 December: [the scoped real mapping review](../../reviews/eden_pilot_2026-12-09/REPORT.md)
supports placement conversion and refines the interpretation of maki Size: strict
single-class equivalence suggests unmapped. The original uncertain response and
all pilot measurements remain unchanged. Full ontology alignment is not approved.

## What changed

This separate protocol strengthens the uncertain/unmapped definitions, null and
direction requirements, examples and final checklist. It also adds individual
mapping and source SHACL context. The parser accepts bare JSON or exactly one
enclosing JSON fence without editing semantic fields. These combined changes
mean this pilot cannot isolate the effect of prompt wording alone.

## New live results

| Case | Mapping contract, URI, coverage/type checks | Eden export | Mapping F1 | Decision accuracy | Tokens | LLM seconds |
|---|---|---|---:|---:|---:|---:|
| Real thinking free/Hard | Pass | Pass, partial | Not scored | Not scored | 6,674 | 10.50 |
| Real maki free/Hard (stress) | Pass | Pass, partial | Not scored | Not scored | 7,737 | 15.09 |
| Unmapped property regression | Pass | Blocked safely | 1.00 | 1.00 | 3,692 | 4.29 |
| Ambiguous mapping regression | Pass | Pass, partial | 1.00 | 1.00 | 3,446 | 3.38 |

Total: **21,549 tokens** (17,629 input, 3,920 output), **33.26 recorded LLM seconds**.
No monetary tariff is known. Structure/URI success is 4/4 in this focused pilot;
this is not evidence of stable or general reliability.

The two synthetic cases reuse their unchanged expectations. Unmapped barcode and
weight-based capacity both have null target/direction (2/2 correct); ambiguous
sizeCategory is uncertain with null target/direction (1/1 correct). The previous
Qwen trials failed these checks. This single new trial per case is insufficient
for a reliability claim. The regressions contain no inverse property; inverse
conversion is tested offline, not measured here as new LLM performance.

The unmapped case has a source capacity with a different meaning from reference
capacity. Eden's rename reader would silently pass the unresolved local name
through as reference capacity. Export is deliberately blocked, although the rich
mapping is valid. Inverse mappings are also blocked by that legacy export and
must use a graph adapter that reverses direction.

## Real inputs and connection checks

Source commit: `03384098` (full commit recorded in assessment.json).

- Thinking bundle: `Shape synthesis loop/Loop1_output_self/qwen3.8-27b-thinking/free/Hard/2026-12-07_2350_selffree_thinking_r1`.
  Four classes, nine properties, five individuals; all 18 mapped. Reference
  BookSize, ShelfSize and Collection classes have no source counterparts in this
  export. Their absence must not be hidden by fabricating mappings.
- Maki bundle: `Shape synthesis loop/Loop1_output_self/maki-chat/free/Hard/2026-12-07_2350_selffree_maki_r1`.
  Six classes, nine properties, five individuals; 19 mapped and generic Size
  uncertain. The output does not force Size onto BookSize or ShelfSize.
- Both mapping_eden.json files load with Eden's saved Vocabulary implementation.
  On one existing C answer per bundle, RDFLib/SPARQL CONSTRUCT preserved 12 and
  11 placement triples, respectively. Book/shelf identity maps came from the
  original Hard problem CSV. Results match Eden's vocabulary translation.
  See each connection_smoke.json and constructed_placements.ttl. These tests
  demonstrate conversion, not correctness of either answer; Gold was not run.
- Named shapes have explicit Rule annotations on the shape or its inline
  constraints. shape_rule_index.json preserves those declarations; no semantic
  correctness is inferred from them.

There is no independently confirmed Expected Mapping for these real Hard cases,
so their semantic precision/recall/F1 remain unscored. In particular, both outputs
map a parent-topic relation to reference ParentTopic. The reference declares
transitivity while source wording describes a parent/direct parent. The intended
equivalence needs semantic review; a valid URI and JSON contract cannot settle it.
Partial exports and these review items must be checked before interpreting Gold
shape-evaluation results.

## Historical format-only replay (no new calls)

All 63 saved baseline/model-comparison replies were replayed with only the new
single-fence transport acceptance, retaining the original two-array schema and
validators. No targets, statuses or directions were repaired.

| Model | Original strict full-valid | Format-only replay full-valid | Unmapped correct / expected | Uncertain correct / expected |
|---|---:|---:|---:|---:|
| qwen3.5-122b | 18/21 | 18/21 | 0/6 | 0/3 |
| llama-3.3-70b | 0/21 | 21/21 | 6/6 | 0/3 |
| gemma4-26b | 0/21 | 17/21 | 4/6 | 2/3 |

This diagnoses a format bottleneck in the old integration. It is not a full-v2
test (old replies lack the new individual array) or evidence of the new prompt's
effect. Do not replace historical scores or transfer the old model ranking to
v2. Repeating the revised protocol across models would be a separate experiment.
Replay details: [historical_transport_replay.csv](../call_c_v2_offline_review_2026-12-08/historical_transport_replay.csv).

## Pipeline dependency and next step

Latest free-naming C/C+R runs used own vocabulary and deferred Gold. Their answer
generation has finished; mapping unlocks offline answer scoring, request grading
and shape evaluation. It does not require rerunning Loop 2. Older runs that load
--mapping during generation are a separate experimental condition.

Review real semantic decisions, bind mappings to accepted revision versions, then
score into separate derived files. Use placements plus trusted problem facts;
keep full-answer diagnostics separate. UNSOLVABLE uses the solver. Do not count
mapping failures or parse failures as ordinary RDF rule violations.

## Reproduce

Prepare all four initial Eden bundles and replay old replies, with zero calls:

```bash
python -m evaluation.call_c_review --output /tmp/call-c-prepared
```

Repeat the two real trials (two paid requests; MAKI_API_KEY must be configured):

```bash
python -m evaluation.call_c_review --live --cases thinking maki \
  --config evaluation/configs/mapping.toml --output /tmp/call-c-real-new
```

For each focused regression, use the direct CLI with its source.ttl and the same
reference/config, writing to a new directory. Expectations are used only for
scoring and never enter the prompt. Raw replies, prompts, hashes and usage are
saved in the real-case folders and
`../call_c_v2_regression_pilot_2026-12-08/`.
