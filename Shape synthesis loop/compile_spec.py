"""Methods 5 and 6 of Loop 1: the LLM writes a compact SPEC, a deterministic compiler writes the SHACL.

[run] generation = "spec"            (method 5)  the reply has ### ONTOLOGY, ### SPEC (JSON: one entry per
                                                 property) and ### RULES (one SPARQL SELECT $this per rule
                                                 clause); the compiler writes SHACL Core shapes for the
                                                 properties and wraps every query in an sh:SPARQLConstraint
[run] generation = "spec_templates"  (method 6)  the same SPEC, but its "rules" list calls templates of a
                                                 small domain-generic library (TEMPLATES below); the escape
                                                 hatch {"template": "custom"} takes a SPARQL body as in method 5

The compiled SHACL is the only SHACL the gate, the level-3 audit and publishing see.

SPEC (JSON):
    {"properties": {
        "<property>": {"subject": "<Class>", "value": "<Class> or xsd:<type>",
                       "min": 0 | 1, "max": 1 | null, "oneOf": ["<Individual or literal>", ...],
                       "minInclusive": 0, "maxInclusive": 10, "default": "<Individual or literal>",
                       "rule": "4", "message": "..."}},
     "rules": [
        {"id": "7.2", "focus": "<Class>", "message": "...", "sparql": "SELECT $this WHERE {...}"},
        {"id": "4",   "focus": "<Class>", "template": "count_at_most", "params": {...}},     (method 6)
        {"id": "3",   "focus": "<Class>", "template": "custom", "message": "..."}]}           (method 6)

### RULES (method 5; method 6 only for "custom" rules), one block per clause:
    #### Rule 7, clause 2
    focus: <Class>
    message: <one sentence>
    ```sparql
    SELECT $this WHERE { ... }
    ```
A block and a SPEC "rules" entry with the same id are one rule (the block gives the query).

Names: a bare name (bookTopic) or ":bookTopic" is a term of the ontology's default namespace; a prefixed
name (ex:bookTopic, xsd:integer) uses the ontology's @prefix lines; <...> is a full IRI. This works the
same with fixed and free naming.

Compilation (one NodeShape per property entry and per rule, each marked with sh:description):
    min >= 1                 sh:minCount
    max                      sh:maxCount
    value = xsd:<type>       sh:datatype (+ sh:minInclusive / sh:maxInclusive)
    value = <Class>          sh:class + sh:nodeKind sh:IRI
    oneOf                    sh:in ( ... )
    rule "N" / "N.M"         sh:description "Rule N" / "Rule N, clause M"
    a rule                   sh:SPARQLConstraint with PREFIX lines for every ontology prefix (and rdf:,
                             rdfs:, xsd:, owl:), sh:message, sh:description "Rule N, clause M", targetClass

Static checks before compiling (each reported with the SPEC entry or rule id): min > max, a default
outside oneOf, an unknown class, property or individual, a value type that does not match the
property's rdfs:range (or a class for a datatype property and vice versa), unknown templates and
template parameters.
"""
import json
import re

GENERATIONS = ("spec", "spec_templates")

STANDARD_PREFIXES = {"rdf": "http://www.w3.org/1999/02/22-rdf-syntax-ns#",
                     "rdfs": "http://www.w3.org/2000/01/rdf-schema#",
                     "owl": "http://www.w3.org/2002/07/owl#",
                     "xsd": "http://www.w3.org/2001/XMLSchema#"}
XSD = STANDARD_PREFIXES["xsd"]
RDF_TYPE = STANDARD_PREFIXES["rdf"] + "type"
NUMERIC = {"integer", "nonNegativeInteger", "positiveInteger", "nonPositiveInteger", "negativeInteger", "int",
           "long", "short", "byte", "unsignedInt", "unsignedLong", "decimal", "double", "float"}


# ------------------------------------------------------------------ JSON Schema of the SPEC

SCALAR = ["string", "number", "boolean"]
PROPERTY_SCHEMA = {
    "type": "object", "required": ["subject", "value", "rule"], "additionalProperties": False,
    "properties": {
        "subject": {"type": ["string", "array"], "items": {"type": "string"}, "minItems": 1},
        "value": {"type": "string"},
        "min": {"type": "integer", "minimum": 0},
        "max": {"type": ["integer", "null"], "minimum": 0},
        "oneOf": {"type": "array", "items": {"type": SCALAR}, "minItems": 1},
        "minInclusive": {"type": "number"},
        "maxInclusive": {"type": "number"},
        "default": {"type": SCALAR},
        "rule": {"type": ["string", "integer"]},
        "message": {"type": "string"},
    },
}
RULE_SCHEMA = {
    "type": "object", "required": ["id"], "additionalProperties": False,
    "properties": {
        "id": {"type": ["string", "integer"]},
        "focus": {"type": "string"},
        "message": {"type": "string"},
        "sparql": {"type": "string"},
        "template": {"type": "string"},
        "params": {"type": "object"},
    },
}
SPEC_SCHEMA = {
    "type": "object", "required": ["properties"], "additionalProperties": False,
    "properties": {
        "properties": {"type": "object", "additionalProperties": PROPERTY_SCHEMA},
        "rules": {"type": "array", "items": RULE_SCHEMA},
    },
}

_JSON_TYPES = {"object": dict, "array": list, "string": str, "null": type(None)}


def _is_type(value, name):
    if name == "integer":
        return isinstance(value, int) and not isinstance(value, bool)
    if name == "number":
        return isinstance(value, (int, float)) and not isinstance(value, bool)
    if name == "boolean":
        return isinstance(value, bool)
    return isinstance(value, _JSON_TYPES[name])


