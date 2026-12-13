# Mapping compatibility for saved-result scoring

The newer [integrated report](results/evaluation_2026-12-13_latest/REPORT.md)
recovers the owl2shacl Call C caches from commit `694e778d` and rechecks the
available saved answers. The historical availability notes below are retained.

The connected runner also offers `--reuse-equivalent-ontology-mappings`:
resolved placement/profile correspondences may transfer only when the ontology
RDF graphs are isomorphic, under the same registry reference/prompt/model
configuration. This opt-in never transfers shape-to-rule claims or full bundle
validation. Changed ontology triples remain pending; donor keys, graph-equivalence
proof and lack of a new semantic review are logged. See the latest report's
reproduction commands. Raw caches and assessments remain unchanged.

This update addresses the four reported issues in the new owl2shacl runs.
The named `owl_free_1209_int` and `analysis_owl_int_gold/` artifacts were not
available in the repository when this fix was prepared. Validation therefore
uses offline reproductions, an actual Gold check on a synthetic PV2c answer,
and the published mapping cache. No new owl2shacl scores are claimed here.

## 1. Complete mapping audit and scoring usability are separate

The Mapping Generator's strict validator, prompt and reliability benchmark are
unchanged. The scorer additionally uses `scoring_mapping.scoring_projection`:

| Scope | Required correspondences |
|---|---|
| placements | One resolved placement property targeting reference storedOn, with a known source URI and explicit same/inverse direction |
| profiles | Book, storedOn, bookTopic, bookSize, isRare, series, Normal and Large for anonymous-book matching |

Unknown, missing, duplicate, ambiguous or uncertain required correspondences
remain uncheckable. Unused correspondence/coverage/format problems no longer
block placement scores. JSON must still be parseable without duplicate keys.
Incomplete model completions remain unusable, and input/config provenance must
match before any cached response is read.

ObjectProperty/DatatypeProperty conflicts are logged in the full audit. Unused
conflicting properties appear as uncertain in `ontology_abstentions`; this is
a derived diagnostic and does not modify the LLM's response. Used predicates
are operational RDF translation rules, not claims of OWL equivalence. Actual
values, Book/Shelf identities and profile counts still pass through the existing
RDF adapter, matcher and Gold checker. A schema declaration alone does not
silently convert literals, repair values or invent placements.

The registry can read a complete raw `llm_response.txt` even when strict Call C
validation rejected the full mapping and never wrote `mapping.json`. It records:

- `llm_mapping_valid`: the original full-validation result;
- `mapping_origin=automatic_scoring_projection` when only the scoring scope is usable;
- `scoring_scopes`: required projection, full-validation error, warnings and abstentions;
- existing reviewed overrides keep `mapping_origin=reviewed_override` and their review requirement.

Raw responses, original assessments and published reliability scores are not
rewritten. Automatic projection is not counted as an unaided full-mapping success.
For a failed full mapping, the original raw response is preferred over an
untracked edited mapping.json. A placement-only reviewed override cannot erase
needed PV2c evidence: if the original response has a usable profile projection
and an identical placement correspondence, that scope uses the raw evidence.
The override remains preserved, and each scope records its own mapping origin.
An explicitly profile-reviewed override is kept.

## 2. PV2c support

PV2c support was already added to main in the preceding update. The scorer uses
the unchanged `anonymous_book_facts` matcher after profile translation. This fix
also removes the requirement for a new free-naming bundle to appear in a
hardcoded semantic-review file before scoring. A matching review is still used
and reported when available; otherwise `profile_mapping_reviewed=false` makes
the remaining semantic assumption visible.

The profile scope must be usable. In particular, uncertain bookSize cannot be
ignored merely because placement-only scoring would not need it. Missing/extra
books, changed attributes and invalid entity identities remain answer failures.
Shelf facts always come from the original problem.

## 3. Task-scoped Eden export

The existing full-ontology Eden exporter remains strict. A separate offline
export handles assignment scoring with unused uncertain terms:

```bash
python -m evaluation.scoring_mapping \
  "path/to/Ontology.ttl" loop_pipeline/pipeline_input/Ontology.ttl \
  --response "path/to/mapping_cache/entry/llm_response.txt" \
  --output /tmp/eden-scoring-export
```

This writes `mapping_eden_scoring.json` and `scoring_audit.json`. The export is
for profile/placement scoring, including the existing `rescore_loop2.py` path;
it is not a full RDF vocabulary alignment. Unused terms colliding with reference
schema names receive explicit blocker aliases. This prevents the existing
Vocabulary translator's local-name fallback from turning uncertain into mapped.
Topic/series instance IDs follow the original checked problem-identifier contract.

Inverse properties and multiple source namespaces remain unsupported by the
legacy rename-only format. Use the connected RDFLib/CONSTRUCT evaluator for
those cases; the exporter refuses rather than dropping direction.

`rescore_loop2.py` writes into its input results. If using it, work on a copy.
The connected evaluator instead writes separate derived outputs and is the
preferred path. No Loop 1/2 or Gold Checker code was changed for this export.

## 4. Windows line endings and cache/review hashes

Cache keys use LF-normalized input text. Existing raw hashes and older LF/CRLF
cache keys are accepted only when the actual files differ by line endings alone.
The selected legacy cache directory is logged. Review hashes use the same narrow
LF/CRLF equivalence, including reviewed mapping files. Any other content change
still invalidates cache/review matching. Original files are not normalized in place.

## Checks and existing results

The offline suite covers all three conflicting property kinds, required-field
failures, a new unreviewed PV2c bundle scored with the real Gold checker, safe
uncertain export, inverse refusal, LF/CRLF cache/review reuse, changed-content
rejection and incomplete-response rejection.

```bash
python -m pytest -q \
  tests/test_scoring_mapping_compatibility.py \
  tests/test_evaluation_pipeline.py tests/test_anonymous_books.py \
  tests/test_call_c.py tests/test_saved_evaluation_analysis.py
```

All four published placement correspondences, review flags and original mapping
origins were also checked against a temporary copy of the published cache. They
are unchanged; the existing thinking-model profile review still matches. This
is a mapping/cache regression, not a rerun of the 1,180-case experiment.

No paid calls or generation reruns were performed. The new owl2shacl run still
needs a saved-data replay once its actual ontology, cache and answer artifacts
are available. A genuinely unusable required mapping remains an explicit
uncheckable result rather than an invented Gold verdict.
