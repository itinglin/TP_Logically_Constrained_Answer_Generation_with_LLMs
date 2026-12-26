"""Self gate with level 2's clause examples and technical checks (conditions DS and JS), and compare_gates.py."""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SHAPES = ROOT / "Shape synthesis loop"
sys.path[:0] = [str(SHAPES), str(ROOT), str(ROOT / "tests")]

import compare_gates  # noqa: E402
import loop1_decision  # noqa: E402
import self_gate  # noqa: E402
import shape_loop  # noqa: E402
from prompts import CLAUSE_EXAMPLES  # noqa: E402
from test_component_ablation import FakeLLM  # noqa: E402
from test_self_gate_and_mapping import EASY, INVALID, VALID, example_section, full_reply  # noqa: E402

RULES_EASY = (SHAPES / "rules" / "rules_easy.txt").read_text(encoding="utf-8")
RULES_HARD = (SHAPES / "rules" / "rules_hard.txt").read_text(encoding="utf-8")
SHACL = (EASY / "SHACL.ttl").read_text(encoding="utf-8")
OPTIONS = {"query_prefixes": "file", "sparql_focus": True}


def block(rule, kind, label, turtle):
    return f"\n#### Rule {rule} {kind} ({label})\n```turtle\n{turtle}\n```"


def clause_blocks():
    """The clause examples Easy asks for on top of one valid / invalid example per rule."""
    out = ""
    tests, _ = self_gate.parse_tests(example_section(), "Easy")
    for rule in (1, 2, 3, 4):
        while any(p.startswith(f"Rule {rule} ") for p in self_gate.clause_problems(
                self_gate.parse_tests(example_section() + out, "Easy")[0], RULES_EASY, "Easy")):
            out += block(rule, "invalid", "clause 2", INVALID[rule])
            assert out.count("####") < 12
    return out


def gate(shacl, tests, **options):
    return self_gate.self_gate(EASY / "Ontology.ttl", shacl, tests, "Easy", log=lambda *_: None, **options)


def with_query(query):
    """The Easy SHACL plus one Rule 4 constraint with this query."""
    return SHACL + ('\n<http://example.org/bookshelf#ExtraShape> a sh:NodeShape ; '
                    'sh:targetClass <http://example.org/bookshelf#Shelf> ; sh:description "Rule 4" ;\n'
                    '  sh:sparql [ a sh:SPARQLConstraint ; sh:message "Rule 4" ; sh:select """' + query + '""" ] .\n')


def test_labels_are_kept_and_survive_the_published_tests_file():
    text = example_section() + block(4, "invalid", "clause 2", INVALID[4])
    tests, problems = self_gate.parse_tests(text, "Easy")
    assert not problems and tests[-1]["label"] == "clause 2" and tests[0]["label"] == ""
    assert self_gate.parse_tests(shape_loop.tests_markdown(tests), "Easy")[0] == tests


def test_clause_examples_are_required_by_the_same_rule_as_at_level_2():
    tests = [{"rule": n, "valid": v, "label": "", "turtle": "X"} for n in self_gate.RULE_NUMBERS["Hard"]
             for v in (True, False)]
    problems = " ".join(self_gate.clause_problems(tests, RULES_HARD, "Hard"))
    assert "Rule 7 has 2 bullet points" in problems and "Rule 5 says what a missing value means" in problems
    assert "Rule 9" not in problems
    tests += [{"rule": n, "valid": False, "label": "clause 2", "turtle": "X"} for n in (1, 2, 7)]
    tests += [{"rule": n, "valid": v, "label": "value left out", "turtle": "X"} for n in (5, 6) for v in (True, False)]
    assert self_gate.clause_problems(tests, RULES_HARD, "Hard") == []


def test_prompt_asks_for_clause_examples_only_when_switched_on():
    assert CLAUSE_EXAMPLES not in self_gate.instructions("Hard", "v2")
    assert CLAUSE_EXAMPLES in self_gate.instructions("Hard", "v2", clause_examples=True)
    assert "extra examples" not in self_gate.output_format("Hard")
    assert "extra examples" in self_gate.output_format("Hard", clause_examples=True)


