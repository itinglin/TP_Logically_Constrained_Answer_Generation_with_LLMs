"""Offline tests for methods 5 and 6 of Loop 1 ([run] generation = "spec" / "spec_templates"):
the LLM writes a JSON SPEC (+ rule queries or template calls) and compile_spec.py writes the SHACL."""

import json
import re
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
SHAPES = ROOT / "Shape synthesis loop"
sys.path.insert(0, str(SHAPES))

import compile_spec  # noqa: E402
import shape_loop  # noqa: E402
from prompts import build_prompt, parse_reply  # noqa: E402
from run_gate import ShaclValidator  # noqa: E402
from test_component_ablation import FakeLLM  # noqa: E402
from test_self_gate_and_mapping import INVALID, VALID, example_section  # noqa: E402

HARD_ONTO = SHAPES / "Loop1_output" / "maki-chat" / "Hard" / "Ontology.ttl"
EASY_ONTO = SHAPES / "Loop1_output" / "maki-chat" / "Easy" / "Ontology.ttl"
FREE_EASY = SHAPES / "Loop1_output" / "maki-chat" / "free-mapping" / "Easy"
PREFIXES = ("@prefix : <http://example.org/bookshelf#> .\n"
            "@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .\n")

HARD_PROPERTIES = {
    "bookTopic": {"subject": "Book", "value": "Topic", "min": 1, "max": 1, "rule": "1"},
    "storedOn": {"subject": "Book", "value": "Shelf", "min": 1, "max": 1, "rule": "2"},
    "capacity": {"subject": "Shelf", "value": "xsd:integer", "min": 1, "max": 1, "minInclusive": 0, "rule": "4"},
    "bookSize": {"subject": "Book", "value": "BookSize", "max": 1, "oneOf": ["Normal", "Large"],
                 "default": "Normal", "rule": "5"},
    "shelfSize": {"subject": "Shelf", "value": "ShelfSize", "max": 1, "oneOf": ["Normal", "Oversized"], "rule": "5"},
    "isRare": {"subject": "Book", "value": "xsd:boolean", "max": 1, "default": False, "rule": "6"},
    "collection": {"subject": "Shelf", "value": "Collection", "max": 1, "oneOf": ["General", "Special"], "rule": "6"},
    "series": {"subject": "Book", "value": "Series", "max": 1, "rule": "7"},
}
HARD_TEMPLATE_RULES = [
    {"id": "3", "focus": "Shelf", "template": "compatible_via_hierarchy",
     "params": {"member": "storedOn", "value": "bookTopic", "hierarchy": "ParentTopic"}},
    {"id": "4", "focus": "Shelf", "template": "count_at_most", "params": {"path": "storedOn", "limit": "capacity"}},
    {"id": "5", "focus": "Book", "template": "if_then_via",
     "params": {"if_property": "bookSize", "if_value": "Large", "path": "storedOn",
                "then_property": "shelfSize", "then_value": "Oversized"}},
    {"id": "6", "focus": "Book", "template": "if_then_via",
     "params": {"if_property": "isRare", "if_value": True, "path": "storedOn",
                "then_property": "collection", "then_value": "Special"}},
    {"id": "7.1", "focus": "Book", "template": "group_same_target", "params": {"group": "series", "target": "storedOn"}},
    {"id": "7.2", "focus": "Shelf", "template": "homogeneous_target", "params": {"member": "storedOn", "property": "series"}},
]
COUNT_QUERY = """SELECT $this WHERE {
    { SELECT $this (COUNT(?b) AS ?n) WHERE { ?b :storedOn $this } GROUP BY $this }
    $this :capacity ?cap .
    FILTER (?n > ?cap)
}"""
SAME_TOPIC_QUERY = """SELECT $this WHERE {
    ?b1 :storedOn $this ; :bookTopic ?t1 .
    ?b2 :storedOn $this ; :bookTopic ?t2 .
    FILTER (?t1 != ?t2)
}"""
BASE = """:S1 a :Shelf ; :capacity 2 ; :shelfSize :Oversized ; :collection :Special .
:B1 a :Book ; :bookTopic :Genetics ; :storedOn :S1 .
:Genetics a :Topic ; :ParentTopic :Biology .
:Biology a :Topic .
"""


