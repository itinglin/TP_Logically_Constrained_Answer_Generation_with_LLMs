"""Reproduce strict mapping, PV2c, uncertain export and Windows hash failures offline."""

import copy
import hashlib
import json
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest
from rdflib import Graph, Literal, Namespace, OWL, RDF

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from evaluation import evaluation_pipeline as pipeline
from evaluation.call_c import inventory, validate_response
from evaluation.scoring_mapping import eden_profile_mapping, scoring_projection
from evaluation.text_provenance import hash_matches
from loop_pipeline.answer_loop import checking, vocabulary
from loop_pipeline import loop_checker

ROOT = Path(__file__).resolve().parents[1]
SRC = Namespace("https://compat.example/#")
EX = Namespace("http://example.org/bookshelf#")


@pytest.fixture
def fixture(tmp_path, monkeypatch):
    source = tmp_path / "source"
    reference = source / "loop_pipeline/pipeline_input/Ontology.ttl"
    reference.parent.mkdir(parents=True)
    reference.write_bytes((ROOT / "loop_pipeline/pipeline_input/Ontology.ttl").read_bytes())
    bundle = source / "bundle"
    bundle.mkdir()
    (bundle / "SHACL.ttl").write_text("# shapes context\n")
    prompt = tmp_path / "prompt.txt"
    prompt.write_text("Offline prompt\nNo requests\n")
    monkeypatch.setattr(pipeline, "PROMPT", prompt)
    monkeypatch.setattr(pipeline, "call_c", lambda *a, **k: pytest.fail("No API calls are allowed"))
    graph = Graph()
    for name in ("Book", "Shelf", "Topic", "Series"):
        graph.add((SRC[name], RDF.type, OWL.Class))
    properties = ("storedOn", "bookTopic", "bookSize", "isRare", "series", "collection", "shelfSize", "ParentTopic", "capacity")
    for name in properties:
        graph.add((SRC[name], RDF.type, OWL.DatatypeProperty if name in ("isRare", "capacity") else OWL.ObjectProperty))
    for name in ("bookSize", "collection", "shelfSize"):
        graph.add((SRC[name], RDF.type, OWL.DatatypeProperty))
    for name in ("Normal", "Large"):
        graph.add((SRC[name], RDF.type, OWL.NamedIndividual))
    graph.serialize(destination=bundle / "Ontology.ttl", format="turtle")
    source_inventory, reference_inventory = inventory(bundle / "Ontology.ttl"), inventory(reference)
    mapping = {"class_mappings": [], "property_mappings": [], "individual_mappings": []}
    for group, terms in (("class_mappings", "classes"), ("property_mappings", "properties"), ("individual_mappings", "individuals")):
        for term in source_inventory[terms]:
            name = term["uri"].split("#")[-1]
            entry = {"source_uri": term["uri"], "target_uri": str(EX[name]), "status": "mapped", "reason": "Fixture correspondence."}
            if group == "property_mappings":
                entry["direction"] = "same"
            if name == "ParentTopic":
                entry.update(target_uri=None, status="uncertain", direction=None)
            mapping[group].append(entry)
    llm = {"model": "offline", "temperature": 0}
    cache = tmp_path / "cache"
    registry = pipeline.MappingRegistry(source, cache, llm)
    _, record = registry.resolve(bundle)
    folder = cache / record["key"]
    folder.mkdir()
    raw = json.dumps(mapping, indent=2) + "\n"
    (folder / "llm_response.txt").write_text(raw)
    assessment = {"protocol": "call_c_v2", "mapping_valid": False, "error": "property type conflict",
                  "attempted_calls": 1, "llm": llm,
                  "inputs": {k: {"sha256": v} for k, v in record["hashes"].items()}}
    (folder / "assessment.json").write_text(json.dumps(assessment))
    (folder / "stats.json").write_text(json.dumps({"finish_reason": "stop"}))
    return SimpleNamespace(source=source, bundle=bundle, reference=reference, cache=cache, folder=folder,
                           source_inventory=source_inventory, reference_inventory=reference_inventory,
                           mapping=mapping, raw=raw, llm=llm, paths={"source": bundle / "Ontology.ttl", "shacl": bundle / "SHACL.ttl",
                                                                 "reference": reference, "prompt": prompt})