def test_a_failing_clause_example_fails_its_rule_and_is_named_in_the_feedback():
    tests, _ = self_gate.parse_tests(example_section() + block(4, "invalid", "clause 2", VALID), "Easy")
    report = gate(SHACL, tests)
    assert report["failed_stage"] == "self_tests" and report["verdicts"]["R4"] == "MISSING"
    assert "your invalid example (clause 2)" in report["feedback"]


def test_technical_checks_match_level_2_only_when_switched_on():
    tests, _ = self_gate.parse_tests(example_section(), "Easy")
    file_prefix = with_query("SELECT $this WHERE { $this <http://example.org/bookshelf#capacity> ?c . "
                             "FILTER (?c < 0 && datatype(?c) = xsd:integer) }")
    if "@prefix xsd:" not in file_prefix:
        file_prefix = "@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .\n" + file_prefix
    assert gate(file_prefix, tests)["failed_stage"] == "sparql_syntax"          # A and C: unchanged
    assert gate(file_prefix, tests, **OPTIONS)["passed"]
    no_this = with_query("SELECT ?s WHERE { ?s <http://example.org/bookshelf#capacity> ?c . FILTER (?c < 0) }")
    assert gate(no_this, tests)["failed_stage"] != "sparql_focus"               # A and C: unchanged
    report = gate(no_this, tests, **OPTIONS)
    assert report["failed_stage"] == "sparql_focus" and "never uses $this" in report["feedback"]


def config(name, tmp_path):
    cfg = shape_loop.load_config(SHAPES / "configs" / name)
    cfg["run"].update(difficulties=["Easy"], max_rounds=2, repeats=1, generation="full")
    cfg["output"].update(loop1_dir=tmp_path / "gold", loop1_self_dir=tmp_path / "self")
    return cfg


def test_configs_differ_from_level_2_only_in_the_gate():
    for level2, own in (("plan_D_level2_v2", "plan_DS_self_v2"),
                        ("plan_J_owl2shacl_clauses", "plan_JS_self_owl2shacl_clauses")):
        a, b = (shape_loop.load_config(SHAPES / "configs" / f"{n}.toml") for n in (level2, own))
        assert a["llm"] == b["llm"] and a["input"] == b["input"]
        assert {k: v for k, v in a["run"].items() if k != "gate"} == {k: v for k, v in b["run"].items() if k != "gate"}
        assert (a["run"]["gate"], b["run"]["gate"]) == ("gold", "self")
        assert a["gate"]["clause_examples"] == b["gate"]["clause_examples"] and not b["gate"]["own_mutations"]
        assert b["gate"]["self_query_prefixes"] == a["gate"]["query_prefixes"] == "file" and b["gate"]["sparql_focus"]
        assert not b["gate"]["rule9_shape"]
    for old in ("plan_A_self_v1", "plan_C_self_v2"):
        g = shape_loop.load_config(SHAPES / "configs" / f"{old}.toml")["gate"]
        assert g["self_query_prefixes"] == "strict" and not g["sparql_focus"] and g["rule9_shape"]


def test_loop_sends_missing_clause_examples_back_and_never_calls_the_gold_gate(tmp_path, monkeypatch):
    def no_gold(*_, **__):
        raise AssertionError("the gold gate must not run inside a self gate loop")
    monkeypatch.setattr(shape_loop, "gate", no_gold)
    extra = clause_blocks()
    assert extra
    client = FakeLLM([full_reply(), full_reply() + extra])
    cfg = config("plan_JS_self_owl2shacl_clauses.toml", tmp_path)
    result = shape_loop.run_shape_loop(cfg, client, "scripted", "Easy", tmp_path / "run", tmp_path / "stats.jsonl",
                                       {"experiment_id": "test"})
    assert result["outcome"] == "verified" and result["rounds"] == 2
    assert "bullet points that can be broken" in client.calls[1]["messages"][-1]["content"]
    bundle = tmp_path / "self" / "scripted" / "fixed" / "Easy" / "test_r1"
    status = json.loads((bundle / "status.json").read_text(encoding="utf-8"))
    assert status["query_prefixes"] == "file" and status["sparql_focus"] and status["clause_examples"]
    assert "level3_score" not in status and not list(tmp_path.rglob("mapping*.json"))
    assert loop1_decision.decide(bundle, 4)["decision"] == "verified"           # usable by Loop 2