def schema_errors(value, schema, path="SPEC"):
    """The subset of JSON Schema the SPEC uses (type, required, properties, additionalProperties, items,
    minItems, minimum, enum) -> list of readable errors with their JSON path."""
    errors = []
    types = schema.get("type")
    if types is not None:
        types = [types] if isinstance(types, str) else types
        if not any(_is_type(value, t) for t in types):
            got = "null" if value is None else type(value).__name__.replace("dict", "object").replace("list", "array") \
                .replace("str", "string").replace("bool", "boolean").replace("int", "integer").replace("float", "number")
            return [f"{path} must be {' or '.join(types)}, not {got} ({json.dumps(value)[:60]})"]
    if "enum" in schema and value not in schema["enum"]:
        errors.append(f"{path} must be one of {', '.join(map(json.dumps, schema['enum']))}")
    if "minimum" in schema and _is_type(value, "number") and value < schema["minimum"]:
        errors.append(f"{path} must be at least {schema['minimum']}")
    if isinstance(value, dict):
        for key in schema.get("required", []):
            if key not in value:
                errors.append(f"{path} has no \"{key}\"")
        props = schema.get("properties", {})
        extra = schema.get("additionalProperties", True)
        for key, item in value.items():
            if key in props:
                errors += schema_errors(item, props[key], f"{path}.{key}")
            elif extra is False:
                errors.append(f"{path} has the unknown key \"{key}\" (allowed: {', '.join(props)})")
            elif isinstance(extra, dict):
                errors += schema_errors(item, extra, f"{path}.{key}")
    if isinstance(value, list):
        if len(value) < schema.get("minItems", 0):
            errors.append(f"{path} must have at least {schema['minItems']} item(s)")
        if "items" in schema:
            for i, item in enumerate(value):
                errors += schema_errors(item, schema["items"], f"{path}[{i}]")
    return errors


def load_spec_json(text):
    """SPEC text -> (dict or None, problems). Tolerates // comments and trailing commas."""
    text = (text or "").strip()
    if not text:
        return None, ["Section ### SPEC is missing or empty: give the SPEC as one ```json block."]
    try:
        return json.loads(text), []
    except json.JSONDecodeError as first:
        relaxed = re.sub(r"(?m)^\s*//[^\n]*$", "", text)
        relaxed = re.sub(r",(\s*[}\]])", r"\1", relaxed)
        try:
            return json.loads(relaxed), []
        except json.JSONDecodeError:
            line = text.splitlines()[first.lineno - 1] if 0 < first.lineno <= len(text.splitlines()) else ""
            return None, [f"The SPEC is not valid JSON: {first.msg} at line {first.lineno}, column {first.colno}"
                          + (f" (`{line.strip()[:80]}`)" if line.strip() else "")
                          + ". Use double quotes for keys and strings, null instead of None, and no comments."]


# ------------------------------------------------------------------ rule ids and the RULES section

_RULE_ID = re.compile(r"^\s*(?:rule\s*)?(\d+)\s*(?:(?:\.|,\s*clause|clause)\s*(\d+))?\s*$", re.IGNORECASE)


def rule_id(raw):
    """"7.2" / "Rule 7, clause 2" / 7 -> (7, 2) / (7, None); None if it is not a rule id."""
    m = _RULE_ID.match(str(raw))
    return (int(m.group(1)), int(m.group(2)) if m.group(2) else None) if m else None


def rule_label(rid):
    return f"Rule {rid[0]}" + (f", clause {rid[1]}" if rid[1] is not None else "")


def rule_key(rid):
    return f"{rid[0]}" + (f".{rid[1]}" if rid[1] is not None else "")


_SECTION_HEAD = re.compile(r"^#{1,3}\s*(ONTOLOGY|SHACL|MAPPING|EXAMPLES|SPEC|RULES|TESTS|PLAN)\b[^\n]*$",
                           re.IGNORECASE | re.MULTILINE)
_BLOCK_HEAD = re.compile(r"^#{2,5}\s*Rule\s*(\d+)\s*(?:(?:,|\.)\s*(?:clause\s*)?(\d+)|clause\s*(\d+))?[^\n]*$",
                         re.IGNORECASE | re.MULTILINE)
_FENCE = re.compile(r"```[A-Za-z]*[^\S\n]*\n(.*?)```", re.DOTALL)


def rules_section(text):
    """The body of the ### RULES section ("" if there is none)."""
    text = re.sub(r"<think>.*?</think>", "", text or "", flags=re.DOTALL | re.IGNORECASE)
    heads = list(_SECTION_HEAD.finditer(text))
    for i, h in enumerate(heads):
        if h.group(1).upper() == "RULES":
            return text[h.end():heads[i + 1].start() if i + 1 < len(heads) else len(text)]
    return ""


def parse_rule_blocks(text):
    """-> ({"7.2": {"id": (7, 2), "focus", "message", "sparql"}}, problems) from the ### RULES section."""
    body = rules_section(text)
    heads = list(_BLOCK_HEAD.finditer(body))
    blocks, problems = {}, []
    for i, h in enumerate(heads):
        part = body[h.end():heads[i + 1].start() if i + 1 < len(heads) else len(body)]
        rid = (int(h.group(1)), int(h.group(2) or h.group(3)) if (h.group(2) or h.group(3)) else None)
        label = rule_label(rid)
        fence = _FENCE.search(part)
        head_text = part[:fence.start()] if fence else part
        fields = {k.lower(): v.strip() for k, v in re.findall(r"^\s*[-*]?\s*(focus|message)\s*:\s*(.+)$",
                                                              head_text, re.IGNORECASE | re.MULTILINE)}
        if not fence or not fence.group(1).strip():
            problems.append(f"RULES, {label}: no ```sparql block with the query.")
            continue
        if rule_key(rid) in blocks:
            problems.append(f"RULES: {label} appears twice; give every clause its own number.")
            continue
        blocks[rule_key(rid)] = {"id": rid, "focus": fields.get("focus"), "message": fields.get("message"),
                                 "sparql": fence.group(1).strip()}
    if "```" in body and not heads:
        problems.append("The ### RULES section has no blocks: start each one with a heading like "
                        "'#### Rule 7, clause 2', then 'focus: <class>', 'message: <text>' and a ```sparql block.")
    return blocks, problems


