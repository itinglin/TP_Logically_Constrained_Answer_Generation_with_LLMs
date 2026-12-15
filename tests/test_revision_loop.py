"""Offline tests for variant C+R: in any reply the answering model may ask for a revision of its Loop 1
files (no extra call); a request re-runs Loop 1 (call A'), whose model decides whether to change them."""

import json
import re

import pytest

from loop_pipeline.answer_loop.revision import contains_answer, ends_with_keep, parse_request, quoted_sources
from loop_pipeline.answer_loop.runner import LOOP1, run_case
from loop_pipeline.answer_loop.vocabulary import ShapeBundle
from test_answer_loops import answer_for, case_for, config
from test_component_ablation import FakeLLM
from test_self_gate_and_mapping import INVALID, VALID

SOURCE = LOOP1 / "maki-chat" / "Easy"   # fixed naming; its SHACL passes the self-tests below
ONTOLOGY = (SOURCE / "Ontology.ttl").read_text(encoding="utf-8")
SHACL = (SOURCE / "SHACL.ttl").read_text(encoding="utf-8")
CAPACITY_QUOTE = "> The number of books stored on a shelf must not exceed its `:capacity`."
STORED_QUOTE = "> Each book must have exactly one `:storedOn` relationship."
TOO_STRICT = SHACL.replace("FILTER(?count > ?cap)", "FILTER(?count >= 0)")   # rejects every used shelf
NO_RULE_2 = SHACL.split(":Rule2Shape")[0] + ":Rule3Shape" + SHACL.split(":Rule3Shape")[1]   # too lenient


def tests_md(prefix=""):
    blocks = []
    for rule in (1, 2, 3, 4):
        blocks.append(f"#### Rule {rule} valid\n```turtle\n{prefix}{VALID}\n```")
        blocks.append(f"#### Rule {rule} invalid\n```turtle\n{prefix}{INVALID[rule]}\n```")
    return "\n\n".join(blocks) + "\n"


def self_bundle(tmp_path, shacl=SHACL):
    """A self-gate Loop 1 result with Tests.md, as shape_loop.py publishes it."""
    directory = tmp_path / "loop1" / "test_r1"
    directory.mkdir(parents=True)
    (directory / "Ontology.ttl").write_text(ONTOLOGY, encoding="utf-8")
    (directory / "SHACL.ttl").write_text(shacl, encoding="utf-8")
    status = {**json.loads((SOURCE / "status.json").read_text(encoding="utf-8")), "gate": "self"}
    (directory / "status.json").write_text(json.dumps(status), encoding="utf-8")
    (directory / "Tests.md").write_text(tests_md(), encoding="utf-8")
    return ShapeBundle.load(directory, "Easy")


def request(quote=CAPACITY_QUOTE, answer=""):
    """A call B reply with a revision request, optionally followed by an answer."""
    return f"I think the SHACL is wrong.\n\n### SHACL REVISION REQUEST\n{quote}\nThe shape is wrong.\n\n{answer}"


def loop1_reply(shacl=SHACL, ontology=ONTOLOGY, tests=None):
    """A reply of the Loop 1 model (call A') with all three sections."""
    return (f"### ONTOLOGY\n```turtle\n{ontology}\n```\n### SHACL\n```turtle\n{shacl}\n```\n"
            f"### TESTS\n{tests or tests_md()}")


def missing_placement(answer):
    return re.sub(r" ;\n    :storedOn :S\d+", "", answer, count=1)


def run(tmp_path, bundle, replies, case=None):
    case = case or case_for("Easy", "csv")[0]
    rules = case_for("Easy", "csv")[1]
    model = FakeLLM(replies)
    cfg = config(tmp_path / "out")
    cfg["run"]["max_rounds"] = 5
    result = run_case(case, bundle, rules, cfg, gold_in_loop=False, revisable=True, client=model)
    return result, model


def test_reading_call_b_replies():
    rules = case_for("Easy", "csv")[1]
    parsed = parse_request(request(STORED_QUOTE, "```turtle\n:B1 :storedOn :S1 .\n```"))
    assert "The shape is wrong." in parsed["critique"] and "```" not in parsed["critique"]
    assert quoted_sources(parsed["critique"], [rules]) == [STORED_QUOTE[2:]]
    assert parse_request("```turtle\n:B1 :storedOn :S1 .\n```") is None
    assert contains_answer("text\n```turtle\n:B1 :storedOn :S1 .\n```") and not contains_answer(request())
    assert ends_with_keep("The SHACL checks every rule.\n\nKEEP") and not ends_with_keep("keep calm\nUNSOLVABLE")


