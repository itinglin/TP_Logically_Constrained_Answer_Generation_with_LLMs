"""Resolve saved experiment paths and explicit bundle bindings without generation."""

import json
import re
from pathlib import Path

MANIFEST = Path(__file__).parent / "configs/bundle_manifest.json"


def portable_path(root, value):
    root = Path(root).resolve()
    text = str(value).replace("\\", "/")
    path = Path(text)
    # A POSIX path saved on macOS/Linux ("/Users/...") is not absolute for Windows pathlib: check the text too.
    if path.is_absolute() or text.startswith("/") or re.match(r"^[A-Za-z]:/", text):
        if path.is_absolute() and path.resolve().is_relative_to(root):
            return path.resolve()
        for marker in ("loop_pipeline/", "Shape synthesis loop/"):
            if "/" + marker in text:
                text = marker + text.split("/" + marker, 1)[1]
                break
        else:
            raise ValueError("Saved path escapes the source tree")
    if ".." in Path(text).parts:
        raise ValueError("Saved path escapes the source tree")
    result = (root / text).resolve()
    if not result.is_relative_to(root):
        raise ValueError("Saved path escapes the source tree")
    return result


def bindings():
    return json.loads(MANIFEST.read_text())["bindings"] if MANIFEST.exists() else []


def resolve_bundle(root, meta, episode=None):
    """Use explicit metadata/manifest first; preserve the historical layout fallback."""
    if meta.get("prompt_ontology") == "gold" or meta.get("shape_model") == "gold":
        return Path(root) / "loop_pipeline/pipeline_input"
    if meta.get("shape_bundle"):
        return portable_path(root, meta["shape_bundle"])
    matches = [b for b in bindings() if all(meta.get(k) == v for k, v in b["when"].items())
               and (episode is None or str(episode).replace("\\", "/").startswith(b["result_prefix"]))]
    if len(matches) > 1:
        raise ValueError("Ambiguous experiment bundle binding")
    if matches:
        return portable_path(root, matches[0]["bundle"])
    parent = "Loop1_output_self" if meta["shape_gate"] == "self" else "Loop1_output"
    parts = ["Shape synthesis loop", parent, meta["shape_model"]]
    parts += ([meta["naming"], meta["difficulty"], meta["shape_run"]]
              if parent == "Loop1_output_self" else [meta["difficulty"]])
    return portable_path(root, "/".join(parts))
