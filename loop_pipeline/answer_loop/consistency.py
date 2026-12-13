"""Problem-text consistency check for Loop 2 in the model's own vocabulary (free naming, --loop-mapping none).

Without a mapping in the loop, AnswerChecker.generated() validates the answer graph as written with the
Loop 1 SHACL. The SHACL then only sees the facts the model chose to restate, so an answer with invented
IDs (Book1), missing books, an empty graph or a miscopied value (capacity 2 -> 5) can pass. This check
compares the answer graph with the problem text before the answer is accepted.

It uses no gold schema and no mapping:
  * the expected IDs and values are the parse of the problem text (ProblemCase.facts, which is
    validate_text() of the prompt the model saw: only values stated in the text, no defaults);
  * the answer is read through its IRIs, literals and graph structure only. A value matches when an
    object of the entity (IRI local name, literal or rdf:type) spells it, whatever the property is called;
    a placement is any non-type triple between a book and a shelf of the problem, in either direction.

Two kinds of problems are reported, as violations in the same format as SHACL violations, so they reach
the model as feedback and C+R can react to them:
  Problem IDs     missing / extra book or shelf IDs, an empty graph, a book with no shelf of the problem
  Problem values  a number or a true/false value that differs from the text, or a stated value
                  (topic, size, collection, series) the answer does not give for that ID, or a size or
                  collection (Large, Oversized, Special) the text does not give for that ID

PV2c books have no IDs: the answer books are matched to the stated book profiles (one-to-one, any order).
Values the text does not state for an entity (for example a default size) are not reported, except
numbers and "true", which change what the rules allow.
"""

import re
from collections import defaultdict

from rdflib import BNode, Literal, URIRef
from rdflib.namespace import OWL, RDF, RDFS, XSD

from loop_pipeline.loop_checker import violation

IDS = "Problem IDs"
VALUES = "Problem values"
SCHEMA_NAMESPACES = (str(RDF), str(RDFS), str(OWL), str(XSD))
NEGATIONS = ("not", "non", "no")
NUMERIC = re.compile(r"[+-]?\d+(\.\d+)?")
# Size and collection values of the rules text that change what the rules allow. Normal and General
# are the defaults: an answer may restate them for an entity whose text leaves them out.
UNSTATED_CATEGORIES = ("Large", "Oversized", "Special")


def norm(text):
    """Case- and punctuation-free form used to compare names: 'Special_Collection' -> 'specialcollection'."""
    return re.sub(r"[^0-9a-z]", "", str(text).lower())


def local_name(term):
    """Local name of an IRI (after the last '#', '/' or ':'), the text of a literal, None for a blank node."""
    if isinstance(term, Literal):
        return str(term)
    if isinstance(term, URIRef):
        return re.split(r"[#/:]", str(term))[-1]
    return None


def is_schema(term):
    return isinstance(term, URIRef) and str(term).startswith(SCHEMA_NAMESPACES)


def number_of(term):
    """The number a literal states (integer / decimal / numeric string), or None."""
    if not isinstance(term, Literal):
        return None
    value = term.toPython()
    if isinstance(value, bool):
        return None
    if isinstance(value, (int, float)) or type(value).__name__ == "Decimal":
        return float(value)
    if isinstance(value, str) and NUMERIC.fullmatch(value.strip()):
        return float(value)
    return None


def boolean_of(term):
    """True / False for a boolean literal (typed or the plain strings "true" / "false"), else None."""
    if not isinstance(term, Literal):
        return None
    value = term.toPython()
    if isinstance(value, bool):
        return value
    if isinstance(value, str) and value.strip().lower() in ("true", "false"):
        return value.strip().lower() == "true"
    return None


def show(number):
    return str(int(number)) if float(number).is_integer() else str(number)


class Expected:
    """What the problem text states about one entity (a shelf, a named book or one anonymous book)."""

    def __init__(self, attrs):
        self.numbers = sorted(float(v) for v in attrs.values() if isinstance(v, (int, float))
                              and not isinstance(v, bool))
        self.true_flags = sorted(k for k, v in attrs.items() if v is True)
        self.false_flags = sorted(k for k, v in attrs.items() if v is False)
        self.tokens = [str(v) for v in attrs.values() if isinstance(v, str)]

    def label(self):
        return ", ".join([*self.tokens, *self.true_flags, *(show(n) for n in self.numbers)]) or "no values"


