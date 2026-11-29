"""Expected graph: the given facts of a problem as RDF, for consistency = "shacl".

loop_checker merges this graph into the answer graph, so the problem: shapes of shacl.ttl can compare
what the model wrote (:bookTopic, :capacity, ...) with what the problem gives (problem:expectedTopic, ...).
"""

from rdflib import RDF, Graph, Literal

from loop_pipeline.vocab import EX, PROBLEM, ancestors


def to_rdf_value(value):
    """A problem attribute as RDF: booleans and integers as typed literals, names as :Name."""
    if isinstance(value, (bool, int)):
        return Literal(value)
    return EX[str(value)]


def build_expected_graph(problem):
    """
    Convert the original problem dictionary into an RDF graph.
    """

    expected = Graph()
    expected.bind("", EX)
    expected.bind("problem", PROBLEM)

    # 1. Expected books
    for book, attributes in problem["books"].items():
        node = EX[book]
        expected.add((
            node,
            RDF.type,
            PROBLEM.ExpectedBook
        ))
        attribute_mapping = {
            "topic": PROBLEM.expectedTopic,
            "size": PROBLEM.expectedSize,
            "rare": PROBLEM.expectedRare,
            "series": PROBLEM.expectedSeries
        }

        for attribute, property_uri in attribute_mapping.items():
            if attribute in attributes:
                value = to_rdf_value(attributes[attribute])
                expected.add((
                    node,
                    property_uri,
                    value
                ))

    # 2. Expected shelves
    for shelf, attributes in problem["shelves"].items():
        node = EX[shelf]
        expected.add((
            node,
            RDF.type,
            PROBLEM.ExpectedShelf
        ))
        attribute_mapping = {
            "capacity": PROBLEM.expectedCapacity,
            "size": PROBLEM.expectedShelfSize,
            "collection": PROBLEM.expectedCollection
        }

        for attribute, property_uri in attribute_mapping.items():
            if attribute in attributes:
                value = to_rdf_value(attributes[attribute])
                expected.add((
                    node,
                    property_uri,
                    value
                ))

    # 3. Expected topics and hierarchy
    topics = problem.get("topics", {})
    for topic, parents in topics.items():
        node = EX[topic]
        expected.add((
            node,
            RDF.type,
            PROBLEM.ExpectedTopic
        ))

        # Direct parent relationships
        for parent in parents:
            expected.add((
                node,
                PROBLEM.expectedParent,
                EX[parent]
            ))

        # All valid ancestors (including direct parents)
        for ancestor in ancestors(topic, topics):
            expected.add((
                node,
                PROBLEM.allowedAncestor,
                EX[ancestor]
            ))

    return expected

