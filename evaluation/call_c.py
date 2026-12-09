"""Versioned evaluation-only Call C; preserve the original mapping benchmark."""

import argparse
import hashlib
import json
import os
import re
from pathlib import Path

from rdflib import BNode, Graph, URIRef
from rdflib.namespace import OWL, RDF, RDFS, SH, SKOS

from evaluation.mapping_generator import (
    ROOT, _existing_call_llm, extract_terms, load_llm_config, parse_mapping_json,
    validate_mapping,
)

PROTOCOL = "call_c_v2"
PROMPT = ROOT / "evaluation/prompts/call_c_v2.txt"
GROUPS = ("class_mappings", "property_mappings", "individual_mappings")


def inventory(path):
    """Reuse schema extraction and add explicitly declared named individuals."""
    result = extract_terms(path)
    graph = Graph().parse(path, format="turtle")
    classes = {URIRef(t["uri"]) for t in result["classes"]}
    individuals = {s for s, t in graph.subject_objects(RDF.type)
                   if isinstance(s, URIRef) and (t in classes or t == OWL.NamedIndividual)}
    result["individuals"] = [
        {"uri": str(term), "types": sorted(map(str, graph.objects(term, RDF.type))),
         "labels": sorted({str(v) for p in (RDFS.label, SKOS.prefLabel) for v in graph.objects(term, p)}),
         "descriptions": sorted({str(v) for p in (RDFS.comment, SKOS.definition) for v in graph.objects(term, p)})}
        for term in sorted(individuals, key=str)]
    return result


def parse_response(text):
    """Accept bare JSON or exactly one enclosing JSON fence; never repair fields."""
    body = text.strip()
    fence = re.fullmatch(r"```json\s*\n(.*?)\n```", body, re.DOTALL | re.IGNORECASE)
    if fence:
        body = fence[1]
    return parse_mapping_json(body), "single_json_fence" if fence else "bare_json"


def validate_response(text, source, reference):
    mapping, transport = parse_response(text)
    if not isinstance(mapping, dict) or set(mapping) != set(GROUPS):
        raise ValueError("Call C v2 requires exactly three mapping arrays")
    core = {g: mapping[g] for g in GROUPS[:2]}
    validate_mapping(json.dumps(core), source, reference)
    # Individuals have the same entry contract and coverage rules as named classes.
    individuals = {"class_mappings": mapping["individual_mappings"], "property_mappings": []}
    validate_mapping(json.dumps(individuals),
                     {"classes": source["individuals"], "properties": []},
                     {"classes": reference["individuals"], "properties": []})
    return mapping, transport


def shape_rule_index(path):
    """Index explicit Rule annotations, not the semantic correctness of a shape."""
    if path is None:
        return []
    graph = Graph().parse(path, format="turtle")
    shapes = set(graph.subjects(RDF.type, SH.NodeShape)) | set(graph.subjects(RDF.type, SH.PropertyShape))
    rows = []
    for shape in sorted(shapes, key=str):
        if not isinstance(shape, URIRef):
            continue
        # Descriptions also occur on inline sh:property and sh:sparql constraints.
        nodes, pending = {shape}, [shape]
        while pending:
            node = pending.pop()
            children = {v for v in graph.objects(node) if isinstance(v, BNode)} - nodes
            nodes.update(children)
            pending.extend(children)
        annotations = sorted({str(v) for node in nodes
                              for p in (SH.description, SH.message, RDFS.comment, RDFS.label, SH.name)
                              for v in graph.objects(node, p)})
        ids = sorted({int(n) for a in annotations
                      for n in re.findall(r"\bRule\s*([1-9])(?:[a-z])?\b", a, re.IGNORECASE)})
        rows.append({"shape_uri": str(shape), "declared_rule_ids": ids,
                     "status": "declared" if len(ids) == 1 and ids[0] != 8 else "needs_review",
                     "evidence": annotations})
    return rows


def split_uri(uri):
    index = max(uri.rfind("#"), uri.rfind("/")) + 1
    if not index or index == len(uri):
        raise ValueError(f"Not a namespace/local-name URI: {uri}")
    return uri[:index], uri[index:]


def eden_mapping(mapping, source, reference):
    """Export only correspondences representable by Eden's rename-only interface."""
    entries = [e for group in GROUPS for e in mapping[group]]
    mapped = [e for e in entries if e["status"] == "mapped"]
    if any(e.get("direction") == "inverse" for e in mapped):
        raise ValueError("Eden rename-only format cannot represent inverse properties; use an RDF adapter")
    namespaces = {split_uri(e["source_uri"])[0] for e in entries}
    reference_namespaces = {split_uri(t["uri"])[0] for terms in reference.values() for t in terms}
    if len(namespaces) != 1 or len(reference_namespaces) != 1:
        raise ValueError("Eden rename-only format requires one source and one reference namespace")
    terms = {}
    for entry in mapped:
        key, value = split_uri(entry["target_uri"])[1], split_uri(entry["source_uri"])[1]
        if key in terms or value in terms.values():
            raise ValueError("Eden rename-only format requires one-to-one correspondences")
        terms[key] = value
    reference_names = {split_uri(t["uri"])[1] for values in reference.values() for t in values}
    # Vocabulary.translate falls back to unchanged local names. Block abstentions
    # that would silently become a reference term through that fallback.
    if any(e["status"] != "mapped" and split_uri(e["source_uri"])[1] in reference_names for e in entries):
        raise ValueError("Unresolved source name would silently pass through as a reference term")
    if not {"Book", "Shelf", "storedOn"} <= terms.keys():
        raise ValueError("Cannot score placements without mapped Book, Shelf and storedOn")
    return {"namespace": namespaces.pop(), "terms": terms,
            "missing": sorted(reference_names - terms.keys()), "protocol": PROTOCOL}


