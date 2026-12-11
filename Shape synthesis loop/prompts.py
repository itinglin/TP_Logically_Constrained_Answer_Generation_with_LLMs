"""Prompt for LLM call A (rules -> ontology + SHACL [+ mapping]) and parsing of its reply.

naming = "fixed"  the LLM must use the gold names (http://example.org/bookshelf#, :bookTopic, ...);
                  the mapping is the identity
naming = "free"   the LLM chooses its own namespace and names and returns a mapping
                  (gold term -> its own term) as a third section
"""
import json
import re

GOLD_NS = "http://example.org/bookshelf#"


# ------------------------------------------------------------------ prompt

def vocabulary_list(concepts):
    """The concept inventory as the fixed-naming vocabulary list."""
    lines = ["  Classes:      " + " ".join(f":{c}" for c in concepts["classes"])]
    if concepts["object_properties"]:
        lines.append("  Object props: " + "  ".join(f":{p} ({s['domain']} -> {s['range']})"
                                                     for p, s in concepts["object_properties"].items()))
    if concepts["datatype_properties"]:
        lines.append("  Datatype:     " + "  ".join(f":{p} ({s['domain']} -> {s['range']})"
                                                     for p, s in concepts["datatype_properties"].items()))
    if concepts["individuals"]:
        lines.append("  Individuals:  " + "  ".join(f":{i} (a {' and a '.join(s['types'])})"
                                                     for i, s in concepts["individuals"].items()))
    return "\n".join(lines)


def concept_keys(concepts):
    return [k for part in ("classes", "object_properties", "datatype_properties", "individuals")
            for k in concepts[part]]


GIVEN_FACTS = """
## Given facts (write shapes for these too)
Every answer is validated together with the facts of its problem, written like this
(prefix problem: <http://example.org/problem#>; the subjects and values use the
same names as the answer):
  :B1 a problem:ExpectedBook ; problem:expectedTopic :Genetics {book_extra}.
  :S1 a problem:ExpectedShelf ; problem:expectedCapacity 3 {shelf_extra}.
  :Genetics a problem:ExpectedTopic {topic_extra}.
A fact that is not given is left out. Write shapes that reject an answer which leaves
out or invents a book or shelf of the problem, or changes, leaves out or invents a given
fact{hierarchy_clause}.{defaults_clause}
"""


OWL_ONTOLOGY = """- Express every rule that OWL can express as an OWL axiom on the class it is about:
  rdfs:subClassOf an owl:Restriction with owl:onProperty and one of owl:cardinality,
  owl:minCardinality, owl:maxCardinality, owl:qualifiedCardinality (with owl:onClass),
  owl:someValuesFrom, owl:allValuesFrom or owl:hasValue, using named classes or XSD datatypes.
  Put the rule number in the rdfs:comment of the restriction, e.g. rdfs:comment "Rule 2".
  These axioms are converted to SHACL automatically (owl2shacl): the ontology is the single
  source of truth."""

OWL_SHACL = """- Write in SHACL only what OWL cannot express, as SPARQL constraints (sh:sparql): two
  paths that meet at one node (a join), counting, comparing values, or "no other ..."
  (a join plus negation). Each node shape has a target, sh:sparql and sh:description "Rule N".
- Do not repeat what an OWL axiom already says. No sh:property, sh:path, sh:minCount,
  sh:maxCount, sh:class, sh:datatype or sh:hasValue here: write those as OWL axioms.
- Every rule except Rule 8 needs an OWL axiom or a SPARQL constraint with its rule number."""


