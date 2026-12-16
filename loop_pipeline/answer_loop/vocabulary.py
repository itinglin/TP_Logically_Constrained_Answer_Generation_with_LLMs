"""Translate the Loop 1 vocabulary at the RDF and feedback boundaries."""

import json
import re
from dataclasses import dataclass
from pathlib import Path

from rdflib import Graph, Namespace, URIRef

from loop_pipeline.loop_checker import DEFAULT_PREFIXES, EX


@dataclass(frozen=True)
class Vocabulary:
    namespace: Namespace
    terms: dict

    def __post_init__(self):
        object.__setattr__(self, "inverse", {name: gold for gold, name in self.terms.items()})

    def translate(self, graph, *, to_gold):
        """Translate named terms and instance IRIs while preserving RDF literals and blank nodes."""
        names = self.inverse if to_gold else self.terms
        source, target = (self.namespace, EX) if to_gold else (EX, self.namespace)

        def term(value):
            if isinstance(value, URIRef) and value.startswith(source):
                local = value[len(source):]
                return target[names.get(local, local)]
            return value

        translated = Graph()
        for subject, predicate, value in graph:
            translated.add((term(subject), term(predicate), term(value)))
        return translated

    def parse(self, turtle):
        prefixes = DEFAULT_PREFIXES.replace(str(EX), str(self.namespace))
        return Graph().parse(data=prefixes + turtle, format="turtle")

    def model_terms(self, text, *, feedback=False):
        """Render colon-prefixed terms in prompts, or local names in structured Gold feedback."""
        renamed = {name: model_name for name, model_name in self.terms.items() if name != model_name}
        if not renamed:
            return text
        names = "|".join(re.escape(name) for name in sorted(renamed, key=len, reverse=True))
        start = r"(?<![\w-])" if feedback else r"(?<![\w-]):"
        return re.sub(start + rf"({names})(?![\w-])",
                      lambda match: ("" if feedback else ":") + renamed[match[1]], text)

    def gold_only_names(self):
        """Explicit gold spellings that would otherwise pass through an in-place rename."""
        return {EX[name] for name, mapped in self.terms.items() if name != mapped and name not in self.inverse}


def load_mapping(path):
    """Read a mapping.json (gold term -> model term) and return its Vocabulary.

    The file may come from call A (old free-naming runs) or from the separate call C
    (mapping_call.py); both write {"namespace": ..., "terms": {...}}.
    """
    mapping = json.loads(Path(path).read_text(encoding="utf-8"))
    if not isinstance(mapping, dict):
        raise ValueError(f"{path}: mapping.json must contain an object")
    namespace, terms = mapping.get("namespace"), mapping.get("terms")
    if (not isinstance(namespace, str) or not re.fullmatch(r"[A-Za-z][A-Za-z0-9+.-]*:[^\s<>]+", namespace)
            or not isinstance(terms, dict) or not terms
            or any(not isinstance(name, str) or not name.strip() for name in terms.values())
            or len(set(terms.values())) != len(terms)):
        raise ValueError(f"{path}: invalid or ambiguous mapping")
    return Vocabulary(Namespace(namespace), terms)


def ontology_namespace(path):
    """The namespace bound to the empty prefix of an ontology file (else the most common one)."""
    graph = Graph().parse(path, format="turtle")
    for prefix, namespace in graph.namespaces():
        if prefix == "":
            return Namespace(str(namespace))
    counts = {}
    for subject in set(graph.subjects()):
        if isinstance(subject, URIRef):
            text = str(subject)
            ns = text.rsplit("#", 1)[0] + "#" if "#" in text else text.rsplit("/", 1)[0] + "/"
            counts[ns] = counts.get(ns, 0) + 1
    return Namespace(max(counts, key=counts.get)) if counts else EX


TRUSTED_SHACL = "SHACL_trusted.ttl"
LOOP1_RESULTS = Path(__file__).resolve().parents[2] / "Shape synthesis loop" / "results"


