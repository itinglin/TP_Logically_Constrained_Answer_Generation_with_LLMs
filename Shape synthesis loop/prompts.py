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

# [gate] clause_examples = true (verifier level 2): more examples per rule, so that defaults and second
# clauses get tested too. Generic: the clause count and the default sentences come from the rules text.
CLAUSE_EXAMPLES = """
Write MORE examples for rules with several bullet points or a default:
- one INVALID example per bullet point of the rule that it breaks, under its own heading,
  e.g. "#### Rule 7 invalid (clause 2)"; make each a small edit of the rule's valid example;
- for every rule that says what a missing value means (e.g. "A book without ... is ..."), one
  VALID example that leaves that value out and still follows the rule, e.g.
  "#### Rule 5 valid (value left out)", and one INVALID example that leaves it out and breaks the
  rule because of the default, e.g. "#### Rule 5 invalid (value left out)".
Your SHACL must accept every valid example and reject every invalid one.
"""


_OBLIGATION = re.compile(r"\bmust\b|\bcannot\b|\bmay only\b|\bnot exceed\b", re.IGNORECASE)


def rule_clauses(rules_text):
    """{rule number: [bullet lines]} read from the rules text (### N. title, then "- " bullets)."""
    out, current = {}, None
    for line in (rules_text or "").splitlines():
        m = re.match(r"^#{2,4}\s*(\d+)\.", line.strip())
        if m:
            current = int(m.group(1))
            out[current] = []
        elif line.strip().startswith("#"):
            current = None
        elif current is not None and line.strip().startswith("- "):
            out[current].append(line.strip()[2:])
    return out


def clause_example_problems(examples, rules_text, rule_numbers):
    """Format problems when the clause examples are missing (one invalid per bullet, a valid and an invalid
    "value left out" example for a rule with a default sentence)."""
    extra = getattr(examples, "extra", [])
    problems = []
    for n, bullets in rule_clauses(rules_text).items():
        if n not in rule_numbers or not bullets:
            continue
        # a bullet that can be broken on its own states an obligation; "may" bullets and definitions cannot
        required = sum(1 for b in bullets if _OBLIGATION.search(b))
        invalid = 1 + sum(1 for r, kind, label, _ in extra if r == n and kind == "invalid"
                          and not re.search(r"left out|default|missing value|value missing|no value", label, re.I))   # "missing topic" is a clause
        if invalid < required:
            problems.append(f"Rule {n} has {required} bullet points that can be broken but only {invalid} invalid "
                            f"example(s): write one invalid example per such bullet point "
                            f"(#### Rule {n} invalid (clause k)).")
        if any(re.search(r"\bwithout\b", b, re.IGNORECASE) for b in bullets):
            left_out = {kind for r, kind, label, _ in extra if r == n and re.search(r"left out|default|missing value|value missing|no value", label, re.I)}
            for kind in ("valid", "invalid"):
                if kind not in left_out:
                    problems.append(f"Rule {n} says what a missing value means: write {'a valid' if kind == 'valid' else 'an invalid'} example that leaves the "
                                    f"value out (#### Rule {n} {kind} (value left out)).")
    return problems


class Examples(dict):
    """{(rule, "valid"|"invalid"): turtle} for the first example of each kind; .extra = further examples
    [(rule, kind, heading label, turtle)] (clause and "value left out" examples)."""
    def __init__(self, *a, **k):
        super().__init__(*a, **k)
        self.extra = []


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