def test_loop_1_decision_checks_a_bundle_the_way_it_was_accepted():
    assert self_gate.gate_options({"gate": "self"}) == {"query_prefixes": "strict", "sparql_focus": False}
    assert self_gate.gate_options(OPTIONS) == OPTIONS


def test_compare_gates_counts_wrong_accepts_and_missed_runs(tmp_path):
    def run(exp, n, accepted, gold, rules):
        final = tmp_path / exp / "maki-chat" / "Hard" / f"run{n}" / "final"
        (final / "evaluation").mkdir(parents=True)
        (final / "status.json").write_text(json.dumps({"verified": accepted, "difficulty": "Hard", "naming": "fixed",
                                                       "rounds": n}), encoding="utf-8")
        if gold is not None:
            (final / "evaluation" / "evaluation.json").write_text(json.dumps(
                {"gold_gate_passed": gold, "rules_ok": rules, "verdicts": {}}), encoding="utf-8")
    for n, (accepted, gold, rules) in enumerate([(True, True, 8), (True, False, 6), (False, True, 8), (False, None, 0)], 1):
        run("2026_self_DJ_DS_maki-chat", n, accepted, gold, rules)
    run("2026_fixed_DEIJ_D_maki-chat", 1, True, True, 8)
    m = compare_gates.measure(compare_gates.load("DS", ["self_DJ"], tmp_path))
    assert (m["runs"], m["scored"], m["accepted"], m["trustworthy"], m["wrong_accepts"], m["missed"]) == (4, 3, 2, 1, 1, 1)
    text = compare_gates.report([("D", "DS")], ["fixed_DEIJ"], ["self_DJ"], tmp_path)
    assert "| D | level 2 | fixed | 1/1 | 1 | 1 |" in text and "| D | self | fixed | 3/4 | 2 | 1 | 50% |" in text


def test_align_mapping_covers_one_size_class_and_a_separate_normal_shelf():
    from rdflib import Graph
    from align_mapping import align
    from render import Variant, render_triples
    head = ("@prefix : <http://x#> . @prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .\n"
            ":bookSize a :P ; rdfs:range :Size . :shelfSize a :P ; rdfs:range %s .\n")
    base = {"namespace": "http://x#", "terms": {"bookSize": "bookSize", "BookSize": "Size", "Normal": "Normal",
                                                "Oversized": "Big"}, "missing": ["shelfSize", "ShelfSize"]}
    merged = align(base, Graph().parse(data=head % ":Size" + ":Normal a :Size . :Big a :Size .", format="turtle"))
    assert merged["terms"]["ShelfSize"] == "Size" and merged["terms"]["shelfSize"] == "shelfSize"
    assert merged["values"] == {} and merged["missing"] == []
    split = align(base, Graph().parse(data=head % ":SS" + ":Normal a :Size . :Plain a :SS . :Big a :SS .", format="turtle"))
    variant = Variant.from_mapping("http://x#", split["terms"])
    variant.values = split["values"]
    text = " ".join(render_triples([("S1", "shelfSize", "Normal"), ("B1", "bookSize", "Normal")], variant))
    assert ":shelfSize :Plain" in text and ":bookSize :Normal" in text


def test_align_mapping_covers_separate_values_for_books_and_shelves():
    from rdflib import Graph
    from align_mapping import align
    props = {"bookSize": "bookSize", "shelfSize": "shelfSize"}
    onto = Graph().parse(data="@prefix : <http://x#> . :bookSize a :P . :shelfSize a :P .", format="turtle")
    shapes = Graph().parse(format="turtle", data="@prefix : <http://x#> . @prefix sh: <http://www.w3.org/ns/shacl#> .\n"
                           ":A sh:property [ sh:path :bookSize ; sh:in ( :BookNormal :BookLarge ) ] .\n"
                           ":B sh:property [ sh:path :shelfSize ; sh:in ( :ShelfNormal :ShelfOversized ) ] .")
    none = align({"namespace": "http://x#", "terms": props, "missing": ["Normal", "Large", "Oversized"]}, onto, shapes)
    assert none["missing"] == [] and none["terms"]["Large"] == "BookLarge" and none["terms"]["Normal"] == "BookNormal"
    assert none["terms"]["Oversized"] == "ShelfOversized" and none["values"] == {"shelfSize": {"Normal": "ShelfNormal"}}
    shelf = align({"namespace": "http://x#", "missing": [], "terms": {
        **props, "Normal": "ShelfNormal", "Large": "BookLarge", "Oversized": "ShelfOversized"}}, onto, shapes)
    assert shelf["values"] == {"bookSize": {"Normal": "BookNormal"}}