def test_one_bad_property_does_not_block_clean_placements(fixture):
    f = fixture
    with pytest.raises(ValueError, match="incompatible"):
        validate_response(f.raw, f.source_inventory, f.reference_inventory)
    hashes = {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in f.folder.iterdir()}
    registry = pipeline.MappingRegistry(f.source, f.cache, f.llm)
    result, record = registry.resolve(f.bundle)
    assert result and record["llm_mapping_valid"] is False
    assert record["mapping_origin"] == "automatic_scoring_projection"
    audit = record["scoring_scopes"]["placements"]
    assert audit["full_mapping_valid"] is False and audit["scoring_usable"] is True
    assert len(audit["ontology_abstentions"]) == 3
    assert result["mapping"]["property_mappings"][0]["target_uri"] == str(EX.storedOn)
    assert hashes == {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in f.folder.iterdir()}
    assert registry.new_calls == 0


@pytest.mark.parametrize("failure", ["uncertain", "missing", "unknown_uri", "duplicate", "direction"])
def test_required_placement_errors_still_block(fixture, failure):
    f = fixture
    mapping = copy.deepcopy(f.mapping)
    entry = next(e for e in mapping["property_mappings"] if e["target_uri"] == str(EX.storedOn))
    if failure == "uncertain":
        entry.update(status="uncertain", target_uri=None, direction=None)
    elif failure == "missing":
        mapping["property_mappings"].remove(entry)
    elif failure == "unknown_uri":
        entry["source_uri"] = "urn:invented"
    elif failure == "duplicate":
        mapping["property_mappings"].append(dict(entry))
    else:
        entry["direction"] = None
    with pytest.raises(ValueError):
        scoring_projection(json.dumps(mapping), f.source_inventory, f.reference_inventory)


def test_profile_scope_cannot_ignore_uncertain_book_size(fixture):
    f = fixture
    mapping = copy.deepcopy(f.mapping)
    next(e for e in mapping["property_mappings"] if e["target_uri"] == str(EX.bookSize)).update(
        status="uncertain", target_uri=None, direction=None)
    raw = json.dumps(mapping)
    assert scoring_projection(raw, f.source_inventory, f.reference_inventory)[1]["scoring_usable"]
    with pytest.raises(ValueError, match="bookSize"):
        scoring_projection(raw, f.source_inventory, f.reference_inventory, "profiles")


def test_nonessential_format_and_coverage_errors_are_audited_not_blocking(fixture):
    f = fixture
    entry = next(e for e in f.mapping["property_mappings"] if e["target_uri"] == str(EX.storedOn))
    minimal = {"property_mappings": [{k: v for k, v in entry.items() if k != "reason"}], "debug": "extra metadata"}
    projection, audit, _ = scoring_projection(json.dumps(minimal), f.source_inventory, f.reference_inventory)
    assert audit["full_mapping_valid"] is False and audit["scoring_usable"] is True
    assert projection["property_mappings"][0]["direction"] == "same"


def test_pv2c_new_free_bundle_scores_without_a_hardcoded_review(fixture, tmp_path):
    f = fixture
    graph = Graph()
    for book, size, rare in ((SRC.alpha, SRC.Normal, False), (SRC.beta, SRC.Large, True)):
        graph.add((book, RDF.type, SRC.Book))
        graph.add((book, SRC.bookTopic, SRC.Physics))
        graph.add((book, SRC.bookSize, size))
        graph.add((book, SRC.isRare, Literal(rare)))
        graph.add((book, SRC.storedOn, SRC.S1))
    graph.add((SRC.S1, SRC.capacity, Literal(999)))
    facts = {"books": {"originalA": {"topic": "Physics", "size": "Normal", "rare": False},
                        "originalB": {"topic": "Physics", "size": "Large", "rare": True}},
             "shelves": {"S1": {"capacity": 2, "size": "Oversized", "collection": "Special"}},
             "topics": {"Physics": []}}
    evaluator = pipeline.Evaluator.__new__(pipeline.Evaluator)
    evaluator.source, evaluator.artifacts, evaluator.gold_cache = f.source, tmp_path / "answers", {}
    evaluator.registry = pipeline.MappingRegistry(f.source, f.cache, f.llm)
    evaluator.gold = SimpleNamespace(lc=loop_checker, checking=checking, vocabulary=vocabulary)
    case = SimpleNamespace(facts=facts, expected_solvable=True, variant="pv2c")
    answer = "```turtle\n" + graph.serialize(format="turtle") + "```"
    result = evaluator.score({"variant": "pv2c", "naming": "free", "mapping_source": "own"}, case, answer, f.bundle, "case")
    assert result["validation_status"] == "gold_pass"
    assert result["profile_mapping_reviewed"] is False
    assert "strict_task_correct" not in result   # restated facts (capacity 999) are not scored
    data = Graph().parse(tmp_path / "answers/case/gold_data.ttl", format="turtle")
    assert (EX.S1, EX.capacity, Literal(2)) in data
    assert not any(v == Literal(999) for v in data.objects())
    assert evaluator.registry.new_calls == 0


