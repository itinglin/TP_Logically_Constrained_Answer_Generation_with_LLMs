"""Task-scoped mapping checks; strict Call C and reliability validation stay unchanged."""

import argparse
import hashlib
import json

from pathlib import Path
from rdflib.namespace import OWL

from evaluation.call_c import GROUPS, inventory, parse_response, split_uri, validate_response

EX = "http://example.org/bookshelf#"
POLICY = "scoring_projection_v1"
PROFILE_PROPERTIES = ("storedOn", "bookTopic", "bookSize", "isRare", "series")


def scoring_projection(text, source, reference, scope="placements"):
    """Validate consumed correspondences, without asserting full OWL equivalence.

    Property-kind problems are diagnostics. Actual RDF values and identities are
    still checked by CONSTRUCT and the existing profile matcher/Gold checker.
    Unknown, ambiguous or uncertain required correspondences cannot be guessed.
    """
    if scope not in ("placements", "profiles"):
        raise ValueError("Unknown scoring scope")
    mapping, _ = parse_response(text)
    if not isinstance(mapping, dict):
        raise ValueError("Mapping must be a JSON object")
    audit = {"policy": POLICY, "scope": scope, "full_mapping_valid": False,
             "full_mapping_error": None, "warnings": [], "ontology_abstentions": []}
    try:
        validate_response(text, source, reference)
        audit["full_mapping_valid"] = True
    except (ValueError, KeyError, TypeError) as exc:
        audit["full_mapping_error"] = str(exc)
    projection = {g: [] for g in GROUPS}
    required = {"class_mappings": ("Book",) if scope == "profiles" else (),
                "property_mappings": PROFILE_PROPERTIES if scope == "profiles" else ("storedOn",),
                "individual_mappings": ("Normal", "Large") if scope == "profiles" else ()}
    for group, terms in zip(GROUPS, ("classes", "properties", "individuals")):
        entries = mapping.get(group, [])
        if not isinstance(entries, list):
            if required[group]:
                raise ValueError(f"{group} must be an array for {scope} scoring")
            continue
        source_uris = {t["uri"] for t in source[terms]}
        target_uris = {t["uri"] for t in reference[terms]}
        for target in required[group]:
            candidates = [e for e in entries if isinstance(e, dict) and e.get("target_uri") == EX + target]
            if len(candidates) != 1 or candidates[0].get("status") != "mapped":
                raise ValueError(f"Exactly one resolved {target} correspondence is required for {scope}")
            entry = candidates[0]
            source_uri = entry.get("source_uri")
            if not isinstance(source_uri, str) or source_uri not in source_uris or entry["target_uri"] not in target_uris:
                raise ValueError(f"Unknown source/target URI for required {target}")
            if sum(isinstance(e, dict) and e.get("source_uri") == source_uri for e in entries) != 1:
                raise ValueError(f"Ambiguous source correspondence for required {target}")
            if group == "property_mappings" and entry.get("direction") not in ("same", "inverse"):
                raise ValueError(f"Required {target} direction must be same or inverse")
            selected = {k: entry[k] for k in ("source_uri", "target_uri", "status")}
            reason = entry.get("reason")
            selected["reason"] = reason if isinstance(reason, str) and reason.strip() else "Operational scoring correspondence; see raw mapping."
            if group == "property_mappings":
                selected["direction"] = entry["direction"]
            projection[group].append(selected)
    source_props = {t["uri"]: t for t in source["properties"]}
    target_props = {t["uri"]: t for t in reference["properties"]}
    used = {e["source_uri"] for e in projection["property_mappings"]}
    object_type, datatype_type = str(OWL.ObjectProperty), str(OWL.DatatypeProperty)
    for entry in mapping.get("property_mappings", []):
        if not isinstance(entry, dict) or not isinstance(entry.get("source_uri"), str):
            continue
        st = set(source_props.get(entry.get("source_uri"), {}).get("types", []))
        target_uri = entry.get("target_uri") if isinstance(entry.get("target_uri"), str) else None
        tt = set(target_props.get(target_uri, {}).get("types", []))
        conflict = ({object_type, datatype_type} <= st or
                    object_type in st and datatype_type in tt or datatype_type in st and object_type in tt)
        if conflict:
            warning = {"source_uri": entry.get("source_uri"), "code": "object_datatype_kind_conflict",
                       "used_for_scoring": entry.get("source_uri") in used}
            audit["warnings"].append(warning)
            if not warning["used_for_scoring"]:
                audit["ontology_abstentions"].append({"source_uri": entry.get("source_uri"), "target_uri": None,
                                                     "status": "uncertain", "direction": None,
                                                     "reason": "Conflicting property kind; outside this scoring scope."})
    audit["required_correspondences"] = projection
    audit["scoring_usable"] = True
    return projection, audit, mapping


