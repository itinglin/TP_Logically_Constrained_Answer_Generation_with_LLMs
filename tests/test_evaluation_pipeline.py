"""Check version selection, mapping cache and Gold denominators without LLM calls."""

import json
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest
from rdflib import Graph, Literal, Namespace

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from evaluation import evaluation_pipeline as pipeline
from evaluation.call_c import run as offline_call_c


def make_history(tmp_path, variant="C+R"):
    original = tmp_path / "Shape synthesis loop/Loop1_output_self/model/free/Hard/run"
    original.mkdir(parents=True)
    folder = tmp_path / "loop_pipeline/results/model/run/hard_001_pv1"
    revised = folder / "revisions/rev1"
    revised.mkdir(parents=True)
    for name in ("Ontology.ttl", "SHACL.ttl"):
        (revised / name).write_text("# revised")
    answer = "```turtle\n<urn:b> <urn:old-placement> <urn:s> .\n```"
    later = "### REVISION REQUEST\nPlease reconsider the constraint."
    (folder / "round1.txt").write_text(answer)
    (folder / "round2.txt").write_text(later)
    (folder / "stats.jsonl").write_text("\n".join(json.dumps({"round": n, "answer_file": f"round{n}.txt"}) for n in (1, 2)))
    meta = {"shape_gate": "self", "shape_model": "model", "naming": "free", "difficulty": "Hard", "shape_run": "run",
            "loop2_variant": variant, "rounds": 2, "answer": answer,
            "revision": {"revisions": [{"reply": 1, "accepted": True,
                  "files": revised.relative_to(tmp_path).as_posix().replace("/", "\\")}]}}
    return original, revised, folder, meta


def test_same_reply_revision_does_not_change_answer_origin(tmp_path):
    original, revised, folder, meta = make_history(tmp_path)
    history, final = pipeline.answer_timeline(tmp_path, folder, meta, lambda text: "```turtle" in text, lambda text: False)
    assert history[1]["before_bundle"] == original
    assert history[1]["answer_bundle"] == original
    assert history[1]["validation_bundle"] == revised
    assert history[2]["before_bundle"] == revised
    assert final["answer_bundle"] == original
    assert final["answer_origin_round"] == 1
    assert final["validation_bundle"] == revised
    assert not final["is_new_answer"]


def test_non_revision_reply_without_turtle_fence_is_still_the_answer(tmp_path):
    original, revised, folder, meta = make_history(tmp_path, "C")
    meta["revision"] = None
    meta["answer"] = (folder / "round2.txt").read_text()
    history, final = pipeline.answer_timeline(tmp_path, folder, meta, lambda text: "```turtle" in text, lambda text: False)
    assert final["answer"] == meta["answer"]
    assert final["answer_origin_round"] == 2
    assert final["answer_bundle"] == original


def test_empty_revision_history_is_a_missing_answer_not_a_corrupt_run(tmp_path):
    _, _, folder, meta = make_history(tmp_path)
    meta.update(answer="", revision=None)
    for number in (1, 2):
        (folder / f"round{number}.txt").write_text("")
    history, final = pipeline.answer_timeline(tmp_path, folder, meta, bool, lambda text: False)
    assert not any(item["is_new_answer"] for item in history.values())
    assert final["answer"] == "" and final["answer_origin_round"] is None
    (folder / "round1.txt").write_text("previous answer")
    with pytest.raises(ValueError, match="disagrees"):
        pipeline.answer_timeline(tmp_path, folder, meta, bool, lambda text: False)


def test_missing_history_or_different_final_is_not_guessed(tmp_path):
    _, _, folder, meta = make_history(tmp_path)
    meta["answer"] = "different final answer"
    with pytest.raises(ValueError, match="disagrees"):
        pipeline.answer_timeline(tmp_path, folder, meta, lambda text: "```turtle" in text, lambda text: False)
    (folder / "stats.jsonl").write_text(json.dumps({"round": 2, "answer_file": "round2.txt"}))
    with pytest.raises(ValueError, match="Incomplete"):
        pipeline.answer_timeline(tmp_path, folder, meta, lambda text: True, lambda text: False)