class AnswerEntity:
    """What the answer states about one node: its objects (one blank-node level deep) and types."""

    def __init__(self, graph, node):
        objects = []
        for predicate, value in graph.predicate_objects(node):
            objects.append((predicate, value))
            if isinstance(value, BNode):
                objects.extend(graph.predicate_objects(value))
        self.numbers = [n for _, o in objects if (n := number_of(o)) is not None]
        self.booleans = [b for p, o in objects if p != RDF.type and (b := boolean_of(o)) is not None]
        self.names = {norm(local_name(o)) for _, o in objects
                      if not isinstance(o, BNode) and not is_schema(o) and number_of(o) is None
                      and boolean_of(o) is None and local_name(o)}
        self.names.discard("")
        # Names given as property values only (not rdf:type): used for the unstated-category check, so a
        # class name such as :SpecialShelf of the model's own ontology is never read as a stated value.
        self.value_names = {norm(local_name(o)) for p, o in objects
                            if p != RDF.type and not isinstance(o, BNode) and not is_schema(o)
                            and number_of(o) is None and boolean_of(o) is None and local_name(o)}
        self.value_names.discard("")


class ConsistencyChecker:
    """Compares one answer graph with the facts stated in one problem text."""

    def __init__(self, facts, anonymous):
        self.shelves = {sid: Expected(attrs) for sid, attrs in facts["shelves"].items()}
        self.books = {bid: Expected(attrs) for bid, attrs in facts["books"].items()}
        self.anonymous = anonymous
        values = [v for group in (facts["books"], facts["shelves"]) for attrs in group.values()
                  for v in attrs.values() if isinstance(v, str)]
        for topic, parents in (facts.get("topics") or {}).items():
            values += [topic, *parents]
        self.known_values = {norm(v) for v in values}
        self.book_topics = {norm(attrs["topic"]) for attrs in facts["books"].values() if "topic" in attrs}
        # Words of the true/false attributes as the text spells them ("rare"): evidence such as :RareBook
        self.flag_words = sorted({norm(k) for attrs in facts["books"].values() for k, v in attrs.items()
                                  if isinstance(v, bool)})

    # ------------------------------------------------------------ matching helpers

    def matches(self, name, token):
        """An answer name spells a stated value: equal, or prefixed / suffixed when it is no other value
        of the problem ('specialcollection' ~ Special, but 'inorganicchemistry' is not Chemistry)."""
        token = norm(token)
        if name == token:
            return True
        return name not in self.known_values and (name.startswith(token) or name.endswith(token))

    def says_flag(self, entity, word):
        """The answer marks the entity with the flag word (:RareBook, :rarity :Rare), not negated."""
        return any(word in name and not name.startswith(NEGATIONS) for name in entity.names)

    def is_value_node(self, node):
        """A node named exactly as a value of the problem (a topic, size, collection or series)."""
        return norm(local_name(node) or "") in self.known_values


    # ------------------------------------------------------------ the check

    def check(self, graph):
        if len(graph) == 0:
            return [violation("consistency", IDS, None, "Your answer graph is empty. Give every book and "
                                                        "shelf of the problem and assign every book to a shelf.")]
        issues = []
        nodes = {term for triple in graph for term in (triple[0], triple[2])
                 if isinstance(term, (URIRef, BNode)) and not is_schema(term)}
        by_name = defaultdict(set)
        for node in nodes:
            if isinstance(node, URIRef):
                by_name[local_name(node)].add(node)

        # Shelves: found by their IDs.
        shelf_nodes = {}
        for sid in self.shelves:
            if by_name.get(sid):
                shelf_nodes[sid] = sorted(by_name[sid])[0]
            else:
                issues.append(violation("consistency", IDS, sid, f"Shelf {sid} of the problem is missing from "
                                                                 "your answer."))
        shelf_set = set(shelf_nodes.values())

        books = self._book_nodes(graph, nodes, by_name, shelf_set)
        placements, extra_shelves = self._placements(graph, books, shelf_set)

        # Extra shelves: placed-on targets that are no shelf of the problem, or nodes of a shelf class.
        shelf_types = {t for s in shelf_set for t in graph.objects(s, RDF.type) if not is_schema(t)}
        extra_shelves |= {n for t in shelf_types for n in graph.subjects(RDF.type, t)} - shelf_set
        given_shelves = ", ".join(self.shelves)
        extra_shelves = {n for n in extra_shelves - set(books)
                         if not (isinstance(n, URIRef) and self.is_value_node(n))}
        for node in sorted(extra_shelves, key=str):
            issues.append(violation("consistency", IDS, local_name(node) or "a blank node",
                                    f"{local_name(node) or 'A blank node'} is not a shelf of this problem. "
                                    f"Use only the given shelves ({given_shelves})."))

        if self.anonymous:
            issues += self._anonymous_books(graph, books)
        else:
            given_books = ", ".join(self.books)
            for bid in self.books:
                if not by_name.get(bid) or not (by_name[bid] & set(books)):
                    issues.append(violation("consistency", IDS, bid, f"Book {bid} of the problem is missing "
                                                                     "from your answer."))
            for node in sorted(books, key=str):
                if local_name(node) not in self.books:
                    issues.append(violation("consistency", IDS, local_name(node) or "a blank node",
                                            f"{local_name(node) or 'A blank node'} is not a book of this problem. "
                                            f"Use only the given book IDs ({given_books})."))
            for node in books:
                bid = local_name(node)
                if bid in self.books:
                    issues += self._values(bid, self.books[bid], AnswerEntity(graph, node))

        for node in sorted(books, key=str):
            if not placements.get(node):
                name = local_name(node) or "A blank node"
                issues.append(violation("consistency", IDS, name, f"{name} is not assigned to any shelf of the "
                                                                  "problem. Assign every book to a shelf."))
        if not books:
            issues.append(violation("consistency", IDS, None, "Your answer contains no books. Give every book "
                                                              "of the problem and assign it to a shelf."))

        for sid, node in shelf_nodes.items():
            issues += self._values(sid, self.shelves[sid], AnswerEntity(graph, node))
        return issues

    def _book_nodes(self, graph, nodes, by_name, shelf_set):
        """Answer nodes that stand for books: a book ID of the text, a node with a book topic of the text
        as an object, a node that points to a shelf of the problem, or a node of the same class as these."""
        books = set()
        if not self.anonymous:
            books |= {n for bid in self.books for n in by_name.get(bid, ())}
        for node in nodes - shelf_set:
            name = local_name(node)
            if name in self.shelves or (isinstance(node, URIRef) and self.is_value_node(node)):
                continue
            objects = list(graph.predicate_objects(node))
            if any(p != RDF.type and norm(local_name(o) or "") in self.book_topics for p, o in objects):
                books.add(node)
            elif any(p != RDF.type and o in shelf_set for p, o in objects):
                books.add(node)
        book_types = {t for b in books for t in graph.objects(b, RDF.type) if not is_schema(t)}
        for book_type in book_types:
            for node in graph.subjects(RDF.type, book_type):
                if (node not in shelf_set and local_name(node) not in self.shelves
                        and not (isinstance(node, URIRef) and self.is_value_node(node))):
                    books.add(node)
        return books

    def _placements(self, graph, books, shelf_set):
        """{book node: shelf nodes} through any non-type triple, and invented shelves: targets of the same
        predicates that are not shelves of the problem, and other nodes that carry a number."""
        placements, forward, backward = defaultdict(set), set(), set()
        for book in books:
            for predicate, target in graph.predicate_objects(book):
                if predicate != RDF.type and target in shelf_set:
                    placements[book].add(target)
                    forward.add(predicate)
            for source, predicate in graph.subject_predicates(book):
                if predicate != RDF.type and source in shelf_set:
                    placements[book].add(source)
                    backward.add(predicate)
        extra = set()
        # A node with a number that is no shelf or book of the problem (:Shelf1 :capacity 2)
        extra |= {s for s, o in graph.subject_objects() if number_of(o) is not None
                  and isinstance(s, URIRef) and s not in shelf_set and s not in books}
        for book in books:
            extra |= {o for p in forward for o in graph.objects(book, p)
                      if isinstance(o, (URIRef, BNode)) and o not in shelf_set}
        for predicate in backward:
            extra |= {s for s, o in graph.subject_objects(predicate) if o in books and s not in shelf_set}
        return placements, extra

    def _anonymous_books(self, graph, books):
        """PV2c: match the answer books one-to-one to the stated book profiles (any order)."""
        issues = []
        expected = list(self.books.values())
        entities = {node: AnswerEntity(graph, node) for node in books}
        order = sorted(books, key=str)
        fits = {node: [i for i, profile in enumerate(expected) if self._fits(profile, entities[node])]
                for node in order}
        owner = {}   # profile index -> answer node (augmenting-path bipartite matching)

        def assign(node, seen):
            for i in fits[node]:
                if i not in seen:
                    seen.add(i)
                    if i not in owner or assign(owner[i], seen):
                        owner[i] = node
                        return True
            return False

        matched = {node for node in order if assign(node, set())}
        missing = defaultdict(int)
        for i, profile in enumerate(expected):
            if i not in owner:
                missing[profile.label()] += 1
        for label, count in missing.items():
            issues.append(violation("consistency", IDS, None, f"Missing {count} book(s) of the problem with "
                                                              f"the values: {label}."))
        for node in order:
            if node not in matched:
                name = local_name(node) or "A blank node"
                issues.append(violation("consistency", VALUES, name, f"{name} does not match any remaining book "
                                                                     "of the problem: check its values against "
                                                                     "the book list."))
        return issues

    def _fits(self, profile, entity):
        if any(not any(self.matches(name, token) for name in entity.names) for token in profile.tokens):
            return False
        if entity.numbers:
            return False
        stated_true = any(entity.booleans) or any(self.says_flag(entity, w) for w in self.flag_words)
        return stated_true == bool(profile.true_flags)

    def _values(self, entity_id, expected, entity):
        """Numbers and true/false values must equal the text; every stated value must be given."""
        issues = []
        for number in sorted(set(entity.numbers) - set(expected.numbers)):
            if expected.numbers:
                text = (f"{entity_id}: your answer states {show(number)}, but the problem gives "
                        f"{', '.join(show(n) for n in expected.numbers)}.")
            else:
                text = f"{entity_id}: your answer states the number {show(number)}, which the problem does not give."
            issues.append(violation("consistency", VALUES, entity_id, text))
        for number in sorted(set(expected.numbers) - set(entity.numbers)):
            issues.append(violation("consistency", VALUES, entity_id, f"{entity_id}: the problem gives "
                                                                      f"{show(number)}, which your answer does "
                                                                      "not state."))
        says_true = any(entity.booleans) or any(self.says_flag(entity, w) for w in self.flag_words)
        if expected.true_flags and not says_true:
            issues.append(violation("consistency", VALUES, entity_id, f"{entity_id}: the problem states "
                                                                      f"{', '.join(expected.true_flags)} true, "
                                                                      "which your answer does not state."))
        if says_true and not expected.true_flags:
            stated = (f"states {', '.join(expected.false_flags)} false" if expected.false_flags
                      else "does not state it")
            issues.append(violation("consistency", VALUES, entity_id, f"{entity_id}: your answer states a true "
                                                                      f"value, but the problem {stated}."))
        # A size or collection the text does not give for this entity (B1 written as Large): the closed
        # value words of the rules text. The defaults (Normal, General) may be restated without being given.
        stated = {norm(token) for token in expected.tokens}
        for word in UNSTATED_CATEGORIES:
            if norm(word) not in stated and any(self.matches(name, word) for name in entity.value_names):
                issues.append(violation("consistency", VALUES, entity_id, f"{entity_id}: your answer states "
                                                                          f"{word}, which the problem does not "
                                                                          f"give for {entity_id}."))
        for token in expected.tokens:
            if not any(self.matches(name, token) for name in entity.names):
                issues.append(violation("consistency", VALUES, entity_id, f"{entity_id}: the problem gives "
                                                                          f"{token}, which your answer does not "
                                                                          f"state for {entity_id}."))
        return issues


def consistency_violations(graph, facts, anonymous):
    """Violations of one answer graph against the problem text (see the module docstring)."""
    return ConsistencyChecker(facts, anonymous).check(graph)