def compile_ok(spec, onto=HARD_ONTO, generation="spec_templates", blocks=None):
    shacl, _, problems = compile_spec.compile_spec(spec, blocks or {}, onto.read_text(encoding="utf-8"), generation)
    assert not problems, problems
    return shacl


def conforms(shacl, data, onto=HARD_ONTO):
    ok, sigs, _ = ShaclValidator(shacl, str(onto), "light")(PREFIXES + data)
    assert ok is not None, sigs
    return ok


def block(rule, focus, query, message="violation"):
    return f"#### Rule {rule}\nfocus: {focus}\nmessage: {message}\n```sparql\n{query}\n```\n"


def check_problems(spec, generation="spec_templates", onto=HARD_ONTO, blocks=None):
    _, _, problems = compile_spec.compile_spec(spec, blocks or {}, onto.read_text(encoding="utf-8"), generation)
    return problems


# ------------------------------------------------------------------ SHACL Core from the properties

@pytest.fixture(scope="module")
def hard_shacl():
    return compile_ok({"properties": HARD_PROPERTIES, "rules": HARD_TEMPLATE_RULES})


def test_compiled_shacl_marks_every_shape_with_its_rule(hard_shacl):
    for n in (1, 2, 3, 4, 5, 6, 7):
        assert re.search(rf'sh:description "Rule {n}\b', hard_shacl)
    assert 'sh:description "Rule 7, clause 2"' in hard_shacl
    assert "sh:nodeKind sh:IRI" in hard_shacl and "sh:in ( :Normal :Large )" in hard_shacl
    assert "PREFIX : <http://example.org/bookshelf#>" in hard_shacl


def test_valid_answer_is_accepted(hard_shacl):
    assert conforms(hard_shacl, BASE)


@pytest.mark.parametrize("name,data", [
    ("topic is a literal", BASE.replace(":bookTopic :Genetics", ':bookTopic "Genetics"')),
    ("shelf is a literal", BASE.replace(":storedOn :S1", ':storedOn "S1"')),
    ("capacity is a string", BASE.replace(":capacity 2", ':capacity "2"')),
    ("negative capacity", BASE.replace(":capacity 2", ":capacity -1")),
    ("missing capacity", BASE.replace(":capacity 2 ;", "")),
    ("two topics", BASE.replace(":bookTopic :Genetics", ":bookTopic :Genetics, :Biology")),
    ("size out of set", BASE.replace(":shelfSize :Oversized", ":shelfSize :Large")),
    ("rare flag not boolean", BASE.replace(":storedOn :S1 .", ':storedOn :S1 ; :isRare "yes" .')),
])
def test_structural_violations_are_rejected(hard_shacl, name, data):
    assert not conforms(hard_shacl, data), name


# ------------------------------------------------------------------ templates

def test_count_at_most_rejects_one_too_many(hard_shacl):
    two = BASE + ":B2 a :Book ; :bookTopic :Genetics ; :storedOn :S1 .\n"
    assert conforms(hard_shacl, two)
    assert not conforms(hard_shacl, two + ":B3 a :Book ; :bookTopic :Genetics ; :storedOn :S1 .\n")


def test_count_at_most_uses_the_default_limit():
    spec = {"properties": {**HARD_PROPERTIES, "capacity": {**HARD_PROPERTIES["capacity"], "min": 0}},
            "rules": [{"id": "4", "focus": "Shelf", "template": "count_at_most",
                       "params": {"path": "storedOn", "limit": "capacity", "default": 1}}]}
    shacl = compile_ok(spec)
    no_cap = BASE.replace(":capacity 2 ;", "")
    assert conforms(shacl, no_cap)
    assert not conforms(shacl, no_cap + ":B2 a :Book ; :bookTopic :Genetics ; :storedOn :S1 .\n")