def setup_registry(tmp_path):
    source = tmp_path / "source"
    reference = source / "loop_pipeline/pipeline_input/Ontology.ttl"
    reference.parent.mkdir(parents=True)
    reference.write_bytes((ROOT / "loop_pipeline/pipeline_input/Ontology.ttl").read_bytes())
    bundle = source / "bundle"
    bundle.mkdir()
    case = ROOT / "evaluation/test_cases/different_namespaces"
    (bundle / "Ontology.ttl").write_bytes((case / "source.ttl").read_bytes())
    (bundle / "SHACL.ttl").write_text("# empty valid SHACL graph\n")
    expected = json.loads((case / "expected.json").read_text())
    expected["individual_mappings"] = []
    return source, bundle, expected


def test_exact_input_cache_is_used_and_revision_shape_change_gets_new_key(tmp_path, monkeypatch):
    source, bundle, expected = setup_registry(tmp_path)
    calls = []

    def fake(source_path, reference_path, output, **kwargs):
        calls.append(str(output))
        return offline_call_c(source_path, reference_path, output, shacl_path=kwargs["shacl_path"],
                              llm=kwargs["llm"], response_text=json.dumps(expected))

    monkeypatch.setattr(pipeline, "call_c", fake)
    monkeypatch.setenv("MAKI_API_KEY", "offline-fixture")
    llm = {"model": "offline", "temperature": 0, "api_key": "must-not-be-recorded"}
    cache = tmp_path / "cache"
    first = pipeline.MappingRegistry(source, cache, llm, True)
    a, r1 = first.resolve(bundle)
    b, _ = first.resolve(bundle)
    assert a and b and len(calls) == 1
    assert "api_key" not in r1["llm"]
    second = pipeline.MappingRegistry(source, cache, llm, False)
    c, _ = second.resolve(bundle)
    assert c and len(calls) == 1
    (bundle / "SHACL.ttl").write_text("# a different revision\n")
    third = pipeline.MappingRegistry(source, cache, llm, True)
    d, r2 = third.resolve(bundle)
    assert d and len(calls) == 2
    assert r1["key"] != r2["key"]


def test_failed_mapping_is_retained_and_not_retried(tmp_path, monkeypatch):
    source, bundle, _ = setup_registry(tmp_path)
    calls = []

    def fail(source_path, reference_path, output, **kwargs):
        calls.append(1)
        output.mkdir()
        (output / "assessment.json").write_text(json.dumps({"mapping_valid": False, "attempted_calls": 1}))
        raise RuntimeError("Injected client failure")

    monkeypatch.setattr(pipeline, "call_c", fail)
    monkeypatch.setenv("MAKI_API_KEY", "offline-fixture")
    cache = tmp_path / "cache"
    first = pipeline.MappingRegistry(source, cache, {"model": "offline", "temperature": 0}, True)
    assert first.resolve(bundle)[0] is None
    assert first.new_calls == 1
    second = pipeline.MappingRegistry(source, cache, {"model": "offline", "temperature": 0}, True)
    assert second.resolve(bundle)[0] is None
    assert calls == [1]
    assert second.new_calls == 0


def test_offline_missing_mapping_is_pending_without_a_request(tmp_path):
    source, bundle, _ = setup_registry(tmp_path)
    registry = pipeline.MappingRegistry(source, tmp_path / "cache", {"model": "offline", "temperature": 0})
    entry, record = registry.resolve(bundle)
    assert entry is None and record["status"] == "mapping_missing"
    assert registry.new_calls == 0