# ------------------------------------------------------------------ the ontology, as far as the compiler needs it

_PREFIX_DECL = re.compile(r"@?prefix\s+([A-Za-z][\w\-]*|)\s*:\s*<([^>]*)>", re.IGNORECASE)
_LOCAL_OK = re.compile(r"^[A-Za-z_][\w\-]*$")


class Ontology:
    """Prefixes, classes, properties (with domain, range and kind) and typed individuals of the LLM's ontology.

    graph is None when the ontology is not valid Turtle: then names are still resolved, but the checks
    against the ontology are skipped (the gate reports the syntax error)."""

    def __init__(self, text):
        from rdflib import Graph, URIRef
        self.prefixes = dict(STANDARD_PREFIXES)
        self.prefixes.update({p: iri for p, iri in _PREFIX_DECL.findall(text or "")})
        self.declared_prefixes = {p: iri for p, iri in _PREFIX_DECL.findall(text or "")}
        try:
            self.graph = Graph().parse(data=text or "", format="turtle")
        except Exception:
            self.graph = None
        self.ns = self.prefixes.get("") or self._guess_ns()
        self.classes, self.properties, self.individuals = set(), {}, {}
        if self.graph is None:
            return
        g, owl, rdfs = self.graph, STANDARD_PREFIXES["owl"], STANDARD_PREFIXES["rdfs"]
        self.classes |= {str(s) for s in g.subjects(URIRef(RDF_TYPE), URIRef(owl + "Class")) if isinstance(s, URIRef)}
        self.classes |= {str(s) for s in g.subjects(URIRef(RDF_TYPE), URIRef(rdfs + "Class")) if isinstance(s, URIRef)}
        for kind, iri in (("object", owl + "ObjectProperty"), ("datatype", owl + "DatatypeProperty"),
                          ("any", STANDARD_PREFIXES["rdf"] + "Property")):
            for s in g.subjects(URIRef(RDF_TYPE), URIRef(iri)):
                if isinstance(s, URIRef) and (str(s) not in self.properties or kind != "any"):
                    self.properties[str(s)] = {"kind": kind,
                                               "domain": str(g.value(s, URIRef(rdfs + "domain")) or "") or None,
                                               "range": str(g.value(s, URIRef(rdfs + "range")) or "") or None}
        for s, o in g.subject_objects(URIRef(RDF_TYPE)):
            if isinstance(s, URIRef) and str(o) in self.classes:
                self.individuals.setdefault(str(s), set()).add(str(o))

    def _guess_ns(self):
        own = [iri for p, iri in self.declared_prefixes.items() if iri not in STANDARD_PREFIXES.values()]
        return own[0] if own else ""

    def resolve(self, name):
        """Name as written in the SPEC -> (full IRI or None, problem or None)."""
        name = str(name).strip()
        if name.startswith("<") and name.endswith(">"):
            return name[1:-1], None
        if ":" in name and not name.startswith(":"):
            prefix, local = name.split(":", 1)
            if prefix in ("http", "https"):
                return name, None
            if prefix not in self.prefixes:
                return None, f"the prefix {prefix}: of {name} is not declared in your ontology"
            return self.prefixes[prefix] + local, None
        local = name[1:] if name.startswith(":") else name
        if not self.ns:
            return None, f"{name} has no prefix and your ontology declares no default namespace (@prefix : <...>)"
        return self.ns + local, None

    def render(self, iri):
        """Full IRI -> prefixed name if possible (the default prefix first), else <iri>."""
        order = sorted(self.prefixes.items(), key=lambda kv: (kv[0] != "", -len(kv[1])))
        for prefix, ns in order:
            if ns and iri.startswith(ns) and _LOCAL_OK.match(iri[len(ns):]) and \
                    (prefix in self.declared_prefixes or prefix in STANDARD_PREFIXES):
                return f"{prefix}:{iri[len(ns):]}"
        return f"<{iri}>"

    def short(self, iri):
        return self.render(iri)

    def turtle_prefixes(self):
        names = dict(STANDARD_PREFIXES, sh="http://www.w3.org/ns/shacl#")
        names.update(self.declared_prefixes)
        return "\n".join(f"@prefix {p}: <{iri}> ." for p, iri in names.items())

    def sparql_prefixes(self, query=""):
        """PREFIX lines for every ontology prefix (and rdf:, rdfs:, xsd:, owl:) the query does not declare itself."""
        own = {p for p, _ in re.findall(r"PREFIX\s+([\w\-]*):\s*<([^>]*)>", query, re.IGNORECASE)}
        names = dict(STANDARD_PREFIXES)
        names.update(self.declared_prefixes)
        return "\n".join(f"PREFIX {p}: <{iri}>" for p, iri in names.items() if p not in own)


# ------------------------------------------------------------------ values (individuals and literals)

def is_datatype(iri):
    return bool(iri) and iri.startswith(XSD)