def test_if_then_via_with_and_without_defaults(hard_shacl):
    large = BASE.replace(":storedOn :S1 .", ":storedOn :S1 ; :bookSize :Large .")
    assert conforms(hard_shacl, large)
    assert not conforms(hard_shacl, large.replace(" ; :shelfSize :Oversized", ""))   # no size: not Oversized
    assert not conforms(hard_shacl, large.replace(":shelfSize :Oversized", ":shelfSize :Normal"))
    assert conforms(hard_shacl, BASE.replace(" ; :shelfSize :Oversized", ""))         # no book size: Normal
    rare = BASE.replace(":storedOn :S1 .", ":storedOn :S1 ; :isRare true .")
    assert conforms(hard_shacl, rare)
    assert not conforms(hard_shacl, rare.replace(" ; :collection :Special", ""))
    # a then_default equal to then_value: a missing value satisfies the rule, another value does not
    rules = [dict(HARD_TEMPLATE_RULES[3], params={**HARD_TEMPLATE_RULES[3]["params"], "then_default": "Special"})]
    shacl = compile_ok({"properties": HARD_PROPERTIES, "rules": rules})
    assert conforms(shacl, rare.replace(" ; :collection :Special", ""))
    assert not conforms(shacl, rare.replace(":collection :Special", ":collection :General"))


def test_if_then_via_takes_the_spec_default_of_the_if_property():
    props = {**HARD_PROPERTIES, "bookSize": {**HARD_PROPERTIES["bookSize"], "default": "Large"}}
    shacl = compile_ok({"properties": props, "rules": [HARD_TEMPLATE_RULES[2]]})
    assert not conforms(shacl, BASE.replace(" ; :shelfSize :Oversized", ""))   # a book without size is Large now


def test_group_and_homogeneous_templates(hard_shacl):
    two_shelves = BASE + (":S2 a :Shelf ; :capacity 2 ; :shelfSize :Oversized ; :collection :Special .\n"
                          ":SerA a :Series .\n:B2 a :Book ; :bookTopic :Genetics ; :storedOn :S2 ; :series :SerA .\n")
    series_book = two_shelves.replace(":storedOn :S1 .", ":storedOn :S1 ; :series :SerA .")
    assert not conforms(hard_shacl, series_book)                                   # series split over two shelves
    together = series_book.replace(":storedOn :S2 ; :series :SerA", ":storedOn :S1 ; :series :SerA")
    assert conforms(hard_shacl, together)
    mixed = BASE + ":SerA a :Series .\n:B2 a :Book ; :bookTopic :Genetics ; :storedOn :S1 ; :series :SerA .\n"
    assert not conforms(hard_shacl, mixed)                                         # series book next to a non-series book


def test_compatible_via_hierarchy(hard_shacl):
    sibling = BASE + ":B2 a :Book ; :bookTopic :MolecularBiology ; :storedOn :S1 .\n:MolecularBiology a :Topic ; :ParentTopic :Biology .\n"
    assert conforms(hard_shacl, sibling)
    other = BASE + ":B2 a :Book ; :bookTopic :Optics ; :storedOn :S1 .\n:Optics a :Topic ; :ParentTopic :Physics .\n:Physics a :Topic .\n"
    assert not conforms(hard_shacl, other)


def test_template_library_is_domain_generic():
    text = json.dumps({n: {k: v for k, v in t.items() if k != "build"} for n, t in compile_spec.TEMPLATES.items()})
    text += compile_spec.template_catalogue()
    assert not re.search(r"book|shelf|topic|series|capacity|rare|oversized", text, re.IGNORECASE)


# ------------------------------------------------------------------ method 5: query rules

def test_query_rules_count_over_limit_rejected_and_custom_counted():
    blocks, problems = compile_spec.parse_rule_blocks("### RULES\n" + block("4, clause 1", "Shelf", COUNT_QUERY))
    assert not problems and set(blocks) == {"4.1"}
    shacl = compile_ok({"properties": HARD_PROPERTIES}, generation="spec", blocks=blocks)
    assert 'sh:description "Rule 4, clause 1"' in shacl and "sh:SPARQLConstraint" in shacl
    assert conforms(shacl, BASE.replace(":capacity 2", ":capacity 1"))
    assert not conforms(shacl, BASE.replace(":capacity 2", ":capacity 0"))