def test_call_b_claim_cannot_override_independent_call_c(fixture, tmp_path):
    f = fixture
    evaluator = pipeline.Evaluator.__new__(pipeline.Evaluator)
    evaluator.source, evaluator.artifacts, evaluator.gold_cache = f.source, tmp_path / "scored", {}
    evaluator.registry = pipeline.MappingRegistry(f.source, f.cache, f.llm)
    evaluator.gold = SimpleNamespace(lc=loop_checker, checking=checking, vocabulary=vocabulary)
    case = SimpleNamespace(variant="pv1", expected_solvable=True,
        facts={"books": {"B1": {"topic": "Physics"}}, "shelves": {"S1": {"capacity": 2}}, "topics": {"Physics": []}})
    answer = '### MAPPING\n```json\n{"storedOn":"invented_wrong_relation"}\n```\n```turtle\n' + \
             f'@prefix : <{SRC}> . :B1 :storedOn :S1 .\n```'
    meta = {"variant": "pv1", "naming": "free", "mapping_source": "call_b"}
    result = evaluator.score(meta, case, answer, f.bundle, "good-c")
    assert result["task_correct"] is True
    changed = {"property_mappings": [{"source_uri": str(SRC.bookTopic), "target_uri": str(EX.storedOn),
                "status": "mapped", "direction": "same"}]}
    (f.folder / "llm_response.txt").write_text(json.dumps(changed))
    evaluator.registry = pipeline.MappingRegistry(f.source, f.cache, f.llm)
    result = evaluator.score(meta, case, answer, f.bundle, "different-c")
    assert result["task_correct"] is False and result["validation_status"] == "gold_violations"


def test_rescore_call_b_uses_external_mapping_on_a_copy(fixture, tmp_path, monkeypatch):
    import rescore_loop2
    f = fixture
    case = SimpleNamespace(variant="pv1", expected_solvable=True,
        facts={"books": {"B1": {"topic": "Physics"}}, "shelves": {"S1": {"capacity": 2}}, "topics": {"Physics": []}})
    bundle = vocabulary.ShapeBundle(f.bundle / "Ontology.ttl", f.bundle / "SHACL.ttl",
                {"difficulty": "Hard", "naming": "free"}, vocabulary.Vocabulary(SRC, {}), mapping_source="call_b")
    monkeypatch.setattr(rescore_loop2, "bundle_of", lambda meta: bundle)
    monkeypatch.setattr(rescore_loop2.ProblemCase, "load", lambda *a, **k: [case])
    folder = tmp_path / "copied-results"
    folder.mkdir()
    answer = '### MAPPING\n```json\n{"storedOn":"wrong"}\n```\n```turtle\n' + f'@prefix : <{SRC}> . :B1 :storedOn :S1 .\n```'
    record = {"mapping_source": "call_b", "naming": "free", "difficulty": "Hard", "case_id": "case", "variant": "pv1",
              "loop2_variant": "C", "rounds": 1, "answer": answer, "gold_pending": True, "model": "offline",
              "round_validator_result": {"conforms": False, "unsolvable": False}, "revision": None}
    (folder / "round.txt").write_text(answer)
    (folder / "stats.jsonl").write_text(json.dumps({"round": 1, "answer_file": "round.txt"}))
    path = folder / "result.json"
    path.write_text(json.dumps(record))
    mapping = tmp_path / "independent.json"
    mapping.write_text(json.dumps({"namespace": str(SRC), "terms": {"storedOn": "storedOn"}}))
    result = rescore_loop2.rescore(path, vocabulary.load_mapping(mapping), mapping)
    assert result["gold_conforms"] is True and result["outcome"] == "solved"
    assert result["evaluation_mapping_registry"][0]["mapping_origin"] == "explicit_external_mapping"


