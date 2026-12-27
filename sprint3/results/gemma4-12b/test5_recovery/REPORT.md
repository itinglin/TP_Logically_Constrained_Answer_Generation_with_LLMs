# Supplement · Recovery of the 13 interrupted Gemma cases

[Raw files](raw.zip) · [Archive checksum](raw.sha256) · [Experiment index](../../../README.md)

**All 13 cases now have final answers.** Four were correct. Gemma incorrectly declared six solvable cases impossible and three placements exceeded shelf capacity. All original results remain available in the [team report](../plan_d4256deb/REPORT.md).

## Impact on scores

| Condition | Correct | Solved | Unsolvable detected | H | Technical failures |
|---|---:|---:|---:|---:|---:|
| Test 5 · Original | 44/84 | 18/56 | 26/28 | 47.8% | 13 |
| Test 5 · After recovery | 48/84 | 20/56 | 28/28 | 52.6% | 0 |
| Test 8 · Original | 38/84 | 13/56 | 25/28 | 36.8% | 10 |
| Test 8 · After recovery | 41/84 | 14/56 | 27/28 | 39.7% | 0 |
| Fixed Gemma JS run 2 · Unchanged | 40/84 | 12/56 | 28/28 | 35.3% | 0 |

H is the harmonic mean of solvable success and unsolvable detection. The original protocol scores exhausted attempts as wrong. The supplementary rates include additional calls after the original two-attempt limit. Use the original figures for comparisons with teams that kept that limit.

Test 8 reused only the first reply from each of ten recovered Test 5 episodes assigned to fallback. Three of these first replies were correct. The other three recovered cases already had direct Test 8 results, which remain unchanged.

## Same 84 cases with two fixed validators

| Measure | Shared Qwen JS run 1 | Own Gemma JS run 2 |
|---|---:|---:|
| Hard | 27/30 | 19/30 |
| Hardest | 21/54 | 21/54 |
| Correct only in this condition | 11 | 3 |
| False UNSOLVABLE claims | 31 | 39 |
| Mean rounds | 2.38 | 2.94 |
| Tokens in completed episodes | 2,789,058 | 3,458,346 |

The shared setup led by eight correct answers. The entire net difference was on Hard problems. Both setups solved only 3 of 36 solvable Hardest cases. When grouped by wording, the counts were 25 versus 17 on pv1 and 23 versus 23 on pv3b. These are descriptive comparisons of two bundles with the same answer model. Wording variants repeat the same problems. The ontology, SHACL and feedback vary together.

## Recovery procedure

Only cases in the [original failure list](../validators/failed.json) were eligible. No completed answer was replaced. We kept the Qwen bundle, answer model, temperature, prompts and round limits from Test 5. We scored the first completed episode for each missing case with the saved Call C mapping. Gold used trusted problem facts and the mapped placements. The supplementary run used two workers and allowed two extra attempts per missing case.

Twelve cases completed on the first additional attempt. The first recovery attempt for fi_014 pv1 timed out after three replies. Its next attempt completed. The 14 attempts logged 635,493 tokens across 40 replies. Completed episodes used 562,036 of those tokens. Together with the original 2,523,292 logged tokens, the shared condition used 3,158,785 tokens including all interruptions. The completed-episode comparison above excludes interruptions. Reusing the first replies for Test 8 cost no extra tokens.

The three invalid final placements violated R4. In fi_029 pv1 the placement also broke R3 and R7. The [case table](recovered_cases.csv) distinguishes the Gold verdict from the loop's feedback. The original failure logs and this supplement remain separate.

[Recovery settings](recovery.toml) · [Attempts](attempts.csv) · [Summary](summary.csv) · [Paired final results](final_cases.csv) · [Test 8 final results](test8_final.csv)