def test_parse_reply_compiles_the_spec_for_both_generations():
    concepts = json.loads((SHAPES / "concepts_easy.json").read_text(encoding="utf-8"))
    for generation, reply in (("spec", easy_reply("spec")), ("spec_templates", easy_reply("spec_templates"))):
        sections, problems = parse_reply(reply, "fixed", concepts, 3, "Easy", generation=generation)
        assert not problems, problems
        assert sections["shacl"].startswith("# SHACL compiled from the SPEC")
        stats = sections["spec_info"]["stats"]
        assert stats["rules"] == 2
        assert stats["custom_rules"] == (None if generation == "spec" else 1)


# ------------------------------------------------------------------ static checks and format problems

@pytest.mark.parametrize("change,expected", [
    (lambda s: s["properties"]["capacity"].update(min=2, max=1), "min 2 is greater than max 1"),
    (lambda s: s["properties"]["bookSize"].update(default="Huge"), "Huge"),
    (lambda s: s["properties"]["shelfSize"].update(default="Large"), "not one of the oneOf values"),
    (lambda s: s["properties"].update(pages={"subject": "Book", "value": "xsd:integer", "rule": "1"}),
     "pages is not a property of your ontology"),
    (lambda s: s["properties"]["series"].update(subject="Volume"), "Volume is not a class of your ontology"),
    (lambda s: s["properties"]["capacity"].update(value="xsd:string"), "does not match the rdfs:range"),
    (lambda s: s["properties"]["bookTopic"].update(value="xsd:string"), "is an owl:ObjectProperty"),
    (lambda s: s["properties"]["shelfSize"].update(oneOf=["Normal", "Huge"]), "Huge is not an individual"),
    (lambda s: s["properties"]["shelfSize"].update(oneOf=["Normal", "Large"]), "Large is not declared as a ShelfSize"),
    (lambda s: s["rules"].append({"id": "9", "focus": "Topic", "template": "transitive"}), "unknown template"),
    (lambda s: s["rules"][1]["params"].pop("limit"), "needs \"limit\""),
    (lambda s: s["rules"][1]["params"].update(maximum=3), "unknown parameter \"maximum\""),
    (lambda s: s["rules"][1].update(focus="Room"), "Room is not a class"),
    (lambda s: s["rules"][1]["params"].update(path="placedOn"), "placedOn is not a property"),
    (lambda s: s["rules"].append(dict(s["rules"][0])), "used twice"),
])
def test_static_spec_checks(change, expected):
    spec = json.loads(json.dumps({"properties": HARD_PROPERTIES, "rules": HARD_TEMPLATE_RULES}))
    change(spec)
    problems = check_problems(spec)
    assert any(expected in p for p in problems), problems


def test_templates_are_refused_in_query_mode():
    problems = check_problems({"properties": HARD_PROPERTIES, "rules": HARD_TEMPLATE_RULES[:1]}, generation="spec")
    assert any("templates are not available" in p for p in problems)


@pytest.mark.parametrize("spec_text,expected", [
    ('{"properties": {"capacity": {"subject": "Shelf", "value": "xsd:integer", "rule": "4",}}', "not valid JSON"),
    ('{"properties": {"capacity": {"subject": "Shelf", "value": "xsd:integer", "maxCount": 1, "rule": "4"}}}',
     'SPEC.properties.capacity has the unknown key "maxCount"'),
    ('{"properties": {"capacity": {"subject": "Shelf", "value": "xsd:integer", "max": "one", "rule": "4"}}}',
     "SPEC.properties.capacity.max must be integer or null"),
    ('{"properties": {"capacity": {"subject": "Shelf", "rule": "4"}}}', 'SPEC.properties.capacity has no "value"'),
    ('[]', "SPEC must be object"),
    ('', "SPEC is missing or empty"),
])
def test_spec_format_problems_are_explained(spec_text, expected):
    info, problems = compile_spec.process_reply("", spec_text, HARD_ONTO.read_text(encoding="utf-8"), "spec")
    assert info["stage"] == "spec_format" and info["shacl"] is None
    assert any(expected in p for p in problems), problems
    assert "Your SPEC could not be read" in compile_spec.format_problems(problems, info["stage"])


