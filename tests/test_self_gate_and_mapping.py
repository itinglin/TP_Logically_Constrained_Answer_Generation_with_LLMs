"""Offline tests for the Loop 1 self-test gate and for LLM call C (mapping.json)."""

import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
SHAPES = ROOT / "Shape synthesis loop"
sys.path.insert(0, str(SHAPES))

import self_gate  # noqa: E402
import shape_loop  # noqa: E402
from prompts import build_prompt  # noqa: E402

from loop_pipeline.answer_loop.mapping_call import run_call_c  # noqa: E402
from loop_pipeline.answer_loop.vocabulary import load_mapping  # noqa: E402
from test_component_ablation import FakeLLM  # noqa: E402

EASY = SHAPES / "Loop1_output" / "maki-chat" / "Easy"
FREE_EASY = SHAPES / "Loop1_output" / "maki-chat" / "free-mapping" / "Easy"

VALID = """:B1 a :Book ; :bookTopic :Physics ; :storedOn :S1 .
:B2 a :Book ; :bookTopic :Physics ; :storedOn :S1 .
:S1 a :Shelf ; :capacity 2 .
:Physics a :Topic ."""
INVALID = {
    1: """:B1 a :Book ; :storedOn :S1 .
:S1 a :Shelf ; :capacity 2 .""",
    2: """:B1 a :Book ; :bookTopic :Physics .
:S1 a :Shelf ; :capacity 2 .
:Physics a :Topic .""",
    3: """:B1 a :Book ; :bookTopic :Physics ; :storedOn :S1 .
:B2 a :Book ; :bookTopic :Biology ; :storedOn :S1 .
:S1 a :Shelf ; :capacity 2 .
:Physics a :Topic . :Biology a :Topic .""",
    4: """:B1 a :Book ; :bookTopic :Physics ; :storedOn :S1 .
:B2 a :Book ; :bookTopic :Physics ; :storedOn :S1 .
:S1 a :Shelf ; :capacity 1 .
:Physics a :Topic .""",
}


def example_section(invalid=INVALID):
    blocks = []
    for rule in (1, 2, 3, 4):
        blocks.append(f"#### Rule {rule} valid\n```turtle\n{VALID}\n```")
        blocks.append(f"#### Rule {rule} invalid\n```turtle\n{invalid[rule]}\n```")
    return "### TESTS\n" + "\n".join(blocks)


def full_reply(invalid=INVALID):
    return ("### ONTOLOGY\n```turtle\n" + (EASY / "Ontology.ttl").read_text(encoding="utf-8") + "\n```\n"
            "### SHACL\n```turtle\n" + (EASY / "SHACL.ttl").read_text(encoding="utf-8") + "\n```\n"
            + example_section(invalid))


def test_self_gate_accepts_shapes_that_match_their_own_examples():
    tests, problems = self_gate.parse_tests(example_section(), "Easy")
    assert not problems and len(tests) == 8
    report = self_gate.self_gate(EASY / "Ontology.ttl", (EASY / "SHACL.ttl").read_text(encoding="utf-8"),
                                 tests, "Easy", log=lambda *_: None)
    assert report["passed"], report.get("feedback")
    assert set(report["verdicts"].values()) == {"OK"}


def test_self_gate_reports_a_disagreement_without_gold_knowledge():
    wrong = {**INVALID, 4: INVALID[4].replace(":capacity 1", ":capacity 3")}   # not a Rule 4 violation
    tests, _ = self_gate.parse_tests(example_section(wrong), "Easy")
    report = self_gate.self_gate(EASY / "Ontology.ttl", (EASY / "SHACL.ttl").read_text(encoding="utf-8"),
                                 tests, "Easy", log=lambda *_: None)
    assert not report["passed"] and report["failed_stage"] == "self_tests"
    assert report["verdicts"]["R4"] == "MISSING" and report["verdicts"]["R1"] == "OK"
    assert "Rule 4" in report["feedback"] and "decide which of the two" in report["feedback"]


def test_self_gate_requires_every_example():
    _, problems = self_gate.parse_tests(example_section().split("#### Rule 4 invalid")[0], "Easy")
    assert problems == [next(p for p in problems if "invalid example for Rule 4" in p)]


def test_self_mode_prompt_has_tests_and_no_mapping():
    rules = (SHAPES / "rules" / "rules_hard.txt").read_text(encoding="utf-8")
    concepts = json.loads((SHAPES / "concepts_hard.json").read_text(encoding="utf-8"))
    system, user = build_prompt(rules, concepts, "free", False, "Hard", with_mapping=False,
                                extra=self_gate.instructions("Hard"), output=self_gate.output_format("Hard"))
    assert "### TESTS" in system and "### MAPPING" not in system and "mapping" not in user.lower()
    assert "Rule 9" in system


