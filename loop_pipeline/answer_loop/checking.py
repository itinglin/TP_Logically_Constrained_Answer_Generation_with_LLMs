"""Round checks and final scoring with Loop 1 SHACL, the team's gold SHACL or the Python judge, and trusted facts."""

from collections import defaultdict, deque

from rdflib import Graph, Namespace, RDF, URIRef

from loop_pipeline.expected_graph import build_expected_graph, to_rdf_value
from loop_pipeline.instances import solution_to_turtle
from loop_pipeline.loop_checker import (
    BOOK_FACTS, CHECK_LOCK, EX, PROBLEM, claims_unsolvable, parse_answer_graph,
    ShaclRuntimeError, shacl_check, short, violation,
)

from Problem_instance_generator.solver import check_assignment

from .consistency import consistency_violations
from .mapping_call import load_concepts, mapping_from_answer
from .problems import PIPELINE
from .vocabulary import ShapeBundle, Vocabulary

GOLD_ONTOLOGY = PIPELINE / "pipeline_input" / "Ontology.ttl"
GOLD_SHACL = PIPELINE / "shacl.ttl"
BOOK_PROPERTIES = ("topic", "size", "rare", "series")
GOLD_RUN = "gold_ontology"   # ShapeBundle.name of gold_bundle()


def gold_bundle(difficulty):
    """The team's ontology and SHACL as a Loop 1 bundle: the prompt source when Loop 2 runs without any
    Loop 1 result (--prompt-ontology gold). Fixed names, so no mapping is needed."""
    status = {"model": "gold", "difficulty": difficulty, "naming": "fixed", "gate": "gold", "verified": True,
              "fact_rules": False, "experiment_id": None}
    return ShapeBundle(GOLD_ONTOLOGY, GOLD_SHACL, status, Vocabulary(EX, {}))


def is_gold_bundle(bundle):
    return bundle.ontology == GOLD_ONTOLOGY and bundle.shacl == GOLD_SHACL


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


def trusted_graph(facts, decisions):
    """Facts of the problem in the gold vocabulary plus the model's :storedOn decisions.

    The facts always come from the problem file, never from the answer, so a model cannot
    change a capacity or drop a book by restating the facts differently. A book without a
    decision simply has no :storedOn triple, which the Rule 2 shapes report.
    """
    graph = Graph().parse(data=solution_to_turtle(facts, {}), format="turtle")
    for book, shelf in decisions:
        graph.add((EX[book], EX.storedOn, EX[shelf]))
    return graph


