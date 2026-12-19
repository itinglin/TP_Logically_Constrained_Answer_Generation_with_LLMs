# G1 + C+R vs J + C on the Hardest held-out tier (2026-12-19)

**Question (RQ4):** with a cheaper Loop 1 (gate G1, syntax only), can Loop 2 revision (C+R) reach the same score as
J + C on the Hardest held-out problems, counting Loop 1 + Loop 2 tokens and time?

The dev pilot (`../pilot_g1_cr_vs_j_c_2026-12-18/`) could not separate the arms on accuracy (27/30 vs 28/30). This run
repeats its syntax-gate setup on the Hardest tier, where J + C is no longer at the ceiling for the weaker models.

## Setup

- Problems: Hardest tier ho_067-ho_092 (26 problems, 13 solvable / 13 unsolvable) × PV1 / PV2a / PV3b = 78 cases
  per model (39 solvable + 39 unsolvable). Models: maki-chat, qwen3.8-27b, qwen3.8-27b-thinking.
- G1 + C+R (new): Loop 1 SHACL = G1 run1 of the same model from the 2026-12-17 G1 rerun
  (`Shape synthesis loop/Loop1_output_G1/<model>/free/Hard/2026-12-17_2203_G1_syntax_<model>_r1`), used as it is
  (no rerun-until-pass). Loop 2 = C+R; a revision is checked by the same syntax gate as G1 (main d5c0131a).
  Free naming, mapping-first (`--loop-mapping call_b`), placements only, at most 5 rounds, T = 0.7, `--defer-gold`.
- J + C (reference, not rerun): the C arm of held-out step 1 on the Hardest tier
  (`../heldout_hardest_step1_2026-12-16/`, J run1 SHACL of the same model, same Loop 2 settings).
- Gold is used only for scoring, after all answers were written: Call C mapping (qwen3.5-122b) + trusted problem
  facts + Gold SHACL; UNSOLVABLE checked by the exact solver. Same scorer as step 1 (`evaluation.evaluation_pipeline`).
- Run: 2026-12-19 14:44-15:31 (CET), 234 case-runs in 47 minutes, 12 jobs in parallel (one per model × wording,
  thinking split in two halves), no crashes. Launcher: `run_job.sh` + `jobs.txt`; raw runs in
  `loop_pipeline/results_g1cr_hardest/<model>/`, launcher output in `logs/g1cr_hardest/`.

## Result (78 cases per model)

H = harmonic mean of solvable and unsolvable accuracy. Accuracy = correct / 78.

| Model | Arm | H | Accuracy | Solvable | Unsolvable | False UNSOLVABLE | Violations left | Tokens / case (Loop 2 + Loop 1 revision) | Time / case |
|---|---|---|---|---|---|---|---|---|---|
| maki-chat | G1 + C+R | 58.2% | 70.5% | 16/39 | 39/39 | 18 | 5 | 61.7k (49.4k + 12.2k) | 97 s |
| maki-chat | J + C | **81.8%** | **84.6%** | 27/39 | 39/39 | 12 | 0 | **31.5k** | **47 s** |
| qwen3.8-27b | G1 + C+R | 78.1% | 82.1% | 25/39 | 39/39 | 12 | 2 | 50.3k (42.4k + 7.8k) | 83 s |
| qwen3.8-27b | J + C | 75.4% | 79.5% | 24/39 | 38/39 | 15 | 0 | **33.9k** | **53 s** |
| qwen3.8-27b-thinking | G1 + C+R | 98.7% | 98.7% | 39/39 | 38/39 | 0 | 0 | 68.8k (60.6k + 8.2k) | 187 s |
| qwen3.8-27b-thinking | J + C | 100.0% | 100.0% | 39/39 | 39/39 | 0 | 0 | **25.1k** | **52 s** |

Matched cases (same problem and wording), exact McNemar test:

| Model | Matched | Only G1 + C+R right | Only J + C right | p |
|---|---|---|---|---|
| maki-chat | 78 | 3 | 14 | **0.013** |
| qwen3.8-27b | 78 | 6 | 4 | 0.75 |
| qwen3.8-27b-thinking | 78 | 0 | 1 | 1.00 |

Revision use in G1 + C+R:

