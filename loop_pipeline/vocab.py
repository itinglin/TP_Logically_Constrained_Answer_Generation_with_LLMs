"""Shared RDF vocabulary and topic-hierarchy helper of the pipeline.

One place for the namespaces, so the checker, the expected graph and the Turtle writer cannot drift apart.
(Problem_instance_generator/solver.py keeps its own hierarchy walk on purpose: it is the independent
ground truth that the checker is tested against.)
"""

from rdflib import Namespace

EX = Namespace("http://example.org/bookshelf#")          # the ontology and every answer graph
PROBLEM = Namespace("http://example.org/problem#")       # expected graph + consistency shapes
SH = Namespace("http://www.w3.org/ns/shacl#")


def ancestors(topic, topics):
    """All ancestors of a topic in the Rule 9 hierarchy {topic: [parents]} (:ParentTopic is transitive)."""
    found, todo = set(), list(topics.get(topic, []))
    while todo:
        parent = todo.pop()
        if parent not in found:
            found.add(parent)
            todo += topics.get(parent, [])
    return found