def test_trailing_commas_are_tolerated_and_rule_blocks_need_a_query():
    info, problems = compile_spec.process_reply(
        "### RULES\n#### Rule 4, clause 1\nfocus: Shelf\nmessage: too many\n",
        '{"properties": {"capacity": {"subject": "Shelf", "value": "xsd:integer", "rule": "4"},},}',
        HARD_ONTO.read_text(encoding="utf-8"), "spec")
    assert problems == ["RULES, Rule 4, clause 1: no ```sparql block with the query."]


def test_feedback_note_points_at_the_spec_entries():
    info = {"spec": {"properties": HARD_PROPERTIES}, "rules": [
        {"id": "4.1", "focus": "Shelf", "template": "query", "params": None, "sparql": COUNT_QUERY, "message": None},
        {"id": "5", "focus": "Book", "template": "if_then_via", "params": {"path": "storedOn"}, "sparql": None,
         "message": None}]}
    note = compile_spec.feedback_note(info, {"failed_stage": "examples",
                                             "verdicts": {"R4": {"verdict": "MISSING"}, "R1": {"verdict": "OK"}}})
    assert "properties.capacity" in note and "rule 4.1" in note
    assert "properties.bookTopic" not in note and "rule 5" not in note


# ------------------------------------------------------------------ prompt and config

def test_prompt_asks_for_a_spec_instead_of_shacl():
    rules = (SHAPES / "rules" / "rules_hard.txt").read_text(encoding="utf-8")
    concepts = json.loads((SHAPES / "concepts_hard.json").read_text(encoding="utf-8"))
    for generation in ("spec", "spec_templates"):
        for naming in ("fixed", "free"):
            system, user = build_prompt(rules, concepts, naming, False, "Hard", 2, prompt_version="v2",
                                        generation=generation)
            assert "### SPEC" in system and "### RULES" in system and "### EXAMPLES" in system
            assert "### SHACL" not in system and "## Requirements for the SHACL" not in system
            assert ("### MAPPING" in system) == (naming == "free")
            assert "SPEC" in user
    system, _ = build_prompt(rules, concepts, "fixed", False, "Hard", 2, generation="spec_templates")
    assert all(f'"{name}"' in system for name in compile_spec.TEMPLATES)
    with pytest.raises(ValueError):
        build_prompt(rules, concepts, "fixed", False, "Hard", generation="owl")


def test_load_config_validates_generation(tmp_path):
    for name, generation in (("plan_F_spec.toml", "spec"), ("plan_G_spec_templates.toml", "spec_templates")):
        cfg = shape_loop.load_config(SHAPES / "configs" / name)
        assert cfg["run"]["generation"] == generation and cfg["gate"]["level"] == 2 and cfg["run"]["gate"] == "gold"
    assert shape_loop.load_config(SHAPES / "configs" / "plan_D_level2_v2.toml")["run"]["generation"] == "full"
    text = (SHAPES / "configs" / "plan_F_spec.toml").read_text(encoding="utf-8")   # its paths are relative to SHAPES
    bad = tmp_path / "bad.toml"
    bad.write_text(text.replace('generation = "spec"', 'generation = "partial"'), encoding="utf-8")
    with pytest.raises(ValueError, match="generation"):
        shape_loop.load_config(bad)
    bad.write_text(text.replace("fact_rules = false", "fact_rules = true"), encoding="utf-8")
    with pytest.raises(ValueError, match="fact_rules = false"):
        shape_loop.load_config(bad)


# ------------------------------------------------------------------ scripted Loop 1 runs

EASY_PROPERTIES = {
    "bookTopic": {"subject": "Book", "value": "Topic", "min": 1, "max": 1, "rule": "1"},
    "storedOn": {"subject": "Book", "value": "Shelf", "min": 1, "max": 1, "rule": "2"},
    "capacity": {"subject": "Shelf", "value": "xsd:integer", "min": 1, "max": 1, "minInclusive": 0, "rule": "4"},
}


def easy_spec(generation, names=None):
    names = names or {}
    props = {names.get(k, k): {**v, "subject": names.get(v["subject"], v["subject"]),
                               "value": names.get(v["value"], v["value"])} for k, v in EASY_PROPERTIES.items()}
    if generation == "spec":
        return {"properties": props}
    return {"properties": props, "rules": [
        {"id": "3.1", "focus": "Shelf", "template": "custom", "message": "Books of different topics share a shelf."},
        {"id": "4", "focus": "Shelf", "template": "count_at_most",
         "params": {"path": "storedOn", "limit": "capacity"}}]}