# Prompt v2 ([run] prompt_version = "v2"): asks for the "Properties" part of the rules, a
# checklist per constraint type, one shape per clause, a short plan, and shows one worked example
# from another domain. Generic: nothing here comes from the gold SHACL or the test battery.
PROMPT_V2 = """
## How to cover every rule (checklist)
The rules have two parts, and both need shapes:
- The "Properties" part says which values each book and shelf must or may have. For EVERY
  property answer four questions and write a constraint for each answer:
  1. Required?            -> sh:minCount 1 (leave it out for an optional property)
  2. At most one value?   -> sh:maxCount 1
  3. Which kind of value? -> sh:class <the class> and sh:nodeKind sh:IRI for an object property;
                             sh:datatype <the xsd type> for a literal, plus sh:minInclusive 0
                             for a "non-negative" number
  4. Only listed values?  -> sh:in ( ... ) with the allowed individuals
  Put these shapes under the rule that uses the property (e.g. the capacity shapes under
  sh:description "Rule 4", the size shapes under "Rule 5").
- The numbered rules: split each rule into its bullet points (clauses). Write at least one
  shape per clause and name it, e.g. sh:description "Rule 7, clause 2". A missing optional value
  has the default meaning the rule states: handle it with FILTER NOT EXISTS or OPTIONAL in
  the query, never by requiring the value.

## Plan first
Before the ontology, write a short plan as a section "### PLAN": a Markdown table with one
row per property and per clause, and the columns: rule / clause, focus class, constraint
(minCount, maxCount, class, datatype, in, SPARQL), default for a missing value.

## Worked example (another domain; do not copy its names)
Rule: "A member may borrow at most as many books as their loan limit. A member without a
loan limit has a limit of 3." Every member has at most one integer loanLimit.
```turtle
ex:LoanLimitShape a sh:NodeShape ;
    sh:targetClass ex:Member ;
    sh:description "Rule 2, clause 1" ;
    sh:property [ sh:path ex:loanLimit ; sh:maxCount 1 ; sh:datatype xsd:integer ;
                  sh:minInclusive 0 ; sh:description "Rule 2, clause 1" ] ;
    sh:sparql [
        a sh:SPARQLConstraint ;
        sh:description "Rule 2, clause 1" ;
        sh:message "The member borrows more books than the loan limit." ;
        sh:select \"\"\"
            PREFIX ex: <http://example.org/library#>
            SELECT $this WHERE {
                { SELECT ?m (COUNT(?b) AS ?n) WHERE { ?b ex:borrowedBy ?m } GROUP BY ?m }
                FILTER (?m = $this)
                OPTIONAL { $this ex:loanLimit ?given }
                BIND (COALESCE(?given, 3) AS ?limit)
                FILTER (?n > ?limit)
            }
        \"\"\" ;
    ] .
```
"""

# Methods 5 and 6 ([run] generation = "spec" / "spec_templates"): the LLM writes a JSON SPEC (and rule
# queries or template calls) instead of SHACL; compile_spec.py writes the SHACL. These blocks replace the
# "Requirements for the SHACL" section and PROMPT_V2. Generic: nothing comes from the gold SHACL.
SPEC_PROPERTIES = """
## Requirements for the SPEC (you do not write SHACL)
A compiler turns your SPEC into the SHACL shapes. Write no SHACL yourself.

### Part 1: one SPEC entry per property (section ### SPEC, one JSON object)
For EVERY property the rules mention, add an entry under "properties", keyed by the
property's name in your ontology:
  "subject"       the class whose instances have the property (its rdfs:domain)
  "value"         the class of its values (object property), or its xsd datatype such as
                  "xsd:integer" (datatype property); it must be the property's rdfs:range
  "min"           1 if every subject must have the property, 0 if it is optional
  "max"           1 if a subject has at most one value, null if it may have several
  "oneOf"         the allowed values, if the rules list them: individuals of your ontology
                  (each declared with rdf:type <value class>) or literals such as true / false
  "minInclusive"  / "maxInclusive": bounds of a number, e.g. 0 for "non-negative"
  "default"       the value a missing property means, if the rules give one (one of "oneOf")
  "rule"          the rule the property belongs to, e.g. "4" (or "4.1" for clause 1 of Rule 4)
Answer four questions for every property: required? at most one value? which kind of value?
only listed values? The compiler writes sh:minCount, sh:maxCount, sh:class with
sh:nodeKind sh:IRI (class values), sh:datatype with the bounds (literal values) and sh:in, each
with sh:description "Rule N". Put each property under the rule that uses it.
Names: write a term of your ontology as name, :name or prefix:name; JSON true / false / numbers
are literals.
"""

