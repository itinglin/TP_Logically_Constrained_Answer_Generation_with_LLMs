"""Exercise Call C v2 without API calls or generated expectations."""

import copy
import json
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest
from rdflib import Graph, URIRef

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from evaluation import call_c


def case(name):
    folder = ROOT / "evaluation/test_cases" / name
    source = call_c.inventory(folder / "source.ttl")
    reference = call_c.inventory(ROOT / "loop_pipeline/pipeline_input/Ontology.ttl")
    expected = json.loads((folder / "expected.json").read_text())
    expected["individual_mappings"] = []
    return source, reference, expected


@pytest.mark.parametrize("name", ["identity", "different_names", "different_namespaces",
                                     "inverse_property", "unmapped_property", "ambiguous_mapping"])
def test_existing_expectations_remain_valid(name):
    source, reference, expected = case(name)
    mapping, transport = call_c.validate_response(json.dumps(expected), source, reference)
    assert mapping == expected
    assert transport == "bare_json"


def test_one_fence_is_transport_not_a_semantic_repair():
    source, reference, expected = case("unmapped_property")
    text = "```json\n" + json.dumps(expected) + "\n```"
    assert call_c.validate_response(text, source, reference)[1] == "single_json_fence"
    expected["property_mappings"][-1]["target_uri"] = reference["properties"][0]["uri"]
    with pytest.raises(ValueError, match="requires null"):
        call_c.validate_response("```json\n" + json.dumps(expected) + "\n```", source, reference)


@pytest.mark.parametrize("text", [
    'Here is JSON: {"a":1}', '```json\n{}\n```\n```json\n{}\n```',
    '{"a":1,"a":2}', '{"a":NaN}', '<think>hello</think>{}',
])
def test_prose_multiple_objects_and_nonstandard_json_stay_invalid(text):
    with pytest.raises(ValueError):
        call_c.parse_response(text)


def test_missing_direction_is_not_repaired():
    source, reference, expected = case("different_names")
    del expected["property_mappings"][0]["direction"]
    with pytest.raises(ValueError, match="direction"):
        call_c.validate_response(json.dumps(expected), source, reference)


def test_abstentions_and_inverse_cannot_be_silently_exported():
    source, reference, expected = case("unmapped_property")
    with pytest.raises(ValueError, match="silently pass through"):
        call_c.eden_mapping(expected, source, reference)
    source, reference, expected = case("inverse_property")
    with pytest.raises(ValueError, match="inverse"):
        call_c.eden_mapping(expected, source, reference)


def test_namespace_renaming_export_and_identity_sparql_construct():
    source, reference, expected = case("different_namespaces")
    exported = call_c.eden_mapping(expected, source, reference)
    assert exported["terms"]["storedOn"] == "storedOn"
    assert "Large" in exported["missing"]
    # Feasibility check: construct existing decisions, without inventing a placement.
    src = next(e["source_uri"] for e in expected["property_mappings"]
               if e["target_uri"].endswith("#storedOn"))
    target = URIRef("http://example.org/bookshelf#storedOn")
    graph = Graph()
    graph.add((URIRef("urn:book:B1"), URIRef(src), URIRef("urn:shelf:S2")))
    result = graph.query("CONSTRUCT { ?b ?target ?s } WHERE { ?b ?source ?s }",
                         initBindings={"source": URIRef(src), "target": target}).graph
    assert set(result) == {(URIRef("urn:book:B1"), target, URIRef("urn:shelf:S2"))}


def test_individuals_and_shape_annotations_are_explicit(tmp_path):
    path = tmp_path / "ontology.ttl"
    path.write_text('''@prefix : <https://test/#> .
        @prefix owl: <http://www.w3.org/2002/07/owl#> .
        :Size a owl:Class . :Large a :Size . :Other a owl:NamedIndividual .''')
    source = call_c.inventory(path)
    assert {e["uri"] for e in source["individuals"]} == {"https://test/#Large", "https://test/#Other"}
    mapping = {"class_mappings": [], "property_mappings": [], "individual_mappings": []}
    for group, inventory in (("class_mappings", "classes"), ("individual_mappings", "individuals")):
        mapping[group] = [{"source_uri": e["uri"], "target_uri": e["uri"], "status": "mapped", "reason": "Identity."}
                          for e in source[inventory]]
    call_c.validate_response(json.dumps(mapping), source, source)
    bad = copy.deepcopy(mapping)
    bad["individual_mappings"][0]["target_uri"] = "https://test/#Size"
    with pytest.raises(ValueError, match="Unknown reference"):
        call_c.validate_response(json.dumps(bad), source, source)
    shapes = tmp_path / "shapes.ttl"
    shapes.write_text('''@prefix : <https://test/#> .
        @prefix sh: <http://www.w3.org/ns/shacl#> .
        :NamedRule9 a sh:NodeShape .
        :Check a sh:NodeShape; sh:description "Rule 2: one placement" .
        :Inline a sh:NodeShape; sh:property [ sh:description "Rule 7a" ] .''')
    index = {x["shape_uri"]: x for x in call_c.shape_rule_index(shapes)}
    assert index["https://test/#Check"]["declared_rule_ids"] == [2]
    assert index["https://test/#NamedRule9"]["status"] == "needs_review"
    assert index["https://test/#Inline"]["declared_rule_ids"] == [7]


