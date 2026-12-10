"""Independent mapping generation and validation; no network or API key needed."""

import copy
import json
import subprocess
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest
from rdflib.namespace import OWL

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from evaluation import mapping_generator as mg

EXAMPLES = ROOT / "evaluation/examples"
SOURCE = EXAMPLES / "mock_generated_ontology.ttl"
REFERENCE = ROOT / "loop_pipeline/pipeline_input/Ontology.ttl"
RESPONSE = (EXAMPLES / "mock_llm_response.json").read_text(encoding="utf-8")


@pytest.fixture
def inventories():
    return mg.extract_terms(SOURCE), mg.extract_terms(REFERENCE)


def test_offline_generation_never_loads_client_or_config(tmp_path, monkeypatch):
    def forbidden():
        pytest.fail("Offline generation must not load the LLM wrapper")

    monkeypatch.delenv("MAKI_API_KEY", raising=False)
    monkeypatch.setattr(mg, "_existing_call_llm", forbidden)
    output = tmp_path / "nested/mapping.json"
    mapping = mg.generate_mapping(SOURCE, REFERENCE, output, response_text=RESPONSE)
    assert json.loads(output.read_text()) == mapping == json.loads(RESPONSE)
    properties = {p["source_uri"].split("#")[-1]: p for p in mapping["property_mappings"]}
    assert properties["holdsVolume"]["direction"] == "inverse"
    assert properties["slotLimit"]["target_uri"] == "http://example.org/bookshelf#capacity"
    assert properties["capacity"]["status"] == "unmapped"
    assert properties["marker"]["status"] == "uncertain"


def test_extract_full_uris_and_semantic_context(inventories):
    source, reference = inventories
    assert len(source["classes"]) == 3
    assert len(source["properties"]) == 5
    props = {p["uri"]: p for p in source["properties"]}
    holds = props["https://example.org/mock-library#holdsVolume"]
    assert holds["domain"] == ["https://example.org/mock-library#Rack"]
    assert holds["range"] == ["https://example.org/mock-library#Volume"]
    assert "shelf to book" in holds["descriptions"][0]
    assert str(OWL.ObjectProperty) in holds["types"]
    assert len(reference["classes"]) == 7
    assert len(reference["properties"]) == 9
    assert all("Normal" not in term["uri"] for terms in reference.values() for term in terms)


def test_plain_rdfs_terms_and_multiple_namespaces(tmp_path):
    ontology = tmp_path / "rdfs.ttl"
    ontology.write_text('''
        @prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
        @prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
        @prefix skos: <http://www.w3.org/2004/02/skos/core#> .
        <urn:one:Thing> a rdfs:Class ; skos:definition "A thing" .
        <urn:two:link> a rdf:Property ; rdfs:domain <urn:one:Thing> .
    ''', encoding="utf-8")
    terms = mg.extract_terms(ontology)
    assert terms["classes"][0]["uri"] == "urn:one:Thing"
    assert terms["classes"][0]["descriptions"] == ["A thing"]
    assert terms["properties"][0]["uri"] == "urn:two:link"


@pytest.mark.parametrize("mutation,match", [
    (lambda m: m.update(extra=[]), "Expected exactly"),
    (lambda m: m.update(class_mappings={}), "must be an array"),
    (lambda m: m["class_mappings"][0].update(source_uri="urn:invented"), "Unknown source"),
    (lambda m: m["class_mappings"][0].update(target_uri="urn:invented"), "Unknown reference"),
    (lambda m: m["class_mappings"][0].update(target_uri="http://example.org/bookshelf#storedOn"), "Unknown reference classes"),
    (lambda m: m["class_mappings"][0].update(source_uri="https://example.org/mock-library#slotLimit"), "Unknown source classes"),
    (lambda m: m["class_mappings"].pop(), "missing decisions"),
    (lambda m: m["class_mappings"].append(copy.deepcopy(m["class_mappings"][0])), "Duplicate source"),
    (lambda m: m["class_mappings"][0].update(status="likely"), "invalid status"),
    (lambda m: m["class_mappings"][0].update(reason="  "), "reason must be nonempty"),
    (lambda m: m["class_mappings"][0].update(direction="same"), "needs exactly"),
    (lambda m: m["class_mappings"][0].update(target_uri=None), "Unknown reference"),
    (lambda m: m["property_mappings"][0].update(direction="backward"), "must be same or inverse"),
    (lambda m: m["property_mappings"][0].update(target_uri="http://example.org/bookshelf#capacity"), "incompatible"),
    (lambda m: m["property_mappings"][4].update(direction="inverse"), "inverse requires"),
    (lambda m: m["property_mappings"][1].update(target_uri="http://example.org/bookshelf#capacity"), "requires null"),
    (lambda m: m["property_mappings"][3].update(direction="same"), "requires null"),
    (lambda m: m["class_mappings"][0].update(source_uri=[]), "Unknown source"),
    (lambda m: m["class_mappings"][0].update(target_uri={}), "Unknown reference"),
    (lambda m: m["class_mappings"][0].update(status=[]), "invalid status"),
])
def test_reject_invalid_mappings(inventories, mutation, match):
    mapping = json.loads(RESPONSE)
    mutation(mapping)
    with pytest.raises(ValueError, match=match):
        mg.validate_mapping(json.dumps(mapping), *inventories)


