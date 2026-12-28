# Gemma4-12B · December 26 pipeline plan

[Raw files](raw.zip) · [Archive checksum](raw.sha256) · [Experiment index](../../../README.md)

**Gemma4-12B produced 71 final answers in 84 cases with the shared Qwen validator.** Of those 71, 44 were correct, 25 wrongly claimed the problem was unsolvable and two gave invalid placements. The remaining 13 cases exhausted both technical attempts.

[Supplementary recovery of the original technical failures](../test5_recovery/REPORT.md)

## Final results

| Setup | Correct | Solved (S) | Unsolvable detected (U) | H | Technical failures |
|---|---:|---:|---:|---:|---:|
| Test 5 · Shared Qwen | 44/84 | 18/56 | 26/28 | **47.8%** | 13 |
| Test 8 · Own validator or first reply | 38/84 | 13/56 | 25/28 | **36.8%** | 10 |

Test 5 led by 10.9 percentage points in H using unrounded scores. The team protocol counts technical failures as wrong. The [matched comparison](matched_finals.csv) covers the 71 cases with a completed result on both sides. Test 5 scored 44/71 (H 57.1%) and Test 8 scored 38/71 (H 44.4%).

| Matched cases | Test 5 correct | Test 8 correct | What differed |
|---|---:|---:|---|
| 14 with both validators | 10/14 | 7/14 | Shared Qwen versus Gemma run 2 |
| 57 with a reused first reply | 34/57 | 31/57 | Test 5 final versus its own first reply |

Three of the six additional correct answers came from each group. Only 14 pairs compare two validators directly. That comparison also changes the ontology and model responses. The observed advantage applies to the combined setup. It cannot isolate SHACL quality or establish a general model ranking.

[Summary by tier and wording](test5_8_summary.csv) · [First and final answers](test5_8_cases.csv) · [Rounds in completed episodes](generated_rounds.csv) · [Technical failures](../validators/failed.json)

## What changed