def test_one_request_records_evidence_and_never_retries(tmp_path):
    source, reference, expected = case("different_namespaces")
    calls = []

    def create(**kwargs):
        calls.append(kwargs)
        return SimpleNamespace(usage=None, choices=[SimpleNamespace(
            message=SimpleNamespace(content=json.dumps(expected)), finish_reason="stop")])

    client = SimpleNamespace(chat=SimpleNamespace(completions=SimpleNamespace(create=create)))
    out = tmp_path / "run"
    result = call_c.run(ROOT / "evaluation/test_cases/different_namespaces/source.ttl",
                        ROOT / "loop_pipeline/pipeline_input/Ontology.ttl", out,
                        llm={"model": "offline-stub", "temperature": 0}, client=client)
    assert len(calls) == 1
    assert result["mapping_valid"] and result["eden_export_valid"]
    assert result["attempted_calls"] == 1
    assert (out / "llm_response.txt").is_file()
    with pytest.raises(ValueError, match="new or empty"):
        call_c.run("unused", "unused", out)


def test_missing_key_records_zero_calls(tmp_path, monkeypatch):
    monkeypatch.delenv("MAKI_API_KEY", raising=False)
    out = tmp_path / "run"
    with pytest.raises(ValueError, match="no API request"):
        call_c.run(ROOT / "evaluation/test_cases/identity/source.ttl",
                    ROOT / "loop_pipeline/pipeline_input/Ontology.ttl", out,
                    llm={"model": "unused", "temperature": 0})
    record = json.loads((out / "assessment.json").read_text())
    assert record["attempted_calls"] == 0
    assert not record["mapping_valid"]


def test_failed_completion_preserves_raw_output_without_retry(tmp_path):
    calls = []

    def create(**kwargs):
        calls.append(kwargs)
        return SimpleNamespace(usage=None, choices=[SimpleNamespace(
            message=SimpleNamespace(content="partial response"), finish_reason="length")])

    client = SimpleNamespace(chat=SimpleNamespace(completions=SimpleNamespace(create=create)))
    out = tmp_path / "truncated"
    with pytest.raises(ValueError, match="Incomplete completion"):
        call_c.run(ROOT / "evaluation/test_cases/identity/source.ttl",
                    ROOT / "loop_pipeline/pipeline_input/Ontology.ttl", out,
                    llm={"model": "offline-stub", "temperature": 0}, client=client)
    assert len(calls) == 1
    assert (out / "llm_response.txt").read_text() == "partial response"
    assert not (out / "mapping.json").exists()


def test_prepare_eden_bundle_uses_no_api_and_leaves_expectations_unknown(tmp_path):
    from evaluation.call_c_review import main
    out = tmp_path / "review"
    main(["--output", str(out), "--cases", "thinking"])
    report = json.loads((out / "review.json").read_text())
    assert report["new_calls_attempted"] == 0
    case = report["cases"][0]
    assert case["mapping_valid"] is None
    assert case["expected_mapping"] is None
    assert case["source_bundle"].startswith("Shape synthesis loop/")
    prompt = json.loads((out / "thinking/messages.json").read_text())
    context = json.loads(prompt[1]["content"])
    assert len(context["source"]["individuals"]) == 5
    assert "source_shacl" in context


def test_cli_redacts_credentials_from_client_error(monkeypatch, capsys):
    secret = "offline-test-credential"
    monkeypatch.setenv("MAKI_API_KEY", secret)

    def fail(*args, **kwargs):
        raise RuntimeError("Client rejected " + secret)

    monkeypatch.setattr(call_c, "run", fail)
    with pytest.raises(SystemExit) as result:
        call_c.main(["unused-source", "unused-reference", "--output", "unused-output",
                     "--config", str(ROOT / "evaluation/configs/mapping.toml")])
    assert result.value.code == 1
    error = capsys.readouterr().err
    assert secret not in error
    assert "[REDACTED]" in error
