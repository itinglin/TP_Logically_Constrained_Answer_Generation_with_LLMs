# Gold evaluation: C vs C+R on owl_free_1209_int (free naming, Hard, pv1 / pv2c / pv3b)

Status: **temporary version** (2026-12-11). Loop 1 runs `2026-12-09_2339_owl_free_1209_int_r1` (SHACL from the fixed owl2shacl).
Loop 2: C = generated SHACL, no revision; C+R = generated SHACL with revision requests.
20 Hard problems x 3 wordings = 60 cases per model and variant (30 solvable, 30 unsolvable).
Mappings and Gold were computed after all answers were written and never fed back into any loop.

## Results

| Model | Variant | Solvable: Gold correct | Unsolvable detected | False accept | Solvable -> UNSOLVABLE | Avg rounds | Avg tokens |
|---|---|---|---|---|---|---|---|
| maki-chat | C | 25/30 | 29/30 | 3 | 2 | 1.83 | 18.6k |
| maki-chat | C+R | 27/30 | 30/30 | 2 | 1 | 1.55 | 31.3k |
| qwen3.8-27b-thinking | C | 27/30 | 30/30 | 3 | 0 | 1.50 | 11.5k |
| qwen3.8-27b-thinking | C+R | 28/30 | 30/30 | 2 | 0 | 1.52 | 12.3k |
| qwen3.8-27b (unverified Loop 1) | C+R | 25/30 | 30/30 | 2 | 3 | 1.60 | 42.1k |

No false alarms on final answers: no correct answer was finally rejected by the model's own SHACL.

### Paired C vs C+R (same problem and wording; right = solved or correctly UNSOLVABLE)

| Model | Pairs | Both right | Only C right | Only C+R right | Neither | McNemar p |
|---|---|---|---|---|---|---|
| maki-chat | 60 | 54 | 0 | 3 | 3 | 0.25 |
| qwen3.8-27b-thinking | 60 | 57 | 0 | 1 | 2 | 1.00 |

## Findings (for the slides)

**F1. C+R gives at most a small, non-significant gain over C**
- thinking: 27 -> 28 / 30 solved; 1 discordant pair, p = 1.00
- maki-chat: 25 -> 27 / 30 solved, 29 -> 30 / 30 unsolvable; 3 discordant pairs, all in favour of C+R, p = 0.25
- C+R never made a correct C answer wrong (0 "only C right" pairs)

**F2. C+R costs more tokens**
- maki-chat: 18.6k -> 31.3k per case (+68%); 41 revision requests, 14 accepted
- thinking: 11.5k -> 12.3k (+7%); 1 revision request, 0 accepted

**F3. Every remaining false accept is a fact-reproduction error, not a rule error**
- All 12 false accepts violate only the Gold "Given facts" check (answer restates a problem fact wrongly)
- hard_014_pv2c and hard_016_pv2c fail for every model and both variants (anonymous-book wording)
- The other two (maki C hard_005_pv3b, thinking C hard_006_pv3b) are fixed by C+R
- -> The Loop 2 consistency check (problem IDs and numbers vs answer) targets exactly this error

**F4. Unsolvable detection is near-perfect; the weak spot is solvable problems declared UNSOLVABLE**
- Unsolvable detected: 29-30 / 30 for every model and variant
- Solvable -> UNSOLVABLE: qwen3.8-27b 3 (unverified Loop 1 shapes), maki-chat 2 (C) / 1 (C+R), thinking 0

**F5. Loop 1 shape quality matters more than the Loop 2 variant**
- The verified-shape models (thinking, maki-chat) reach 25-28 / 30 with either variant
- qwen3.8-27b with unverified shapes: 25 / 30 and the most wrong UNSOLVABLE claims
- qwen3.8-27b-short: Loop 1 SHACL.ttl is not valid Turtle (line 60), so it could not run at all (stress-test finding)

## How Gold was computed

- **Mapping:** Call C (Xi Liu's `evaluation/evaluation_pipeline.py`, sprint2/evaluation-analysis @ 840fe1e7), one call per Loop 1 ontology, qwen3.5-122b, temperature 0.
  - thinking: 16 terms mapped; qwen3.8-27b: 14 mapped, 1 uncertain
  - maki-chat: the raw response failed Xi's validation because its ontology declares `collection` and `shelfSize` as both DatatypeProperty and ObjectProperty, and `bookSize` as a DatatypeProperty with a class range
- **Temporary fix to the evaluation (no manual override):** `eval_mapping_autouncertain.patch`, applied only in the local eval worktree, not committed to Xi's branch
  - kind-conflicting properties automatically become "uncertain", with the reason logged
  - the mapping fails only if Book, Shelf or storedOn (the terms the scorer reads) are unresolved
  - saved failed responses are re-validated without a new LLM call
  - maki-chat now maps: bookSize, collection, shelfSize -> uncertain (name fallback recorded), everything else mapped
- **Scoring:** Eden's checker (`rescore_loop2.py` with the Call C mapping in Eden format), full answer RDF, all three wordings. This writes Gold into each `result.json`; previous values are kept under `gold_before_rescore`, and file copies from before rescoring are in `backup_result_json_2026-12-11/`.
- **Cross-check:** Xi's connected evaluation (placements on trusted facts) on pv1/pv3b. It does not support the anonymous-book wording pv2c. Where both checkers apply, they agree on every case (Xi's checker reports the two pv3b fact errors as identity failures).
- maki-chat scores from the earlier manual override (bookSize, collection, shelfSize -> uncertain) are identical to those from the automatic rule.

## Files

- `summary.md` (this file), `build_table.py`
- `eval_mapping_autouncertain.patch` - the evaluation fix (call_c.py, evaluation_pipeline.py, tests/test_auto_uncertain.py)
- `connected_eval/`: first run of Xi's pipeline
- `connected_eval_auto/`: rerun with the automatic rule
- `connected_eval_maki_override/`: manual-override run
- `mapping_cache/` (original), `mapping_cache_auto/` (rerun; includes `mapping_revalidated.json` and `mapping_eden_auto.json` for maki-chat), `mapping_cache_maki_override/`
- logs: `eval_run.log`, `eval_auto.log`, `rescore_run.log`, `rescore_maki.log`
- `backup_result_json_2026-12-11/` - result.json files before Gold rescoring (thinking, qwen3.8-27b, maki-chat)