def literal(raw, datatype=None):
    """A JSON value -> (Turtle/SPARQL literal, problem or None) for the given xsd datatype IRI."""
    dt = (datatype or "")[len(XSD):] if is_datatype(datatype) else None
    if dt == "boolean" or (dt is None and isinstance(raw, bool)):
        if isinstance(raw, bool):
            return ("true" if raw else "false"), None
        if str(raw).strip().lower() in ("true", "false"):
            return str(raw).strip().lower(), None
        return None, f"{json.dumps(raw)} is not a boolean (true or false)"
    if dt in NUMERIC or (dt is None and isinstance(raw, (int, float))):
        try:
            number = float(raw) if not isinstance(raw, (int, float)) else raw
        except (TypeError, ValueError):
            return None, f"{json.dumps(raw)} is not a number"
        if dt in (None, "integer") and float(number).is_integer():
            return str(int(number)), None
        if dt in NUMERIC - {"decimal", "double", "float"} and not float(number).is_integer():
            return None, f"{json.dumps(raw)} is not an integer"
        return f'"{raw}"^^<{datatype or XSD + "decimal"}>', None
    text = str(raw).replace("\\", "\\\\").replace('"', '\\"')
    if dt in (None, "string"):
        return f'"{text}"', None
    return f'"{text}"^^<{datatype}>', None


def value_term(onto, raw, datatype=None):
    """A value of a property: a literal if the property's values are literals (datatype given, or a JSON
    boolean / number), else an individual of the ontology. -> (rendered term, iri or None, problem)."""
    if datatype or isinstance(raw, (bool, int, float)):
        text, problem = literal(raw, datatype)
        return text, None, problem
    iri, problem = onto.resolve(raw)
    return (onto.render(iri) if iri else None), iri, problem


# ------------------------------------------------------------------ property paths (templates)

_PATH_TOKEN = re.compile(r"\s*(\^|/|\||\(|\)|[*+?]|<[^>]*>|[^\s/|^*+?()]+)")


def render_path(onto, path, problems, where):
    """A property path written with SPEC names (e.g. "^storedOn", "partOf*", "a/b") -> SPARQL path text.
    Every name must be a property of the ontology."""
    out, pos, text = [], 0, str(path).strip()
    if not text:
        problems.append(f"{where}: the path is empty")
        return "<>"
    while pos < len(text):
        m = _PATH_TOKEN.match(text, pos)
        if not m or not m.group(1):
            break
        tok, pos = m.group(1), m.end()
        if tok in "^/|()*+?":
            out.append(tok)
            continue
        iri, problem = onto.resolve(tok)
        if problem:
            problems.append(f"{where}: {problem}")
            out.append("<>")
            continue
        if onto.graph is not None and iri not in onto.properties:
            problems.append(f"{where}: {tok} is not a property of your ontology")
        out.append(onto.render(iri))
    return "".join(f" {t} " if t in "/|" else t for t in out).strip()


def single_property(onto, name, problems, where):
    """A parameter that must be one property -> (rendered name, iri)."""
    iri, problem = onto.resolve(name)
    if problem:
        problems.append(f"{where}: {problem}")
        return "<>", None
    if onto.graph is not None and iri not in onto.properties:
        problems.append(f"{where}: {name} is not a property of your ontology")
    return onto.render(iri), iri


# ------------------------------------------------------------------ the template library (method 6)
# Domain-generic graph patterns. Every template gets the focus class (the nodes the shape checks, $this)
# and its parameters (names of the ontology, property paths written with those names, values, numbers).
# Each returns the body of SELECT $this ... WHERE { ... } with one row per violation.

def _effective(subject, prop, value, default, var):
    """SPARQL condition "subject has prop = value", where a missing prop counts as `default`."""
    has = f"EXISTS {{ {subject} {prop} {value} }}"
    if default is not None and default == value:
        return f"({has} || NOT EXISTS {{ {subject} {prop} {var} }})"
    return has


def t_count_at_most(p):
    limit = (f"OPTIONAL {{ $this {p['limit']} ?given }}\n    BIND (COALESCE(?given, {p['default']}) AS ?limit)"
             if p.get("default") is not None else f"$this {p['limit']} ?limit .")
    return (f"SELECT $this ?count ?limit WHERE {{\n"
            f"    {{ SELECT $this (COUNT(DISTINCT ?member) AS ?count) WHERE {{ ?member {p['path']} $this . }} GROUP BY $this }}\n"
            f"    {limit}\n"
            f"    FILTER (?count > ?limit)\n}}")


def t_if_then_via(p):
    cond = _effective("$this", p["if_property"], p["if_value"], p.get("if_default"), "?anyIfValue")
    then = _effective("?other", p["then_property"], p["then_value"], p.get("then_default"), "?anyThenValue")
    return (f"SELECT $this ?other WHERE {{\n"
            f"    $this {p['path']} ?other .\n"
            f"    FILTER ({cond})\n"
            f"    FILTER (!({then}))\n}}")


def t_group_same_target(p):
    return (f"SELECT $this ?other ?target ?otherTarget WHERE {{\n"
            f"    $this {p['group']} ?group .\n"
            f"    ?other {p['group']} ?group .\n"
            f"    $this {p['target']} ?target .\n"
            f"    ?other {p['target']} ?otherTarget .\n"
            f"    FILTER (?target != ?otherTarget)\n}}")


def t_homogeneous_target(p):
    return (f"SELECT $this ?without WHERE {{\n"
            f"    ?with {p['member']} $this .\n"
            f"    ?with {p['property']} ?anyValue .\n"
            f"    ?without {p['member']} $this .\n"
            f"    FILTER NOT EXISTS {{ ?without {p['property']} ?someValue . }}\n}}")


def t_compatible_via_hierarchy(p):
    if p.get("hierarchy"):
        common = (f"FILTER NOT EXISTS {{\n        ?value1 {p['hierarchy']}* ?ancestor .\n"
                  f"        ?value2 {p['hierarchy']}* ?ancestor .\n    }}")
    else:
        common = "FILTER (?value1 != ?value2)"
    return (f"SELECT $this ?member1 ?member2 WHERE {{\n"
            f"    ?member1 {p['member']} $this ; {p['value']} ?value1 .\n"
            f"    ?member2 {p['member']} $this ; {p['value']} ?value2 .\n"
            f"    FILTER (STR(?member1) < STR(?member2))\n"
            f"    {common}\n}}")