def loop1_source_dir(directory, status):
    """The Loop 1 round folder a bundle comes from (round files, gate_round<n>/report.json), or None.

    results/<experiment>/<model>/<level>[/run<n>]/final  -> its parent folder
    a published copy (Loop1_output/...)                  -> found via status experiment_id / repeat
    """
    directory = Path(directory)
    if directory.name == "final" and directory.parent.is_dir():
        return directory.parent
    experiment = status.get("experiment_id")
    if not experiment or not status.get("model") or not status.get("difficulty"):
        return None
    base = (LOOP1_RESULTS / experiment / re.sub(r"[^A-Za-z0-9._-]+", "_", status["model"])
            / status["difficulty"])
    for candidate in (base / f"run{status.get('repeat', 1)}", base):
        if (candidate / "final").is_dir():
            return candidate
    return None


@dataclass(frozen=True)
class ShapeBundle:
    """A verified Loop 1 result and where its mapping comes from.

    mapping_source
      "none"    fixed naming: the names are the gold names, no mapping
      "file"    free naming with a mapping.json (call C, or an old call A run)
      "call_b"  free naming, default: the answering model writes the mapping in every answer;
                vocabulary then only holds the ontology namespace (no terms)
      "own"     free naming, no mapping in the loop (--loop-mapping none): the answer graph is checked as
                written; consistency_check adds the problem-text check of consistency.py
    """
    ontology: Path
    shacl: Path
    status: dict
    vocabulary: Vocabulary
    mapping_file: Path | None = None
    mapping_source: str = "none"
    # Own vocabulary only: also compare the answer graph with the problem text (consistency.py)
    consistency_check: bool = False
    # Fixed names (the gold bundle): the answer gives only its :storedOn placements and the checker adds the
    # trusted problem facts, as in mapping-first but without a mapping (--gold-answer placements)
    placements_only: bool = False

    @property
    def name(self):
        return self.ontology.parent.name

    @classmethod
    def load(cls, directory, difficulty, mapping=None, require_verified=True, use_trusted=False, folder_mapping=True):
        """Load a verified Loop 1 result (require_verified=False: also one that did not pass its gate).

        use_trusted  use SHACL_trusted.ttl (written by loop1_decision.py for a "partial" run: the shapes
                     of the rules that failed their own examples removed) instead of SHACL.ttl, when the
                     folder has one; bundle.shacl.name says which file was used.

        mapping  path of a mapping.json (call C). Without it, a free-naming result uses the
                 mapping.json in its own folder if there is one (old call A runs), otherwise
                 call B writes the mapping. A fixed-naming result needs no mapping.
        folder_mapping  False: ignore a mapping.json in the folder, so call B writes the mapping
                 (mapping-first, --loop-mapping call_b; e.g. the setting J bundles carry the Loop 1
                 model's own mapping.json).
        """
        directory = Path(directory)
        status = json.loads((directory / "status.json").read_text(encoding="utf-8"))
        if (not isinstance(status, dict) or (require_verified and status.get("verified") is not True)
                or status.get("difficulty") != difficulty):
            raise ValueError(f"{directory}: expected a verified Loop 1 result for {difficulty}")
        ontology, shacl = directory / "Ontology.ttl", directory / "SHACL.ttl"
        if use_trusted and (directory / TRUSTED_SHACL).is_file():
            shacl = directory / TRUSTED_SHACL
        for file in (ontology, shacl):
            if not file.is_file():
                raise FileNotFoundError(file)
        naming = status.get("naming")
        if naming not in ("fixed", "free"):
            raise ValueError(f"{directory}: Loop 1 status must specify fixed or free naming")
        if mapping is None and folder_mapping and naming == "free" and (directory / "mapping.json").is_file():
            mapping = directory / "mapping.json"
        if mapping is not None:
            return cls(ontology, shacl, status, load_mapping(mapping), Path(mapping), "file")
        if naming == "free":
            return cls(ontology, shacl, status, Vocabulary(ontology_namespace(ontology), {}), None, "call_b")
        return cls(ontology, shacl, status, Vocabulary(EX, {}))


def find_bundles(level_dir):
    """Every verified Loop 1 result for one model, naming and level.

    The self gate keeps each run in its own subfolder (<experiment>_r<n>); an older layout
    keeps one result directly in the level folder. Unverified runs are skipped.
    """
    level_dir = Path(level_dir)
    candidates = [level_dir] if (level_dir / "status.json").is_file() else sorted(
        d for d in level_dir.iterdir() if (d / "status.json").is_file()) if level_dir.is_dir() else []
    return [d for d in candidates
            if json.loads((d / "status.json").read_text(encoding="utf-8")).get("verified") is True]