def easy_examples():
    blocks = []
    for rule in (1, 2, 3, 4):
        blocks.append(f"#### Rule {rule} valid\n```turtle\n{PREFIXES}{VALID}\n```")
        blocks.append(f"#### Rule {rule} invalid\n```turtle\n{PREFIXES}{INVALID[rule]}\n```")
    return "### EXAMPLES\n" + "\n".join(blocks)


def easy_reply(generation, spec=None, onto=EASY_ONTO, rules_blocks=None, tail=""):
    spec = spec or easy_spec(generation)
    if rules_blocks is None:
        rules_blocks = block("3, clause 1", "Shelf", SAME_TOPIC_QUERY)
        if generation == "spec":
            rules_blocks += block("4, clause 1", "Shelf", COUNT_QUERY)
    return ("### PLAN\n| rule | ... |\n### ONTOLOGY\n```turtle\n" + onto.read_text(encoding="utf-8") + "\n```\n"
            "### SPEC\n```json\n" + json.dumps(spec, indent=1) + "\n```\n### RULES\n" + rules_blocks + tail)


def loop_cfg(tmp_path, generation, gate="gold", level=2, naming="fixed"):
    return {
        "llm": {"model": ["scripted"], "temperature": 0.2},
        "input": {"rules_files": {"Easy": SHAPES / "rules" / "rules_easy.txt"}},
        "run": {"difficulties": ["Easy"], "max_rounds": 2, "naming": naming, "fact_rules": False,
                "history": "last", "unstick_temperature": 0.8, "gate": gate, "generation": generation,
                "prompt_version": "v2"},
        "gate": {"seeds": 1, "inference": "light", "jobs": 1, "meta_shacl": True, "keep_test_files": False,
                 "seed_base": 1000, "level": level},
        "output": {"loop1_dir": tmp_path / "Loop1_output", "loop1_self_dir": tmp_path / "Loop1_output_self",
                   "loop1_syntax_dir": tmp_path / "Loop1_output_syntax"},
    }


@pytest.mark.parametrize("generation", ["spec", "spec_templates"])
def test_gold_gate_level2_run_publishes_the_compiled_shacl(tmp_path, generation):
    bad = easy_spec(generation)
    bad["properties"]["capacity"]["min"] = 2   # min > max: a static SPEC problem, fed back before the gate
    client = FakeLLM([easy_reply(generation, bad, tail=easy_examples()),
                      easy_reply(generation, tail=easy_examples())])
    cfg = loop_cfg(tmp_path, generation)
    result = shape_loop.run_shape_loop(cfg, client, "scripted", "Easy", tmp_path / "run", tmp_path / "stats.jsonl",
                                       {"experiment_id": "test"})
    assert result["outcome"] == "verified" and result["rounds"] == 2, result
    assert "### SPEC" in client.calls[0]["messages"][0]["content"]
    feedback = client.calls[1]["messages"][-1]["content"]
    assert "SPEC properties.capacity: min 2 is greater than max 1" in feedback
    rows = [json.loads(l) for l in (tmp_path / "stats.jsonl").read_text(encoding="utf-8").splitlines()]
    rounds = [r for r in rows if r.get("type") != "audit"]
    assert rounds[0]["failed_stage"] == "spec_check" and rounds[1]["passed"]
    assert rounds[1]["spec_stats"]["custom_rules"] == (None if generation == "spec" else 1)
    run = tmp_path / "run"
    assert (run / "round1_spec.json").is_file() and (run / "round2_spec.json").is_file()
    compiled = (run / "round2_shacl.ttl").read_text(encoding="utf-8")
    assert compiled.startswith("# SHACL compiled from the SPEC")
    target = tmp_path / "Loop1_output" / "scripted" / generation / "verifier_level2" / "Easy"
    assert (target / "SHACL.ttl").read_text(encoding="utf-8") == compiled
    assert json.loads((target / "Spec.json").read_text(encoding="utf-8"))["spec"] == easy_spec(generation)
    status = json.loads((target / "status.json").read_text(encoding="utf-8"))
    assert status["generation"] == generation and status["verified"]
    assert status["spec_stats"]["rules"] == 2
    final = json.loads((run / "final" / "status.json").read_text(encoding="utf-8"))
    assert final["level3_score"]["audit_passed"], final["level3_score"]   # the compiled SHACL passes the battery