def test_false_alarm_is_repaired_by_rerunning_loop1(tmp_path):
    case, _ = case_for("Easy", "csv")
    answer = answer_for(case)
    replies = [answer,                 # B1: rejected by the too strict SHACL (gold accepts it)
               request(),              # B2: asks for a revision, no new answer
               loop1_reply()]          # A': the Loop 1 model writes correct files; they pass its tests
    result, model = run(tmp_path, self_bundle(tmp_path, TOO_STRICT), replies)

    assert len(model.calls) == 3                                                  # no extra call B
    assert "### SHACL REVISION REQUEST" in model.calls[0]["messages"][0]["content"]
    # v3: no revision hint after a failed answer (it made weak models request after every failure)
    assert "### SHACL REVISION REQUEST" not in model.calls[1]["messages"][-1]["content"]
    loop1_call = model.calls[2]["messages"]
    assert loop1_call[0]["content"].startswith("You are a knowledge engineer")   # the Loop 1 prompt
    assert "FILTER(?count >= 0)" in loop1_call[2]["content"]                      # its own current files
    assert "Decide yourself" in loop1_call[3]["content"] and "exceed its" in loop1_call[3]["content"]
    # C+R v2: the author sees the answer graph and every violation, and a KEEP must name the rule sentence
    assert "The answer graph the request refers to:\n```turtle\n" in loop1_call[3]["content"]
    assert "as a valid example for that rule" in loop1_call[3]["content"]
    assert "name the exact sentence of the rules text" in loop1_call[3]["content"]
    # C+R v2: call B may not request a revision because no solution exists
    assert "that is not a reason\nto request a revision" in model.calls[0]["messages"][0]["content"]

    assert result["outcome"] == "solved" and result["answer"] == answer and result["rounds"] == 2
    summary = result["revision"]
    assert summary["n_revised"] == 1 and summary["loop1_tokens"] == 15
    assert [(c["choice"], c["right_choice"]) for c in summary["choices"]] == [
        ("no_request", False), ("request", True)]                               # B1 missed the false alarm
    assert summary["n_missed"] == 1 and summary["n_requests_right"] == 1
    revision, = summary["revisions"]
    assert revision["answer_before"] == {"loop_conforms": False, "gold_conforms": True}
    assert revision["answer_after"]["loop_conforms"] is True
    assert (tmp_path / "out" / "revisions" / "rev1" / "SHACL.ttl").read_text(encoding="utf-8").strip() == SHACL.strip()


def test_request_with_the_answer_catches_a_lenient_shacl(tmp_path):
    case, _ = case_for("Easy", "csv")
    answer = answer_for(case)
    wrong = missing_placement(answer)
    replies = [request(STORED_QUOTE, wrong),   # B1: answer + request: the SHACL has no Rule 2 shape
               loop1_reply(),                  # A': adds the Rule 2 shape back
               answer]                         # B2: the revised SHACL rejected B1, so the answer is fixed
    result, model = run(tmp_path, self_bundle(tmp_path, NO_RULE_2), replies)

    request_turn = model.calls[1]["messages"][-1]["content"]
    assert "Your SHACL accepts this answer." in request_turn and "```turtle\n" in request_turn
    feedback = model.calls[2]["messages"][-1]["content"]
    assert "revised the files" in feedback and "[Rule 2]" in feedback
    assert result["outcome"] == "solved" and result["rounds"] == 2
    assert [(c["choice"], c["with_answer"], c["right_choice"]) for c in result["revision"]["choices"]] == [
        ("request", True, True), ("no_request", True, True)]
    revision, = result["revision"]["revisions"]
    assert revision["answer_before"] == {"loop_conforms": True, "gold_conforms": False}   # a false accept
    assert revision["answer_after"]["loop_conforms"] is False                           # now caught


def test_loop1_model_may_keep_its_files(tmp_path):
    case, _ = case_for("Easy", "csv")
    answer = answer_for(case)
    replies = [missing_placement(answer), request(STORED_QUOTE),
               "The Rule 2 shape already requires exactly one shelf per book.\nKEEP", answer]
    result, model = run(tmp_path, self_bundle(tmp_path), replies)
    assert "kept the files unchanged" in model.calls[3]["messages"][-1]["content"]
    revision, = result["revision"]["revisions"]
    assert revision["decision"] == "keep" and not revision["accepted"]
    assert result["revision"]["n_requests_unneeded"] == 1   # the SHACL agreed with gold
    assert result["outcome"] == "solved"