def build_prompt(rules_text, concepts, naming="fixed", fact_rules=True, difficulty="Hard",
                 with_mapping=True, extra="", output=None, shacl_from="llm"):
    """(system_prompt, user_message) for LLM call A.

    with_mapping  free naming only: False leaves the MAPPING section out (the mapping is
                  then written in Loop 2 by call B, or by call C as a variant;
                  see loop_pipeline/answer_loop/mapping_call.py)
    extra         text added before the output format (e.g. the self-test instructions)
    output        replaces the output format section
    shacl_from    "llm": every rule is a SHACL shape written by the LLM (no OWL axioms);
                  "owl": rules OWL can express are OWL axioms, converted by owl2shacl.py, and
                  the SHACL section holds only SPARQL constraints for the rest
    """
    if shacl_from not in ("llm", "owl"):
        raise ValueError(f"shacl_from must be 'llm' or 'owl', not {shacl_from!r}")
    if naming == "fixed":
        vocabulary = f"""- Use the namespace @prefix : <{GOLD_NS}> .
- Use exactly these names, and no other classes, properties or individuals:
{vocabulary_list(concepts)}"""
        output = output or OUTPUT_FIXED
    elif naming == "free":
        vocabulary = """- Choose your own namespace and your own names for classes, properties and
  individuals. The rules text uses names like :bookTopic; you do not have to reuse them.
- Every concept the rules need must exist exactly once in your ontology.
- Do not add classes, properties or individuals that the rules do not need."""
        keys = concept_keys(concepts)
        skeleton = json.dumps({"namespace": "", **{k: "" for k in keys}}, indent=1)
        output = output or (OUTPUT_FREE.replace("{SKELETON}", skeleton) if with_mapping else OUTPUT_FIXED)
    else:
        raise ValueError(f"naming must be 'fixed' or 'free', not {naming!r}")

    medium = difficulty in ("Medium", "Hard")
    facts = ""
    if fact_rules:
        facts = GIVEN_FACTS.format(
            book_extra="; problem:expectedSize :Large ; problem:expectedRare true ; problem:expectedSeries :SeriesA " if medium else "",
            shelf_extra="; problem:expectedShelfSize :Oversized ; problem:expectedCollection :Special " if medium else "",
            topic_extra="; problem:expectedParent :Biology ; problem:allowedAncestor :Biology " if difficulty == "Hard" else "",
            hierarchy_clause=", and an answer whose parent-topic links differ from Rule 9" if difficulty == "Hard" else "",
            defaults_clause=(" The defaults of the rules still apply: an answer may state the default\n"
                             "value of a fact that is not given (a size of Normal, rare false, collection General).") if medium else "",
        )

    vocab_head = "Define the vocabulary:" if shacl_from == "owl" else "Only define vocabulary:"
    ontology_rules = (OWL_ONTOLOGY if shacl_from == "owl"
                      else "- No owl:Restriction and no cardinalities: every rule belongs in SHACL.")
    shacl_rules = (OWL_SHACL if shacl_from == "owl" else
                   "- Write one or more shapes for every rule except Rule 8, and put the rule number in\n"
                   "  sh:description, e.g. sh:description \"Rule 3\".\n"
                   "- SPARQL constraints (sh:sparql) are allowed.")
    defaults = ("- A missing optional value has a meaning (a book without a size is Normal, a shelf\n"
                "  without a collection is not Special). Answers that leave such values out are valid.\n") if medium else ""
    system = f"""You are a knowledge engineer. Model the book-assignment problem defined by the
rules below as an OWL ontology, and write SHACL shapes that check whether an answer
(an RDF graph that assigns books to shelves) follows the rules.

## Rules
{rules_text.strip()}

## Requirements for the ontology
- {vocab_head} classes, object properties, datatype properties, and the
  named individuals for the allowed values the rules list (sizes, collections). Give
  each term rdfs:label and rdfs:comment, and each property rdfs:domain and rdfs:range.
{ontology_rules}
- Declare every prefix you use, including rdf:, rdfs: and xsd:.
- Do not declare books, shelves, topics or series: they belong to the answers.
{vocabulary}

## Requirements for the SHACL
- Use only terms that your ontology defines, plus sh:, xsd:, rdf: and rdfs:.
- Declare every prefix you use, including rdf:, rdfs: and xsd:.
{shacl_rules}
- Declare every prefix a SPARQL query uses.
- Turtle syntax: end every top-level statement (each shape) with " ." . Inside a
  statement, ";" means "same subject, next property", so a "[ ... ]" block that is the
  last part of a shape is closed with "] ." , not "] ;" .
- Validation runs with pySHACL. The only inference is rdf:type from rdfs:domain and
  rdfs:range: there is no OWL reasoning, so follow a hierarchy with a property path
  (p*) instead of relying on a transitive property.
{defaults}- The shapes must work for any problem with these rules. Do not refer to specific
  books, shelves or values.
{facts}{extra}
## Output format
{output}"""
    user = "Write the ontology and the SHACL shapes for these rules." + (
        " Also give the mapping." if naming == "free" and with_mapping else "")
    return system, user