def test_shape_loop_self_gate_publishes_apart_from_gold_results(tmp_path):
    cfg = {
        "llm": {"model": ["scripted"], "temperature": 0.2},
        "input": {"rules_files": {"Easy": SHAPES / "rules" / "rules_easy.txt"}},
        "run": {"difficulties": ["Easy"], "max_rounds": 2, "naming": "fixed", "fact_rules": False,
                "history": "last", "unstick_temperature": 0.8, "gate": "self"},
        "gate": {"seeds": 1, "inference": "light", "jobs": 1, "meta_shacl": True, "keep_test_files": False,
                 "seed_base": 1000},
        "output": {"loop1_dir": tmp_path / "Loop1_output", "loop1_self_dir": tmp_path / "Loop1_output_self"},
    }
    wrong = {**INVALID, 4: INVALID[4].replace(":capacity 1", ":capacity 3")}
    client = FakeLLM([full_reply(wrong), full_reply()])
    result = shape_loop.run_shape_loop(cfg, client, "scripted", "Easy", tmp_path / "run", tmp_path / "stats.jsonl",
                                       {"experiment_id": "test"})
    assert result["outcome"] == "verified" and result["rounds"] == 2
    assert "Rule 4" in client.calls[1]["messages"][-1]["content"]
    target = tmp_path / "Loop1_output_self" / "scripted" / "fixed" / "Easy" / "test_r1"   # one folder per run
    status = json.loads((target / "status.json").read_text(encoding="utf-8"))
    assert status["gate"] == "self" and status["verified"] and not status["fact_rules"]
    assert (target / "Tests.md").is_file() and not (target / "mapping.json").exists()
    assert not (tmp_path / "Loop1_output").exists()


def mapping_reply(**changes):
    mapping = json.loads((FREE_EASY / "mapping.json").read_text(encoding="utf-8"))
    return "```json\n" + json.dumps({"namespace": mapping["namespace"], **mapping["terms"], **changes}) + "\n```"


def test_call_c_writes_a_mapping_loop_2_can_load(tmp_path):
    client = FakeLLM(["no json here", mapping_reply(Book="hasTopic"), mapping_reply()])
    out = tmp_path / "mapping_scripted.json"
    summary = run_call_c(FREE_EASY, "scripted", client, out=out, log=lambda *_: None)
    assert summary["valid"] and summary["rounds"] == 3
    feedback = [call["messages"][-1]["content"] for call in client.calls[1:]]
    assert "not valid JSON" in feedback[0]
    assert '"Book" is a class, but :hasTopic is a object property' in feedback[1]
    vocabulary = load_mapping(out)
    assert vocabulary.terms["bookTopic"] == "hasTopic"
    assert json.loads(out.read_text(encoding="utf-8"))["mapping_model"] == "scripted"


def test_call_c_allows_null_for_a_concept_the_ontology_lacks(tmp_path):
    client = FakeLLM([mapping_reply(capacity=None)])
    summary = run_call_c(FREE_EASY, "scripted", client, out=tmp_path / "m.json", log=lambda *_: None)
    assert summary["valid"] and summary["missing"] == ["capacity"]
    assert "capacity" not in load_mapping(tmp_path / "m.json").terms


def test_repeated_self_gate_runs_are_kept_apart(tmp_path):
    cfg = {
        "llm": {"model": ["scripted"], "temperature": 0.2},
        "input": {"rules_files": {"Easy": SHAPES / "rules" / "rules_easy.txt"}},
        "run": {"difficulties": ["Easy"], "max_rounds": 1, "naming": "fixed", "fact_rules": False,
                "history": "last", "unstick_temperature": 0.8, "gate": "self", "repeats": 2},
        "gate": {"seeds": 1, "inference": "light", "jobs": 1, "meta_shacl": True, "keep_test_files": False,
                 "seed_base": 1000},
        "output": {"loop1_dir": tmp_path / "Loop1_output", "loop1_self_dir": tmp_path / "Loop1_output_self"},
    }
    exp_dir = tmp_path / "exp"
    for repeat in (1, 2):
        shape_loop.run_shape_loop(cfg, FakeLLM([full_reply()]), "scripted", "Easy", exp_dir / f"run{repeat}",
                                  exp_dir / "stats.jsonl", {"experiment_id": "exp", "repeat": repeat})
    level = tmp_path / "Loop1_output_self" / "scripted" / "fixed" / "Easy"
    assert sorted(d.name for d in level.iterdir()) == ["exp_r1", "exp_r2"]
    assert json.loads((level / "exp_r2" / "status.json").read_text(encoding="utf-8"))["repeat"] == 2
    (exp_dir / "experiment.json").write_text(json.dumps({"experiment_id": "exp"}), encoding="utf-8")
    summary = shape_loop.write_summary(exp_dir)
    assert "scripted run 1" in summary and "scripted run 2" in summary


