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


@dataclass(frozen=True)
class ShapeBundle:
    ontology: Path
    shacl: Path
    status: dict
    vocabulary: Vocabulary

    @classmethod
    def load(cls, directory, difficulty):
        status = json.loads((directory / "status.json").read_text(encoding="utf-8"))
        if (not isinstance(status, dict) or status.get("verified") is not True
                or status.get("difficulty") != difficulty):
            raise ValueError(f"{directory}: expected a verified Loop 1 result for {difficulty}")
        ontology, shacl = directory / "Ontology.ttl", directory / "SHACL.ttl"
        for file in (ontology, shacl):
            if not file.is_file():
                raise FileNotFoundError(file)
        if status.get("naming") == "fixed":
            vocabulary = Vocabulary(EX, {})
        elif status.get("naming") == "free":
            mapping = json.loads((directory / "mapping.json").read_text(encoding="utf-8"))
            if not isinstance(mapping, dict):
                raise ValueError(f"{directory}: mapping.json must contain an object")
            namespace, terms = mapping.get("namespace"), mapping.get("terms")
            if (not isinstance(namespace, str) or not re.fullmatch(r"[A-Za-z][A-Za-z0-9+.-]*:[^\s<>]+", namespace)
                    or not isinstance(terms, dict) or not terms
                    or any(not isinstance(name, str) or not name.strip() for name in terms.values())
                    or len(set(terms.values())) != len(terms)):
                raise ValueError(f"{directory}: invalid or ambiguous Loop 1 mapping")
            vocabulary = Vocabulary(Namespace(namespace), terms)
        else:
            raise ValueError(f"{directory}: Loop 1 status must specify fixed or free naming")
        return cls(ontology, shacl, status, vocabulary)