@pytest.mark.parametrize("bad", [SHACL.split(":Rule4Shape")[0],                                    # rule deleted
                                 SHACL.replace("FILTER(?count > ?cap)", "FILTER(?count > ?cap + 100)")])  # weakened
def test_revision_that_fails_its_own_tests_is_rejected(tmp_path, bad):
    case, _ = case_for("Easy", "csv")
    answer = answer_for(case)
    replies = [missing_placement(answer), request(), loop1_reply(bad), loop1_reply(bad), loop1_reply(bad), answer]
    result, model = run(tmp_path, self_bundle(tmp_path), replies)
    assert "did not pass its own tests in 3 attempts" in model.calls[5]["messages"][-1]["content"]
    assert "Rule 4" in model.calls[3]["messages"][-1]["content"]   # gate feedback to the Loop 1 model
    revision, = result["revision"]["revisions"]
    assert revision["decision"] == "rejected" and revision["loop1_rounds"] == 3
    assert result["revision"]["final_shapes"] is None and result["outcome"] == "solved"


def test_revision_with_free_naming_and_call_b_mapping(tmp_path):
    """Free naming: answers carry a ### MAPPING section; Loop 1 is re-run with free naming."""
    from rdflib import Namespace
    from loop_pipeline.answer_loop.vocabulary import Vocabulary
    from test_answer_loops import free_bundle, with_mapping
    bundle_dir, reference = free_bundle(tmp_path)
    vocabulary = Vocabulary(Namespace(reference["namespace"]), reference["terms"])
    status = json.loads((bundle_dir / "status.json").read_text(encoding="utf-8"))
    (bundle_dir / "status.json").write_text(json.dumps({**status, "gate": "self"}), encoding="utf-8")
    prefix = f"@prefix : <{reference['namespace']}> .\n"   # examples declare the prefixes they use
    tests = vocabulary.model_terms(tests_md(prefix))
    (bundle_dir / "Tests.md").write_text(tests, encoding="utf-8")
    bundle = ShapeBundle.load(bundle_dir, "Easy")
    assert bundle.mapping_source == "call_b"

    case, _ = case_for("Easy", "csv")
    native = with_mapping(answer_for(case, vocabulary), reference)
    ontology = (bundle_dir / "Ontology.ttl").read_text(encoding="utf-8")
    shacl = (bundle_dir / "SHACL.ttl").read_text(encoding="utf-8")
    replies = [missing_placement(native), request(STORED_QUOTE),
               loop1_reply(shacl + "\n# Rule 2 clarified.\n", ontology, tests), native]
    result, model = run(tmp_path, bundle, replies)
    assert "revised the files" in model.calls[3]["messages"][-1]["content"]
    # v3: the answering model sees the revised SHACL from the next round on
    assert "# Rule 2 clarified." not in model.calls[0]["messages"][0]["content"]
    assert "# Rule 2 clarified." in model.calls[3]["messages"][0]["content"]
    assert result["outcome"] == "solved" and result["revision"]["n_revised"] == 1
    assert result["answer_mapping"]["terms"]["bookTopic"] == reference["terms"]["bookTopic"]


def test_summary_of_self_gate_runs(tmp_path, monkeypatch):
    import sys
    import summarize_loop2_self as summary
    case, rules = case_for("Easy", "csv")
    answer = answer_for(case)
    bundle = self_bundle(tmp_path, TOO_STRICT)
    for folder, revisable, replies in (("run_C", False, [answer] * 5),
                                       ("run_CR", True, [answer, request(), loop1_reply()])):
        case_dir = tmp_path / "results" / "scripted" / folder / case.label
        result = run_case(case, bundle, rules, config(case_dir), gold_in_loop=False, revisable=revisable,
                          client=FakeLLM(replies))
        (case_dir / "result.json").write_text(json.dumps(result, default=str), encoding="utf-8")
    monkeypatch.setattr(summary, "MIN_CASES", 1)
    monkeypatch.setattr(sys, "argv", ["summarize_loop2_self.py", "--root", str(tmp_path / "results"),
                                      "--upper-root", str(tmp_path / "none"), "--loop1-root", str(tmp_path / "none"),
                                      "--out", str(tmp_path / "analysis")])
    summary.main()
    text = (tmp_path / "analysis" / "summary.md").read_text(encoding="utf-8")
    assert "| scripted | C | 0 | 1 | 0 | 0 |" in text        # own SHACL: false alarm in C
    assert "| scripted | C+R | 1 | 0 | 0 | 0 |" in text      # repaired by the revision
    assert "scripted: C+R vs C" in text
    assert "| scripted | 2 | 1 | 1 | 0 | 1 | 1 / 0 / 0 | 1 | 0 | 15 |" in text


