# Harder problems only, and why thinking's J does not help

Harder tier: 24 problems × 3 wordings = 72 cases per cell (36 solvable, 36 unsolvable). Every arm detects all
36 unsolvable cases, and every Hard-tier case is solved, so all the differences come from the 36 solvable Harder cases.

| Answering model | own J A | own J C | own J A+V | own J C+V | thinking J A+V | thinking J C+V |
|---|---|---|---|---|---|---|
| maki-chat | 94.1% (32/36) | 92.5% (31/36) | 97.1% (34/36) | 98.6% (35/36) | 89.2% (29/36) | 92.5% (31/36) |
| qwen3.8-27b | 90.9% (30/36) | 92.5% (31/36) | 92.5% (31/36) | 94.1% (32/36) | 90.9% (30/36) | 89.2% (29/36) |
| qwen3.8-27b-short | – | – | – | – | 85.7% (27/36) | 94.1% (32/36) |
| qwen3.8-27b-thinking | 100% (36/36) | 100% (36/36) | 100% (36/36) | 100% (36/36) | – | – |

H with (solvable correct / 36). V = verbalizer.

## Why thinking's J is not better

1. **It is not a better SHACL on these rules.** The J runs of maki-chat, qwen3.8-27b and thinking all get 8/8 rules
   right against the Gold SHACL and agree with it on all 329 test graphs (`Loop1_output_J/<model>/free/Hard/run1/evaluation/evaluation.json`).
   Swapping in thinking's J changes the wording of the shapes, not what they accept or reject.
2. **Every remaining error is a false UNSOLVABLE, and the SHACL almost never sees it.** Over all Harder cells of
   maki-chat, qwen3.8-27b and 27b-short: 68 false UNSOLVABLE finals. 58 of them never sent an assignment: the
   model declared UNSOLVABLE in its first reply and kept it after the confirmation round, so no SHACL report was ever
   produced. The other 10 came after a correct SHACL rejection (the answer really broke a rule) and the model then gave
   up instead of repairing.
3. **No SHACL false alarm caused an error.** Answers rejected by the loop but valid under Gold (26) were all mapping
   failures (the call B mapping could not be parsed or applied), never the SHACL itself, and none ended in a false
   UNSOLVABLE.
4. So the differences between the columns (a few cases out of 36) are run-to-run noise in whether the answering model
   gives up on the same few hard problems (mostly ho_016, ho_018, ho_019, ho_043, ho_044), not an effect of the
   SHACL source. The verbalizer's gain for maki-chat is in the same range and also not significant.

Reproduce: `python evaluation/heldout_false_unsolvable.py`.