| Model | Revision requests | Accepted (syntax gate) | Kept by author | Rejected | Correct solvable answers the loop itself accepted |
|---|---|---|---|---|---|
| maki-chat | 62 | 38 | 23 | 1 | 6 of 16 |
| qwen3.8-27b | 45 | 32 | 13 | 0 | 21 of 25 |
| qwen3.8-27b-thinking | 42 | 42 | 0 | 0 | 4 of 39 |

## Findings

1. **maki-chat is significantly worse with G1 + C+R** (H 58.2% vs 81.8%, p = 0.013): 6 more false UNSOLVABLE and
   5 solvable answers submitted with rule violations left (J + C: 0). The loop itself accepted only 6 of its 16
   correct solvable answers, so its G1 SHACL (with revisions) did little of the checking.
2. **qwen3.8-27b is the only model where G1 + C+R is level or slightly better** (78.1% vs 75.4%, p = 0.75, not
   significant). It is also the only model whose revisions lead to answers the loop itself accepts (21 of 25), as in
   the dev pilot.
3. **thinking is at the ceiling either way** (98.7% vs 100%); one unsolvable case got 5 empty replies (no answer)
   and is counted as wrong. But the loop accepted only 4 of its 39 correct solvable answers: the model solved the
   problems alone, and the G1 SHACL (with revisions) rarely confirmed them.
4. **Cost: G1 + C+R uses 1.5-2.7 times the tokens and 1.6-3.6 times the time per case** (61.7k vs 31.5k,
   50.3k vs 33.9k, 68.8k vs 25.1k tokens). G1 saves about 96k tokens once in Loop 1 (G1 about 15k vs J about 111k per
   model, 2026-12-17 runs); the extra cost per case uses that up after about 3 (maki-chat), 6 (27b) and 2 (thinking)
   cases. Over 78 cases G1 + C+R costs about 2.3M, 1.2M and 3.4M tokens more than J + C.
5. **RQ4 answer: no.** On the Hardest tier G1 + C+R does not reach J + C's score for maki-chat, is equal for 27b
   and thinking, and costs more for every model once there are more than a few problems.

## Notes and caveats

- Time per case is wall-clock under load: this run had 12 jobs in parallel, step 1 had 7, so part of the time gap can
  be server load. The token counts are not affected.
- Tokens: Loop 2 = sum of `total_tokens` in each case's `stats.jsonl` (all answering rounds, both arms); Loop 1
  revision = `revision.loop1_tokens` in `result.json`. The step-1 report shows slightly different J + C averages
  (31.8k / 32.6k / 25.0k) because it counts its folders a little differently; here both arms are counted the same way.
- Scoring setup changes (no effect on earlier results):
  - `evaluation/configs/bundle_manifest.json`: the three G1 run1 bundles are bound to `loop_pipeline/results_g1cr_hardest/`
    with their existing Call C mapping (qwen3.5-122b, written after the 2026-12-17 Loop 1 run). Without the binding the
    scorer looked for the bundle under `Loop1_output/` and every assignment came out as `mapping_missing`.
  - `evaluation/evaluation_pipeline.py`: a revision whose Ontology and SHACL text equal those of an earlier revision
    shares its mapping record; it now gets the same equivalent-ontology reuse instead of staying unscored.
  - Three accepted revisions (1 maki-chat, 2 thinking) changed the ontology itself, so no existing mapping applied.
    maki-chat and thinking were therefore scored with `--generate-missing`: Call C (qwen3.5-122b) writes a mapping for
    each revised bundle (13 and 17 new calls, kept in `scored/<model>/mapping_cache/`). 27b needed no new call
    (its revisions kept the ontology; the G1 mapping is reused, as in step 1). For maki-chat, scoring without the new calls
    gave the same status counts except for that one unscored case.
- One thinking case (ho_087 PV2a, unsolvable) has 5 empty replies; the scorer reports `input_error`, and the
  comparison counts it as a wrong answer.

## Files

- `run_job.sh`, `jobs.txt`: launcher (`xargs -P 12 -L 1 bash run_job.sh < jobs.txt`, needs MAKI_API_KEY).
- `scored/<model>/`: scorer output (`per_final_results.csv`, `per_answer_results.csv`, `REPORT.md`, `gold_details.jsonl`,
  `mapping_cache/`); answer graphs (`answers/`) are not kept, they are rebuilt by rescoring.