def test_equivalent_ontology_reuse_is_opt_in_and_does_not_transfer_shape_claims(tmp_path, monkeypatch):
    source, bundle, expected = setup_registry(tmp_path)
    monkeypatch.setenv("MAKI_API_KEY", "offline-fixture")
    def fake(source_path, reference_path, output, **kwargs):
        return offline_call_c(source_path, reference_path, output, shacl_path=kwargs["shacl_path"],
                              llm=kwargs["llm"], response_text=json.dumps(expected))
    monkeypatch.setattr(pipeline, "call_c", fake)
    llm, cache = {"model": "offline", "temperature": 0}, tmp_path / "cache"
    first = pipeline.MappingRegistry(source, cache, llm, True)
    assert first.resolve(bundle)[0]
    revised = source / "revision"
    revised.mkdir()
    Graph().parse(bundle / "Ontology.ttl", format="turtle").serialize(destination=revised / "Ontology.ttl", format="turtle")
    (revised / "SHACL.ttl").write_text("<urn:new> <urn:rule> <urn:changed> .")
    conservative = pipeline.MappingRegistry(source, cache, llm)
    assert conservative.resolve(revised)[0] is None
    scoped = pipeline.MappingRegistry(source, cache, llm, reuse_equivalent_ontology=True)
    donor, _ = scoped.resolve(bundle)
    transferred, record = scoped.resolve(revised)
    assert transferred["mapping"] == donor["mapping"]
    assert record["ontology_graph_isomorphic"] is True
    assert record["shape_correspondences_transferred"] is False
    assert record["placement_reviewed"] is False and record["llm_mapping_valid"] is None
    assert scoped.new_calls == 0
    (revised / "Ontology.ttl").write_text((bundle / "Ontology.ttl").read_text() + '\n<urn:new> <urn:meaning> <urn:changed> .')
    fresh = pipeline.MappingRegistry(source, cache, llm, reuse_equivalent_ontology=True)
    fresh.resolve(bundle)
    assert fresh.resolve(revised)[0] is None


def test_pending_mapping_is_excluded_from_score_denominator_and_conditions_stay_separate():
    base = {"dataset": "main", "model": "model", "variant": "C", "wording": "pv1", "difficulty": "Hard",
            "condition": "verified", "shape_model": "model", "shape_run": "run", "gold_conforms": None}
    rows = [{**base, "expected_solvable": True, "task_correct": True, "gold_conforms": True},
            {**base, "expected_solvable": True, "task_correct": None},
            {**base, "expected_solvable": False, "task_correct": True},
            {**base, "dataset": "stress", "condition": "unverified", "expected_solvable": True, "task_correct": False}]
    a, b = pipeline.summary_rows(rows)
    assert a["attempts"] == 3 and a["task_checked"] == 2 and a["pending"] == 1
    assert a["S_denominator"] == a["U_denominator"] == 1
    assert a["H"] == 1
    assert b["attempts"] == 1 and b["S"] == 0 and b["H"] is None


def test_live_hook_keeps_eden_script_and_disables_only_legacy_mapping(tmp_path, monkeypatch):
    (tmp_path / "run_loop2_self.sh").write_text("# fixture, never executed")
    calls = []
    monkeypatch.setenv("MAPPING_MODEL", "legacy-mapper")
    monkeypatch.setenv("NAMING", "free")
    monkeypatch.setattr(pipeline.subprocess, "run", lambda *a, **k: calls.append((a, k)))
    pipeline.run_loop2_hook(tmp_path, "test-model")
    args, kwargs = calls[0]
    assert args[0][-1] == "test-model"
    assert kwargs["check"] is True
    assert kwargs["env"]["MAPPING_MODEL"] == ""
    assert kwargs["env"]["NAMING"] == "free"


def test_windows_paths_are_normalized_and_escaping_paths_fail(tmp_path):
    assert pipeline.local_path(tmp_path, "revisions\\rev1") == tmp_path / "revisions/rev1"
    with pytest.raises(ValueError, match="escapes"):
        pipeline.local_path(tmp_path, "../outside")


def test_reviewed_override_is_separate_from_failed_llm_output_and_requires_review(tmp_path):
    source, bundle, expected = setup_registry(tmp_path)
    llm = {"model": "offline", "temperature": 0}
    cache = tmp_path / "cache"
    initial = pipeline.MappingRegistry(source, cache, llm)
    _, record = initial.resolve(bundle)
    folder = cache / record["key"]
    folder.mkdir()
    original = "invalid original response"
    (folder / "llm_response.txt").write_text(original)
    (folder / "assessment.json").write_text(json.dumps({"mapping_valid": False, "attempted_calls": 1,
        "llm": llm, "inputs": {k: {"sha256": v} for k, v in record["hashes"].items()}}))
    raw = json.dumps(expected).encode()
    (folder / "reviewed_mapping.json").write_bytes(raw)
    unresolved = pipeline.MappingRegistry(source, cache, llm)
    assert unresolved.resolve(bundle)[0] is None
    entry = next(e for e in expected["property_mappings"] if e["target_uri"] == str(pipeline.STORED_ON))
    review = {"scope": "placement_conversion_only", "decision": "supported_for_scope",
              "mapping_sha256": pipeline.digest(raw), "source_ontology_sha256": record["hashes"]["source"],
              "source_shacl_sha256": record["hashes"]["shacl"], "reference_ontology_sha256": record["hashes"]["reference"],
              "placement_correspondence": {k: entry[k] for k in ("source_uri", "target_uri", "direction")}}
    (folder / "placement_review.json").write_text(json.dumps(review))
    resolved = pipeline.MappingRegistry(source, cache, llm)
    result, record = resolved.resolve(bundle)
    assert result and record["mapping_origin"] == "reviewed_override"
    assert record["llm_mapping_valid"] is False and record["placement_reviewed"]
    assert (folder / "llm_response.txt").read_text() == original
    assert resolved.new_calls == 0