# parameter kinds: "path" (property path), "property" (one property), "value" (individual or literal of
# the property named by `of`), "number"
TEMPLATES = {
    "count_at_most": {
        "doc": "The number of nodes linked to the focus node via `path` (?member path $this) is at most the "
               "focus node's numeric `limit` property. A focus node without `limit` uses `default`; without a "
               "default it is not checked.",
        "params": {"path": ("path", True, "path from a counted node to the focus node"),
                   "limit": ("property", True, "numeric property of the focus node: the maximum"),
                   "default": ("number", False, "maximum when the focus node has no `limit`")},
        "message": "{$this} has {?count} linked nodes, more than its limit {?limit}.",
        "build": t_count_at_most,
    },
    "if_then_via": {
        "doc": "If the focus node has `if_property` = `if_value`, then every node reached via `path` must have "
               "`then_property` = `then_value`. A missing value counts as `if_default` / `then_default` "
               "(default: the SPEC \"default\" of that property; without one a missing value is just missing).",
        "params": {"if_property": ("property", True, "property of the focus node"),
                   "if_value": ("value:if_property", True, "value that triggers the rule"),
                   "if_default": ("value:if_property", False, "value a missing if_property means"),
                   "path": ("path", True, "path from the focus node to the other node"),
                   "then_property": ("property", True, "property of the other node"),
                   "then_value": ("value:then_property", True, "value the other node must have"),
                   "then_default": ("value:then_property", False, "value a missing then_property means")},
        "message": "{$this} requires {?other} to have the required value.",
        "build": t_if_then_via,
    },
    "group_same_target": {
        "doc": "All focus nodes that share a value of `group` must reach the same node via `target`.",
        "params": {"group": ("path", True, "path from the focus node to its group"),
                   "target": ("path", True, "path from the focus node to its target")},
        "message": "{$this} and {?other} share a group but reach different targets ({?target}, {?otherTarget}).",
        "build": t_group_same_target,
    },
    "homogeneous_target": {
        "doc": "If one member of the focus node (?member member $this) has `property`, every member of the "
               "focus node must have `property`.",
        "params": {"member": ("path", True, "path from a member to the focus node"),
                   "property": ("property", True, "property all members must have once one has it")},
        "message": "{$this} holds a member with the property and member {?without} without it.",
        "build": t_homogeneous_target,
    },
    "compatible_via_hierarchy": {
        "doc": "All members of the focus node (?member member $this) must have `value`s that share an ancestor "
               "under `hierarchy` (a value is its own ancestor; the hierarchy is followed with hierarchy*). "
               "Without `hierarchy` the values must be equal.",
        "params": {"member": ("path", True, "path from a member to the focus node"),
                   "value": ("path", True, "path from a member to its category"),
                   "hierarchy": ("property", False, "property from a category to its parent category")},
        "message": "{$this} holds {?member1} and {?member2}, whose values share no ancestor.",
        "build": t_compatible_via_hierarchy,
    },
}


def template_catalogue():
    """The template library as prompt text (method 6)."""
    out = []
    for name, t in TEMPLATES.items():
        params = ", ".join(f"\"{p}\"{'' if req else ' (optional)'}: {doc}" for p, (_, req, doc) in t["params"].items())
        out.append(f"- \"{name}\": {t['doc']}\n  params: {params}")
    out.append("- \"custom\": the escape hatch for a clause no template fits: give \"message\" and write the query "
               "in the ### RULES section under the same id (or as \"sparql\" in the entry).")
    return "\n".join(out)


# ------------------------------------------------------------------ checks and compilation

def _esc(text):
    return str(text).replace("\\", "\\\\").replace('"', '\\"').replace("\n", " ")


def _long(text):
    return str(text).replace("\\", "\\\\").replace('"', '\\"')


def _shape_name(onto, local):
    local = re.sub(r"[^A-Za-z0-9_]", "_", local)
    return onto.render(onto.ns + local) if onto.ns else f"<urn:spec:{local}>"


def _check_class(onto, name, where, problems):
    iri, problem = onto.resolve(name)
    if problem:
        problems.append(f"{where}: {problem}")
        return None
    if onto.graph is not None and iri not in onto.classes:
        problems.append(f"{where}: {name} is not a class of your ontology (declare it as owl:Class)")
    return iri


