# Component Ablation Study

The completed study is available in [the results publication](../results/2026-10-30_component_ablation/README.md).
It contains all 2,250 attempted trajectories, including 17 recorded execution errors.
The original inference commit is db151fd; publishing these artifacts does not rerun models.

Full study only: 5 models × 30 problems × 5 variants × 3 repetitions = **2,250 trajectories**.
No pilot or paid inference has been performed during implementation.

Use the same committed revision of `experiment/component-ablation` on both computers.
Existing experiment folders and Eden's branch are preserved. The runner refuses execution
when its source, shared configuration or dataset has uncommitted changes. `--dry-run`
works before committing, without an API key, and creates no output files.

## Setup and shared settings

From the repository root, with Python 3.11 or newer:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m pytest -q tests/test_component_ablation.py tests/test_tiered_pipeline.py tests/test_e4_time_budget.py tests/test_model_comparison.py
```

The shared file is `loop_pipeline/configs/component_ablation.toml`. It fixes temperature
0.7, all five variants, no precheck, no trajectory time budget, and exactly three
repetitions. A 900-second **request timeout** prevents hung requests; it is not a
reference-model time budget. API errors are recorded, without retries or seed fallback.

Default sampling is **three independent repetitions**: the endpoint's effective seed
support has not been verified. Seeds are logged as `null`; labels 17/29/43 identify the
repetition schedule and are **not claimed as controlled seeds**. If the team has verified
support, change `[ablation] sampling = "seeded"` in the shared TOML and commit that change
before either computer starts. Then seeds 17/29/43 are sent on every request in their
corresponding repetition. Backend determinism still depends on the service; response
IDs, served model IDs and system fingerprints are recorded when supplied. Do not mix sampling policies.

The runner always executes these variants for each selected model:

| Variant | Mode | Maximum generations | Stopping |
|---|---|---:|---|
| B1 | none | 1 | Single answer |
| S1 | self | 5 | UNSOLVABLE or generation 5 |
| B1.5 | minimal | 5 | UNSOLVABLE, checker success, or generation 5 |
| B2 | raw | 5 | UNSOLVABLE, checker success, or generation 5 |
| Ours | detailed | 5 | UNSOLVABLE, checker success, or generation 5 |

Every variant stops on a leading `UNSOLVABLE` keyword, case-insensitively, including
Markdown emphasis or a fenced answer. False UNSOLVABLE predictions also stop immediately.
Synonyms such as `UNSATISFIABLE` and misspellings are not silently rescored.

> **Answer format changed on 2026-11-07** (git tag `turtle-only-format` = last old version). The runs documented here used the old rule: a leading `UNSOLVABLE` keyword stops the loop immediately. The current code grades the last line (`UNSOLVABLE`) or the last complete fenced graph, and an `UNSOLVABLE` before the last round must be confirmed by a second one. Rerun from the tag to reproduce these results.

S1's only follow-up is: “Please review your previous answer and correct any mistakes you
identify.” The checker is not called until generation ends. Earlier valid answers do
not stop S1 and do not replace its final answer. Five generations means four revisions.

Eden's minimal/raw/detailed implementations are reused: minimal says the answer is
invalid and requests a corrected graph; raw includes the unchanged pySHACL report plus
parse/compare messages and the common header/footer; detailed lists up to 20 deduplicated
violations. Raw reports are uncapped. These are the frozen feedback definitions for this
study; B2 does not introduce an additional OWL reasoner justification.

## Frozen dataset

`loop_pipeline/datasets/component_ablation_v1/instances.csv` contains 30 newly generated
problems, labeled by the existing exact solver:

| Difficulty | Solvable | Unsolvable |
|---|---:|---:|
| Easy | 4 | 5 |
| Medium | 5 | 4 |
| Hard | 6 | 6 |

`manifest.json` records generation seed 20261029, each instance's generation seed and
content hash, CSV checksum, and exclusions. Content is disjoint from **all 60 existing
CSV instances**, including the baseline ten and E4 cases. All pass the cheap precheck;
the runner nevertheless keeps precheck off. Do not regenerate data separately on the
two computers. The generation script is only for maintaining a new dataset version.

The latest source document still says “Solvable (35)” in its metric-table headings;
this implementation follows the specified composition, **15 solvable + 15 unsolvable**.

## Execute any model subset

Inspect the shared plan first (offline):

```bash
python loop_pipeline/experiments/component_ablation.py --dry-run --models qwen3.8-27b-thinking gemma4-26b-thinking
```

When the team is ready for paid execution, set `MAKI_API_KEY` in each computer's environment.
These examples give two models to each person, with the fifth model as a separate job on
person B's computer. All use the complete 30-problem dataset and all five variants.

```bash
# Computer A: 900 trajectories
python loop_pipeline/experiments/component_ablation.py --models qwen3.8-27b-thinking gemma4-26b-thinking --output-dir component_ablation_results/person-a