def test_partially_verified_loop1_run_needs_an_explicit_decision(tmp_path):
    bundle = self_bundle(tmp_path)
    directory = bundle.ontology.parent
    status = json.loads((directory / "status.json").read_text(encoding="utf-8"))
    (directory / "status.json").write_text(json.dumps({**status, "verified": False}), encoding="utf-8")
    with pytest.raises(ValueError):
        ShapeBundle.load(directory, "Easy")
    loaded = ShapeBundle.load(directory, "Easy", require_verified=False)
    case, _ = case_for("Easy", "csv")
    result, _ = run(tmp_path, loaded, [answer_for(case)])
    assert result["shape_verified"] is False and result["outcome"] == "solved"


def test_loop1_publishes_the_best_round_not_the_last(tmp_path):
    import shape_loop
    from test_self_gate_and_mapping import SHAPES, full_reply
    cfg = {
        "llm": {"model": ["scripted"], "temperature": 0.2},
        "input": {"rules_files": {"Easy": SHAPES / "rules" / "rules_easy.txt"}},
        "run": {"difficulties": ["Easy"], "max_rounds": 3, "naming": "fixed", "fact_rules": False,
                "history": "last", "unstick_temperature": 0.8, "gate": "self"},
        "gate": {"seeds": 1, "inference": "light", "jobs": 1, "meta_shacl": True, "keep_test_files": False,
                 "seed_base": 1000},
        "output": {"loop1_dir": tmp_path / "Loop1_output", "loop1_self_dir": tmp_path / "Loop1_output_self"},
    }
    wrong = {**INVALID, 4: INVALID[4].replace(":capacity 1", ":capacity 3")}
    best = full_reply(wrong)                                       # round 1: only Rule 4 fails its own tests
    broken = best.replace("sh:NodeShape ;", "sh:NodeShape [[ ;", 1)  # round 3: SHACL syntax error (earlier stage)
    client = FakeLLM([best, "I could not write the files.", broken])
    result = shape_loop.run_shape_loop(cfg, client, "scripted", "Easy", tmp_path / "run", tmp_path / "stats.jsonl",
                                       {"experiment_id": "test"})
    assert result["outcome"] == "not_verified" and result["rounds"] == 3
    target = tmp_path / "Loop1_output_self" / "scripted" / "fixed" / "Easy" / "test_r1"
    status = json.loads((target / "status.json").read_text(encoding="utf-8"))
    assert status["from_round"] == 1 and status["published"] == "best round"
    assert "sh:NodeShape [[" not in (target / "SHACL.ttl").read_text(encoding="utf-8")


def own_bundle(tmp_path, name="run_r1"):
    """Free naming with no mapping in the loop (--loop-mapping none): the model's own vocabulary only."""
    from dataclasses import replace
    from rdflib import Namespace
    from loop_pipeline.answer_loop.vocabulary import Vocabulary, ontology_namespace
    from test_answer_loops import free_bundle
    bundle_dir, reference = free_bundle(tmp_path, name)
    vocabulary = Vocabulary(Namespace(reference["namespace"]), reference["terms"])
    status = json.loads((bundle_dir / "status.json").read_text(encoding="utf-8"))
    (bundle_dir / "status.json").write_text(json.dumps({**status, "gate": "self"}), encoding="utf-8")
    prefix = f"@prefix : <{reference['namespace']}> .\n"
    tests = vocabulary.model_terms(tests_md(prefix))
    (bundle_dir / "Tests.md").write_text(tests, encoding="utf-8")
    (bundle_dir / "mapping_eval.json").write_text(json.dumps(reference), encoding="utf-8")
    bundle = ShapeBundle.load(bundle_dir, "Easy")
    own = replace(bundle, mapping_source="own", vocabulary=Vocabulary(ontology_namespace(bundle.ontology), {}))
    return own, vocabulary, bundle_dir / "mapping_eval.json", tests


