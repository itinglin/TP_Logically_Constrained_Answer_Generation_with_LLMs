# Loop 2 evaluation and Gold rule errors · 17 December 2026

**The main failure was declaring a solvable problem UNSOLVABLE:** 346 of 392 unsuccessful finals (88.3%). Of those 346, 284 had no generated answer recorded at the SHACL stage. Rewriting SHACL feedback alone cannot address a run that never gets that feedback.

Among RDF answers, **capacity (R4)** failed most often during generation and **topic compatibility (R3)** most often in finals. The same pattern holds in the main own-J experiment, separately from the Gold controls.

## Coverage and final outcomes

At `b2a3e70e5916c1ba640d91ee06916c502b9b782b`, all **6,516** held-out case-runs in 201 run folders have a final outcome: **6,124 correct, 392 unsuccessful, 0 pending**. Four answering models used 76 distinct problems (ho_001–050 and ho_067–092) and three correlated wordings. There are no runs for ho_051–066 in this snapshot. Earlier overlapping publications, including the first 720 cases, are counted once. Pilots are excluded.

| Tier | Correct / attempts | False UNSOLVABLE / solvable | Gold-invalid RDF | Parse failure | Missing |
|---|---:|---:|---:|---:|---:|
| Hard | 2,474 / 2,496 | 11 / 1,248 (0.9%) | 11 | 0 | 0 |
| Harder | 2,177 / 2,304 | 111 / 1,152 (9.6%) | 16 | 0 | 0 |
| Hardest | 1,473 / 1,716 | 224 / 858 (26.1%) | 9 | 3 | 7 |
| All observed runs | 6,124 / 6,516 | 346 / 3,258 (10.6%) | 36 | 3 | 7 |

The four error columns are mutually exclusive. Of the 36 invalid RDF finals, 25 were on solvable problems and 11 on unsolvable problems. Of 3,258 unsolvable cases, 3,238 ended with a correct claim; the other 20 comprise those 11 RDF submissions, two parse failures and seven missing answers. Do not count those 20 again. Rule 8 is a solver decision, separate from the RDF ranking. [Inventory by problem and tier](inventory.csv).

These are workload counts, not a pooled model comparison. Hardest lacks the Gold full-graph and transferred-J arms. Restricting to the same own-J run1 models and A/C/C+R, false UNSOLVABLE still rises from 3/351 to 29/324 to 88/351. On ho_068 alone, 41/66 attempts incorrectly claimed UNSOLVABLE; 37 of those had no generated answer recorded at SHACL.

## Scores by condition

As and Au are accuracy on solvable and unsolvable problems. H is their harmonic mean. Each own-J run1 cell below uses the same 76 problems × three wordings (114 solvable, 114 unsolvable). A hides SHACL, C shows it, C+R allows a revision request. These are descriptive comparisons, not evidence that a variant always wins.

| Own J run1 | A: H | C: H | C+R: H |
|---|---:|---:|---:|
| maki-chat | 90.9% | 91.9% | 88.8% |
| qwen3.8-27b | 89.3% | 90.0% | 90.9% |
| qwen3.8-27b-thinking | 98.7% | 100.0% | 97.8% |

| Setting | Correct / attempts | False UNSOLVABLE | Invalid RDF | Parse / missing | Most frequent round rule(s) / checked RDF |
|---|---:|---:|---:|---:|---|
| Own J run1 | 1,923 / 2,052 | 120 | 5 | 1 / 3 | R4: 166/1,153 |
| Own J + verbalizer | 1,289 / 1,368 | 74 | 2 | 1 / 2 | R4: 144/797 |
| Thinking's J + verbalizer, other answer models | 862 / 900 | 38 | 0 | 0 / 0 | R3: 85/530 |
| Short own J run3, exploratory | 625 / 684 | 57 | 2 | 0 / 0 | R4 and R7: 40/359 each |
| Gold placements only | 856 / 912 | 47 | 6 | 1 / 2 | R4: 41/473 |
| Gold full graph | 569 / 600 | 10 | 21 | 0 / 0 | R3: 139/472 |

The short model's run1 and run2 failed the self gate. Its run3 is exploratory. Model sets, variants and coverage differ across rows. [Scores by setting, model, arm, tier and wording](scores.csv) use `all` for subtotals; do not sum overlapping rows.

## Which rules failed?

