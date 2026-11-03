
from rdflib import Graph, Namespace, RDF, Literal, URIRef

EX = Namespace("http://example.org/bookshelf#")
PROBLEM = Namespace("http://example.org/problem#")

def to_rdf_value(value, attribute):
    """
    Convert a Python problem attribute into its expected RDF representation.
    """
    if attribute == "rare":
        return Literal(value, datatype=None)
    if isinstance(value, bool):
        return Literal(value)
    if isinstance(value, int):
        return Literal(value)
    return EX[str(value)]

def get_ancestors(topic, topics):
    """Return all transitive ancestors of a topic."""
    ancestors = set()
    todo = list(topics.get(topic, []))

    while todo:
        parent = todo.pop()
        if parent not in ancestors:
            ancestors.add(parent)
            todo.extend(topics.get(parent, []))
    return ancestors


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
                value = to_rdf_value(
                    attributes[attribute],
                    attribute
                )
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
                value = to_rdf_value(
                    attributes[attribute],
                    attribute
                )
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
        for ancestor in get_ancestors(topic, topics):
            expected.add((
                node,
                PROBLEM.allowedAncestor,
                EX[ancestor]
            ))
            
    return expected

