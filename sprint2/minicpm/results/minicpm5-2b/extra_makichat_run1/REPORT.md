# Extra cell · minicpm5-2b with the maki-chat run 1 validator

[Raw files](raw.zip) · [Archive checksum](raw.sha256) · [Experiment index](../../../README.md)

**minicpm5-2b solved 15 of 56 solvable cases and detected 24 of 28 unsolvable cases with the maki-chat Test 1 run 1 bundle (39/84 correct, H 40.8%).** This is the first Test 5 run, made before the Qwen3.8-27B-Thinking bundle was picked. Four cases have no result and count as wrong. This cell is not part of the official Tests 5 and 8.

## Results

| Final results | Qwen3.8-27B-Thinking run 1 (official Test 5) | maki-chat run 1 (this cell) |
|---|---:|---:|
| Correct | 43/84 | 39/84 |
| Solved (S) | 16/56 | 15/56 |
| Unsolvable detected (U) | 27/28 | 24/28 |
| H | 44.1% | 40.8% |
| False UNSOLVABLE claims | 32/56 | 34/56 |
| Hard solvable solved | 14/20 | 15/20 |
| Hardest solvable solved | 2/36 | 0/36 |
| Mean rounds | 2.92 (84 episodes) | 3.01 (80 episodes) |
| Answer tokens per completed episode | 62,493 | 63,500 |
| Replies cut at 32,768 tokens | 33/245 | 22/241 |

The maki-chat bundle passed its self gate in 2 rounds. Its [Gold audit](../validators/maki-chat_run1/evaluation.json) reports 8/8 rules and 329/329 matching checks, the same as the Qwen bundle. Its Call C mapping used 3,424 tokens.

On the 80 cases with a result in both cells, the shared bundle was correct on 42 and the maki-chat bundle on 39 (7 only shared, 4 only maki-chat, exact McNemar p = 0.549). With the four missing cases counted wrong the figures are 43 and 39 (8 against 4, p = 0.388). The two good bundles are not distinguishable in this data.

## The four missing cases

fi_020 and fi_023, each in pv1 and pv3b, have no `result.json` (see [failed.json](failed.json)). Each has two folders. The first attempt started between 26 December 23:54 and 27 December 00:03 and ran at most 3 rounds. The second attempt of 27 December 03:06 holds only `problem.txt`. We did not establish the cause. All four are solvable cases, so they lower S. The first replies of the first attempts were scored ([interrupted_first_replies.csv](interrupted_first_replies.csv)): fi_020 pv1 and pv3b claimed UNSOLVABLE, fi_023 pv1 was a valid solution, and fi_023 pv3b had no usable first reply. The final answers stay missing. A rerun of these four cases is described below.

Interrupted attempts used 208,884 tokens across 8 attempts. [Attempts](attempts.csv) · [Cases](cases.csv) · [Rounds](rounds.csv) · [Summary](summary.csv) · [Tier and wording](maki_by_tier_wording.csv) · [Tokens](maki_tokens.csv) · [Rule counts](maki_rule_violations.csv) · [First to final](maki_first_to_final.csv) · [Loop against Gold](maki_loop_vs_gold.csv) · [Disagreements with the shared cell](disagreements_main_vs_maki.csv) · [McNemar](mcnemar_main_vs_maki_final_all84.csv) · [Original file digests](original.sha256)

## Rerun of the four missing cases

The four cases were rerun on 28 December (10:35 to 10:46) into a new folder, with the Test 5 settings and the same maki-chat run 1 bundle. The original folder was not touched. The rerun used 465,684 tokens. None of the four was solved: fi_020 pv1, fi_023 pv1 and fi_023 pv3b ended with a false UNSOLVABLE claim, and fi_020 pv3b ended with an invalid solution after 5 rounds ([recovered_cases.csv](recovered_cases.csv)).

With the rerun results in place of the four missing cases, the cell has 84 results: 39/84 correct, S 15/56, U 24/28, H 40.8% and 37 false UNSOLVABLE claims. S, U and H do not change. False UNSOLVABLE claims rise from 34 to 37. The rerun is not part of the official result and the means above exclude it. [Rerun archive](recovery_raw.zip) · [Checksum](recovery_raw.sha256) · [Original file digests](recovery_original.sha256)