def compile_properties(spec, onto, problems):
    """SPEC "properties" -> list of (rule number, Turtle text) and the property defaults {iri: raw default}."""
    shapes, defaults, kinds = [], {}, {}
    for name, entry in (spec.get("properties") or {}).items():
        where = f"SPEC properties.{name}"
        piri, problem = onto.resolve(name)
        if problem:
            problems.append(f"{where}: {problem}")
            continue
        info = onto.properties.get(piri)
        if onto.graph is not None and info is None:
            problems.append(f"{where}: {name} is not a property of your ontology (declare it as owl:ObjectProperty "
                            f"or owl:DatatypeProperty)")
        rid = rule_id(entry.get("rule", ""))
        if rid is None:
            problems.append(f"{where}.rule: {json.dumps(entry.get('rule'))} is not a rule number (write e.g. \"4\" or \"7.2\")")
            continue
        subjects = entry["subject"] if isinstance(entry["subject"], list) else [entry["subject"]]
        subject_iris = [_check_class(onto, s, f"{where}.subject", problems) for s in subjects]
        if info and info.get("domain") and any(s and s != info["domain"] for s in subject_iris):
            problems.append(f"{where}.subject: {', '.join(subjects)} does not match the rdfs:domain "
                            f"{onto.short(info['domain'])} of {name} in your ontology")
        viri, problem = onto.resolve(entry["value"])
        if problem:
            problems.append(f"{where}.value: {problem}")
            continue
        literal_value = is_datatype(viri)
        if not literal_value and onto.graph is not None and viri not in onto.classes:
            problems.append(f"{where}.value: {entry['value']} is neither an xsd datatype nor a class of your ontology")
        if info:
            if info.get("range") and info["range"] != viri:
                problems.append(f"{where}.value: {entry['value']} does not match the rdfs:range "
                                f"{onto.short(info['range'])} of {name} in your ontology")
            if info["kind"] == "object" and literal_value:
                problems.append(f"{where}.value: {name} is an owl:ObjectProperty, but the value is the datatype "
                                f"{entry['value']}")
            if info["kind"] == "datatype" and not literal_value:
                problems.append(f"{where}.value: {name} is an owl:DatatypeProperty, but the value is the class "
                                f"{entry['value']}")
        kinds[piri] = viri
        lo, hi = entry.get("min", 0), entry.get("max")
        if hi is not None and lo > hi:
            problems.append(f"{where}: min {lo} is greater than max {hi}")
        if (entry.get("minInclusive") is not None or entry.get("maxInclusive") is not None) and \
                not (literal_value and viri[len(XSD):] in NUMERIC):
            problems.append(f"{where}: minInclusive / maxInclusive need a numeric xsd value type, not {entry['value']}")
        allowed = []
        for i, raw in enumerate(entry.get("oneOf") or []):
            text, iri, problem = value_term(onto, raw, viri if literal_value else None)
            if problem:
                problems.append(f"{where}.oneOf[{i}]: {problem}")
                continue
            if iri and onto.graph is not None:
                if iri not in onto.individuals:
                    problems.append(f"{where}.oneOf[{i}]: {raw} is not an individual of your ontology "
                                    f"(declare it with rdf:type {entry['value']})")
                elif viri not in onto.individuals[iri]:
                    problems.append(f"{where}.oneOf[{i}]: {raw} is not declared as a {entry['value']} in your ontology")
            allowed.append(text)
        if "default" in entry:
            text, _, problem = value_term(onto, entry["default"], viri if literal_value else None)
            if problem:
                problems.append(f"{where}.default: {problem}")
            elif allowed and text not in allowed:
                problems.append(f"{where}.default: {json.dumps(entry['default'])} is not one of the oneOf values")
            defaults[piri] = entry["default"]

        label = rule_label(rid)
        path, msg_base = onto.render(piri), entry.get("message")
        targets = ", ".join(onto.render(s) for s in subject_iris if s) or "<>"
        cls = " / ".join(subjects)
        parts = []

        def prop(body, message):
            parts.append(f"    sh:property [\n        sh:path {path} ;\n        {body} ;\n"
                         f"        sh:description \"{label}\" ;\n"
                         f"        sh:message \"{_esc(msg_base or message)} ({label}, SPEC {name})\" ;\n    ]")

        if lo and lo > 0:
            prop(f"sh:minCount {lo}", f"Every {cls} must have {'a value' if lo == 1 else f'at least {lo} values'} for {name}.")
        if hi is not None:
            prop(f"sh:maxCount {hi}", f"A {cls} has at most {hi} value(s) for {name}.")
        if literal_value:
            body = f"sh:datatype {onto.render(viri)}"
            for key in ("minInclusive", "maxInclusive"):
                if entry.get(key) is not None:
                    body += f" ;\n        sh:{key} {literal(entry[key], viri)[0] or entry[key]}"
            prop(body, f"The value of {name} must be a literal of type {entry['value']}"
                       + (f" and at least {entry['minInclusive']}" if entry.get("minInclusive") is not None else "") + ".")
        else:
            prop(f"sh:class {onto.render(viri)} ;\n        sh:nodeKind sh:IRI",
                 f"The value of {name} must be a {entry['value']} (an IRI, not a literal).")
        if allowed:
            prop(f"sh:in ( {' '.join(allowed)} )",
                 f"The value of {name} must be one of {', '.join(map(str, entry['oneOf']))}.")
        comment = f"# from SPEC properties.{name}" + (f" (default when missing: {entry['default']})"
                                                      if "default" in entry else "")
        shapes.append((rid[0], f"{comment}\n{_shape_name(onto, 'Spec_' + str(name).split(':')[-1] + '_Shape')}\n"
                               f"    a sh:NodeShape ;\n    sh:targetClass {targets} ;\n"
                               f"    sh:description \"{label}\" ;\n" + " ;\n".join(parts) + " ."))
    return shapes, defaults, kinds


def _template_params(onto, rule, template, defaults, kinds, problems, where):
    """Check and render the parameters of a template call."""
    raw = rule.get("params") or {}
    spec_params = TEMPLATES[template]["params"]
    for key in raw:
        if key not in spec_params:
            problems.append(f"{where}.params: unknown parameter \"{key}\" for template {template} "
                            f"(allowed: {', '.join(spec_params)})")
    out, iris = {}, {}
    for key, (kind, required, _) in spec_params.items():
        if key not in raw or raw[key] in (None, ""):
            if required:
                problems.append(f"{where}.params: template {template} needs \"{key}\"")
            continue
        if kind == "path":
            out[key] = render_path(onto, raw[key], problems, f"{where}.params.{key}")
        elif kind == "property":
            out[key], iris[key] = single_property(onto, raw[key], problems, f"{where}.params.{key}")
        elif kind == "number":
            if isinstance(raw[key], bool) or not isinstance(raw[key], (int, float)):
                problems.append(f"{where}.params.{key}: must be a number, not {json.dumps(raw[key])}")
            else:
                out[key] = literal(raw[key])[0]
    for key, (kind, _, _) in spec_params.items():   # values: typed by the property they belong to
        if not kind.startswith("value:"):
            continue
        owner = iris.get(kind.split(":", 1)[1])
        info = onto.properties.get(owner) if owner else None
        datatype = kinds.get(owner) if is_datatype(kinds.get(owner)) else \
            (info["range"] if info and is_datatype(info.get("range")) else None)
        value = raw.get(key)
        if value in (None, "") and key.endswith("_default") and owner in defaults:
            value = defaults[owner]   # the SPEC default of that property
        if value in (None, ""):
            continue
        text, iri, problem = value_term(onto, value, datatype)
        if problem:
            problems.append(f"{where}.params.{key}: {problem}")
            continue
        if iri and onto.graph is not None and iri not in onto.individuals:
            problems.append(f"{where}.params.{key}: {value} is not an individual of your ontology")
        out[key] = text
    return out