def fake_evaluator(tmp_path, monkeypatch, validator_error=False):
    source, gold = Namespace("https://source.example/#"), Namespace("http://example.org/bookshelf#")
    graph = Graph()
    graph.add((source.B1, source.placed, source.S1))
    graph.add((source.S1, source.capacity, Literal(999)))
    facts = {"books": {"B1": {}}, "shelves": {"S1": {"capacity": 2}}}
    calls = []

    def trusted(case_facts, decisions):
        assert case_facts is facts
        data = Graph()
        data.add((gold.S1, gold.capacity, Literal(case_facts["shelves"]["S1"]["capacity"])))
        for book, shelf in decisions:
            data.add((gold[book], gold.storedOn, gold[shelf]))
        return data

    def validate(data, *args, **kwargs):
        calls.append(data)
        assert (gold.S1, gold.capacity, Literal(2)) in data
        assert not any(v == Literal(999) for v in data.objects())
        assert kwargs["consistency"] == "shacl"
        if validator_error:
            raise RuntimeError("Injected SHACL runtime failure")
        return [], "Validation Report: conforms"

    mapping = {"property_mappings": [{"source_uri": str(source.placed), "target_uri": str(gold.storedOn),
                                      "status": "mapped", "direction": "same"}]}
    evaluator = pipeline.Evaluator.__new__(pipeline.Evaluator)
    evaluator.source, evaluator.artifacts, evaluator.gold_cache = tmp_path, tmp_path / "answers", {}
    evaluator.registry = SimpleNamespace(resolve=lambda bundle: ({"mapping": mapping}, {"key": "fixture", "placement_reviewed": True}))
    checker = SimpleNamespace(_parse=lambda answer: (graph, {"graded_block": "1/1", "violations": []}, None))
    evaluator.gold = SimpleNamespace(
        lc=SimpleNamespace(EX=gold, claims_unsolvable=lambda text: text == "UNSOLVABLE", shacl_check=validate),
        vocabulary=SimpleNamespace(ontology_namespace=lambda path: source, Vocabulary=lambda *a: None),
        checking=SimpleNamespace(AnswerChecker=lambda *a: checker, trusted_graph=trusted,
                                 build_expected_graph=lambda facts: Graph(), GOLD_SHACL="existing-shapes", GOLD_ONTOLOGY="existing-ontology"))
    monkeypatch.setattr(pipeline, "inventory", lambda path: {"properties": [{"uri": str(source.placed)}, {"uri": str(source.capacity)}]})
    case = SimpleNamespace(facts=facts, expected_solvable=True)
    meta = {"variant": "pv1", "naming": "free", "mapping_source": "own"}
    return evaluator, case, meta, calls


def test_answer_facts_cannot_replace_trusted_facts_in_gold_input(tmp_path, monkeypatch):
    evaluator, case, meta, calls = fake_evaluator(tmp_path, monkeypatch)
    result = evaluator.score(meta, case, "RDF answer", tmp_path, "example")
    assert result["gold_conforms"] is True and result["task_correct"] is True
    assert len(calls) == 1
    assert (tmp_path / "answers/example/gold_data.ttl").exists()
    assert "strict_task_correct" not in result   # one score only


