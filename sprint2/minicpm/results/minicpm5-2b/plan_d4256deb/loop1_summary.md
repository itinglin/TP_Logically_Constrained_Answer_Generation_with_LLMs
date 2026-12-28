# Shape generation 2026-12-26_2046_tp1_JS_minicpm5-2b

- **note**: action plan condition JS
- **started**: 2026-12-26T20:46:41
- **finished**: 2026-12-26T22:53:16
- **gate**: self
- **naming**: free
- **fact_rules**: False
- **max_rounds**: 8
- **temperature**: 0.2
- **gate_seeds**: 2
- **verifier_level**: 3
- **prompt_version**: v2
- **own_mutations**: False
- **generation**: owl2shacl
- **dual_encoding**: False

## 1. Outcome (rounds used)

| model | Hard |
|---|---|
| minicpm5-2b run 1 | not_verified (r8) |
| minicpm5-2b run 2 | not_verified (r8) |
| minicpm5-2b run 3 | not_verified (r8) |
| minicpm5-2b run 4 | not_verified (r8) |
| minicpm5-2b run 5 | not_verified (r8) |

## 2. Per round: where the gate stopped and which rules were not OK

| model | difficulty | run | round | stage | rules not OK | tests agree | tokens | LLM s | gate s |
|---|---|---|---|---|---|---|---|---|---|
| minicpm5-2b | Hard | 1 | 1 | format | - | - | 32768 | 233.9 | - |
| minicpm5-2b | Hard | 1 | 2 | format | - | - | 32768 | 240.87 | - |
| minicpm5-2b | Hard | 1 | 3 | format | - | - | 32768 | 233.59 | - |
| minicpm5-2b | Hard | 1 | 4 | format | - | - | 32768 | 233.36 | - |
| minicpm5-2b | Hard | 1 | 5 | format | - | - | 32768 | 235.86 | - |
| minicpm5-2b | Hard | 1 | 6 | format | - | - | 19373 | 140.83 | - |
| minicpm5-2b | Hard | 1 | 7 | format | - | - | 32768 | 253.02 | - |
| minicpm5-2b | Hard | 1 | 8 | format | - | - | 32768 | 246.43 | - |
| minicpm5-2b | Hard | 2 | 1 | format | - | - | 32768 | 244.56 | - |
| minicpm5-2b | Hard | 2 | 2 | format | - | - | 2796 | 19.59 | - |
| minicpm5-2b | Hard | 2 | 3 | format | - | - | 32768 | 243.89 | - |
| minicpm5-2b | Hard | 2 | 4 | format | - | - | 32768 | 244.91 | - |
| minicpm5-2b | Hard | 2 | 5 | format | - | - | 2796 | 19.58 | - |
| minicpm5-2b | Hard | 2 | 6 | format | - | - | 32768 | 245.43 | - |
| minicpm5-2b | Hard | 2 | 7 | format | - | - | 32768 | 245.21 | - |
| minicpm5-2b | Hard | 2 | 8 | format | - | - | 2779 | 19.48 | - |
| minicpm5-2b | Hard | 3 | 1 | format | - | - | 32768 | 244.88 | - |
| minicpm5-2b | Hard | 3 | 2 | format | - | - | 32768 | 239.97 | - |
| minicpm5-2b | Hard | 3 | 3 | format | - | - | 32768 | 238.85 | - |
| minicpm5-2b | Hard | 3 | 4 | format | - | - | 32768 | 262.55 | - |
| minicpm5-2b | Hard | 3 | 5 | ontology | - | - | 32768 | 277.26 | None |
| minicpm5-2b | Hard | 3 | 6 | ontology_syntax | - | - | 32768 | 265.52 | None |
| minicpm5-2b | Hard | 3 | 7 | ontology_syntax | - | - | 32768 | 272.72 | None |
| minicpm5-2b | Hard | 3 | 8 | format | - | - | 32768 | 273.74 | - |
| minicpm5-2b | Hard | 4 | 1 | format | - | - | 32768 | 242.94 | - |
| minicpm5-2b | Hard | 4 | 2 | format | - | - | 2926 | 20.43 | - |
| minicpm5-2b | Hard | 4 | 3 | format | - | - | 2795 | 19.63 | - |
| minicpm5-2b | Hard | 4 | 4 | format | - | - | 32768 | 243.52 | - |
| minicpm5-2b | Hard | 4 | 5 | format | - | - | 13885 | 99.26 | - |
| minicpm5-2b | Hard | 4 | 6 | format | - | - | 32768 | 249.28 | - |
| minicpm5-2b | Hard | 4 | 7 | format | - | - | 32768 | 241.96 | - |
| minicpm5-2b | Hard | 4 | 8 | format | - | - | 2795 | 19.2 | - |
| minicpm5-2b | Hard | 5 | 1 | format | - | - | 32768 | 240.87 | - |
| minicpm5-2b | Hard | 5 | 2 | format | - | - | 32768 | 239.78 | - |
| minicpm5-2b | Hard | 5 | 3 | format | - | - | 32768 | 238.91 | - |
| minicpm5-2b | Hard | 5 | 4 | format | - | - | 32768 | 238.97 | - |
| minicpm5-2b | Hard | 5 | 5 | format | - | - | 13954 | 98.86 | - |
| minicpm5-2b | Hard | 5 | 6 | ontology | - | - | 13818 | 100.84 | None |
| minicpm5-2b | Hard | 5 | 7 | ontology_syntax | - | - | 7881 | 57.02 | None |
| minicpm5-2b | Hard | 5 | 8 | ontology_syntax | - | - | 9334 | 66.62 | None |