def compile_rules(spec, blocks, onto, generation, defaults, kinds, problems):
    """SPEC "rules" + RULES blocks -> list of (rule number, Turtle text), and the rule records."""
    entries, seen = [], {}
    for i, rule in enumerate(spec.get("rules") or []):
        where = f"SPEC rules[{i}]"
        rid = rule_id(rule.get("id", ""))
        if rid is None:
            problems.append(f"{where}.id: {json.dumps(rule.get('id'))} is not a rule id (write e.g. \"7.2\" for Rule 7, clause 2)")
            continue
        key = rule_key(rid)
        if key in seen:
            problems.append(f"{where}.id: the id {key} is used twice; give every clause its own id")
            continue
        seen[key] = True
        entries.append(dict(rule, _id=rid, _where=f"SPEC rules ({key})"))
    for key, block in blocks.items():   # RULES blocks: the query of a SPEC entry, or a rule of their own
        match = next((e for e in entries if rule_key(e["_id"]) == key), None)
        if match is not None:
            if match.get("template") not in (None, "", "custom"):
                problems.append(f"RULES, {rule_label(block['id'])}: SPEC rule {key} uses the template "
                                f"{match['template']}, so it takes no query; remove the block or make it \"custom\"")
                continue
            match.setdefault("sparql", block["sparql"])
            match.setdefault("focus", block["focus"])
            match.setdefault("message", block["message"])
            match["template"] = match.get("template") or ("custom" if generation == "spec_templates" else None)
        else:
            entries.append({"id": key, "focus": block["focus"], "message": block["message"], "sparql": block["sparql"],
                            "template": "custom" if generation == "spec_templates" else None,
                            "_id": block["id"], "_where": f"RULES, {rule_label(block['id'])}"})

    shapes, records = [], []
    for e in entries:
        where, rid = e["_where"], e["_id"]
        label = rule_label(rid)
        template = e.get("template") or None
        if generation == "spec_templates" and template is None and e.get("sparql"):
            template = "custom"   # a query without a template is the escape hatch
        if generation == "spec" and template not in (None, "custom"):
            problems.append(f"{where}: templates are not available in this mode; write the query in ### RULES")
            continue
        if generation == "spec_templates" and template is None:
            problems.append(f"{where}: give \"template\" (one of {', '.join(TEMPLATES)} or \"custom\")")
            continue
        if template not in (None, "custom") and template not in TEMPLATES:
            problems.append(f"{where}: unknown template \"{template}\" (use one of {', '.join(TEMPLATES)} or \"custom\")")
            continue
        if not e.get("focus"):
            problems.append(f"{where}: no focus class (\"focus\": the class of the nodes the clause checks, $this)")
            continue
        focus = _check_class(onto, e["focus"], f"{where}.focus", problems)
        if template in (None, "custom"):
            if e.get("params"):
                problems.append(f"{where}: \"params\" belong to a template call; a query rule has none")
            body = (e.get("sparql") or "").strip()
            if not body:
                problems.append(f"{where}: no query (write it in ### RULES under '#### {label}')")
                continue
            if re.match(r"^\s*\{", body):
                body = "SELECT $this WHERE " + body
            elif re.match(r"^\s*WHERE\b", body, re.IGNORECASE):
                body = "SELECT $this " + body
            if "$this" not in body:
                problems.append(f"{where}: the query never uses $this, the {e['focus']} being checked "
                                f"(write SELECT $this WHERE {{ ... $this ... }})")
            message = e.get("message") or f"{label} is violated."
            source = f"# from {where} (query)" if template is None else f"# from {where} (template custom)"
        else:
            params = _template_params(onto, e, template, {**defaults}, kinds, problems, where)
            if any(k not in params for k, (_, req, _) in TEMPLATES[template]["params"].items() if req):
                continue
            body = TEMPLATES[template]["build"](params)
            message = e.get("message") or TEMPLATES[template]["message"]
            source = f"# from {where} (template {template}: {json.dumps(e.get('params') or {})})"
        query = onto.sparql_prefixes(body) + "\n" + body
        shapes.append((rid[0], f"{source}\n{_shape_name(onto, 'Rule_' + rule_key(rid).replace('.', '_') + '_Shape')}\n"
                               f"    a sh:NodeShape ;\n    sh:targetClass {onto.render(focus) if focus else '<>'} ;\n"
                               f"    sh:description \"{label}\" ;\n    sh:sparql [\n        a sh:SPARQLConstraint ;\n"
                               f"        sh:description \"{label}\" ;\n"
                               f"        sh:message \"{_esc(message)} ({label})\" ;\n"
                               f"        sh:select \"\"\"\n{_long(query)}\n\"\"\" ;\n    ] ."))
        records.append({"id": rule_key(rid), "focus": e.get("focus"), "template": template or "query",
                        "params": e.get("params"), "message": e.get("message"), "sparql": e.get("sparql")})
    return shapes, records