def test_changed_capacity_in_the_answer_does_not_change_the_score(tmp_path, monkeypatch):
    evaluator, case, meta, _ = fake_evaluator(tmp_path, monkeypatch)
    entry, record = evaluator.registry.resolve(tmp_path)
    entry["mapping"]["property_mappings"].append({"source_uri": "https://source.example/#capacity",
        "target_uri": "http://example.org/bookshelf#capacity", "status": "mapped", "direction": "same"})
    result = evaluator.score(meta, case, "RDF answer", tmp_path, "changed-capacity")
    assert result["gold_conforms"] is result["task_correct"] is True
    assert (tmp_path / "answers/changed-capacity/raw_answer.ttl").exists()


def test_saved_gold_cache_requires_equal_graphs_and_consistent_verdicts(tmp_path):
    connected = tmp_path / "old"
    artifact = connected / "answers/case"
    artifact.mkdir(parents=True)
    graph = Graph().parse(data="<urn:b> <urn:on> <urn:s> .", format="turtle")
    graph.serialize(destination=artifact / "gold_data.ttl", format="turtle")
    row = {"gold_conforms": True, "artifact_path": "answers/case",
           "details": {"violations": [], "raw_report": "conforms"}}
    path = connected / "gold_details.jsonl"
    path.write_text(json.dumps(row) + "\n")
    evaluator = pipeline.Evaluator.__new__(pipeline.Evaluator)
    evaluator.gold_cache = {}
    assert evaluator.reuse_gold(connected) == 1
    assert frozenset(graph) in evaluator.gold_cache
    assert frozenset(Graph().parse(data="<urn:b> <urn:on> <urn:other> .", format="turtle")) not in evaluator.gold_cache
    row["gold_conforms"] = False
    path.write_text(json.dumps(row) + "\n")
    with pytest.raises(ValueError, match="verdict and report disagree"):
        evaluator.reuse_gold(connected)


def test_broken_gold_shapes_are_not_counted_as_answer_rule_violations(tmp_path, monkeypatch):
    evaluator, case, meta, calls = fake_evaluator(tmp_path, monkeypatch, validator_error=True)
    result = evaluator.score(meta, case, "RDF answer", tmp_path, "example")
    assert result["validation_status"] == "gold_validator_error"
    assert result["gold_conforms"] is result["task_correct"] is None
    assert result["violated_rule_ids"] == ""


def test_unsolvable_uses_solver_backed_case_not_mapping_or_gold_rdf(tmp_path, monkeypatch):
    evaluator, case, meta, calls = fake_evaluator(tmp_path, monkeypatch)
    wrong = evaluator.score(meta, case, "UNSOLVABLE", None, "no-rdf")
    assert wrong["validation_status"] == "unsolvable_incorrect"
    assert wrong["task_correct"] is False
    case.expected_solvable = False
    correct = evaluator.score(meta, case, "UNSOLVABLE", None, "no-rdf")
    assert correct["task_correct"] is True
    assert not calls


def test_rules_outside_the_problem_scope_are_not_claimed_checked(tmp_path, monkeypatch):
    evaluator, case, meta, calls = fake_evaluator(tmp_path, monkeypatch)
    result = evaluator.score(meta, case, "RDF answer", tmp_path, "example", {1, 2, 3, 4, 8})
    assert result["checked_rule_ids"] == "2;3;4"


def test_opt_in_experiment_hook_runs_before_automatic_evaluation(tmp_path, monkeypatch):
    from contextlib import contextmanager
    steps = []

    @contextmanager
    def source(*args):
        yield tmp_path, None

    def evaluate(*args):
        steps.append("evaluate")
        return [], [], [], []

    monkeypatch.setattr(pipeline, "run_loop2_hook", lambda *a: steps.append("loop2"))
    monkeypatch.setattr(pipeline, "source_tree", source)
    monkeypatch.setattr(pipeline, "MappingRegistry", lambda *a: SimpleNamespace(new_calls=0))
    monkeypatch.setattr(pipeline, "evaluate", evaluate)
    monkeypatch.setattr(pipeline, "write_report", lambda *a: None)
    out = tmp_path / "output"
    pipeline.main(["--source-root", str(tmp_path), "--run-loop2-model", "fixture-model", "--output", str(out)])
    assert steps == ["loop2", "evaluate"]
    assert json.loads((out / "run.json").read_text())["loop_experiments_rerun"] is True