SPEC_QUERY_RULES = """
### Part 2: one SPARQL query per rule clause (section ### RULES)
Split each numbered rule into its clauses (bullet points). Every rule except Rule 8{rule9}
needs at least one property entry or clause with its number. Write a query for every clause
that the property entries do not fully check, as a block:
  #### Rule 7, clause 2
  focus: <the class of the nodes the clause checks>
  message: <one sentence describing the violation>
  ```sparql
  SELECT $this WHERE {{ ... }}
  ```
- $this is the node being checked (an instance of the focus class). Return one row per
  violation; a query that never uses $this reports nothing.
- The compiler adds the PREFIX lines of your ontology's prefixes and rdf:, rdfs:, xsd:, owl:.
- A subquery is evaluated on its own and does not see the variables outside it: to count per
  node, return the node from the subquery and GROUP BY it.
- A missing optional value has the default meaning the rule states: handle it with OPTIONAL
  and COALESCE, or with FILTER NOT EXISTS, never by requiring the value.
- Validation runs with pySHACL and no OWL reasoning (only rdf:type from rdfs:domain and
  rdfs:range): follow a hierarchy with a property path (p*).
- Queries must work for any problem: do not refer to specific instances, only to the listed values.

## Worked example (another domain; do not copy its names)
Rules: "Every member has at most one non-negative integer loanLimit. A member may borrow at most
as many books as their loan limit; a member without a loan limit has a limit of 3."
SPEC:
```json
{{"properties": {{"loanLimit": {{"subject": "Member", "value": "xsd:integer", "min": 0, "max": 1,
                              "minInclusive": 0, "rule": "2"}}}}}}
```
RULES:
#### Rule 2, clause 1
focus: Member
message: The member borrows more books than the loan limit.
```sparql
SELECT $this WHERE {{
    {{ SELECT $this (COUNT(?b) AS ?n) WHERE {{ ?b :borrowedBy $this }} GROUP BY $this }}
    OPTIONAL {{ $this :loanLimit ?given }}
    BIND (COALESCE(?given, 3) AS ?limit)
    FILTER (?n > ?limit)
}}
```
"""

SPEC_TEMPLATE_RULES = """
### Part 2: one template call per rule clause (in the SPEC, "rules": [...])
Split each numbered rule into its clauses (bullet points). Every rule except Rule 8{rule9}
needs at least one property entry or clause with its number. For every clause that the
property entries do not fully check, add an entry to "rules":
  {{"id": "7.2", "focus": "<class of the nodes checked>", "template": "<name>",
   "params": {{...}}, "message": "<one sentence describing the violation>"}}
The id "7.2" means Rule 7, clause 2. The focus nodes are the instances of the focus class.
Template library (generic graph patterns; the compiler writes the SPARQL):
{catalogue}
Paths: a property name, ^p (inverse: from the value back to the subject), p/q (sequence), p* (zero
or more steps). Values: individuals of your ontology, or literals (true, false, numbers). A
missing *_default takes the SPEC "default" of that property.
Use "custom" only when no template fits. Its query goes in the ### RULES section as a block:
  #### Rule 7, clause 2
  focus: <class>
  message: <one sentence>
  ```sparql
  SELECT $this WHERE {{ ... }}
  ```
In a query $this is the node being checked (return one row per violation); the compiler adds the
PREFIX lines of your ontology; follow a hierarchy with a property path (p*), there is no OWL reasoning.

## Worked example (another domain; do not copy its names)
Rules: "Every member has at most one non-negative integer loanLimit. A member may borrow at most
as many books as their loan limit; a member without a loan limit has a limit of 3."
```json
{{"properties": {{"loanLimit": {{"subject": "Member", "value": "xsd:integer", "min": 0, "max": 1,
                              "minInclusive": 0, "rule": "2"}}}},
 "rules": [{{"id": "2.1", "focus": "Member", "template": "count_at_most",
            "params": {{"path": "borrowedBy", "limit": "loanLimit", "default": 3}},
            "message": "The member borrows more books than the loan limit."}}]}}
```
"""

SPEC_OUTPUT = """### SPEC
```json
{"properties": {"<property>": {"subject": "...", "value": "...", "min": 0, "max": 1, "rule": "1"}}}
```
### RULES
#### Rule 1, clause 1
focus: ...
message: ...
```sparql
SELECT $this WHERE { ... }
```
(one block per clause that needs a query)"""

SPEC_TEMPLATES_OUTPUT = """### SPEC
```json
{"properties": {"<property>": {"subject": "...", "value": "...", "min": 0, "max": 1, "rule": "1"}},
 "rules": [{"id": "1.1", "focus": "...", "template": "...", "params": {}, "message": "..."}]}
```
### RULES
(only for "custom" rules: one '#### Rule <n>, clause <m>' block each; leave it empty if there are none)"""

GENERATIONS = ("full", "spec", "spec_templates", "owl2shacl")
SPEC_GENERATIONS = ("spec", "spec_templates")   # methods 5 / 6: a SPEC instead of SHACL


