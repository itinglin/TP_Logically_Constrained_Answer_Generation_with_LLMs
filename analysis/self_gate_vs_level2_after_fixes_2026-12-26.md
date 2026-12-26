# D and J after the three fixes: self gate against verifier level 2 (Hard, 4 models x 3 repeats)

96 runs, tags `promptfix` and `promptfix_free` (25 Dec 2026, code a06d6b659). Raw results on the VPS in
`/root/TP_loop1_action_plan/Shape synthesis loop/results`, bundles for Loop 2 in `Loop1_output_promptfix`.
The fixes: a worked prompt example that pySHACL refused, clearer pySHACL error feedback (both gates), and no required
Rule 9 shape in the self gate. The gold gate only measures; no self gate run saw it.

Trustworthy (accepted by its own gate and passed by the gold gate), of 12:

| method | naming | level 2 before | level 2 now | self gate before | self gate now |
|---|---|---|---|---|---|
| D | fixed | 8 | 9 | 4 | 10 |
| J | fixed | 8 | 12 | 4 | 11 |
| D | free | 6 | 9 | 6 | 10 |
| J | free | 8 | 10 | 3 | 11 |
| total of 48 | | 30 | 40 | 17 | 42 |

- Accepts that are correct: level 2 40 of 46, self gate 42 of 45. No correct bundle was rejected by either gate.
- Rounds stopped at the pySHACL runtime stage: 4 now (level 2 3, self gate 1); before, 162 and 181 rounds had such an error.
- The nine wrong accepts were read by hand and are real SHACL errors: seven in Rule 7 (one of these also in Rules 3 and 9),
  one in Rules 3 and 9, one that never checks the allowed shelf sizes and collections (Rules 5 and 6).

Limits:
- The three fixes were made together, so their separate effects are not known.
- The worked example and the tip in the error feedback have the same counting structure as our Rule 4 query. Both gates
  get them, but the Rule 4 results do not show that the models found that pattern unaided.
- Free-naming scoring was corrected after seeing the scores: the mapping had no or a wrong "Normal" for books when a model
  uses separate values for books and shelves. The rule in `align_mapping.py` was checked on all 48 completed mappings, old
  and new. It changed two (DS run 3 and JS run 2 of qwen3.8-27b-thinking); both went from failed to passed. Without it the
  self gate has 9 (D free) and 10 (J free), 40 in total.
- 12 runs per cell and one task: differences of one or two are noise.

# Fixed naming

Trustworthy = accepted by its own gate and passed by the gold gate on held-out seeds. The gold gate only measures; the self gate runs never saw it.

| method | gate | naming | scored | accepted by its gate | trustworthy | share of accepts correct | wrong accepts | missed | mean rules OK | rounds | completion tokens per run |
|---|---|---|---|---|---|---|---|---|---|---|---|
| D | level 2 | fixed | 12/12 | 12 | 9 | 75% | 3 | 0 | 7.6 | 1.6 | 12531 |
| D | self | fixed | 12/12 | 11 | 10 | 91% | 1 | 0 | 7.8 | 1.9 | 15106 |
| J | level 2 | fixed | 12/12 | 12 | 12 | 100% | 0 | 0 | 8.0 | 3.4 | 28110 |
| J | self | fixed | 12/12 | 11 | 11 | 100% | 0 | 0 | 7.9 | 3.4 | 26342 |

## Per model (trustworthy / accepted / runs)

| method | naming | gate | maki-chat | qwen3.8-27b | qwen3.8-27b-short | qwen3.8-27b-thinking |
|---|---|---|---|---|---|---|
| D | fixed | level 2 | 2 / 3 / 3 | 2 / 3 / 3 | 3 / 3 / 3 | 2 / 3 / 3 |
| D | fixed | self | 2 / 3 / 3 | 3 / 3 / 3 | 2 / 2 / 3 | 3 / 3 / 3 |
| J | fixed | level 2 | 3 / 3 / 3 | 3 / 3 / 3 | 3 / 3 / 3 | 3 / 3 / 3 |
| J | fixed | self | 2 / 2 / 3 | 3 / 3 / 3 | 3 / 3 / 3 | 3 / 3 / 3 |

## Runs where the gate and the gold gate disagree, and unscored runs

| run | own gate | gold gate | stage | rules not OK |
|---|---|---|---|---|
| 2026-12-25_2039_promptfix_D_maki-chat/maki-chat/Hard/run2 | accepted | failed | behaviour | R7 |
| 2026-12-25_2039_promptfix_D_qwen3.8-27b/qwen3.8-27b/Hard/run1 | accepted | failed | behaviour | R7 |
| 2026-12-25_2039_promptfix_D_qwen3.8-27b-thinking/qwen3.8-27b-thinking/Hard/run3 | accepted | failed | behaviour | R3, R7, R9 |
| 2026-12-25_2027_promptfix_DS_maki-chat/maki-chat/Hard/run2 | accepted | failed | behaviour | R7 |

# Free naming

Trustworthy = accepted by its own gate and passed by the gold gate on held-out seeds. The gold gate only measures; the self gate runs never saw it.

| method | gate | naming | scored | accepted by its gate | trustworthy | share of accepts correct | wrong accepts | missed | mean rules OK | rounds | completion tokens per run |
|---|---|---|---|---|---|---|---|---|---|---|---|
| D | level 2 | free | 12/12 | 11 | 9 | 82% | 2 | 0 | 7.1 | 3.1 | 22948 |
| D | self | free | 12/12 | 12 | 10 | 83% | 2 | 0 | 7.8 | 1.8 | 17500 |
| J | level 2 | free | 12/12 | 11 | 10 | 91% | 1 | 0 | 7.7 | 3.8 | 30731 |
| J | self | free | 12/12 | 11 | 11 | 100% | 0 | 0 | 7.8 | 3.2 | 26252 |

## Per model (trustworthy / accepted / runs)

| method | naming | gate | maki-chat | qwen3.8-27b | qwen3.8-27b-short | qwen3.8-27b-thinking |
|---|---|---|---|---|---|---|
| D | free | level 2 | 2 / 3 / 3 | 3 / 3 / 3 | 1 / 2 / 3 | 3 / 3 / 3 |
| D | free | self | 3 / 3 / 3 | 3 / 3 / 3 | 2 / 3 / 3 | 2 / 3 / 3 |
| J | free | level 2 | 3 / 3 / 3 | 3 / 3 / 3 | 1 / 2 / 3 | 3 / 3 / 3 |
| J | free | self | 2 / 2 / 3 | 3 / 3 / 3 | 3 / 3 / 3 | 3 / 3 / 3 |

## Runs where the gate and the gold gate disagree, and unscored runs

| run | own gate | gold gate | stage | rules not OK |
|---|---|---|---|---|
| 2026-12-25_2220_promptfix_free_D_maki-chat/maki-chat/Hard/run1 | accepted | failed | behaviour | R5, R6 |
| 2026-12-25_2220_promptfix_free_D_qwen3.8-27b-short/qwen3.8-27b-short/Hard/run3 | accepted | failed | behaviour | R7 |
| 2026-12-25_2205_promptfix_free_DS_qwen3.8-27b-short/qwen3.8-27b-short/Hard/run3 | accepted | failed | behaviour | R7 |
| 2026-12-25_2205_promptfix_free_DS_qwen3.8-27b-thinking/qwen3.8-27b-thinking/Hard/run2 | accepted | failed | behaviour | R7 |
| 2026-12-25_2226_promptfix_free_J_qwen3.8-27b-short/qwen3.8-27b-short/Hard/run1 | accepted | failed | behaviour | R3, R9 |