OUTPUT_FIXED = """Reply with exactly these two sections and nothing else:
### ONTOLOGY
```turtle
...
```
### SHACL
```turtle
...
```"""

OUTPUT_FREE = """Reply with exactly these three sections and nothing else:
### ONTOLOGY
```turtle
...
```
### SHACL
```turtle
...
```
### MAPPING
For every key, give the local name (without prefix) of the term in your ontology
that has this meaning, and give your namespace. Fill every key, add no keys, and
use each of your terms at most once.
```json
{SKELETON}
```"""


# ------------------------------------------------------------------ parsing the reply

_THINK = re.compile(r"<think>.*?</think>", re.DOTALL | re.IGNORECASE)
_SECTION = re.compile(r"^#{1,4}\s*(ONTOLOGY|SHACL|MAPPING)\b[^\n]*$", re.IGNORECASE | re.MULTILINE)
_FENCE = re.compile(r"```[A-Za-z]*\s*\n(.*?)```", re.DOTALL)


def parse_reply(text, naming, concepts, need_mapping=True):
    """-> (sections, problems).

    need_mapping=False: free naming without a MAPPING section; sections["mapping"] is None.

    sections: {"ontology": str, "shacl": str, "mapping": {"namespace": str, "terms": {...}}}
    problems: list of strings describing what is wrong with the format (empty = OK)
    """
    text = _THINK.sub("", text or "")
    problems, sections = [], {}
    heads = list(_SECTION.finditer(text))
    for i, h in enumerate(heads):
        end = heads[i + 1].start() if i + 1 < len(heads) else len(text)
        body = text[h.end():end]
        fence = _FENCE.search(body)
        sections[h.group(1).lower()] = (fence.group(1) if fence else body).strip()
    if not heads:  # fallback: fenced blocks in order
        blocks = _FENCE.findall(text)
        for name, block in zip(["ontology", "shacl", "mapping"], blocks):
            sections[name] = block.strip()
        if not blocks:
            problems.append("The reply has no ### ONTOLOGY / ### SHACL sections and no ``` code blocks.")

    if naming == "free" and not need_mapping:
        sections["mapping"] = None
    needed = ["ontology", "shacl"] + (["mapping"] if naming == "free" and need_mapping else [])
    for name in needed:
        if not sections.get(name):
            problems.append(f"Section ### {name.upper()} is missing or empty.")

    keys = concept_keys(concepts)
    if naming == "fixed":
        sections["mapping"] = {"namespace": GOLD_NS, "terms": {k: k for k in keys}}
    elif need_mapping and sections.get("mapping"):
        try:
            raw = json.loads(sections["mapping"])
        except json.JSONDecodeError as e:
            problems.append(f"The MAPPING section is not valid JSON: {e}")
            raw = None
        if isinstance(raw, dict):
            ns = str(raw.get("namespace", "")).strip()
            terms = {k: str(v).strip().lstrip(":") for k, v in raw.items() if k != "namespace"}
            if not ns:
                problems.append('The mapping has no "namespace".')
            missing = [k for k in keys if not terms.get(k)]
            extra = [k for k in terms if k not in keys]
            if missing:
                problems.append("The mapping has no value for: " + ", ".join(missing) + ".")
            if extra:
                problems.append("The mapping has keys that are not asked for: " + ", ".join(extra) + ".")
            values = [terms[k] for k in keys if terms.get(k)]
            dupes = sorted({v for v in values if values.count(v) > 1})
            if dupes:
                problems.append("Each of your terms may appear only once in the mapping; repeated: " + ", ".join(dupes) + ".")
            sections["mapping"] = {"namespace": ns, "terms": {k: terms.get(k, "") for k in keys}}
        elif raw is not None:
            problems.append("The MAPPING section must be a JSON object.")
    return sections, problems