def spec_prompt(generation, rule9=""):
    """The SPEC block that replaces the SHACL requirements (and PROMPT_V2) for methods 5 and 6."""
    if generation == "spec":
        return SPEC_PROPERTIES + SPEC_QUERY_RULES.format(rule9=rule9)
    from compile_spec import template_catalogue
    return SPEC_PROPERTIES + SPEC_TEMPLATE_RULES.format(rule9=rule9, catalogue=template_catalogue())


PROMPT_SPEC = spec_prompt("spec")
PROMPT_SPEC_TEMPLATES = spec_prompt("spec_templates")


def spec_output(output, generation):
    """Replace the ### SHACL block of an output format with the SPEC sections."""
    block = SPEC_OUTPUT if generation == "spec" else SPEC_TEMPLATES_OUTPUT
    output = re.sub(r"### SHACL\n```turtle\n\.\.\.\n```", lambda _: block, output)
    return re.sub(r"exactly these (two|three) sections", "exactly these sections", output)


# Method 4 ([run] generation = "owl2shacl", see owl2shacl_gen.py): the "Properties" part goes into the
# ontology as OWL axioms and its SHACL shapes are derived from them; the LLM writes SHACL only for the
# numbered rules. OWL2SHACL_ONTOLOGY replaces the "No owl:Restriction and no cardinalities" line,
# PROMPT_OWL2SHACL replaces PROMPT_V2 (with prompt v2 it keeps a plan section). Generic, like PROMPT_V2.
OWL2SHACL_ONTOLOGY = """- State every constraint of the "Properties" part as OWL axioms in the ontology (see
  "Properties as OWL axioms" below). The SHACL shapes for these constraints are derived from your
  ontology automatically and added to your SHACL."""

PROMPT_OWL2SHACL = """
## Properties as OWL axioms (their shapes are derived for you)
The "Properties" part says which values each book and shelf must or may have. For EVERY property
answer four questions and write an OWL axiom for each answer (:C is the class, :p the property):
  1. Required?            -> :C rdfs:subClassOf [ a owl:Restriction ; owl:onProperty :p ;
                                                   owl:minCardinality "1"^^xsd:nonNegativeInteger ] .
                             (leave it out for an optional property)
  2. At most one value?   -> :p a owl:FunctionalProperty .
  3. Which kind of value? -> :p a owl:ObjectProperty with rdfs:range <the class>, or
                             :p a owl:DatatypeProperty with rdfs:range <the xsd type>; for a
                             "non-negative" number keep the xsd range and add
                             :C rdfs:subClassOf [ a owl:Restriction ; owl:onProperty :p ;
                                 owl:allValuesFrom [ a rdfs:Datatype ; owl:onDatatype xsd:integer ;
                                                     owl:withRestrictions ( [ xsd:minInclusive 0 ] ) ] ] .
  4. Only listed values?  -> the range class lists its individuals:
                             :R owl:equivalentClass [ a owl:Class ; owl:oneOf ( :value1 :value2 ) ] .
Start the rdfs:comment of every property with the rule that uses it, e.g. "Rule 4: the capacity
of a shelf". The derived shapes become sh:minCount, sh:maxCount, sh:class with sh:nodeKind sh:IRI,
sh:datatype, sh:minInclusive and sh:in, with that rule in sh:description ("Properties" if the comment
names no rule). They are added after your own shapes; when one of them fails, fix the OWL axiom in the
ontology. Do not repeat these constraints in your SHACL.

## The numbered rules (your SHACL)
Write SHACL only for the numbered rules: split each rule into its bullet points (clauses). Write at
least one shape per clause and name it, e.g. sh:description "Rule 7, clause 2". A clause that only
repeats a "Properties" constraint (e.g. "exactly one topic") is covered by the derived shapes when the
property's rdfs:comment names that rule; do not write it again. A missing optional value has the
default meaning the rule states:
handle it with FILTER NOT EXISTS or OPTIONAL in the query, never by requiring the value.
{plan}
## Worked example (another domain; do not copy its names)
Rule: "A member may borrow at most as many books as their loan limit. A member without a
loan limit has a limit of 3." Every member has at most one non-negative integer loanLimit.
Ontology:
```turtle
ex:loanLimit a owl:DatatypeProperty , owl:FunctionalProperty ;
    rdfs:domain ex:Member ; rdfs:range xsd:integer ;
    rdfs:label "loan limit" ; rdfs:comment "Rule 2: how many books a member may borrow" .
ex:Member rdfs:subClassOf [ a owl:Restriction ; owl:onProperty ex:loanLimit ;
    owl:allValuesFrom [ a rdfs:Datatype ; owl:onDatatype xsd:integer ;
                        owl:withRestrictions ( [ xsd:minInclusive 0 ] ) ] ] .
```
SHACL (the maxCount, datatype and minInclusive shapes are derived from the ontology):
```turtle
ex:LoanLimitShape a sh:NodeShape ;
    sh:targetClass ex:Member ;
    sh:description "Rule 2, clause 1" ;
    sh:sparql [
        a sh:SPARQLConstraint ;
        sh:description "Rule 2, clause 1" ;
        sh:message "The member borrows more books than the loan limit." ;
        sh:select \"\"\"
            PREFIX ex: <http://example.org/library#>
            SELECT $this WHERE {{
                {{ SELECT ?m (COUNT(?b) AS ?n) WHERE {{ ?b ex:borrowedBy ?m }} GROUP BY ?m }}
                FILTER (?m = $this)
                OPTIONAL {{ $this ex:loanLimit ?given }}
                BIND (COALESCE(?given, 3) AS ?limit)
                FILTER (?n > ?limit)
            }}
        \"\"\" ;
    ] .
```
"""