def test_eden_uncertain_term_is_blocked_instead_of_silently_renamed(fixture, tmp_path):
    f = fixture
    projection, _, _ = scoring_projection(f.raw, f.source_inventory, f.reference_inventory, "profiles")
    source = copy.deepcopy(f.source_inventory)
    source["individuals"].append({"uri": str(SRC.Physics), "types": [str(SRC.Topic)]})
    exported = eden_profile_mapping(projection, source, f.reference_inventory)
    path = tmp_path / "mapping.json"
    path.write_text(json.dumps(exported))
    vocab = vocabulary.load_mapping(path)
    graph = Graph()
    graph.add((SRC.Physics, SRC.ParentTopic, SRC.Science))
    graph.add((SRC.book, SRC.bookSize, SRC.Large))
    translated = vocab.translate(graph, to_gold=True)
    assert (EX.Physics, EX.ParentTopic, EX.Science) not in translated
    assert (EX.book, EX.bookSize, EX.Large) in translated
    assert any("__eval_unmapped_" in str(p) for p in translated.predicates())
    assert exported["evaluation_scope"] == "profiles_and_placements_only"


def test_eden_inverse_is_not_silently_dropped(fixture):
    f = fixture
    mapping = copy.deepcopy(f.mapping)
    next(e for e in mapping["property_mappings"] if e["target_uri"] == str(EX.storedOn))["direction"] = "inverse"
    projection, _, _ = scoring_projection(json.dumps(mapping), f.source_inventory, f.reference_inventory, "profiles")
    with pytest.raises(ValueError, match="inverse"):
        eden_profile_mapping(projection, f.source_inventory, f.reference_inventory)


def test_crlf_inputs_reuse_lf_cache_but_real_changes_do_not(fixture):
    f = fixture
    for path in f.paths.values():
        path.write_bytes(path.read_bytes().replace(b"\n", b"\r\n"))
    registry = pipeline.MappingRegistry(f.source, f.cache, f.llm)
    result, record = registry.resolve(f.bundle)
    assert result and record["key"] == f.folder.name
    assert registry.new_calls == 0
    ontology = f.bundle / "Ontology.ttl"
    ontology.write_bytes(ontology.read_bytes() + b"\r\n# Substantive change\r\n")
    changed = pipeline.MappingRegistry(f.source, f.cache, f.llm)
    assert changed.resolve(f.bundle)[0] is None


def test_legacy_crlf_cache_key_is_discovered_without_rewriting_it(fixture):
    f = fixture
    for path in f.paths.values():
        path.write_bytes(path.read_bytes().replace(b"\n", b"\r\n"))
    assessment = json.loads((f.folder / "assessment.json").read_text())
    hashes = {k: hashlib.sha256(p.read_bytes()).hexdigest() for k, p in f.paths.items()}
    assessment["inputs"] = {k: {"sha256": v} for k, v in hashes.items()}
    (f.folder / "assessment.json").write_text(json.dumps(assessment))
    signature = {"protocol": "call_c_v2", "hashes": hashes, "llm": f.llm}
    legacy = f.cache / hashlib.sha256(json.dumps(signature, sort_keys=True).encode()).hexdigest()
    f.folder.rename(legacy)
    registry = pipeline.MappingRegistry(f.source, f.cache, f.llm)
    result, record = registry.resolve(f.bundle)
    assert result and record["legacy_cache_directory"] == legacy.name
    assert not (f.cache / record["key"]).exists()


def test_review_hashes_accept_crlf_but_not_changed_contents(tmp_path):
    path = tmp_path / "text"
    lf = b"first\nsecond\n"
    path.write_bytes(lf.replace(b"\n", b"\r\n"))
    assert hash_matches(hashlib.sha256(lf).hexdigest(), path)
    crlf_hash = hashlib.sha256(path.read_bytes()).hexdigest()
    path.write_bytes(lf)
    assert hash_matches(crlf_hash, path)
    path.write_bytes(b"first\nchanged\n")
    assert not hash_matches(crlf_hash, path)


