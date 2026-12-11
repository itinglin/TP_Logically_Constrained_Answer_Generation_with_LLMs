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


RULE_NUMBERS = {"Easy": [1, 2, 3, 4], "Medium": [1, 2, 3, 4, 5, 6, 7], "Hard": [1, 2, 3, 4, 5, 6, 7]}   # Rule 9 (topic hierarchy) is checked by Rule 3's shapes

EXAMPLES_REQUIREMENTS = """
## Example answers (write these too)
For every rule except Rule 8 ({rule_list}), write two small example answers in Turtle,
using your ontology:
- a VALID example that follows all rules, and
- an INVALID example that breaks only this rule.
Each example is a complete answer on its own: declare its prefixes, type every book, shelf,
topic{series} and give every book its topic and shelf and every shelf its capacity{hierarchy}.
Your SHACL must accept every valid example and reject every invalid one.
"""

EXAMPLES_OUTPUT = """### EXAMPLES
#### Rule 1 valid
```turtle
...
```
#### Rule 1 invalid
```turtle
...
```
(and so on for every rule listed above)"""


def build_prompt(rules_text, concepts, naming="fixed", fact_rules=True, difficulty="Hard", verifier_level=3,
                 with_mapping=True, extra="", output=None, rule9_shape=False):
    """(system_prompt, user_message) for LLM call A.

    verifier_level 2 also asks for a valid and an invalid example answer per rule.
    with_mapping  free naming only: False leaves the MAPPING section out (the mapping is
                  then written in Loop 2 by call B, or by call C as a variant;
                  see loop_pipeline/answer_loop/mapping_call.py)
    extra         text added before the output format (e.g. the self-test instructions of self_gate.py)
    output        replaces the output format section
    rule9_shape   True: Rule 9 needs a shape of its own (the self gate of self_gate.py checks a
                  "Rule 9" shape and Rule 9 self-tests); False: Rule 3's shapes use the hierarchy
    """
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

    defaults = ("- A missing optional value has a meaning (a book without a size is Normal, a shelf\n"
                "  without a collection is not Special). Answers that leave such values out are valid.\n") if medium else ""
    examples = ""
    if verifier_level == 2:
        numbers = RULE_NUMBERS[difficulty]
        examples = EXAMPLES_REQUIREMENTS.format(
            rule_list=", ".join(f"Rule {n}" for n in numbers),
            series=" and series" if medium else "",
            hierarchy=", plus the :ParentTopic links of Rule 9 for the topics it uses" if difficulty == "Hard" else "")
        if fact_rules:
            examples += ("Each example also contains the given facts (problem:ExpectedBook, problem:expectedTopic, ...)\n"
                         "of its books, shelves and topics, as described above.\n")
        output = output.replace("Reply with exactly these two sections", "Reply with exactly these three sections") \
                       .replace("Reply with exactly these three sections and nothing else:\n### ONTOLOGY",
                                "Reply with exactly these sections and nothing else:\n### ONTOLOGY")
        output = output + "\n" + EXAMPLES_OUTPUT
    rule9 = "" if rule9_shape else (" and Rule 9 (it only lists the topic hierarchy; the shapes for Rule 3 use it, so Rule 9 needs\n"
             "  no shape of its own)") if difficulty == "Hard" else ""
    system = f"""You are a knowledge engineer. Model the book-assignment problem defined by the
rules below as an OWL ontology, and write SHACL shapes that check whether an answer
(an RDF graph that assigns books to shelves) follows the rules.

## Rules
{rules_text.strip()}

## Requirements for the ontology
- Only define vocabulary: classes, object properties, datatype properties, and the
  named individuals for the allowed values the rules list (sizes, collections). Give
  each term rdfs:label and rdfs:comment, and each property rdfs:domain and rdfs:range.
- No owl:Restriction and no cardinalities: every rule belongs in SHACL.
- Declare every prefix you use, including rdf:, rdfs: and xsd:.
- Do not declare books, shelves, topics or series: they belong to the answers.
{vocabulary}

## Requirements for the SHACL
- Use only terms that your ontology defines, plus sh:, xsd:, rdf: and rdfs:.
- Declare every prefix you use, including rdf:, rdfs: and xsd:.
- Write one or more shapes for every rule except Rule 8{rule9}, and put the rule number in
  sh:description, e.g. sh:description "Rule 3".
- SPARQL constraints (sh:sparql) are allowed. Declare every prefix a query uses.
  In a SPARQL constraint, $this is the node being checked: write SELECT $this WHERE {{ ... $this ... }},
  one result row per violation. A query that never uses $this reports nothing.
  A subquery is evaluated on its own and does not see the variables outside it: to count per node,
  return the node from the subquery and GROUP BY it.
- Turtle syntax: end every top-level statement (each shape) with " ." . Inside a
  statement, ";" means "same subject, next property", so a "[ ... ]" block that is the
  last part of a shape is closed with "] ." , not "] ;" .
- Validation runs with pySHACL. The only inference is rdf:type from rdfs:domain and
  rdfs:range: there is no OWL reasoning, so follow a hierarchy with a property path
  (p*) instead of relying on a transitive property.
{defaults}- The shapes must work for any problem with these rules. Do not refer to specific
  books, shelves or values.
{facts}{examples}{extra}
## Output format
{output}"""
    user = "Write the ontology and the SHACL shapes for these rules." + (
        " Also give the mapping." if naming == "free" and with_mapping else "") + (
        " Also write the example answers." if verifier_level == 2 else "")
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
_SECTION = re.compile(r"^#{1,3}\s*(ONTOLOGY|SHACL|MAPPING|EXAMPLES)\b[^\n]*$", re.IGNORECASE | re.MULTILINE)
_EXAMPLE = re.compile(r"^#{2,5}\s*Rule\s*(\d+)\s*[-:(]?\s*(invalid|valid)\b[^\n]*\n+\s*```[A-Za-z]*[^\S\n]*\n(.*?)```",
                      re.IGNORECASE | re.MULTILINE | re.DOTALL)


def parse_examples(text):
    """{(rule_number, "valid"|"invalid"): turtle} from an EXAMPLES section (or a whole reply)."""
    text = _THINK.sub("", text or "")
    m = re.search(r"^#{1,3}\s*EXAMPLES\b[^\n]*$", text, re.IGNORECASE | re.MULTILINE)
    body = text[m.end():] if m else text
    return {(int(n), kind.lower()): block.strip() for n, kind, block in _EXAMPLE.findall(body)}
_FENCE = re.compile(r"```[A-Za-z]*\s*\n(.*?)```", re.DOTALL)


def parse_reply(text, naming, concepts, verifier_level=3, difficulty="Hard", need_mapping=True):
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

    if verifier_level == 2:
        sections["examples"] = parse_examples(text)
        sections["examples_text"] = text[text.upper().find("### EXAMPLES"):] if "### EXAMPLES" in text.upper() else ""
        missing = [f"Rule {n} {kind}" for n in RULE_NUMBERS[difficulty] for kind in ("valid", "invalid")
                   if not sections["examples"].get((n, kind))]
        if missing:
            problems.append("The EXAMPLES section has no example (#### Rule <n> valid / invalid with a ```turtle block) for: "
                            + ", ".join(missing) + ".")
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
