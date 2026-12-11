# owl2shacl (vendored)

- Source: https://github.com/sparna-git/owl2shacl
- Commit: `b21614327dde286ecdc2cf2011b98a52286937e5` (branch `main`, committed 2026-11-05), downloaded 2026-12-11
- License: GNU LGPL v3.0, see `LICENSE` (unchanged copy from the repository). The upstream README is kept
  as `UPSTREAM_README.md`. The rules are derived from TopQuadrant's "From OWL to SHACL in an automated way".
- Files: `owl2sh-open.ttl` (the "open" flavour: shapes are not closed and do not check domains), unchanged.
  The closed and semi-closed flavours are not vendored: closed shapes would reject the `problem:` facts
  and any other property of an answer.

Used by `../../owl2shacl_gen.py` (`[run] generation = "owl2shacl"`): the rules are SHACL-AF
`sh:SPARQLRule`s and a `sh:SPARQLFunction`, run with pySHACL (`pyshacl.shacl_rules(..., advanced=True)`)
on the LLM's ontology. What they do not express is added by our own `../../owl2shacl_extra.py`.