# ---------------------------------------------------------------- check 1: syntax gate

EMPTY_SHACL = "@prefix sh: <http://www.w3.org/ns/shacl#> .\n"


def syntax_reply(shacl=None):
    shacl = (EASY / "SHACL.ttl").read_text(encoding="utf-8") if shacl is None else shacl
    return ("### ONTOLOGY\n```turtle\n" + (EASY / "Ontology.ttl").read_text(encoding="utf-8") + "\n```\n"
            "### SHACL\n```turtle\n" + shacl + "\n```\n")


def test_syntax_gate_accepts_well_formed_files_without_rule_shapes_or_tests():
    report = self_gate.self_gate(EASY / "Ontology.ttl", EMPTY_SHACL, None, "Easy", log=lambda *_: None,
                                 syntax_only=True)
    assert report["passed"] and report["gate"] == "syntax" and report["verdicts"] == {}
    # the self gate rejects the same files: no shape per rule
    report = self_gate.self_gate(EASY / "Ontology.ttl", EMPTY_SHACL, [], "Easy", log=lambda *_: None)
    assert not report["passed"] and report["failed_stage"] == "rule_coverage"


def test_syntax_gate_rejects_broken_turtle_and_asks_for_two_sections():
    report = self_gate.self_gate(EASY / "Ontology.ttl", EMPTY_SHACL + ":S a sh:NodeShape ;", None, "Easy",
                                 log=lambda *_: None, syntax_only=True)
    assert report["failed_stage"] == "shacl_syntax"
    assert "both sections (### ONTOLOGY, ### SHACL)" in report["feedback"] and "TESTS" not in report["feedback"]


def test_shape_loop_syntax_gate_publishes_apart_without_tests(tmp_path):
    cfg = {
        "llm": {"model": ["scripted"], "temperature": 0.2},
        "input": {"rules_files": {"Easy": SHAPES / "rules" / "rules_easy.txt"}},
        "run": {"difficulties": ["Easy"], "max_rounds": 2, "naming": "fixed", "fact_rules": True,
                "history": "last", "unstick_temperature": 0.8, "gate": "syntax"},
        "gate": {"seeds": 1, "inference": "light", "jobs": 1, "meta_shacl": True, "keep_test_files": False,
                 "seed_base": 1000},
        "output": {"loop1_dir": tmp_path / "Loop1_output", "loop1_self_dir": tmp_path / "Loop1_output_self",
                   "loop1_syntax_dir": tmp_path / "Loop1_output_syntax"},
    }
    shape_loop.check_gate(cfg["run"])
    assert cfg["run"]["fact_rules"] is False
    client = FakeLLM([syntax_reply("@prefix sh: <http://www.w3.org/ns/shacl#> .\n:S a sh:NodeShape ;"),
                      syntax_reply()])
    result = shape_loop.run_shape_loop(cfg, client, "scripted", "Easy", tmp_path / "run", tmp_path / "stats.jsonl",
                                       {"experiment_id": "test"})
    assert result["outcome"] == "verified" and result["rounds"] == 2 and result["verified"]
    system = client.calls[0]["messages"][0]["content"]
    assert "### TESTS" not in system and "### MAPPING" not in system
    assert "### SHACL" in client.calls[1]["messages"][-1]["content"]
    target = tmp_path / "Loop1_output_syntax" / "scripted" / "fixed" / "Easy" / "test_r1"
    assert result["published_dir"] == str(target)
    status = json.loads((target / "status.json").read_text(encoding="utf-8"))
    assert status["gate"] == "syntax" and status["verified"]
    assert (target / "SHACL.ttl").is_file() and not (target / "Tests.md").exists()
    assert not (tmp_path / "Loop1_output").exists() and not (tmp_path / "Loop1_output_self").exists()


def test_gate_must_be_known():
    with pytest.raises(ValueError):
        shape_loop.check_gate({"gate": "syntax-only", "fact_rules": False})