def compile_spec(spec, blocks, ontology_text, generation="spec"):
    """-> (SHACL Turtle text or None, rule records, problems). Problems are static spec problems; with any of
    them nothing is compiled. The SPEC must already have passed SPEC_SCHEMA."""
    onto = Ontology(ontology_text)
    problems = []
    prop_shapes, defaults, kinds = compile_properties(spec, onto, problems)
    rule_shapes, records = compile_rules(spec, blocks, onto, generation, defaults, kinds, problems)
    if problems:
        return None, records, problems
    shapes = sorted(prop_shapes + rule_shapes, key=lambda s: s[0])
    header = (f"# SHACL compiled from the SPEC by compile_spec.py (generation = \"{generation}\").\n"
              "# Do not edit: fix the SPEC entries and rule queries named in the comments instead.\n")
    text = header + onto.turtle_prefixes() + "\n\n" + "\n\n".join(s for _, s in shapes) + "\n"
    try:   # the compiler's own output must be valid Turtle; a stray character in a query can still break it
        from rdflib import Graph
        Graph().parse(data=text, format="turtle")
    except Exception as e:
        return None, records, ["The SHACL compiled from your SPEC is not valid Turtle "
                               f"({' '.join(str(e).split())[:200]}). Check the messages and queries for unusual "
                               "characters such as triple quotes."]
    return text, records, []


# ------------------------------------------------------------------ the whole reply

def process_reply(text, spec_text, ontology_text, generation):
    """The SPEC part of a reply -> {"shacl", "spec", "rules", "stats", "stage"}, problems.

    stage: None (compiled), "spec_format" (JSON / schema / RULES layout) or "spec_check" (static checks).
    """
    out = {"shacl": None, "spec": None, "rules": [], "stats": None, "stage": None}
    spec, problems = load_spec_json(spec_text)
    if spec is not None:
        problems += schema_errors(spec, SPEC_SCHEMA)
    blocks, block_problems = parse_rule_blocks(text)
    problems += block_problems
    out["spec"], out["blocks"] = spec, {k: {**b, "id": rule_key(b["id"])} for k, b in blocks.items()}
    if problems:
        out["stage"] = "spec_format"
        return out, problems
    shacl, records, problems = compile_spec(spec, blocks, ontology_text, generation)
    out["rules"] = records
    custom = sum(r["template"] in ("custom", "query") for r in records)
    out["stats"] = {"properties": len(spec.get("properties") or {}), "rules": len(records),
                    "custom_rules": custom if generation == "spec_templates" else None,
                    "templates": {t: sum(r["template"] == t for r in records) for t in TEMPLATES
                                  if any(r["template"] == t for r in records)}}
    if problems:
        out["stage"] = "spec_check"
        return out, problems
    out["shacl"] = shacl
    return out, []


def format_problems(problems, stage):
    """Feedback text for SPEC problems (the gate did not run)."""
    head = ("Your SPEC could not be read:" if stage == "spec_format"
            else "Your SPEC does not fit your ontology, so no SHACL was compiled:")
    return (head + "\n" + "\n".join(f"- {p}" for p in problems) +
            "\nFix these entries and reply again with all sections (ONTOLOGY, SPEC, RULES, ...), complete and in "
            "exactly the requested format.")


def _failing_rule_numbers(report):
    nums = set()
    for key, v in (report.get("verdicts") or {}).items():
        verdict = v if isinstance(v, str) else v.get("verdict")
        if verdict != "OK" and re.match(r"^R\d+$", str(key)):
            nums.add(int(key[1:]))
    for key in report.get("uncovered_rules") or []:
        if re.match(r"^R\d+$", str(key)):
            nums.add(int(key[1:]))
    for item in (report.get("sparql_syntax") or []) + (report.get("sparql_focus") or []):
        m = re.search(r"Rule_(\d+)", str(item.get("shape", "")))
        if m:
            nums.add(int(m.group(1)))
    for p in report.get("problems") or []:   # self gate
        nums |= {int(n) for n in re.findall(r"Rule\s*(\d+)", str(p))}
    return sorted(nums)


def feedback_note(info, report):
    """Text added to the gate feedback: the SHACL was compiled, and the SPEC entries of the failing rules."""
    spec = (info or {}).get("spec") or {}
    nums = _failing_rule_numbers(report or {})
    lines = ["Note: your SHACL is compiled from your SPEC (and RULES) by a fixed compiler. The shape names say where "
             "each shape comes from (Spec_<property>_Shape = SPEC properties.<property>, Rule_7_2_Shape = rule id "
             "7.2). Fix the SPEC entries and rule queries, not the compiled SHACL."]
    if report.get("failed_stage") in ("coverage", "rule_coverage"):
        lines.append("A rule without a shape needs a SPEC property entry with \"rule\": \"<n>\" or a rule clause "
                     "with id \"<n>\" or \"<n>.<clause>\".")
    if nums:
        entries = []
        for name, entry in (spec.get("properties") or {}).items():
            rid = rule_id(entry.get("rule", ""))
            if rid and rid[0] in nums:
                entries.append(f"  properties.{name}: {json.dumps(entry)}")
        for r in (info or {}).get("rules") or []:
            rid = rule_id(r["id"])
            if rid and rid[0] in nums:
                if r["template"] in ("query", "custom"):
                    q = " ".join(str(r.get("sparql") or "").split())
                    entries.append(f"  rule {r['id']} ({r['template']}, focus {r['focus']}): {q[:400]}")
                else:
                    entries.append(f"  rule {r['id']} (template {r['template']}, focus {r['focus']}): "
                                   f"{json.dumps(r.get('params') or {})}")
        if entries:
            lines.append("Your SPEC entries for " + ", ".join(f"Rule {n}" for n in nums) + ":\n" + "\n".join(entries))
        else:
            lines.append("Your SPEC has no entry for " + ", ".join(f"Rule {n}" for n in nums) + ".")
    return "\n".join(lines)