The [team guide](https://claude.ai/artifact/9LDa1EEyvmwKH3MP6VYXg1#2764335d-5082) pins [d4256deb](https://github.com/itinglin/TP_Logically_Constrained_Answer_Generation_with_LLMs/tree/d4256deb82ffb2a98bd43c23915ad9ab7eaa2741). Gemma4-12B belongs to Tests 1, 5 and 8. The team completed the model check (Test 0). Tests 2, 3, 6 and 7 cover core models only. Gemma4-26B without thinking is a separate core model.

| Setting | [Original Gemma run](../formal_2026-12-25/REPORT.md) | December 26 plan |
|---|---|---|
| Loop 1 | A–J, three runs each, pick one using development scores | JS, five runs, self gate, all five count |
| Prompt | Worked loan-limit example in D and J | The subquery now selects and groups by `$this`. Explicit pySHACL guidance. JS checks Rule 9 through Rule 3. |
| Answer limit | MAKI default of 16,384 tokens | 32,768 tokens per reply |
| Loop 1 audit | Strict ontology checks | Behaviour-only audit, ontology differences logged |
| Independent mapping | Qwen3.5-122B at T=0 for answer scoring | Qwen3.8-27B-Thinking at T=0.2, up to three rounds after each JS run |
| Loop 2 | Mapping and placements, A/C/C+R | Full graph, visible SHACL, detailed feedback, no in-loop mapping or revisions |
| Dataset | 26 Hardest problems × three wordings | 15 Hard + 27 Hardest, each in pv1 and pv3b |

The old run and both pilots remain separate. The new data cannot estimate the isolated effect of the prompt change. The gate, reply budget, scoring, answer format and problems also changed.

## Test 1 · Generating and checking the validator

| Run | Rounds | Self gate | Gold result | Gemma tokens | Call C tokens | Test 8 cases |
|---|---:|---|---|---:|---:|---:|
| 1 | 8 | Fail | Undefined SHACL term | 101,030 | 3,143 | 17 first replies |
| 2 | 3 | Pass | 5/8 rules OK | 33,887 | 2,891 | 17 own |
| 3 | 8 | Fail | SPARQL syntax | 101,533 | 3,398 | 17 first replies |
| 4 | 8 | Fail | SPARQL syntax | 100,140 | 2,939 | 17 first replies |
| 5 | 8 | Fail | SPARQL syntax | 98,187 | 4,933 | 16 first replies |

Run 2 agreed with Gold on 297/329 checks (90.3%). Capacity (R4), large books (R5) and rare books (R6) were incomplete. This was the only run accepted by the self gate and it failed the independent audit. The other four stopped before individual rules could be tested. The runner's mean of 1.0/8 includes zeros for those four. The per-rule table leaves unavailable verdicts blank.

The five runs used 434,777 Gemma tokens in 35 rounds and 17,304 mapping tokens in six replies. All five Call C outputs were structurally valid after at most two rounds. The team alignment script completed missing size terms for run 2 using the ontology. It mapped both size classes to `Size` and both large and oversized values to `Large`. The placement property remained `storedOn`. No manual edits were made.

[Run-level results](test1_runs.csv) · [Round history](test1_rounds.csv) · [Assignment](test8_assignment.csv) · [Actual Loop 1 settings](effective_JS.toml) · [Plan settings](plan.toml)

## How to interpret Tests 5 and 8

Test 5 measures answering with one shared validator that passed both checks. Test 8 assigns 84 cases across five own runs. Each self-gate failure reuses only the first Test 5 reply for that exact problem and wording. The reused reply saw the shared SHACL in its prompt. It measures performance before feedback, not performance without SHACL. The difference between Test 5 and Test 8 includes the fallback policy.

S is the share of 56 solvable cases solved. U is the share of 28 unsolvable cases detected. H is 2SU/(S+U). A run with two technical failures counts as wrong. A missing input stays pending. The 84 cases repeat 42 problems. Report physical token usage separately from the cost attributed to reused replies.

## Test 5 · Shared validator

The shared [Test 1 selection](../validators/shared_shapes.json) is Qwen3.8-27B-Thinking, JS, Hard, free, run 1. Its self gate passed in two rounds. The supplied [Gold audit](../validators/qwen/evaluation.json) reports 8/8 rules and 329/329 matching checks. The audit logged two ontology differences about normal book and shelf sizes. The team gate checks behaviour. All eight imported files matched the supplied checksums. Gold scoring used the supplied Call C mapping after answer generation.

The 51 final UNSOLVABLE claims included 26 correct and 25 incorrect decisions. Of the 20 final RDF answers, 18 passed Gold. Both failures exceeded shelf capacity (R4). The answer to fi_011 pv1 also broke topic compatibility (R3) and series placement (R7). The shared SHACL agreed with Gold on these 20 final RDF verdicts. This small sample excludes UNSOLVABLE responses and technical failures.

Across 163 replies in completed episodes, 59 reached Gold SHACL. R4 failed in 27 replies, R3 in 26, R7 in 20 and R6 in one. Each rule counts once per reply. From first reply to final answer, four cases became correct and none lost correctness. False UNSOLVABLE claims rose from 15 to 25, so fewer invalid graphs alone would overstate progress.

## Test 8 · First replies

The [assignment](test8_assignment.csv) allocated 17 cases to Gemma run 2 and 67 to the first reply of the corresponding Test 5 episode. Of the 67, 57 had a completed source episode and 10 inherited a technical failure. Three more Test 5 failures had direct Gemma results in Test 8.

Six of the ten interrupted sources had [partial first replies](interrupted_first_replies.csv). Both attempts agreed on correctness where two were available. Only fi_031 pv1 and pv3b were correct. Counting these saved replies while keeping the four missing cases wrong would give Test 8 40/84 and H 37.4%. This sensitivity check leaves the primary scores unchanged.

## Test 8 · Direct cases only

**Gemma's own validator ran on 17 of 84 cases.** The direct subset contains 13 solvable and four unsolvable cases. All were assigned to run 2. Each case used one wording, covering seven Hard and ten Hardest problems. No technical attempts were lost in this subset.

| Stage | Correct | Solved | Unsolvable detected | H, direct subset | False UNSOLVABLE |
|---|---:|---:|---:|---:|---:|
| First reply | 6/17 | 2/13 | 4/4 | 26.7% | 5 |
| Final answer | 7/17 | 3/13 | 4/4 | 37.5% | 8 |

Only [fi_040 · pv3b](../plan_d4256deb/raw.zip) changed from incorrect to correct. Its first reply failed parsing. The other six successful attempts were correct from their first replies. Eight final answers claimed a solvable problem was impossible. [fi_002 · pv1](../plan_d4256deb/raw.zip) had a vocabulary mismatch. [fi_020 · pv3b](../plan_d4256deb/raw.zip) violated R7. Of 53 replies, 21 reached Gold SHACL. R7 failed five times and R4 twice. These are counts of replies, with each rule counted once per reply.

### Why some good answers kept getting feedback

The loop rejected all three Gold-valid final placements on R5. The [generated shape](../validators/gemma/SHACL.ttl) checks for `:shelfSize :Large`. The answers used `:Oversized`. Gold reads shelf sizes from the problem and checks only the mapped placements. The loop saw the full graph. The disagreement therefore includes the choice of vocabulary and which facts the validators read.

[fi_005 · pv3b](../plan_d4256deb/raw.zip) and [fi_015 · pv3b](../plan_d4256deb/raw.zip) passed the placement check in every round but continued to the five-round limit. A third case, fi_040, passed from round 2 onwards. This is a reason to track unnecessary rounds alongside the final score. No mappings or verdicts were changed.

Direct answer generation used 708,832 tokens across 53 replies, including three length stops. The combined usage for Test 1, Call C and these 17 cases was 1,160,913 tokens. Scoring used saved replies. Time in CSV files sums measured episode times, including server waits.

[Direct summary](test8_direct_summary.csv) · [First and final cases](test8_direct_cases.csv) · [Round history](test8_direct_rounds.csv) · [Gold audit of run 2](../validators/gemma/evaluation.json)

## Service interruptions and token use

Test 5 started with five workers. After repeated MAKI errors, new dispatches paused and the run resumed with two workers after 50 completions. A temporary delay reduced requests during further outages. Of 102 [case attempts](test5_attempts.csv), 66 finished on the first attempt, five cases recovered on retry and 13 failed twice. Failures affected fi_014 pv1 and 12 cases in fi_026–fi_032. The reported rates may depend on the affected subset.

Test 5 logged 2,523,292 tokens across 176 replies, including 296,270 tokens in interrupted attempts. Completed episodes account for 2,227,022 tokens. Six replies reached the length limit across all attempts. Test 5 and direct Test 8 together logged 3,232,124 answer tokens. Including Gemma Test 1 and its Call C runs brings the logged total to 3,684,205. This excludes the team's shared Qwen generation and any usage without a returned token record. Reused replies incurred no additional calls.

[Run instructions](../../../README.md) · [Baseline file checksums](baseline_files.sha256)