def test_scoring_can_test_the_shacl_of_an_ontology_that_differs_from_our_concept_list(tmp_path):
    import shutil
    from evaluate_shapes import evaluate
    for name in ("Ontology.ttl", "SHACL.ttl"):
        shutil.copy(EASY / name, tmp_path / name)
    with open(tmp_path / "Ontology.ttl", "a", encoding="utf-8") as f:
        f.write("\n<http://example.org/bookshelf#Extra> a <http://www.w3.org/2002/07/owl#Class> .\n")
    (tmp_path / "status.json").write_text(json.dumps({"difficulty": "Easy", "naming": "fixed", "gate": "self"}))
    strict = evaluate(tmp_path, seeds=1, out_dir=tmp_path / "a", log=lambda *_: None)
    loose = evaluate(tmp_path, seeds=1, out_dir=tmp_path / "b", log=lambda *_: None, ontology_check=False)
    assert strict["failed_stage"] == "ontology" and loose["failed_stage"] != "ontology"
    assert loose["ontology_problems"] and loose["rules_total"] == 4


BAD_SUBQUERY = """PREFIX : <http://example.org/bookshelf#>
SELECT $this WHERE { $this :capacity ?cap . { SELECT ?s (COUNT(?b) AS ?n) WHERE { ?b :storedOn ?s } GROUP BY ?s }
FILTER (?s = $this) FILTER (?n > ?cap) }"""


def test_the_worked_examples_of_both_prompts_run_in_pyshacl():
    import re
    from pyshacl import validate
    from rdflib import Graph
    import prompts
    head = ("@prefix ex: <http://example.org/library#> . @prefix sh: <http://www.w3.org/ns/shacl#> .\n"
            "@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .\n")
    for text in (prompts.PROMPT_V2, prompts.PROMPT_OWL2SHACL.format(plan="")):
        shapes = Graph().parse(data=head + re.search(r"```turtle\n(ex:LoanLimitShape.*?)```", text, re.S).group(1), format="turtle")
        for books, expected in ((3, True), (4, False)):   # no loanLimit given: the limit is 3
            data = head + "ex:M a ex:Member . ex:N a ex:Member . " + " ".join(f"ex:b{i} ex:borrowedBy ex:M ." for i in range(books))
            conforms, report, message = validate(Graph().parse(data=data, format="turtle"), shacl_graph=shapes)
            assert conforms is expected and hasattr(report, "subjects"), message


def test_a_pyshacl_error_is_reported_once_with_its_shape_and_fix_by_both_gates(tmp_path):
    tests, _ = self_gate.parse_tests(example_section(), "Easy")
    report = gate(with_query(BAD_SUBQUERY), tests, **OPTIONS)
    text = report["feedback"]
    assert report["failed_stage"] == "shacl_runtime" and set(report["verdicts"].values()) == {"ERROR"}
    assert text.count("does not return $this") == 1 and "(Rule 4)" in text and "{ SELECT ?s (COUNT(?b) AS ?n)" in text
    assert "The example answers are not the problem" in text and "decide which of the two" not in text
    from feedback import build_feedback
    from test_dual_encoding import RULES_EASY as EASY_TEXT, STRICT, level2
    shape = with_query(BAD_SUBQUERY)[len(SHACL):]
    other = level2(STRICT + shape, tmp_path)
    assert other["failed_stage"] == "shacl_runtime"
    shared = text.split("The example answers")[1].split("Fix this")[0].strip()
    assert shared in build_feedback(other, None, EASY_TEXT)


def test_rule_9_can_be_left_out_of_the_self_gate_and_loop_2_knows_it():
    assert self_gate.bundle_rules({"difficulty": "Hard"}) is None
    rules = self_gate.bundle_rules({"difficulty": "Hard", "rule9_shape": False})
    assert rules == [1, 2, 3, 4, 5, 6, 7]
    assert "Rule 9" not in self_gate.output_format("Hard", rules=rules) and "9" not in self_gate.instructions("Hard", rules=rules)