The audit counts each rule once per checked answer, even when several books trigger it. An answer can break multiple rules. Of 11,519 replies, 11,483 are marked as new answer events; 3,784 reached independent RDF evaluation. The 2,922 checked RDF finals are selections, not extra generations. Rules 1 and 9 concern trusted topic facts and hierarchy and are not independently scored as placement errors.

| Rule | All checked rounds / 3,784 | All checked finals / 2,922 | Own J run1 rounds / 1,153 | Own J run1 finals / 906 | Own J run1 corrected / paired |
|---|---:|---:|---:|---:|---:|
| R4 · Shelf capacity | 587 (15.5%) | 26 (0.89%) | 166 | 3 | 64/65 |
| R3 · Compatible topics | 562 (14.9%) | 29 (0.99%) | 143 | 5 | 44/46 |
| R7 · Series together, no non-series books on a series shelf | 432 (11.4%) | 19 (0.65%) | 120 | 2 | 41/42 |
| R5 · Large books on oversized shelves | 159 (4.2%) | 7 (0.24%) | 39 | 0 | 15/15 |
| R6 · Rare books in special collections | 140 (3.7%) | 6 (0.21%) | 34 | 1 | 7/8 |
| R2 · Exactly one shelf per book | 29 (0.8%) | 1 (0.03%) | 2 | 0 | 1/1 |

**Correction** requires a violation in the first generated answer and a final RDF check for the same rule. A switch to UNSOLVABLE is not a repair. In own J, 118 first answers broke capacity, but only 65 had an assessable final; 64 of those cleared it. R6 had the lowest observed correction fraction in this setting, based on only eight pairs. The data do not establish a single hardest rule. [Rule details](rules.csv) distinguish all eligible pairs from those with recorded feedback on every subsequent reply. These denominators coincide for the own-J rows above; this does not establish a feedback effect.

**Example:** [maki-chat C+R, ho_077 PV1](../../../loop_pipeline/results_bundle/maki-chat_run1/maki-chat/2026-12-16_142401_revision_shacl_rh60xzeg/ho_077_pv1/result.json) triggered seven Gold messages but only three rules. S8 mixed InorganicChemistry and Genetics (R3) and held five books with capacity four (R4). S1 mixed a series book with a non-series book (R7). The loop rejected this final answer too; it was not a false accept.

## Did SHACL catch the errors?

In own J run1, SHACL accepted 900/900 Gold-valid generated RDF answers and rejected 206/206 Gold-invalid ones **where both verdicts existed**. It rejected all five comparable invalid finals. The independent evaluator checked 1,153 generated RDF answers in this setting, but only 1,106 had a SHACL verdict. Mapping or input rejection is not a SHACL decision. No observed false accept proves neither universal agreement nor rule equivalence. In the transferred-J setting there were no invalid RDF finals, so the final false-accept rate is undefined. [SHACL comparisons](shacl_agreement.csv).

## Audit and reproduction

The audit matched 15 non-overlapping score ledgers to raw case directories, checked saved problem texts and exact-solver labels, and compared the per-answer and final CSVs with Gold JSONL diagnostics. It reused the independent qwen3.5-122b Call C mappings for J and reference identity for Gold. Call B's mapping is not the Gold key. Only placements are evaluated against trusted problem facts. No new LLM requests or experiment reruns.

All [46 exceptional cases](recheck.csv) were replayed offline, including every invalid RDF final. The 36 Gold rule sets and three parse failures were confirmed. Five missing answers stayed missing. Two thinking C+R cases (ho_087 PV1 and PV3b) had five empty replies each, all logged with `finish_reason=length`. The runner saved an empty string while the evaluator expected no selected answer. They now count as missing answers instead of pending input errors. The published step tables already counted both as unsuccessful, so their H values did not change. Original experimental files and scoring ledgers are preserved.

[Errors by episode and round](errors.csv) separates `reply` from `final`. Filter `event=final` for the 392 outcomes. [Historical coverage](historical.csv) separately indexes the 1,731 older case directories still present plus 960 archived self-gate cases from earlier ledgers. Together the current tree has 8,247 Loop 2 result files. Historical outcomes were not replayed or added to held-out denominators. See the [earlier selection panel](../evaluation_2026-12-13_latest/REPORT.md) and [fixed Gold-gate study](../loop2_rule_violations_6e973a4/REPORT.md).

From the repository root with the project dependencies installed, regenerate the seven CSVs:

```bash
python -m evaluation.audit_heldout --output /tmp/heldout-audit
```
