# Bonus: connected mapping and Gold evaluation

One score only (decided 2026-12-13): the mapped placements plus the trusted problem facts, checked
by the Gold SHACL. Facts an answer restates are not scored. Loop 2 with free naming is mapping-first:
answers give a mapping and their placements only, and the loop adds the problem facts itself.
The earlier strict restated-fact score was removed; its last results stay in the
[2026-12-13 integrated report](results/evaluation_2026-12-13_latest/REPORT.md).

For task-scoped mapping checks, new-bundle PV2c support, safe partial Eden export
and Windows LF/CRLF compatibility, see [mapping compatibility](SCORING_COMPATIBILITY.md).
The historical measurements below are preserved.

This module is optional. It does not replace the main `run_pipeline.py` entry
point, change the default TOML or turn on extra API calls. The published results
remain pinned to the earlier self-gate/stress snapshot; the newer syntax-gate/P
settings in main are not covered by those measurements.
See [main integration validation](MAIN_INTEGRATION_VALIDATION.md) for preservation
checks, passed integration tests and independently reproduced upstream failures.

`evaluation.evaluation_pipeline` is the unified entry point. It connects Call C,
the existing answer parser, RDFLib/SPARQL CONSTRUCT, trusted facts, the original
Gold checker and solver-backed UNSOLVABLE grading. Eden's upstream pipeline is
included unchanged in this branch. Existing results are never rescored in place.

## Replay the completed evaluation: no API calls

From the repository root, with the existing requirements installed:

```bash
python -m evaluation.evaluation_pipeline \
  --source-ref 03384098 \
  --mapping-cache evaluation/results/connected_evaluation_2026-12-09/mapping_cache \
  --output /tmp/connected-evaluation-replay
```

This processes 220 saved problem-runs: 60 fixed/self-gate, 40 verified free naming
and 120 free-naming stress cases. Four models, 11 runs, Hard/pv1, 20 underlying
problems. Conditions remain separate. The published run checks 98 RDF finals,
119 UNSOLVABLE finals, and retains two identity failures and one parse failure.
It does not rerun answer generation. Use a new output directory.

## Evaluate a current checkout

```bash
python -m evaluation.evaluation_pipeline --source-root . \
  --results loop_pipeline/results_self_free \
  --mapping-cache evaluation/results/connected_evaluation_2026-12-09/mapping_cache \
  --output /tmp/current-free-evaluation
```

Without `--generate-missing`, absent mappings are pending and excluded from
semantic-score denominators. With MAKI_API_KEY configured, add
`--generate-missing` to make one independent Call C per missing exact-input cache
entry. No SDK retries or hidden repair calls are made. Failed requests stay in
the cache and are not retried on later answers or reruns. Changing the actual
ontology/SHACL/reference/prompt/model settings produces a different key.

The cache copies the two earlier reviewed pilot mappings when their inputs and
settings match. It validates every selected mapping, URI, source coverage and
term kind before use. Fixed naming uses reference placement identity, with no
LLM mapping call. Unresolved placement predicates never become guessed mappings.

## Automatically evaluate after a new Eden experiment

This command intentionally starts new experiment calls. It is not needed to
score saved results and was not used for the published 220-case evaluation.

```bash
NAMING=free python -m evaluation.evaluation_pipeline \
  --source-root . --run-loop2-model qwen3.8-27b-thinking \
  --results loop_pipeline/results_self_free/qwen3.8-27b-thinking \
  --generate-missing --mapping-cache /tmp/new-mapping-cache \
  --output /tmp/new-experiment-evaluation
```

The entry point runs Eden's unchanged `run_loop2_self.sh`, waits for it to
finish, then automatically maps and evaluates saved answers. It disables the
legacy `MAPPING_MODEL` call for this invocation so two mapping implementations
are not called. Existing generation settings, self-gate and stopping behavior
are retained. MAKI_API_KEY is needed for generation and missing mappings.
The hook is tested with a stub; no full experiment was rerun for integration.