def write_json(path, value):
    path.write_text(json.dumps(value, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def run(source_path, reference_path, output, *, shacl_path=None, llm=None,
        response_text=None, client=None, prepare_only=False):
    """One completion; persist raw evidence even when validation/export fails."""
    output = Path(output)
    if output.exists() and any(output.iterdir()):
        raise ValueError("Output must be new or empty")
    source, reference = inventory(source_path), inventory(reference_path)
    context = {"source": source, "reference": reference}
    if shacl_path:
        context["source_shacl"] = Path(shacl_path).read_text(encoding="utf-8")
    messages = [{"role": "system", "content": PROMPT.read_text(encoding="utf-8")},
                {"role": "user", "content": json.dumps(context, ensure_ascii=False)}]
    output.mkdir(parents=True, exist_ok=True)
    write_json(output / "messages.json", messages)
    paths = {"source": source_path, "reference": reference_path, "prompt": PROMPT}
    if shacl_path:
        paths["shacl"] = shacl_path
    manifest = {"protocol": PROTOCOL, "mode": "offline_response" if response_text is not None else "live",
                "inputs": {name: {"path": str(path), "sha256": hashlib.sha256(Path(path).read_bytes()).hexdigest()}
                           for name, path in paths.items()},
                "llm": {k: v for k, v in (llm or {}).items() if k in (
                    "model", "base_url", "temperature", "max_tokens", "timeout")},
                "attempted_calls": 0, "mapping_valid": False}
    if prepare_only:
        manifest.update(mode="prepared_only", mapping_valid=None)
        write_json(output / "shape_rule_index.json", shape_rule_index(shacl_path))
        write_json(output / "assessment.json", manifest)
        return manifest
    stats = None
    try:
        if response_text is None:
            if not llm or not isinstance(llm.get("model"), str) or not llm["model"].strip():
                raise ValueError("Configure a single model in [llm]")
            if type(llm.get("temperature")) not in (int, float):
                raise ValueError("Configure a numeric temperature in [llm]")
            if client is None:
                if not os.getenv("MAKI_API_KEY"):
                    raise ValueError("Set MAKI_API_KEY; no API request was sent")
                from openai import OpenAI
                client = OpenAI(base_url=llm["base_url"], api_key=os.environ["MAKI_API_KEY"],
                                max_retries=0, timeout=llm.get("timeout", 180))
            manifest["attempted_calls"] = 1
            response_text, stats = _existing_call_llm()(client, {**llm, "current_model": llm["model"]}, messages)
        (output / "llm_response.txt").write_text(response_text, encoding="utf-8")
        write_json(output / "stats.json", stats)
        if stats is not None and stats["finish_reason"] != "stop":
            raise ValueError(f"Incomplete completion: {stats['finish_reason']}")
        mapping, transport = validate_response(response_text, source, reference)
        manifest.update(mapping_valid=True, transport=transport)
        write_json(output / "mapping.json", mapping)
        write_json(output / "shape_rule_index.json", shape_rule_index(shacl_path))
        try:
            compatible = eden_mapping(mapping, source, reference)
            write_json(output / "mapping_eden.json", compatible)
            manifest.update(eden_export_valid=True, missing_reference_terms=compatible["missing"])
        except ValueError as exc:
            manifest.update(eden_export_valid=False, eden_export_error=str(exc))
    except Exception as exc:
        key = os.getenv("MAKI_API_KEY")
        manifest["error"] = str(exc).replace(key, "[REDACTED]") if key else str(exc)
        raise
    finally:
        write_json(output / "assessment.json", manifest)
    return manifest


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("reference", type=Path)
    parser.add_argument("--shacl", type=Path)
    parser.add_argument("--output", type=Path, required=True)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--config", type=Path)
    mode.add_argument("--mock-response", type=Path)
    parser.add_argument("--model")
    parser.add_argument("--prepare-only", action="store_true", help="Save inputs and prompt without an API request")
    args = parser.parse_args(argv)
    try:
        result = run(args.source, args.reference, args.output, shacl_path=args.shacl,
                     llm=load_llm_config(args.config, args.model) if args.config else None,
                     response_text=args.mock_response.read_text(encoding="utf-8") if args.mock_response else None,
                     prepare_only=args.prepare_only)
    except Exception as exc:
        key = os.getenv("MAKI_API_KEY")
        message = str(exc).replace(key, "[REDACTED]") if key else str(exc)
        parser.exit(1, f"Call C failed ({type(exc).__name__}): {message}\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
