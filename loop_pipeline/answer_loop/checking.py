"""Round checks using generated SHACL or the team's gold SHACL and problem facts."""

from collections import defaultdict, deque

from rdflib import Graph, RDF, URIRef

from loop_pipeline.expected_graph import build_expected_graph, to_rdf_value
from loop_pipeline.loop_checker import (
    BOOK_FACTS, CHECK_LOCK, EX, PROBLEM, claims_unsolvable, parse_answer_graph,
    shacl_check, short, violation,
)

from .problems import PIPELINE

GOLD_ONTOLOGY = PIPELINE / "pipeline_input" / "Ontology.ttl"
GOLD_SHACL = PIPELINE / "shacl.ttl"
BOOK_PROPERTIES = ("topic", "size", "rare", "series")


def anonymous_book_facts(graph, facts):
    """Attach expected facts to PV2c answer IDs by profile, accepting any permutation."""
    expected = defaultdict(deque)
    for book in facts["books"].values():
        profile = tuple(
            to_rdf_value(book[key], key) if key in book else BOOK_FACTS[key][1]
            for key in BOOK_PROPERTIES
        )
        expected[profile].append(book)

    books = (set(graph.subjects(RDF.type, EX.Book)) | set(graph.subjects(EX.storedOn))
             | set(graph.subjects(EX.bookTopic)))
    matched = {}
    issues = []
    for node in sorted(books):
        if not isinstance(node, URIRef) or not node.startswith(EX) or node == EX[""]:
            issues.append(f"{short(node)} must use a unique named book ID in the answer namespace.")
            continue
        properties = [BOOK_FACTS[key] for key in BOOK_PROPERTIES]
        value_sets = [set(graph.objects(node, predicate)) for predicate, _ in properties]
        book_id = str(node)[len(EX):]
        if any(len(values) > 1 for values in value_sets):
            issues.append(f"{book_id} has more than one value for a book attribute.")
            continue
        profile = tuple(next(iter(values)) if values else default
                        for values, (_, default) in zip(value_sets, properties))
        if expected.get(profile):
            matched[book_id] = expected[profile].popleft()
        else:
            issues.append(f"{book_id} does not match any remaining book in the stated counts and attributes.")

    for profile, missing in expected.items():
        if missing:
            topic, size, rare, series = [short(value) if value is not None else "none" for value in profile]
            issues.append(f"Missing {len(missing)} book(s) in topic {topic} (size {size}, rare {rare}, series {series}).")
    return {**facts, "books": matched}, issues


class AnswerChecker:
    def __init__(self, bundle, case):
        self.bundle = bundle
        self.case = case
        self.vocabulary = bundle.vocabulary
        anonymous = case.variant == "pv2c"
        self.expected = None if anonymous else build_expected_graph(case.facts)
        self.facts_for_extraction = {**case.facts, "books": {}} if anonymous else case.facts

    def generated(self, answer):
        """V1 round: check the answer in the vocabulary it was written in."""
        return self._check(answer, gold=False)

    def gold(self, answer):
        """V2 round or V1 post-check: compare with trusted facts in the gold vocabulary."""
        return self._check(answer, gold=True)

    def _check(self, answer, *, gold):
        if claims_unsolvable(answer):
            return {"conforms": False, "unsolvable": True, "violations": [], "raw_report": "",
                    "format_followed": True, "graded_block": None}

        graph, result = parse_answer_graph(
            answer, self.facts_for_extraction, namespace=self.vocabulary.namespace, parse=self.vocabulary.parse,
        )
        if graph is None:
            return result

        # Only the checker can supply trusted problem triples.
        if any(isinstance(term, URIRef) and term.startswith(PROBLEM) for triple in graph for term in triple):
            result["violations"].append(violation(
                "compare", "Given facts", None, "Remove the problem: vocabulary from your answer.",
            ))
            return result

        old_names = self.vocabulary.gold_only_names()
        if self.vocabulary.namespace != EX:
            wrong_terms = {term for triple in graph for term in triple
                           if isinstance(term, URIRef) and term.startswith(EX)}
        else:
            wrong_terms = {term for triple in graph for term in triple if term in old_names}
        if wrong_terms:
            names = ", ".join(self.vocabulary.model_terms(short(term), feedback=True)
                              for term in sorted(wrong_terms))
            result["violations"].append(violation(
                "compare", "Answer vocabulary", None, f"Use the ontology vocabulary and namespace for: {names}.",
            ))
            return result

        if gold:
            graph = self.vocabulary.translate(graph, to_gold=True)
            shapes, ontology = GOLD_SHACL, GOLD_ONTOLOGY
        else:
            shapes, ontology = self.bundle.shacl, self.bundle.ontology

        if gold or self.bundle.status.get("fact_rules"):
            gold_graph = graph if gold else self.vocabulary.translate(graph, to_gold=True)
            expected = self.expected
            if expected is None:
                matched, issues = anonymous_book_facts(gold_graph, self.case.facts)
                if issues:
                    if gold:
                        issues = [self.vocabulary.model_terms(message, feedback=True) for message in issues]
                    result["violations"].extend(
                        violation("compare", "Given facts", None, message) for message in issues
                    )
                    return result
                expected = build_expected_graph(matched)
            if not gold:
                expected = self.vocabulary.translate(expected, to_gold=False)
            graph = graph + expected

        # Reuse the team's SHACL reporter and give it the complete shapes file.
        with CHECK_LOCK:
            violations, report = shacl_check(graph, shapes, ontology, consistency="shacl")
        if gold and self.vocabulary.terms:
            for issue in violations:
                if issue["focus"]:
                    issue["focus"] = self.vocabulary.model_terms(issue["focus"], feedback=True)
                issue["message"] = self.vocabulary.model_terms(issue["message"], feedback=True)
                issue["values"] = [self.vocabulary.model_terms(value, feedback=True) for value in issue["values"]]
        result.update(conforms=not violations, violations=violations, raw_report=report)
        return result