Running Eden's original shell script directly still uses its legacy mapping
path. Use the unified entry point to select the connected v2 evaluation path.
Mapping and Gold information remain outside Loop 1/2 prompts and feedback.

## Correct version selection

A same-reply accepted revision changes the validation bundle, not the vocabulary
of an answer that was already generated. The adapter reconstructs reply history
using the existing RevisionChecker answer-detection semantics and explicit saved
answer files. It tracks answer-origin and validation bundles separately.
Ordinary C replies are still answers even when they are malformed or unfenced.
Final-answer/history disagreement is an input failure, not silently guessed.

The current free-naming data needs only four initial mapping bundles: no later
RDF answer in these runs requires a new accepted-revision vocabulary. The code
will resolve a new mapping key when a future RDF answer actually originates from
a revised bundle. It does not call an LLM merely because an unused revision exists.

## Trusted data and grading

The source revision's ProblemCase loader checks the problem text and recomputes
the exact solver label. Its existing parser and vocabulary guards read RDF.
CONSTRUCT converts only placements, preserving multiplicity and missing decisions.
Book/shelf IDs come from the original case; unknown IDs are explicit failures.

Existing `trusted_graph` and `build_expected_graph` supply the problem facts and
Rule 9 hierarchy. The existing Gold SHACL runs with the same `consistency="shacl"`
setting as Eden's scorer. Generated capacity/topic/size facts cannot overwrite
these trusted inputs. Rule 1/9 answer-fact reproduction is not measured by this
assignment-quality view. UNSOLVABLE is judged separately using the solver label.

## Mapping failure and explicit review

The integration needed two additional Call C requests: **15,656 tokens** and
**28.90 recorded LLM seconds**. One raw full mapping passed; one failed because
source `bookSize` is declared a DatatypeProperty despite a class range, while the
model asserted equivalence to a reference ObjectProperty. That failure and its
raw response/assessment remain unchanged.

The failed entry has a separate `reviewed_mapping.json`: only bookSize is changed
to uncertain with null target/direction. `review_adjustments.json` records the
exact before/after. The proposed storedOn mapping is unchanged and separately
supported by explicit Book-to-Shelf definitions/domain/range. A matching scoped
review is required to use this override. No source ontology was repaired.

`mapping_registry.json` labels this entry `mapping_origin=reviewed_override` and
`llm_mapping_valid=false`. Its assignment scores use an assisted mapping, not a
successful unaided Call C result. Other cached mappings have scoped placement
reviews too. Full ontology equivalence is not certified. Never report the
override as an improvement to original LLM reliability scores.

## Outputs and limits

- `per_final_results.csv`, `summary.csv`: final statuses, checked denominators,
  S/U/H and coverage per experimental condition.
- `per_answer_results.csv`: reply/final events, origin/validation versions and
  mapping keys. Do not mix final-selection rows into round-level counts.
- `gold_details.jsonl`, `answers/`: Gold reports, failures, placements and complete
  Gold input graphs.
- `choice_results.csv`, `revision_results.csv`: operational request judgements,
  including uncheckable requests without an associated RDF answer.
- `mapping_registry.json`, `mapping_cache/`: validated artifacts, hashes, reviews
  and original mapping failures. `mapping_generation_run.json` records the two
  new requests; the final offline validation run itself makes zero requests.

Operational loop-versus-Gold disagreement does not isolate a SHACL defect: own
validation can inspect full RDF while Gold uses trusted facts. Trigger verdict
alignment is not proof of held-out repair quality or causal feedback benefit.
The older call-B mapping condition and anonymous-book identity matching remain
explicitly unsupported/pending. Full-answer diagnostics, held-out SHACL tests,
CQA and the full Q1-Q5 analysis are separate tasks.

See [the completed report](results/connected_evaluation_2026-12-09/REPORT.md).