def test_own_vocabulary_prompt_has_no_standard_names(tmp_path):
    """Call B sees only the problem, the rules, its own ontology and SHACL: no gold names, no mapping task."""
    from test_answer_loops import with_mapping  # noqa: F401  (the call_b format, for contrast)
    bundle, vocabulary, _, _ = own_bundle(tmp_path)
    case, rules = case_for("Easy", "csv")
    model = FakeLLM([answer_for(case, vocabulary)])
    result = run_case(case, bundle, rules, config(tmp_path / "out"), gold_in_loop=False, client=model)
    prompt = model.calls[0]["messages"][0]["content"]
    assert "### MAPPING" not in prompt and "object property" not in prompt
    assert "Generated SHACL for this ontology" in prompt
    # The loop checks the answer graph as written; without a mapping there is no gold score yet.
    assert result["loop_conforms"] is True and result["rounds"] == 1
    assert result["gold_result"] is None and result["gold_pending"] is True
    assert result["loop_outcome"] == "solved" and result["mapping_source"] == "own"


def test_own_vocabulary_is_scored_with_a_mapping_written_outside_the_loop(tmp_path):
    from loop_pipeline.answer_loop.vocabulary import load_mapping
    bundle, vocabulary, mapping_file, _ = own_bundle(tmp_path)
    case, rules = case_for("Easy", "csv")
    model = FakeLLM([missing_placement(answer_for(case, vocabulary)), answer_for(case, vocabulary)])
    result = run_case(case, bundle, rules, config(tmp_path / "out"), gold_in_loop=False, client=model,
                      score_vocabulary=load_mapping(mapping_file))
    assert "### MAPPING" not in model.calls[1]["messages"][-1]["content"]
    assert result["rounds"] == 2 and result["outcome"] == "solved" and result["gold_pending"] is False


def test_cr_in_own_vocabulary_and_rescoring_afterwards(tmp_path, monkeypatch):
    """C+R without a mapping in the loop; rescore_loop2.py adds the gold score and the right choices later."""
    import rescore_loop2
    from loop_pipeline.answer_loop.vocabulary import load_mapping
    bundle, vocabulary, mapping_file, tests = own_bundle(tmp_path)
    case, _ = case_for("Easy", "csv")
    native = answer_for(case, vocabulary)
    ontology = bundle.ontology.read_text(encoding="utf-8")
    shacl = bundle.shacl.read_text(encoding="utf-8")
    replies = [missing_placement(native), request(STORED_QUOTE),
               loop1_reply(shacl + "\n# Rule 2 clarified.\n", ontology, tests), native]
    result, model = run(tmp_path, bundle, replies)
    assert "### MAPPING" not in model.calls[0]["messages"][0]["content"]
    assert result["revision"]["n_requests"] == 1 and result["revision"]["n_revised"] == 1
    assert result["gold_pending"] is True and result["revision"]["n_requests_right"] == 0
    assert all(c["right_choice"] is None for c in result["revision"]["choices"])

    out = tmp_path / "out"
    (out / "result.json").write_text(json.dumps(result, default=str), encoding="utf-8")
    monkeypatch.setattr(rescore_loop2, "bundle_of", lambda r: bundle)
    rescored = rescore_loop2.rescore(out / "result.json", load_mapping(mapping_file), mapping_file)
    assert rescored["gold_pending"] is False and rescored["outcome"] == "solved"
    assert rescored["gold_before_rescore"]["gold_result"] is None
    choices = rescored["revision"]["choices"]
    assert all(c["right_choice"] is not None for c in choices)
    # The request was about an answer that fails the gold check too (missing placement): not needed.
    assert rescored["revision"]["n_requests_unneeded"] == 1
    assert rescore_loop2.rescore(out / "result.json", load_mapping(mapping_file), mapping_file) is None


