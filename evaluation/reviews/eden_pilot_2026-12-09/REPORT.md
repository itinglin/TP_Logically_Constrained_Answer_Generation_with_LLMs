# Review of the two real Call C mappings

Date: 9 December 2026. Method: assistant review of saved source definitions,
domain/range, SHACL context and reference definitions. This is not independent
team confirmation or an Expected Mapping benchmark. All 38 source decisions are
listed in term_review.csv. Original model responses/mappings are unchanged.

## Decision

Both storedOn correspondences support **placement-only conversion**: the source
property explicitly connects a Book to its Shelf, matching reference storedOn
in the same direction. Book and Shelf entity roles are also supported. Instance
identities must still come from the trusted problem, not from generated types.

The two JSON review records bind this narrow finding to exact mapping, ontology,
SHACL and reference hashes. They do not approve full ontology equivalence, Gold
shape evaluation, or mappings for a renamed revision.

## Findings

| Item | Finding | Use in this release |
|---|---|---|
| thinking storedOn and maki storedOn | Explicit Book-to-Shelf relation; same direction | Supported for placement extraction |
| Book / Shelf classes | Same intended entity roles; source/reference axioms are not identical | Use trusted instance IDs; no full OWL-equivalence claim |
| thinking parentTopic / maki hasParentTopic | Reference ParentTopic is declared transitive; source describes parent/direct parent | Full equivalence remains unresolved; not used by CONSTRUCT |
| maki Size | Shared source class is broader than either BookSize or ShelfSize | Abstention is appropriate; strict single-class equivalence suggests unmapped rather than the raw uncertain status |
| capacity | Both measure maximum book count, but nonNegativeInteger and integer ranges differ | Plausible task correspondence, not equal datatype constraints |
| Size/collection properties and individuals | Definitions and SHACL use support task roles; source class typing differs | Plausible task correspondences; not needed by placement-only conversion |
| Missing reference classes | Thinking has no explicit BookSize/ShelfSize/Collection classes; maki has no separate BookSize/ShelfSize | Preserve partial exports; do not fabricate classes |

The earlier pilot described maki Size as a useful uncertain abstention. This
review refines that interpretation: its shared use is documented, so under
strict single-target equivalence the preferred status is unmapped. No raw
response, mapping, pilot metric or historical score is changed.

Other correspondences are recorded as plausible task-level matches, not
certified exact schema equivalences. The real cases still have no independently
confirmed complete Expected Mapping, so no semantic precision/recall/F1 is added.

## Reproducible offline conversion

```bash
python -m evaluation.placement_pipeline --pilot thinking --output /tmp/thinking-placements
python -m evaluation.placement_pipeline --pilot maki --output /tmp/maki-placements
```

Both commands use saved data from commit `03384098`, existing mappings and this
review. They make zero API calls. The expected converted placement counts are
12 and 11. Missing/multiple placements remain missing/multiple; unknown IDs fail.
They do not add trusted facts, run Gold SHACL or establish answer correctness.

See [the evaluation README](../../README.md) for boundaries and next steps.