def eden_profile_mapping(projection, source, reference):
    """A safe legacy rename export for profile/placement scoring, not full RDF.

    Unused terms colliding with reference schema names get blocker aliases, so
    unchanged-local-name fallback cannot silently turn uncertain into mapped.
    Topic/series instance IDs still follow the source problem's checked contract.
    Inverse or multi-namespace mappings still need the connected RDF adapter.
    """
    mapped = [e for group in GROUPS for e in projection[group]]
    required = {EX + p for p in PROFILE_PROPERTIES}
    if not required <= {e["target_uri"] for e in projection["property_mappings"]}:
        raise ValueError("Legacy scoring export requires the profiles scope, including PV2c attributes")
    if any(e.get("direction") == "inverse" for e in mapped):
        raise ValueError("Eden rename-only export cannot express inverse; use the connected evaluator")
    namespaces = {split_uri(e["source_uri"])[0] for e in mapped}
    if len(namespaces) != 1:
        raise ValueError("Eden rename-only export requires one source namespace")
    namespace = namespaces.pop()
    terms, blocked = {}, []
    reference_names = {split_uri(t["uri"])[1] for group in reference.values() for t in group}
    for entry in mapped:
        key, value = split_uri(entry["target_uri"])[1], split_uri(entry["source_uri"])[1]
        if key in terms or value in terms.values():
            raise ValueError("Eden rename-only export requires one-to-one correspondences")
        terms[key] = value
    used = {e["source_uri"] for e in mapped}
    for entry in [t for group in source.values() for t in group]:
        uri = entry["uri"]
        if uri in used:
            continue
        ns, local = split_uri(uri)
        if ns != namespace:
            raise ValueError("Eden rename-only export cannot safely block multiple source namespaces")
        if local in terms.values():
            continue
        if local not in reference_names:
            continue
        alias = "__eval_unmapped_" + hashlib.sha256(uri.encode()).hexdigest()[:16]
        terms[alias] = local
        blocked.append({"source_uri": uri, "translated_uri": EX + alias})
    return {"namespace": namespace, "terms": terms, "evaluation_scope": "profiles_and_placements_only",
            "missing": sorted(reference_names - terms.keys()), "blocked_terms": blocked, "policy": POLICY}


def main():
    parser = argparse.ArgumentParser(description="Export a task-scoped Eden mapping without API calls")
    parser.add_argument("source", type=Path)
    parser.add_argument("reference", type=Path)
    parser.add_argument("--response", type=Path, required=True, help="Raw Call C response or mapping JSON")
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if args.output.exists():
        parser.error("Output directory must be new")
    source, reference = inventory(args.source), inventory(args.reference)
    projection, audit, _ = scoring_projection(args.response.read_text(), source, reference, "profiles")
    exported = eden_profile_mapping(projection, source, reference)
    args.output.mkdir(parents=True)
    for name, value in (("mapping_eden_scoring.json", exported), ("scoring_audit.json", audit)):
        (args.output / name).write_text(json.dumps(value, indent=2) + "\n")


if __name__ == "__main__":
    main()
