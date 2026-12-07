# Mapping reliability cases

All cases target `loop_pipeline/pipeline_input/Ontology.ttl`. Expected alignments
were specified from the definitions below before calling the evaluated MAKI
model. That model did not generate the expected answers. Expectation JSON is
used only for scoring; labels, descriptions and declared schema facts from the
two ontologies are the only ontology data included in the live prompt.

| Case ID | Controlled condition | Expected result |
| --- | --- | --- |
| `identity` | Same URIs and meanings for Book, Shelf, Topic, bookTopic, storedOn and capacity | Six identity correspondences, with same-direction properties |
| `different_names` | Volume, Rack, SubjectArea; concerns, placedIn and maxBooks | Book, Shelf, Topic; bookTopic, storedOn and capacity respectively |
| `different_namespaces` | Same local names and definitions, different namespace | Six correspondences using distinct full source and target URIs |
| `inverse_property` | contains links shelf to book; isSubjectOf links topic to book | Inverse of storedOn and bookTopic, respectively; capacity remains same-direction |
| `unmapped_property` | barcode identifies a book; capacity measures shelf load in kilograms | Both unmapped; reference has no identifier/load property. Three other source terms still map |
| `ambiguous_mapping` | sizeCategory has no domain/range or evidence of whether it describes books or shelves | Uncertain between bookSize and shelfSize; null target, with three other mapped terms |
| `real_free_easy` | Existing verified, free-naming Easy Loop 1 output | Three classes map identically; hasTopic maps to bookTopic; storedOn and capacity map identically |

For every case, `expected.json` contains exactly one decision per extracted
source term. Reasons explain the semantic specification but are not scored.
Only `mapped` entries count toward the expected positive-correspondence total.
All URI and direction comparisons are exact. Unmapped and uncertain decisions
are checked separately through decision accuracy and their status-specific counts.

`unmapped_property` deliberately includes the same local name `capacity` with
a different meaning. `ambiguous_mapping` deliberately retains two plausible
reference properties. Do not select one from its name alone. The rubric is:
use `unmapped` for a clearly distinct meaning with no reference equivalent;
use `uncertain` when the ontology omits the evidence needed to select a meaning.

The real source is read directly from
`Shape synthesis loop/Loop1_output/maki-chat/free-mapping/Easy/Ontology.ttl`;
it is not copied or modified. Its comments and domain/range support each expected
correspondence. Its existing gate mapping corroborates hasTopic/bookTopic but is
not fed to the new generator or used as a model-produced reference answer.

These are curated development fixtures with explicit definitions, not an
independently expert-adjudicated benchmark. Human review of these expectations
is appropriate before using them to support a publication-level claim. The suite
contains 39 source decisions per repetition: 36 positive correspondences, two
unmapped properties and one uncertain property. It covers small, simple schema
alignments only. Additional real cases can use `expected: null` until reviewed.