OWL2SHACL_PLAN = """
## Plan first
Before the ontology, write a short plan as a section "### PLAN": a Markdown table with one
row per property and per clause, and the columns: rule / clause, focus class, constraint
(OWL axiom for a property: minCardinality, FunctionalProperty, range, oneOf, datatype restriction;
SPARQL for a clause), default for a missing value.
"""

PLAN_OUTPUT = """### PLAN
| rule / clause | focus class | constraint | default |
|---|---|---|---|
| ... | ... | ... | ... |
"""


def build_prompt(rules_text, concepts, naming="fixed", fact_rules=True, difficulty="Hard", verifier_level=3,
                 with_mapping=True, extra="", output=None, rule9_shape=False, prompt_version="v1",
                 generation="full", clause_examples=False):
    """(system_prompt, user_message) for LLM call A.

    verifier_level 2 also asks for a valid and an invalid example answer per rule.
    with_mapping  free naming only: False leaves the MAPPING section out (the mapping is
                  then written in Loop 2 by call B, or by call C as a variant;
                  see loop_pipeline/answer_loop/mapping_call.py)
    extra         text added before the output format (e.g. the self-test instructions of self_gate.py)
    output        replaces the output format section
    prompt_version "v2" adds PROMPT_V2 (checklist, clauses, plan, worked example) and a ### PLAN section
    generation    "owl2shacl": the Properties constraints as OWL axioms (PROMPT_OWL2SHACL), SHACL only
                  for the numbered rules; "full" (default): everything in SHACL
    rule9_shape   True: Rule 9 needs a shape of its own (the self gate of self_gate.py checks a
                  "Rule 9" shape and Rule 9 self-tests); False: Rule 3's shapes use the hierarchy
    generation    "full" (default): the LLM writes the SHACL; "spec" / "spec_templates" (methods 5 / 6):
                  it writes a SPEC (+ rule queries or template calls) that compile_spec.py compiles
    """
    if generation not in GENERATIONS:
        raise ValueError(f"generation must be one of {GENERATIONS}, not {generation!r}")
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
        if clause_examples:
            examples += CLAUSE_EXAMPLES
        output = output + "\n" + EXAMPLES_OUTPUT
    v2 = ""
    if prompt_version == "v2":
        v2 = PROMPT_V2
        output = output.replace("Reply with exactly these two sections and nothing else:\n",
                                "Reply with exactly these sections and nothing else:\n" + PLAN_OUTPUT) \
                       .replace("Reply with exactly these three sections and nothing else:\n",
                                "Reply with exactly these sections and nothing else:\n" + PLAN_OUTPUT) \
                       .replace("Reply with exactly these sections and nothing else:\n### ONTOLOGY",
                                "Reply with exactly these sections and nothing else:\n" + PLAN_OUTPUT + "### ONTOLOGY")
    elif prompt_version != "v1":
        raise ValueError(f"prompt_version must be 'v1' or 'v2', not {prompt_version!r}")
    no_axioms = "- No owl:Restriction and no cardinalities: every rule belongs in SHACL."
    if generation == "owl2shacl":   # method 4: OWL axioms for the Properties part, shapes derived from them
        v2 = PROMPT_OWL2SHACL.format(plan=OWL2SHACL_PLAN if prompt_version == "v2" else "")
        no_axioms = OWL2SHACL_ONTOLOGY
    rule9 = "" if rule9_shape else (" and Rule 9 (it only lists the topic hierarchy; the shapes for Rule 3 use it, so Rule 9 needs\n"
             "  no shape of its own)") if difficulty == "Hard" else ""
    shacl_requirements = f"""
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
{v2}"""
    task = "write SHACL shapes that check"
    if generation in SPEC_GENERATIONS:   # methods 5 / 6: a SPEC instead of SHACL (the PLAN section of v2 stays)
        shacl_requirements = (f"\n## Requirements for the checks\n{defaults}" if defaults else "") + spec_prompt(generation, rule9)
        task = "write a SPEC, from which SHACL shapes are compiled, that checks"
        output = spec_output(output, generation)
    system = f"""You are a knowledge engineer. Model the book-assignment problem defined by the
rules below as an OWL ontology, and {task} whether an answer
(an RDF graph that assigns books to shelves) follows the rules.

## Rules
{rules_text.strip()}

## Requirements for the ontology
- Only define vocabulary: classes, object properties, datatype properties, and the
  named individuals for the allowed values the rules list (sizes, collections). Give
  each term rdfs:label and rdfs:comment, and each property rdfs:domain and rdfs:range.
{no_axioms}
- Declare every prefix you use, including rdf:, rdfs: and xsd:.
- Do not declare books, shelves, topics or series: they belong to the answers.
{vocabulary}
{shacl_requirements}{facts}{examples}{extra}
## Output format
{output}"""
    if generation in SPEC_GENERATIONS:
        system = system.replace("every rule belongs in SHACL.", "every rule belongs in the SPEC.") \
                       .replace("Your SHACL must accept every valid example",
                                "The SHACL compiled from your SPEC must accept every valid example")
    user = ("Write the ontology and the SHACL shapes for these rules." if generation not in SPEC_GENERATIONS else
            "Write the ontology and the SPEC for these rules.") + (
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
_SECTION_SPEC = re.compile(r"^#{1,3}\s*(ONTOLOGY|SHACL|MAPPING|EXAMPLES|SPEC|RULES|TESTS|PLAN)\b[^\n]*$",
                           re.IGNORECASE | re.MULTILINE)
_EXAMPLE = re.compile(r"^#{2,5}\s*Rule\s*(\d+)\s*[-:(]?\s*(invalid|valid)\b([^\n]*)\n+\s*```[A-Za-z]*[^\S\n]*\n(.*?)```",
                      re.IGNORECASE | re.MULTILINE | re.DOTALL)


def parse_examples(text):
    """{(rule_number, "valid"|"invalid"): turtle} from an EXAMPLES section (or a whole reply)."""
    text = _THINK.sub("", text or "")
    m = re.search(r"^#{1,3}\s*EXAMPLES\b[^\n]*$", text, re.IGNORECASE | re.MULTILINE)
    body = text[m.end():] if m else text
    out = Examples()
    for n, kind, label, block in _EXAMPLE.findall(body):
        key = (int(n), kind.lower())
        if key not in out:
            out[key] = block.strip()
        else:
            out.extra.append((int(n), kind.lower(), label.strip(" -:()"), block.strip()))
    return out
_FENCE = re.compile(r"```[A-Za-z]*\s*\n(.*?)```", re.DOTALL)


def parse_reply(text, naming, concepts, verifier_level=3, difficulty="Hard", need_mapping=True, generation="full"):
    """-> (sections, problems).

    need_mapping=False: free naming without a MAPPING section; sections["mapping"] is None.
    generation "spec" / "spec_templates": the reply has ### SPEC (+ ### RULES) instead of ### SHACL;
        sections["shacl"] is the SHACL compiled by compile_spec.py and sections["spec_info"] holds the
        raw SPEC, the rule records, the statistics and the failed stage ("spec_format" / "spec_check").

    sections: {"ontology": str, "shacl": str, "mapping": {"namespace": str, "terms": {...}}}
    problems: list of strings describing what is wrong with the format (empty = OK)
    """
    text = _THINK.sub("", text or "")
    problems, sections = [], {}
    # headings inside ``` blocks are Turtle comments ("# SHACL shapes ..."), not section headings
    fenced = [m.span() for m in re.finditer(r"```.*?```", text, re.DOTALL)]
    heads = [h for h in (_SECTION if generation not in SPEC_GENERATIONS else _SECTION_SPEC).finditer(text)
             if not any(a < h.start() < b for a, b in fenced)]
    for i, h in enumerate(heads):
        end = heads[i + 1].start() if i + 1 < len(heads) else len(text)
        body = text[h.end():end]
        fence = _FENCE.search(body)
        sections[h.group(1).lower()] = (fence.group(1) if fence else body).strip()
    if not heads:  # fallback: fenced blocks in order
        blocks = _FENCE.findall(text)
        for name, block in zip(["ontology", "shacl" if generation not in SPEC_GENERATIONS else "spec", "mapping"], blocks):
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
    needed = ["ontology", "shacl" if generation not in SPEC_GENERATIONS else "spec"] + (["mapping"] if naming == "free" and need_mapping else [])
    for name in needed:
        if not sections.get(name):
            problems.append(f"Section ### {name.upper()} is missing or empty.")
    if generation in SPEC_GENERATIONS:   # methods 5 / 6: compile the SPEC; its problems are fed back like format problems
        import compile_spec
        sections["shacl"] = None
        if sections.get("spec"):
            info, spec_problems = compile_spec.process_reply(text, sections["spec"], sections.get("ontology") or "",
                                                             generation)
            if problems and not spec_problems:
                info["stage"] = "format"
            sections["shacl"], sections["spec_info"] = info["shacl"], info
            problems += spec_problems
        else:
            sections["spec_info"] = {"stage": "spec_format", "spec": None, "rules": [], "stats": None}

    keys = concept_keys(concepts)
    if naming == "free" and not need_mapping:
        sections["mapping"] = None
    elif naming == "fixed":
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


# ------------------------------------------------------------------ method 7: a second encoding ([gate] dual_encoding)

# One extra call per round that reaches the dual-encoding stage (dual_encoding.py). It sees ONLY the rules
# text and the LLM's own ontology, never its SHACL, and writes the rules a second time as SPARQL violation
# queries. Where the two encodings disagree on a world, at least one of them is wrong.
PROMPT_DUAL = """You are a knowledge engineer. Below are the rules of a book-assignment problem and an OWL
ontology for it. Write an independent check of the rules: SPARQL queries that find the
violations in an answer (an RDF graph in the ontology's vocabulary that assigns books to shelves).

## Rules
{rules}

## Ontology
```turtle
{ontology}
```

## What to write
- For each of these rules: {rule_list}. Write one query per bullet point (clause) of the rule.
  Write no queries for the other rules (a rule that only lists facts, such as a hierarchy, is
  used by the queries of the rules that refer to it).
- Also check the "Properties" part of the rules: for a property, whether it is required, has at
  most one value, has the right kind of value (a resource of the right class, a literal of the
  right datatype, a non-negative number) and only allowed values. Put these checks under the rule
  that uses the property (e.g. the capacity checks under Rule 4, the size checks under Rule 5),
  as extra clauses of that rule.
- Each query is either
    SELECT DISTINCT ?this WHERE {{ ... }}   one row per offending node (the book or shelf that
                                             breaks the clause), or
    ASK {{ ... }}                            true when the clause is broken.
  A query that finds nothing means the clause holds.
- Use only the ontology's terms, plus rdf:, rdfs:, xsd:. Declare every prefix in every query.
- The data is the answer plus the ontology, with rdf:type inferred from rdfs:domain and
  rdfs:range and nothing else: follow a hierarchy with a property path, do not rely on OWL reasoning.
- A missing optional value has the default meaning the rules state.
- The queries must work for any answer: do not refer to specific books, shelves or values that
  the rules do not name.

## Output format
Reply with exactly this section and nothing else:
### QUERIES
#### Rule {first}, clause 1
```sparql
PREFIX : <...>
SELECT DISTINCT ?this WHERE {{ ... }}
```
#### Rule {first}, clause 2
```sparql
...
```
(one block per clause of every rule listed above)"""


def build_dual_prompt(rules_text, ontology_text, rule_numbers):
    """(system, user) for the second encoding: rules text + the LLM's own ontology, never its SHACL."""
    system = PROMPT_DUAL.format(rules=rules_text.strip(), ontology=ontology_text.strip(),
                                rule_list=", ".join(f"Rule {n}" for n in rule_numbers), first=rule_numbers[0])
    return system, "Write the SPARQL violation queries for these rules."