- `compare_g1cr_vs_jc.py`: the tables above.

## Reproduce

Scoring (no Loop 2 calls; Windows: `PYTHONUTF8=1`; `--generate-missing` needs MAKI_API_KEY):

    python -m evaluation.evaluation_pipeline --source-root . --results loop_pipeline/results_g1cr_hardest/<model> \
        --reuse-equivalent-ontology-mappings [--generate-missing] --output <dir>/<model>

Comparison:

    python evaluation/results/heldout_hardest_g1cr_2026-12-19/compare_g1cr_vs_jc.py \
        --g1 evaluation/results/heldout_hardest_g1cr_2026-12-19/scored \
        --jc evaluation/results/heldout_hardest_step1_2026-12-16 --root .

## Breakdown: did the revisions fix the SHACL, and why do 27b and thinking still score well?

Scripts: `evaluate_revisions.py` (Gold rule tests of every SHACL the run used, the Loop 1 gold gate with 10 new seeds;
output `revision_gold_tests.json`) and `trace_loop_verdicts.py` (loop verdict vs Gold verdict for every reply;
output `LOOP_VERDICTS.md`). All three G1 run1 SHACL files crash at runtime on the test data (thinking's also has two
ontology inventory problems), so every case that got a working SHACL got it from a revision.

### 1. Did revision fix the SHACL? (Gold rule tests, 8 rules)

| Model | Accepted revisions | Pass all 8 rule tests | Wrong rules | Still crash / invalid SPARQL |
|---|---|---|---|---|
| maki-chat | 38 | 9 | 23 (R3 topic compatibility and R9 topic hierarchy wrong) | 6 |
| qwen3.8-27b | 32 | **26** | 0 | 6 |
| qwen3.8-27b-thinking | 42 | **0** | 39 (R3, R9 and mostly R5 size wrong) | 3 |

Per case, the SHACL the loop ended with: 27b 26 cases with a fully correct SHACL; maki-chat 9; thinking 0. The
remaining cases never revised (mostly answered UNSOLVABLE early) and kept the crashing G1 SHACL.

### 2. What the loop told the answering model (replies with an assignment, loop verdict vs Gold)

| Model | Loop accepted, Gold pass | Loop rejected a correct answer | Loop rejected a wrong answer | Loop accepted a wrong answer | SHACL crashed |
|---|---|---|---|---|---|
| maki-chat | 6 | 26 | 20 | 0 | 60 |
| qwen3.8-27b | 21 | 0 | 13 | 0 | 54 |
| qwen3.8-27b-thinking | 4 | **130** | 0 | 0 | 39 |

The false rejections are almost all the revised Rule 3 shape ("books on the same shelf have incompatible topics"),
and for thinking also a broken Rule 5 shape (`NormalBook not in list [NormalShelf, OversizedShelf]`).

### 3. Why the scores differ

- **qwen3.8-27b: the revision really fixed the SHACL.** Its revised SHACL passes every Gold rule test, and in the
  loop it never rejected a correct answer and never accepted a wrong one; 21 of its 25 correct solvable answers were
  accepted by the loop. Here C+R works as intended: the first round crashes, the model asks for a revision, and the
  repaired validator then guides it. That is why it matches J + C.
- **qwen3.8-27b-thinking: the revision did not fix the SHACL; the model is right without it.** No revised SHACL passes
  the rule tests, and the loop rejected 130 correct replies. thinking never gave a wrong assignment (29 of 39 solvable
  cases were already correct in round 1) and kept its answer through the false alarms; the loop just ran out of rounds
  and the last answer was scored. 34 of its 39 correct answers ended with the loop still reporting violations. The
  score comes from the model, not the validator, and costs 2.7 times J + C's tokens.
- **maki-chat: the broken validator hurts.** 10 of its 23 wrong solvable answers had a correct assignment in an earlier
  round, which it dropped after the loop reported a crash or a false violation (7 times it then answered UNSOLVABLE).
  Under J + C this never happened (0 cases). That explains most of the drop from 81.8% to 58.2%.