def test_deferred_gold_computes_nothing_gold_during_the_run(tmp_path, monkeypatch):
    """--defer-gold (fixed naming): no gold score until all answers are written; rescore_loop2.py adds it."""
    import rescore_loop2
    from loop_pipeline.answer_loop import checking
    bundle = self_bundle(tmp_path, NO_RULE_2)   # too lenient: a missing placement passes the own SHACL
    case, rules = case_for("Easy", "csv")
    answer = answer_for(case)
    replies = [missing_placement(answer), request(STORED_QUOTE, answer), "KEEP", answer]
    calls = []
    original = checking.AnswerChecker._validate
    monkeypatch.setattr(checking.AnswerChecker, "_validate",   # record every validation with the gold SHACL
                        lambda self, r, d, shapes, *a: (calls.append(1) if shapes == checking.GOLD_SHACL else None)
                        or original(self, r, d, shapes, *a))
    model = FakeLLM(replies)
    cfg = config(tmp_path / "out")
    cfg["run"]["max_rounds"] = 5
    result = run_case(case, bundle, rules, cfg, gold_in_loop=False, revisable=True, client=model, defer_gold=True)
    assert calls == [] and result["gold_pending"] is True and result["gold_deferred"] is True
    assert result["outcome"] is None and result["loop_outcome"] is not None
    assert all(c["gold_conforms"] is None for c in result["revision"]["choices"])

    out = tmp_path / "out"
    (out / "result.json").write_text(json.dumps(result, default=str), encoding="utf-8")
    monkeypatch.setattr(rescore_loop2, "bundle_of", lambda r: bundle)
    rescored = rescore_loop2.rescore(out / "result.json", None, None)
    assert rescored["gold_pending"] is False and rescored["outcome"] is not None
    assert all(c["right_choice"] is not None for c in rescored["revision"]["choices"])


def test_requests_over_the_limit_are_not_sent_to_loop1(tmp_path):
    """v3: at most max_requests requests per problem reach the Loop 1 model; later ones are logged only."""
    case, rules = case_for("Easy", "csv")
    answer = answer_for(case)
    replies = [answer,                        # B1: rejected by the too strict SHACL
               request(),                     # B2: request 1, no new answer
               "The shape checks Rule 4 as written.\n\nKEEP",   # A': the author keeps the files
               request(answer=answer),        # B3: request 2, over the limit of 1: not sent
               answer, answer]                # B4, B5
    model = FakeLLM(replies)
    cfg = config(tmp_path / "out")
    cfg["run"]["max_rounds"] = 5
    result = run_case(case, self_bundle(tmp_path, TOO_STRICT), rules, cfg, revisable=True, client=model,
                      max_requests=1)
    assert len(model.calls) == 6                                     # 5 call B rounds + 1 call A'
    assert "at most 1 revision requests" in model.calls[0]["messages"][0]["content"]
    assert "used all 1 revision requests" in model.calls[4]["messages"][-1]["content"]
    summary = result["revision"]
    assert summary["n_requests"] == 1 and summary["n_requests_ignored"] == 1
    assert summary["n_kept_by_author"] == 1 and result["max_revision_requests"] == 1


def test_last_history_keeps_only_the_latest_round(tmp_path):
    """v3: with feedback history "last" every call B sees system, problem, latest answer, latest feedback."""
    case, rules = case_for("Easy", "csv")
    answer = answer_for(case)
    model = FakeLLM([answer] * 4)
    cfg = config(tmp_path / "out")
    cfg["run"]["max_rounds"] = 4
    cfg["feedback"]["history"] = "last"
    result = run_case(case, self_bundle(tmp_path, TOO_STRICT), rules, cfg, client=model)
    assert [len(call["messages"]) for call in model.calls] == [2, 4, 4, 4]
    assert model.calls[3]["messages"][1]["content"] == case.text
    assert result["feedback_history"] == "last"


def test_c_r_runs_on_a_loop1_result_without_tests(tmp_path):
    # Setting J results have no Tests.md: the author writes its own examples with the revision,
    # and the revised files must pass them.
    case, _ = case_for("Easy", "csv")
    answer = answer_for(case)
    bundle = self_bundle(tmp_path, TOO_STRICT)
    (bundle.ontology.parent / "Tests.md").unlink()
    no_tests = ShapeBundle.load(bundle.ontology.parent, "Easy")
    result, model = run(tmp_path, no_tests, [answer, request(), loop1_reply()])
    loop1_call = model.calls[2]["messages"]
    assert "No examples were written for these files yet." in loop1_call[2]["content"]
    assert "keep (or write) a valid and an invalid example" in loop1_call[3]["content"]
    assert result["outcome"] == "solved" and result["revision"]["n_revised"] == 1
    assert (tmp_path / "out" / "revisions" / "rev1" / "Tests.md").is_file()