@pytest.mark.parametrize("response", ["not json", "```json\n{}\n```", "[]", '{"class_mappings": [], "class_mappings": []}'])
def test_reject_invalid_json_or_duplicate_keys(inventories, response):
    with pytest.raises(ValueError):
        mg.validate_mapping(response, *inventories)


def test_invalid_response_preserves_existing_output(tmp_path):
    output = tmp_path / "mapping.json"
    output.write_text("previous result", encoding="utf-8")
    with pytest.raises(ValueError):
        mg.generate_mapping(SOURCE, REFERENCE, output, response_text="{}")
    assert output.read_text() == "previous result"


@pytest.mark.parametrize("response,finish,valid", [
    (RESPONSE, "stop", True), ("{}", "stop", False), (RESPONSE, "length", False),
])
def test_real_wrapper_exactly_one_call(tmp_path, response, finish, valid):
    calls = []

    def create(**kwargs):
        calls.append(kwargs)
        return SimpleNamespace(usage=None, choices=[SimpleNamespace(
            message=SimpleNamespace(content=response), finish_reason=finish)])

    client = SimpleNamespace(chat=SimpleNamespace(completions=SimpleNamespace(create=create)))
    output = tmp_path / "mapping.json"
    kwargs = dict(llm={"model": "fake-model", "temperature": 0.1, "max_tokens": 2048}, client=client)
    if valid:
        mg.generate_mapping(SOURCE, REFERENCE, output, **kwargs)
        assert output.exists()
    else:
        with pytest.raises(ValueError):
            mg.generate_mapping(SOURCE, REFERENCE, output, **kwargs)
        assert not output.exists()
    assert len(calls) == 1
    assert calls[0]["model"] == "fake-model"
    assert calls[0]["temperature"] == 0.1
    assert calls[0]["max_tokens"] == 2048
    assert "Matching local names alone" in calls[0]["messages"][0]["content"]
    assert "https://example.org/mock-library#holdsVolume" in calls[0]["messages"][1]["content"]


def test_client_creation_disables_retries(tmp_path, monkeypatch):
    import openai

    options = {}

    def create(**kwargs):
        return SimpleNamespace(usage=None, choices=[SimpleNamespace(
            message=SimpleNamespace(content=RESPONSE), finish_reason="stop")])

    def fake_openai(**kwargs):
        options.update(kwargs)
        return SimpleNamespace(chat=SimpleNamespace(completions=SimpleNamespace(create=create)))

    monkeypatch.setenv("MAKI_API_KEY", "fake-test-key")
    monkeypatch.setattr(openai, "OpenAI", fake_openai)
    mg.generate_mapping(SOURCE, REFERENCE, tmp_path / "mapping.json",
                        llm={"model": "fake-model", "temperature": 0, "base_url": "https://example.invalid/v1"})
    assert options["max_retries"] == 0
    assert options["api_key"] == "fake-test-key"
    assert options["base_url"] == "https://example.invalid/v1"


def test_missing_key_fails_before_network(tmp_path, monkeypatch):
    monkeypatch.delenv("MAKI_API_KEY", raising=False)
    with pytest.raises(ValueError, match="MAKI_API_KEY"):
        mg.generate_mapping(SOURCE, REFERENCE, tmp_path / "mapping.json",
                            llm={"model": "fake-model", "temperature": 0, "base_url": "https://example.invalid/v1"})


def test_invalid_response_is_retained_for_reliability(tmp_path):
    artifacts = tmp_path / "artifacts"
    with pytest.raises(ValueError):
        mg.generate_mapping(SOURCE, REFERENCE, tmp_path / "mapping.json",
                            response_text="not JSON", artifacts_dir=artifacts)
    assert (artifacts / "llm_response.txt").read_text() == "not JSON"
    assert (artifacts / "messages.json").exists()
    assert not (tmp_path / "mapping.json").exists()


@pytest.mark.parametrize("value", ["NaN", "Infinity", "-Infinity"])
def test_nonstandard_json_is_rejected(value):
    with pytest.raises(ValueError, match="Nonstandard JSON"):
        mg.parse_mapping_json('{"value": ' + value + '}')


def test_temperature_must_come_from_config(tmp_path):
    with pytest.raises(ValueError, match="temperature must be configured"):
        mg.generate_mapping(SOURCE, REFERENCE, tmp_path / "mapping.json",
                            llm={"model": "fake"}, client=object())


def test_cli_offline(tmp_path):
    output = tmp_path / "mapping.json"
    completed = subprocess.run([
        sys.executable, "-m", "evaluation.mapping_generator", str(SOURCE), str(REFERENCE),
        "--mock-response", str(EXAMPLES / "mock_llm_response.json"), "--output", str(output),
    ], cwd=ROOT, capture_output=True, text=True)
    assert completed.returncode == 0, completed.stderr
    assert json.loads(output.read_text()) == json.loads(RESPONSE)