def test_reviewed_override_hash_is_portable_and_assistance_stays_visible(fixture):
    f = fixture
    selected = f.folder / "reviewed_mapping.json"
    selected.write_text(f.raw)
    placement = next(e for e in f.mapping["property_mappings"] if e["target_uri"] == str(EX.storedOn))
    review = {"scope": "placement_conversion_only", "decision": "supported_for_scope",
              "mapping_sha256": hashlib.sha256(selected.read_bytes()).hexdigest(),
              "source_ontology_sha256": hashlib.sha256(f.paths["source"].read_bytes()).hexdigest(),
              "source_shacl_sha256": hashlib.sha256(f.paths["shacl"].read_bytes()).hexdigest(),
              "reference_ontology_sha256": hashlib.sha256(f.reference.read_bytes()).hexdigest(),
              "placement_correspondence": {k: placement[k] for k in ("source_uri", "target_uri", "direction")}}
    (f.folder / "placement_review.json").write_text(json.dumps(review))
    for path in [*f.paths.values(), selected]:
        path.write_bytes(path.read_bytes().replace(b"\n", b"\r\n"))
    registry = pipeline.MappingRegistry(f.source, f.cache, f.llm)
    result, record = registry.resolve(f.bundle)
    assert result and record["placement_reviewed"]
    assert record["mapping_origin"] == "reviewed_override"
    selected.write_text(f.raw.replace("Fixture correspondence.", "A changed claim."))
    assert pipeline.MappingRegistry(f.source, f.cache, f.llm).resolve(f.bundle)[0] is None


def test_incomplete_response_is_not_rescued(fixture):
    f = fixture
    (f.folder / "stats.json").write_text(json.dumps({"finish_reason": "length"}))
    result, record = pipeline.MappingRegistry(f.source, f.cache, f.llm).resolve(f.bundle)
    assert result is None and "Incomplete" in record["error"]


def test_failed_raw_mapping_uses_raw_response_not_an_untracked_edited_copy(fixture):
    f = fixture
    (f.folder / "mapping.json").write_text("{}")
    result, record = pipeline.MappingRegistry(f.source, f.cache, f.llm).resolve(f.bundle)
    assert result
    assert record["scoring_scopes"]["placements"]["selected_input_file"] == "llm_response.txt"


def test_placement_only_override_does_not_remove_pv2c_profile_evidence(fixture):
    f = fixture
    amended = copy.deepcopy(f.mapping)
    for entry in amended["property_mappings"]:
        if entry["source_uri"].split("#")[-1] in ("bookSize", "collection", "shelfSize"):
            entry.update(status="uncertain", target_uri=None, direction=None)
    selected = f.folder / "reviewed_mapping.json"
    selected.write_text(json.dumps(amended))
    placement = next(e for e in f.mapping["property_mappings"] if e["target_uri"] == str(EX.storedOn))
    review = {"scope": "placement_conversion_only", "decision": "supported_for_scope",
              "mapping_sha256": hashlib.sha256(selected.read_bytes()).hexdigest(),
              "source_ontology_sha256": hashlib.sha256(f.paths["source"].read_bytes()).hexdigest(),
              "source_shacl_sha256": hashlib.sha256(f.paths["shacl"].read_bytes()).hexdigest(),
              "reference_ontology_sha256": hashlib.sha256(f.reference.read_bytes()).hexdigest(),
              "placement_correspondence": {k: placement[k] for k in ("source_uri", "target_uri", "direction")}}
    (f.folder / "placement_review.json").write_text(json.dumps(review))
    registry = pipeline.MappingRegistry(f.source, f.cache, f.llm)
    assert registry.resolve(f.bundle)[0]
    profile, record = registry.resolve(f.bundle, scope="profiles")
    assert profile and record["placement_override_not_applied_to_profiles"]
    assert record["scoring_scopes"]["placements"]["mapping_origin"] == "reviewed_override"
    assert record["scoring_scopes"]["profiles"]["mapping_origin"] == "automatic_scoring_projection"
    assert record["has_reviewed_override"]
