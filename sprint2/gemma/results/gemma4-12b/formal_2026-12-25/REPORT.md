# Experiment 1 · Gemma4-12B on Hardest

[Raw files](raw.zip) · [Archive checksum](raw.sha256) · [Experiment index](../../../README.md)

**A had the highest H (37.5%) and used the fewest answer tokens.** The main problem was declaring solvable cases impossible. This accounted for 82 of 97 errors. The model solved only 21 of 117 solvable attempts across all arms.

Gemma4-12B generated the validators and answered the problems on 25–26 December 2026 using commit `488464639`. Pilot runs are excluded. [Run settings](experiment.toml) · [A–J configurations](configs/)

## Loop 1 · Choosing one validator

**Three of 30 runs passed their own checks.** Methods A through J each ran three times with free naming and the Hard rules. A and C used the self gate. The others used level 2. Generation used T=0.2, rising to 0.8 when stuck, with eight rounds at most.

| Verified run | Rounds | Total tokens | Dev rules OK | Audit rules OK | Audit decisions matching Gold |
|---|---:|---:|---:|---:|---:|
| [D · 3](shape_checks/D/run3/heldout/evaluation.json) | 2 | 16,497 | 2/8 | 2/8 | 227/329 |
| [E · 3](shape_checks/E/run3/heldout/evaluation.json) | 6 | 63,406 | 5/8 | 5/8 | 273/329 |
| [I · 2](shape_checks/I/run2/heldout/evaluation.json) | 7 | 81,253 | 5/8 | 5/8 | 275/329 |

[Method E, run 3](validator_selection.json) won the development tie with I by using 17,847 fewer tokens. Selection used development seeds 6000–6009. The audit used separate seeds 9000–9009. Answer scores played no part in selection. E passed the independent tests for R1, R2, R3, R7 and R9. Its checks for R4, R5 and R6 missed some violations. R8 is the decision to declare a problem unsolvable.

The search used 2,662,453 reported tokens across 231 rounds. The team's syntax and format category accounted for 147 rounds. The 27 specification failures are separate. Five runs reached a complete eight-rule audit. Seventeen runs had a Gold gate result, including twelve that failed before per-rule checks. The remaining thirteen lack a usable bundle or term mapping for that gate. Blank rule counts mean unavailable.

[Per-method totals](loop1_summary.csv) · [All runs](loop1_runs.csv) · [Round history](loop1_rounds.csv) · [Frozen files](bundle_hashes.json)

## Loop 2 · Same starting validator for all arms

The 26 held-out Hardest problems include 13 solvable and 13 unsolvable cases. Each has three wordings (`pv1`, `pv2a`, `pv3b`). A hides the SHACL. C shows it. C+R also allows two revision requests per episode. All use T=0.7, detailed feedback from the last round, and up to five replies. The model supplies a mapping and placements. The loop builds the facts from the problem. The three wordings repeat the same problems.

All 234 attempts were scored. S measures success on solvable cases. U measures success on unsolvable cases. H is their harmonic mean, 2SU/(S+U). H falls when the model gets most unsolvable problems right but rarely finds a valid placement.

| Arm | Correct | S | U | H | Mean rounds | Tokens per attempt | Seconds per attempt |
|---|---:|---:|---:|---:|---:|---:|---:|
| A | 48/78 | 9/39 | 39/39 | 37.5% | 2.85 | 35,274 | 235.5 |
| C | 44/78 | 6/39 | 38/39 | 26.6% | 3.12 | 49,214 | 267.7 |
| C+R | 45/78 | 6/39 | 39/39 | 26.7% | 2.99 | 49,294 | 266.7 |

A used 28.3% fewer answer tokens than C. The ranking varied by wording. A led on pv1, C+R on pv2a and C on pv3b. There was one run per combination with a single starting validator. These results describe this sample. They cannot establish that hiding SHACL generally helps or that Gemma matches a larger model.

## What went wrong

| Arm | False UNSOLVABLE | Failed Gold SHACL | Parse failure | Total errors |
|---|---:|---:|---:|---:|
| A | 26 | 2 | 2 | 30 |
| C | 26 | 5 | 3 | 34 |
| C+R | 30 | 3 | 0 | 33 |

* **False UNSOLVABLE** occurred in 82/117 solvable attempts (70.1%). Among the 85 solvable attempts whose first placement violated a rule, 58 ended in a false UNSOLVABLE claim and 16 ended with a valid solution. These [transitions](first_to_final.csv) show what changed. They cannot isolate the effect of feedback.
* **Truncation** affected 145/698 replies. All five final parse failures hit the output limit and lacked a usable Call B mapping section. The independent Call C mapping succeeded. Of 109 attempts with at least one truncated reply, 44 still ended correctly.
* **Revision** was enabled. There were no requests across 78 C+R attempts. The evaluator recorded 93 right decisions to skip revision and one uncheckable decision. The revision success rate is undefined.

## Gold checks

One [Call C mapping](evaluation/mapping_registry.json) from Qwen3.5-122B at T=0 mapped the generated `storedOn` to the reference property in the same direction. RDFLib and SPARQL CONSTRUCT extracted placements. Gold SHACL checked them with trusted facts. The exact solver checked UNSOLVABLE claims. The mapping passed automatic validation. No manual override was used.

**Only 31 final answers could be checked as RDF.** The generated validator and Gold agreed on 21 passes and 10 failures. There were no false accepts or false alarms in this subset. The other 203 answers were 198 UNSOLVABLE claims and five parse failures. Agreement here can coexist with the gaps found in Loop 1. Two validators can reject the same graph for different reasons.

| Rule | New RDF answers violating the rule | Final RDF answers violating the rule |
|---|---:|---:|
| R4 · Shelf capacity | 198/239 | 8/31 |
| R3 · Compatible topics | 183/239 | 7/31 |
| R7 · Same series together | 167/239 | 1/31 |
| R5 · Large books | 29/239 | 2/31 |
| R6 · Rare books | 23/239 | 0/31 |
| R2 · One shelf per book | 0/239 | 0/31 |

Each rule counts at most once per checked answer. A graph may violate several rules. The two columns have different denominators, so a lower final count alone cannot show successful correction. The placement check uses R2–R7. The problem supplies topics and their hierarchy. R8 decisions are reported separately.

## Cost and files

The full search used 2,662,453 tokens, including the selected bundle. Loop 2 used 10,435,003 tokens. Call C used 8,830 tokens. The formal total was **13,106,286 reported tokens**. Episode times include waiting and checks. Five workers ran in parallel. Token counts alone do not measure monetary cost.

[Arm and wording metrics](loop2_summary.csv) · [Final outcomes](final_status.csv) · [Rule counts](rule_violations.csv) · [Reply audit](episode_audit.csv) · [All final scores](evaluation/per_final_results.csv) · [All rounds](evaluation/per_answer_results.csv) · [Run instructions](../../../README.md)
