# All methods, scored on held-out gold

Trustworthy = passed its own check and every rule OK on held-out gold. Unscored runs are left out.

| method | level | naming | runs scored | passed own check | trustworthy | share of passes correct | mean rules OK | rounds to pass |
|---|---|---|---|---|---|---|---|---|
| A (full SHACL, v1, self gate) | Hard | fixed | 12 | 7 | 0 | 0% | 2.7 of 8 | 3.1 |
| B (full SHACL, v1, level 2) | Hard | fixed | 12 | 12 | 0 | 0% | 3.8 of 8 | 3.0 |
| C (full SHACL, v2, self gate + mutations) | Hard | fixed | 12 | 7 | 6 | 86% | 4.4 of 8 | 5.0 |
| D (full SHACL, v2, level 2) | Easy | fixed | 0 | 0 | 0 | - | - of ? | - |
| D (full SHACL, v2, level 2) | Hard | fixed | 12 | 10 | 8 | 80% | 6.5 of 8 | 3.7 |
| D (full SHACL, v2, level 2) | Hard | free | 12 | 9 | 6 | 67% | 5.6 of 8 | 4.8 |
| D (full SHACL, v2, level 2) | Medium | fixed | 12 | 10 | 10 | 100% | 5.8 of 7 | 4.3 |
| E (OWL axioms + owl2shacl) | Easy | fixed | 0 | 0 | 0 | - | - of ? | - |
| E (OWL axioms + owl2shacl) | Hard | fixed | 12 | 8 | 6 | 75% | 5.4 of 8 | 3.4 |
| E (OWL axioms + owl2shacl) | Hard | free | 12 | 9 | 8 | 89% | 5.8 of 8 | 4.3 |
| E (OWL axioms + owl2shacl) | Medium | fixed | 12 | 8 | 6 | 75% | 4.2 of 7 | 4.0 |
| F (JSON spec + compiler) | Hard | fixed | 12 | 12 | 7 | 58% | 7.0 of 8 | 1.4 |
| G (spec + templates) | Easy | fixed | 0 | 0 | 0 | - | - of ? | - |
| G (spec + templates) | Hard | fixed | 12 | 8 | 2 | 25% | 6.2 of 8 | 3.8 |
| G (spec + templates) | Hard | free | 0 | 0 | 0 | - | - of ? | - |
| G (spec + templates) | Medium | fixed | 0 | 0 | 0 | - | - of ? | - |
| H (D + dual-encoding vote) | Hard | fixed | 12 | 3 | 3 | 100% | 7.9 of 8 | 7.0 |
| I (D + clause examples) | Hard | fixed | 12 | 8 | 8 | 100% | 5.7 of 8 | 5.5 |
| I (D + clause examples) | Hard | free | 12 | 8 | 8 | 100% | 5.3 of 8 | 6.0 |
| I (D + clause examples) | Medium | fixed | 12 | 8 | 5 | 62% | 4.8 of 7 | 5.4 |
| J (E + clause examples) | Hard | fixed | 12 | 8 | 8 | 100% | 5.3 of 8 | 4.0 |
| J (E + clause examples) | Hard | free | 12 | 8 | 8 | 100% | 5.3 of 8 | 5.5 |
| J (E + clause examples) | Medium | fixed | 12 | 9 | 9 | 100% | 5.8 of 7 | 5.3 |