# Computer B: 900 trajectories
python loop_pipeline/experiments/component_ablation.py --models qwen3.8-flash-next qwen3.6-36b --output-dir component_ablation_results/person-b

# Computer B (or A): remaining 450 trajectories; separate, unique session
python loop_pipeline/experiments/component_ablation.py --models llama-3.3-70b --output-dir component_ablation_results/person-b
```

Omit `--models` to use the shared config's model list (all five by default). Any nonempty
subset of the five models is accepted. Output directories are relative to the current
working directory or may be absolute.

Alternatively, create an ignored `person-a.local.toml` without editing shared source:

```toml
[execution]
models = ["qwen3.8-27b-thinking", "gemma4-26b-thinking"]
output_dir = "component_ablation_results/person-a"
```

```bash
python loop_pipeline/experiments/component_ablation.py --execution-config person-a.local.toml
```

Local configuration can only set models and output directory. CLI values take precedence.
Model assignment and output paths are excluded from the scientific provenance fingerprint.

## Outputs, transfer and merge

Each invocation creates a UTC timestamp + UUID session, with exclusive directory creation:

```text
<output>/<session-id>/
  run.json                 commit, source hashes, resolved scientific settings, dataset, models, seeds
  finished.json            completion/error/interruption status
  models/<model>/<variant>/repetition-<01..03>/<case-id>/
    problem.txt
    answers/<model>_round<N>.txt
    stats.jsonl            evaluated round outcomes, full violations, usage, latency, stop reason
    stats_generation.jsonl S1 only: unvalidated records retained even on later API failure
    result.json            final result or explicit API error
```

Transfer the **complete session directories**, including manifests, logs and answer files,
from both computers to one computer. Keep the `person-a` / `person-b` directory layout.
Merge and generate the final report there:

```bash
python loop_pipeline/experiments/component_ablation_analysis.py merge component_ablation_results/person-a component_ablation_results/person-b --out component_ablation_results/merged
python loop_pipeline/experiments/component_ablation_analysis.py report component_ablation_results/merged --out component_ablation_results/final-report
```

All destinations must be new directories. Repeated execution never overwrites an older
session. Merge rejects mismatched commits, data, scientific settings, code/checker/prompt
hashes or relevant package versions. Identical copied sessions are deduplicated; separate
sessions containing the same model/variant/repetition/problem are rejected. For an
intentional rerun, explicitly select the one source session to include. There is no
automatic latest-run selection or automatic resume that could hide a different sample.

The report requires all five models and complete trajectories by default. For an
intentional model-subset report, add `--models <model...>`. Inspecting errors/incomplete
executions requires explicit `--allow-incomplete`; their planned cases stay in metric
denominators and missing/error counts are shown. Unknown model availability and API
failures cannot be validated without contacting the service; no such calls were made.

## Evaluation

`report.md`, `metrics.csv`, and `metrics.json` contain pooled and per-repetition metrics:

- SSR = solvable cases whose **last** answer is accepted / all planned solvable cases.
- FRR = solvable cases whose last answer is UNSOLVABLE / all planned solvable cases.
- UDR = unsolvable cases whose last answer is UNSOLVABLE / all planned unsolvable cases.
- UDR-R = **pending/null**, never zero or an invented classification. The current generator
  permits infeasibility from constraint combinations outside the document's three suggested
  classes. The team must validate a taxonomy, ground-truth reason annotations and a reason
  scorer before this metric can be computed.

Per model/variant, the pooled denominators are 45 solvable and 45 unsolvable repetitions.
Round-level checker outcomes, exact feedback received, violation details, tokens, latency and stopping reasons are
retained. Request usage preceding an error is retained where the server returned it;
usage of failed requests without a response is unknown. No best-of-round selection is used.
The same frozen checker is used for feedback and evaluation; this is a held-out **problem**
study, not a second independent validator. The existing independent solver/assignment
checker validates dataset labels in the offline tests.

## Changed files and verification

The only changes to the shared pipeline add self-review/deferred checking, optional seed
forwarding, round outcomes/violations/stopping metadata, and consistent fenced-UNSOLVABLE
recognition. The component runner, dataset generator/manifest, aggregation tools, config,
and tests are separate files. Existing results and original branch histories are untouched.

Offline tests cover checker isolation, early stops, final-answer scoring, seed forwarding,
dataset reproducibility/composition/disjointness/labels, two-computer model selection,
all-variant fake execution, provenance conflicts, duplicate detection, completeness and
non-overwriting merge/report output. Run the command in Setup to reproduce verification.