def test_gate_failure_feedback_names_the_spec_entries(tmp_path):
    loose = easy_spec("spec")
    loose["properties"]["capacity"].pop("min")   # the invalid example without capacity is not rejected ... yet
    blocks = block("3, clause 1", "Shelf", SAME_TOPIC_QUERY)   # no query for Rule 4: its invalid example passes
    client = FakeLLM([easy_reply("spec", loose, rules_blocks=blocks, tail=easy_examples()),
                      easy_reply("spec", tail=easy_examples())])
    result = shape_loop.run_shape_loop(loop_cfg(tmp_path, "spec"), client, "scripted", "Easy", tmp_path / "run",
                                       tmp_path / "stats.jsonl", {"experiment_id": "test"})
    assert result["outcome"] == "verified"
    feedback = client.calls[1]["messages"][-1]["content"]
    assert "Rule 4" in feedback and "compiled from your SPEC" in feedback and "properties.capacity" in feedback


def test_free_naming_level1_run_with_templates(tmp_path):
    names = {"bookTopic": "hasTopic"}
    spec = easy_spec("spec_templates", names)
    spec["rules"][0] = {"id": "3", "focus": "bkp:Shelf", "template": "compatible_via_hierarchy",
                        "params": {"member": "storedOn", "value": "hasTopic"}}
    mapping = json.loads((FREE_EASY / "mapping.json").read_text(encoding="utf-8"))
    tail = "### MAPPING\n```json\n" + json.dumps({"namespace": mapping["namespace"], **mapping["terms"]}) + "\n```\n"
    reply = easy_reply("spec_templates", spec, onto=FREE_EASY / "Ontology.ttl", rules_blocks="", tail=tail)
    client = FakeLLM([reply])
    result = shape_loop.run_shape_loop(loop_cfg(tmp_path, "spec_templates", level=1, naming="free"), client,
                                       "scripted", "Easy", tmp_path / "run", tmp_path / "stats.jsonl",
                                       {"experiment_id": "test"})
    assert result["outcome"] == "verified", (tmp_path / "stats.jsonl").read_text(encoding="utf-8")
    target = tmp_path / "Loop1_output" / "scripted" / "free-mapping" / "spec_templates" / "verifier_level1" / "Easy"
    shacl = (target / "SHACL.ttl").read_text(encoding="utf-8")
    assert "bkp:hasTopic" in shacl and (target / "mapping.json").is_file()
    status = json.loads((target / "status.json").read_text(encoding="utf-8"))
    assert status["spec_stats"]["custom_rules"] == 0


def test_self_gate_run_with_a_spec(tmp_path):
    reply = easy_reply("spec", tail=example_section())
    client = FakeLLM([reply])
    cfg = loop_cfg(tmp_path, "spec", gate="self")
    shape_loop.check_gate(cfg["run"])
    system = build_prompt("x", json.loads((SHAPES / "concepts_easy.json").read_text(encoding="utf-8")), "fixed",
                          False, "Easy", with_mapping=False, extra="", output=shape_loop.self_gate.output_format("Easy"),
                          rule9_shape=True, generation="spec")[0]
    assert "### TESTS" in system and "### SPEC" in system and "### SHACL" not in system
    result = shape_loop.run_shape_loop(cfg, client, "scripted", "Easy", tmp_path / "run", tmp_path / "stats.jsonl",
                                       {"experiment_id": "test"})
    assert result["outcome"] == "verified", (tmp_path / "stats.jsonl").read_text(encoding="utf-8")
    target = tmp_path / "Loop1_output_self" / "scripted" / "fixed" / "Easy" / "test_r1"
    assert (target / "SHACL.ttl").read_text(encoding="utf-8").startswith("# SHACL compiled from the SPEC")
    assert (target / "Spec.json").is_file() and (target / "Tests.md").is_file()
    assert json.loads((target / "status.json").read_text(encoding="utf-8"))["generation"] == "spec"
