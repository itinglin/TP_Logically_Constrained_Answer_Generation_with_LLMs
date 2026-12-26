# D and J: self gate against verifier level 2 (Hard, 4 models x 3 repeats)

Self gate runs: tags `self_DJ`, `self_DJ_free` (25 Dec 2026, code 5b611f7f0). Level 2 runs: `fixed_DEIJ`, `fixed_DEIJ_free` (12 Dec 2026).
Raw results are on the VPS in `/root/TP_loop1_action_plan/Shape synthesis loop/results`; the bundles for Loop 2 in `Loop1_output_self_plan/{DS,JS}`.
Fixed naming uses the normal gold score. Free naming uses `--behaviour-only` scoring with `align_mapping.py` for the self gate runs,
because the normal score stops at any difference from our concept list before testing the SHACL. That scoring was added after
seeing the first free-naming scores (self gate: D 1, J 2 trustworthy). The level 2 results are identical under both.

# Fixed naming

Trustworthy = accepted by its own gate and passed by the gold gate on held-out seeds. The gold gate only measures; the self gate runs never saw it.

| method | gate | naming | scored | accepted by its gate | trustworthy | share of accepts correct | wrong accepts | missed | mean rules OK | rounds | completion tokens per run |
|---|---|---|---|---|---|---|---|---|---|---|---|
| D | level 2 | fixed | 12/12 | 10 | 8 | 80% | 2 | 0 | 6.5 | 4.4 | 32332 |
| D | self | fixed | 12/12 | 6 | 4 | 67% | 2 | 2 | 5.2 | 6.8 | 50991 |
| J | level 2 | fixed | 12/12 | 8 | 8 | 100% | 0 | 0 | 5.3 | 5.3 | 41550 |
| J | self | fixed | 12/12 | 4 | 4 | 100% | 0 | 3 | 5.7 | 7.0 | 57695 |

## Per model (trustworthy / accepted / runs)

| method | naming | gate | maki-chat | qwen3.8-27b | qwen3.8-27b-short | qwen3.8-27b-thinking |
|---|---|---|---|---|---|---|
| D | fixed | level 2 | 3 / 3 / 3 | 2 / 3 / 3 | 1 / 1 / 3 | 2 / 3 / 3 |
| D | fixed | self | 0 / 0 / 3 | 1 / 1 / 3 | 0 / 2 / 3 | 3 / 3 / 3 |
| J | fixed | level 2 | 2 / 2 / 3 | 1 / 1 / 3 | 2 / 2 / 3 | 3 / 3 / 3 |
| J | fixed | self | 1 / 1 / 3 | 0 / 0 / 3 | 1 / 1 / 3 | 2 / 2 / 3 |

## Runs where the gate and the gold gate disagree, and unscored runs

| run | own gate | gold gate | stage | rules not OK |
|---|---|---|---|---|
| 2026-12-12_0849_fixed_DEIJ_D_qwen3.8-27b/qwen3.8-27b/Hard/run2 | accepted | failed | behaviour | R7 |
| 2026-12-12_0849_fixed_DEIJ_D_qwen3.8-27b-thinking/qwen3.8-27b-thinking/Hard/run1 | accepted | failed | behaviour | R7 |
| 2026-12-25_1617_self_DJ_DS_maki-chat/maki-chat/Hard/run2 | rejected | passed | - | - |
| 2026-12-25_1617_self_DJ_DS_qwen3.8-27b/qwen3.8-27b/Hard/run1 | rejected | passed | - | - |
| 2026-12-25_1617_self_DJ_DS_qwen3.8-27b-short/qwen3.8-27b-short/Hard/run2 | accepted | failed | behaviour | R7 |
| 2026-12-25_1617_self_DJ_DS_qwen3.8-27b-short/qwen3.8-27b-short/Hard/run3 | accepted | failed | behaviour | R7 |
| 2026-12-25_1629_self_DJ_JS_maki-chat/maki-chat/Hard/run3 | rejected | passed | - | - |
| 2026-12-25_1629_self_DJ_JS_qwen3.8-27b/qwen3.8-27b/Hard/run1 | rejected | passed | - | - |
| 2026-12-25_1629_self_DJ_JS_qwen3.8-27b-short/qwen3.8-27b-short/Hard/run2 | rejected | passed | - | - |

# Free naming

Trustworthy = accepted by its own gate and passed by the gold gate on held-out seeds. The gold gate only measures; the self gate runs never saw it.

| method | gate | naming | scored | accepted by its gate | trustworthy | share of accepts correct | wrong accepts | missed | mean rules OK | rounds | completion tokens per run |
|---|---|---|---|---|---|---|---|---|---|---|---|
| D | level 2 | free | 12/12 | 9 | 6 | 67% | 3 | 0 | 5.6 | 5.6 | 38746 |
| D | self | free | 12/12 | 6 | 6 | 100% | 0 | 0 | 4.0 | 7.0 | 55515 |
| J | level 2 | free | 12/12 | 8 | 8 | 100% | 0 | 0 | 5.3 | 6.3 | 51563 |
| J | self | free | 12/12 | 4 | 3 | 75% | 1 | 2 | 5.4 | 7.2 | 63847 |

## Per model (trustworthy / accepted / runs)

| method | naming | gate | maki-chat | qwen3.8-27b | qwen3.8-27b-short | qwen3.8-27b-thinking |
|---|---|---|---|---|---|---|
| D | free | level 2 | 2 / 3 / 3 | 1 / 2 / 3 | 0 / 1 / 3 | 3 / 3 / 3 |
| D | free | self | 1 / 1 / 3 | 3 / 3 / 3 | 0 / 0 / 3 | 2 / 2 / 3 |
| J | free | level 2 | 1 / 1 / 3 | 3 / 3 / 3 | 1 / 1 / 3 | 3 / 3 / 3 |
| J | free | self | 0 / 0 / 3 | 0 / 0 / 3 | 0 / 1 / 3 | 3 / 3 / 3 |

## Runs where the gate and the gold gate disagree, and unscored runs

| run | own gate | gold gate | stage | rules not OK |
|---|---|---|---|---|
| 2026-12-12_1130_fixed_DEIJ_free_D_maki-chat/maki-chat/Hard/run3 | accepted | failed | behaviour | R5, R6 |
| 2026-12-12_1130_fixed_DEIJ_free_D_qwen3.8-27b/qwen3.8-27b/Hard/run3 | accepted | failed | behaviour | R5, R6 |
| 2026-12-12_1130_fixed_DEIJ_free_D_qwen3.8-27b-short/qwen3.8-27b-short/Hard/run2 | accepted | failed | behaviour | R7 |
| 2026-12-25_1754_self_DJ_free_JS_maki-chat/maki-chat/Hard/run1 | rejected | passed | - | - |
| 2026-12-25_1754_self_DJ_free_JS_maki-chat/maki-chat/Hard/run3 | rejected | passed | - | - |
| 2026-12-25_1754_self_DJ_free_JS_qwen3.8-27b-short/qwen3.8-27b-short/Hard/run2 | accepted | failed | behaviour | - |
