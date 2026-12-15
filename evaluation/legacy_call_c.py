"""Read an independently supplied namespace/terms Call C artifact for scoring."""

import hashlib
import json
import re

from evaluation.call_c import parse_response
from evaluation.scoring_mapping import scoring_projection

EX = "http://example.org/bookshelf#"


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def legacy_projection(text, source, reference, scope="placements"):
    data, _ = parse_response(text)
    if not isinstance(data, dict) or not isinstance(data.get("terms"), dict):
        raise ValueError("External Call C mapping requires namespace and terms")
    namespace = data.get("namespace")
    if not isinstance(namespace, str) or not re.fullmatch(r"[A-Za-z][A-Za-z0-9+.-]*:[^\s<>]+", namespace):
        raise ValueError("Invalid external Call C namespace")
    mapping = {g: [] for g in ("class_mappings", "property_mappings", "individual_mappings")}
    for group, inventory in zip(mapping, ("classes", "properties", "individuals")):
        for target in reference[inventory]:
            name = target["uri"].removeprefix(EX)
            if name not in data["terms"] or data["terms"][name] is None:
                continue
            local = data["terms"][name]
            if not isinstance(local, str) or not local or re.search(r"[\s<>:/#]", local):
                raise ValueError("External Call C terms must be local names")
            entry = {"source_uri": namespace + local, "target_uri": target["uri"],
                     "status": "mapped", "reason": "Independent legacy Call C artifact."}
            if group == "property_mappings":
                entry["direction"] = "same"  # The legacy format is rename-only.
            mapping[group].append(entry)
    projection, audit, full = scoring_projection(json.dumps(mapping), source, reference, scope)
    audit["protocol"] = "legacy_namespace_terms"
    audit["direction_limit"] = "rename_only; inverse is not expressible in this format"
    return projection, audit, full


def verify_logged_mapping(path, log_path):
    """Bind the saved mapping to the final successful independent call, not call A/B."""
    data = json.loads(path.read_text())
    log = json.loads(log_path.read_text())
    if not log.get("valid") or not log.get("round_log"):
        raise ValueError("No successful independent Call C log")
    raw, _ = parse_response(log["round_log"][-1]["reply"])
    namespace = str(raw.get("namespace") or "").strip()
    expected = {k: str(v).strip().lstrip(":").removeprefix(namespace)
                for k, v in raw.items() if k != "namespace" and v is not None}
    if raw.get("namespace") != data.get("namespace") or expected != data.get("terms"):
        raise ValueError("Call C mapping differs from its logged response")
    if data.get("mapping_model") != log.get("mapping_model"):
        raise ValueError("Call C model provenance mismatch")
    return log