class AnswerChecker:
    """Checks one answer of one case.

    generated()  V1 loop check: model decisions + trusted facts, Loop 1 SHACL
    gold()       V2 loop check: the full answer + given facts, gold SHACL (Sprint 1 style)
    python()     Python loop check: model decisions + trusted facts, the independent Python judge
                 (solver.check_assignment), no SHACL
    gold_placements()  gold placements-only loop check: the same graph and shapes as score()
    score()      final score of every version: model decisions + trusted facts, gold SHACL

    With bundle.mapping_source == "call_b" every answer must carry its own ### MAPPING section;
    a missing or invalid mapping is reported as a "Mapping" violation of that answer.

    With bundle.mapping_source == "own" (free naming, no mapping in the loop) the loop never sees the
    standard vocabulary: generated() checks the answer graph as written (its facts and placements in the
    model's own names) with the Loop 1 SHACL, plus (bundle.consistency_check) the problem-text check of
    consistency.py: book and shelf IDs and the stated values, so invented IDs, missing books, an empty graph
    or a miscopied capacity are reported like SHACL violations. score() needs score_vocabulary (a mapping.json written
    outside the loop, e.g. by call C) or returns None (scored later, see rescore_loop2.py).
    """

    def __init__(self, bundle, case, score_vocabulary=None, defer_gold=False):
        self.bundle = bundle
        self.case = case
        self.defer_gold = defer_gold   # True: no gold score while the run is going on (rescore_loop2.py adds it)
        self.own = bundle.mapping_source == "own"
        self.score_vocabulary = score_vocabulary
        self.call_b = bundle.mapping_source == "call_b"
        if self.call_b:
            self.concepts = load_concepts(bundle.status["difficulty"])
            self.ontology = Graph().parse(bundle.ontology, format="turtle")
        self.anonymous = case.variant == "pv2c"
        self.expected = None if self.anonymous else build_expected_graph(case.facts)
        self.facts_for_extraction = {**case.facts, "books": {}} if self.anonymous else case.facts

    def generated(self, answer):
        """V1 round: Loop 1 SHACL on the decisions and the trusted facts, in the model's vocabulary."""
        graph, result, vocabulary = self._parse(answer)
        if graph is None:
            return result
        if self.own:   # no mapping in the loop: the answer graph as written, own SHACL and ontology
            result = self._validate(result, graph, self.bundle.shacl, self.bundle.ontology, None)
            if self.bundle.consistency_check:
                # IDs and values come from the problem text only; no gold schema or mapping is used.
                issues = consistency_violations(graph, self.case.facts, self.anonymous)
                result["violations"] = issues + result["violations"]
                result["n_consistency_violations"] = len(issues)
                result["conforms"] = not result["violations"]
            return result
        data, facts, issues = self._decision_graph(graph, vocabulary)
        if issues:
            return self._with_issues(result, issues, vocabulary)
        if self.bundle.status.get("fact_rules"):
            data += build_expected_graph(facts)
        data = vocabulary.translate(data, to_gold=False)
        return self._validate(result, data, self.bundle.shacl, self.bundle.ontology, None)

    def score(self, answer):
        """Final score: gold SHACL on the decisions and the trusted facts (None: no mapping to score with)."""
        if self.defer_gold or (self.own and self.score_vocabulary is None):
            return None
        graph, result, vocabulary = self._parse(answer)
        if graph is None:
            return result
        if self.own:
            vocabulary = self.score_vocabulary
        data, facts, issues = self._decision_graph(graph, vocabulary)
        if issues:
            return self._with_issues(result, issues, vocabulary)
        return self._validate(result, data + build_expected_graph(facts), GOLD_SHACL, GOLD_ONTOLOGY, vocabulary)

    def gold_placements(self, answer):
        """Gold placements-only round: the final-score check (decisions + trusted facts, gold SHACL) as the
        loop validator, so the loop and the final score cannot disagree. Runs also with defer_gold."""
        graph, result, vocabulary = self._parse(answer)
        if graph is None:
            return result
        data, facts, issues = self._decision_graph(graph, vocabulary)
        if issues:
            return self._with_issues(result, issues, vocabulary)
        return self._validate(result, data + build_expected_graph(facts), GOLD_SHACL, GOLD_ONTOLOGY, vocabulary)

    def gold(self, answer):
        """V2 round: the full answer with its restated facts, compared with the given facts."""
        if self.own:
            raise ValueError("the gold SHACL in the loop (V2) needs a mapping in the loop")
        graph, result, vocabulary = self._parse(answer)
        if graph is None:
            return result
        graph = vocabulary.translate(graph, to_gold=True)
        expected = self.expected
        if expected is None:
            matched, issues = anonymous_book_facts(graph, self.case.facts)
            if issues:
                return self._with_issues(result, issues, vocabulary)
            expected = build_expected_graph(matched)
        return self._validate(result, graph + expected, GOLD_SHACL, GOLD_ONTOLOGY, vocabulary)

    def python(self, answer):
        """Python round: the model's :storedOn decisions checked by the independent rule judge, no SHACL.

        Like V1 the facts are trusted data from the problem file; only the placements come from the answer.
        """
        if self.own:
            raise ValueError("the Python check needs a mapping in the loop (not --loop-mapping none)")
        graph, result, vocabulary = self._parse(answer)
        if graph is None:
            return result
        _, facts, issues = self._decision_graph(graph, vocabulary)
        if issues:
            return self._with_issues(result, issues, vocabulary)
        gold_graph = vocabulary.translate(graph, to_gold=True)
        assignment = {}
        for book, shelf in gold_graph.subject_objects(EX.storedOn):
            book_id, shelf_id = str(book)[len(EX):], str(shelf)[len(EX):]
            if book_id in facts["books"] and shelf_id in facts["shelves"]:
                if book_id in assignment and assignment[book_id] != shelf_id:
                    result["violations"].append(violation(
                        "python", "Rule 2", book_id, f"{book_id} is stored on more than one shelf",
                    ))
                assignment.setdefault(book_id, shelf_id)
        problem = {**facts, "topics": facts.get("topics") or self.case.facts.get("topics", {})}
        for rule, message in check_assignment(problem, assignment):
            result["violations"].append(violation("python", rule, None, message))
        for issue in result["violations"]:
            issue["message"] = vocabulary.model_terms(issue["message"], feedback=True)
            if issue["focus"]:
                issue["focus"] = vocabulary.model_terms(issue["focus"], feedback=True)
        result.update(conforms=not result["violations"], raw_report="")
        return result

    # ------------------------------------------------------------ helpers

    def _vocabulary(self, answer):
        """(vocabulary, mapping, problems) for one answer."""
        if not self.call_b:
            return self.bundle.vocabulary, None, []
        mapping, problems = mapping_from_answer(answer, self.concepts, self.ontology)
        if problems:
            return None, mapping, problems
        return Vocabulary(Namespace(mapping["namespace"]), mapping["terms"]), mapping, []

    def _parse(self, answer):
        """Shared parsing and vocabulary checks. Returns (graph, result, vocabulary); graph is None on failure."""
        if claims_unsolvable(answer):
            return None, {"conforms": False, "unsolvable": True, "violations": [], "raw_report": "",
                          "format_followed": True, "graded_block": None}, None

        vocabulary, mapping, problems = self._vocabulary(answer)
        if problems:
            result = {"conforms": False, "unsolvable": False, "raw_report": "", "graded_block": None,
                      "format_followed": True, "mapping": mapping, "mapping_valid": False,
                      "violations": [violation("compare", "Mapping", None, message) for message in problems]}
            return None, result, None

        graph, result = parse_answer_graph(
            answer, self.facts_for_extraction, namespace=vocabulary.namespace, parse=vocabulary.parse,
        )
        if self.call_b:
            result.update(mapping=mapping, mapping_valid=True)
        if graph is None:
            return None, result, vocabulary

        # Only the checker can supply trusted problem triples.
        if any(isinstance(term, URIRef) and term.startswith(PROBLEM) for triple in graph for term in triple):
            result["violations"].append(violation(
                "compare", "Given facts", None, "Remove the problem: vocabulary from your answer.",
            ))
            return None, result, vocabulary

        old_names = vocabulary.gold_only_names()
        if vocabulary.namespace != EX:
            wrong_terms = {term for triple in graph for term in triple
                           if isinstance(term, URIRef) and term.startswith(EX)}
        else:
            wrong_terms = {term for triple in graph for term in triple if term in old_names}
        if wrong_terms:
            names = ", ".join(vocabulary.model_terms(short(term), feedback=True)
                              for term in sorted(wrong_terms))
            result["violations"].append(violation(
                "compare", "Answer vocabulary", None, f"Use the ontology vocabulary and namespace for: {names}.",
            ))
            return None, result, vocabulary
        return graph, result, vocabulary

    def _decision_graph(self, graph, vocabulary):
        """(trusted graph in gold names, facts keyed by answer IDs, issues)."""
        gold_graph = vocabulary.translate(graph, to_gold=True)
        facts, issues = self.case.facts, []
        if self.anonymous:
            # PV2c has no book IDs: the stated attributes only identify which book is which.
            facts, issues = anonymous_book_facts(gold_graph, self.case.facts)

        decisions = []
        for book, shelf in sorted(gold_graph.subject_objects(EX.storedOn)):
            book_id = str(book)[len(EX):] if isinstance(book, URIRef) and book.startswith(EX) else None
            shelf_id = str(shelf)[len(EX):] if isinstance(shelf, URIRef) and shelf.startswith(EX) else None
            if book_id not in facts["books"]:
                issues.append(f"{short(book)} is not a book of this problem. Place only the given books.")
            elif shelf_id not in facts["shelves"]:
                issues.append(f"{short(shelf)} is not a shelf of this problem. Use only the given shelves.")
            else:
                decisions.append((book_id, shelf_id))
        return trusted_graph(facts, decisions), facts, issues

    def _with_issues(self, result, issues, vocabulary):
        issues = [vocabulary.model_terms(message, feedback=True) for message in issues]
        result["violations"].extend(violation("compare", "Given facts", None, message) for message in issues)
        return result

    def _validate(self, result, graph, shapes, ontology, vocabulary):
        """Run pySHACL. vocabulary: rename gold terms in the messages to the model's names (None = keep)."""
        with CHECK_LOCK:
            try:
                violations, report = shacl_check(graph, shapes, ontology, consistency="shacl")
            except ShaclRuntimeError as exc:   # the shapes cannot run: reported like a violation, never a pass
                message = (f"The SHACL could not be run on your answer graph (pySHACL error: {exc}). "
                           "This is an error in the SHACL itself, not a rule your answer breaks. "
                           "If you may request a SHACL revision, request one now and give this error.")
                result.update(conforms=False, raw_report=message, shacl_runtime_error=True,
                              violations=[violation("shacl", "SHACL runtime error", None, message)])
                return result
        if vocabulary is not None and vocabulary.terms:
            for issue in violations:
                if issue["focus"]:
                    issue["focus"] = vocabulary.model_terms(issue["focus"], feedback=True)
                issue["message"] = vocabulary.model_terms(issue["message"], feedback=True)
                issue["values"] = [vocabulary.model_terms(value, feedback=True) for value in issue["values"]]
        result.update(conforms=not violations, violations=violations, raw_report=report)
        return result
