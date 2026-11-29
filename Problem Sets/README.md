# Problem text variants

These six sets contain different textual representations of the **same 20 Hard
instances**, based on
[`hard_instances.csv`](../Problem_instance_generator/generated_data/hard_instances.csv).
They provide 120 prompts, with 10 solvable and 10 unsolvable base problems per
variant. They are paired representations, not 120 independent problem instances.

## Variants

| Variant | Representation | Book IDs |
|---|---|---|
| PV1 | One attribute list per book and shelf; preserves the source's explicit attributes | Preserved |
| PV2a | One list per book; omits book size `Normal` and `rare false`; shelf descriptions are retained | Preserved |
| PV2b | Books grouped by topic, with non-default attributes in brackets | Preserved |
| PV2c | Books grouped by topic and attribute combination, expressed as counts | Omitted |
| PV3a | One sentence per book and shelf; book size and rarity defaults are explicit | Preserved |
| PV3b | Natural prose combining descriptions of books with shared attributes | Preserved |

For every variant, `problem_NNN_pv*.txt` corresponds to `hard_NNN` in the source
CSV. The source supplies the structured facts, solvability label, topic hierarchy
and one valid assignment for each solvable problem. The existing exact solver
can recheck the labels and assignments.

Use the Hard rules in
[`rules_hard.txt`](../Shape%20synthesis%20loop/rules/rules_hard.txt), including the
topic hierarchy in Rule 9. The hierarchy is supplied by the rules, not repeated
in each problem text. The same rules are in `loop_pipeline/pipeline_input/`.

## Default values and equivalence

An omitted book size means `Normal`; omitted rarity means false; omitted series
means no series. An omitted shelf size is not `Oversized`, and an omitted
collection is not `Special`. For semantic comparison, the audit represents the
last two defaults as `Normal` and `General`, consistent with the existing solver
and fact checker.

PV1 and variants that omit or spell out defaults can differ in their explicitly
written facts while describing the same assignment problem. The audit compares
their meanings after applying defaults. It checks book IDs and all attributes
for the five variants that retain IDs. For PV2c, it compares the multiset of book
attributes, including series membership, and the exact shelf IDs and attributes.

PV2c does not expose the original B1, B2, etc. Its anonymous books therefore need
an explicit naming or matching convention when used by the answer pipeline.
The audit does not assign source book IDs to anonymous counts.

## Run the offline audit

From the repository root:

```bash
python3 Problem_instance_generator/validate_problem_sets.py
```

The audit uses only the Python standard library and the existing generator and
solver. It makes no model calls and does not change the problem texts. It checks:

- Expected file coverage for all six variants.
- Every text's facts against its corresponding source instance.
- Declared counts, duplicate IDs, and supported sentence templates.
- All source solvability labels with the exact solver.
- Every stored solution with the independent assignment checker.

The process exits with status 1 if any check fails. To save a JSON report:

```bash
python3 Problem_instance_generator/validate_problem_sets.py \
  --report "Problem Sets/validation_report.json"
```

The committed report records a passing audit of all 120 texts and 20 base cases.
It describes data integrity; it is not an LLM performance result. The validator
recognizes the finite templates used in these files. New prose templates require
corresponding audit support before they can pass.

Run the regression checks without additional dependencies:

```bash
python3 -m unittest discover -s tests -p 'test_problem_sets.py' -v
```

The tests also check that changed topics, capacities, rarity, series, anonymous
counts, duplicate IDs, missing files and incorrect ground truth are detected.

## Scope and correction

These files are the problem-instance contribution. Loading their prompts into
Loop 2, choosing the ontology and SHACL, and running model feedback loops belong
to the answer pipeline. The existing batch runner currently regenerates list
prompts from CSV; placing these files here does not select them for a model run.

The audit found one transcription error in PV1: `problem_013_pv1.txt` described
S4 with `topic 3`. It has been corrected to `capacity 3`, matching `hard_013` and
the other representations. The remaining prompts retain their submitted text.
