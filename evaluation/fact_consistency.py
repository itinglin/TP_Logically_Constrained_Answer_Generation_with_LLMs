"""Check only restated facts, hierarchy and domain entities before trusted projection."""

from numbers import Number
from collections import Counter

from rdflib import Graph, Literal, Namespace, RDF, URIRef

EX = Namespace("http://example.org/bookshelf#")
POLICY = "restated_facts_v1"
BOOK_FIELDS = {"topic": (EX.bookTopic, None), "size": (EX.bookSize, EX.Normal),
               "rare": (EX.isRare, Literal(False)), "series": (EX.series, None)}
SHELF_FIELDS = {"capacity": (EX.capacity, None), "size": (EX.shelfSize, EX.Normal),
                "collection": (EX.collection, EX.General)}
PROPERTY_NAMES = {"storedOn", "ParentTopic", "bookTopic", "bookSize", "isRare", "series", "capacity", "shelfSize", "collection"}
ENTITY_TYPES = {EX.Book: "book", EX.Shelf: "shelf", EX.Topic: "topic"}


def same_value(left, right):
    if left == right:
        return True
    if isinstance(left, Literal) and isinstance(right, Literal):
        a, b = left.toPython(), right.toPython()
        if isinstance(a, bool) or isinstance(b, bool):
            return type(a) is bool and type(b) is bool and a == b
        if isinstance(a, Number) and isinstance(b, Number):
            return a == b
    return False


def rdf_value(value, attribute):
    if isinstance(value, (bool, int, float)):
        return Literal(value)
    return EX[str(value)]


def check_restated_facts(graph, facts, namespace, mapping, source_inventory, *, fixed=False,
                         book_fields=None, shelf_fields=None, to_rdf=None, ancestors=None):
    """Return a tri-state audit and the mapped facts that were actually examined.

    Missing restatements are allowed. A confirmed contradiction remains a failure
    even if some other statement has unresolved mapping. No RDF is repaired.
    """
    book_fields, shelf_fields = book_fields or BOOK_FIELDS, shelf_fields or SHELF_FIELDS
    to_rdf = to_rdf or rdf_value
    namespace = str(namespace)
    issues, unresolved, normalized = [], [], Graph()
    unresolved_values = set()
    property_targets = {EX[name] for name in PROPERTY_NAMES}
    classes, properties, values = {}, {}, {}
    source_classes = {URIRef(t["uri"]) for t in source_inventory.get("classes", [])}
    source_properties = {URIRef(t["uri"]) for t in source_inventory.get("properties", [])}
    source_individuals = {URIRef(t["uri"]) for t in source_inventory.get("individuals", [])}

    def unique_entries(group):
        entries = [e for e in mapping.get(group, []) if isinstance(e, dict) and isinstance(e.get("source_uri"), str)]
        counts = Counter(e["source_uri"] for e in entries)
        return [e for e in entries if counts[e["source_uri"]] == 1 and e.get("status") == "mapped"]

    reference_classes = set(ENTITY_TYPES) | {EX.Series, EX.BookSize, EX.ShelfSize, EX.Collection}
    mapped_classes = {URIRef(e["source_uri"]) for e in unique_entries("class_mappings")
                      if e.get("target_uri") in {str(c) for c in reference_classes}}
    allowed_topics = set(facts.get("topics", {}))
    allowed_topics.update(parent for parents in facts.get("topics", {}).values() for parent in parents)
    allowed_topics.update(a["topic"] for a in facts["books"].values() if "topic" in a)
    allowed_series = {a["series"] for a in facts["books"].values() if a.get("series") is not None}
    enum_values = {EX.Normal, EX.Large, EX.Oversized, EX.General, EX.Special}
    if fixed:
        classes = {c: c for c in ENTITY_TYPES}
        properties = {p: (p, "same") for p in property_targets}
        values = {v: v for v in enum_values}
    else:
        for entry in unique_entries("class_mappings"):
            src, target = entry.get("source_uri"), entry.get("target_uri")
            if URIRef(src) in source_classes and isinstance(target, str) and URIRef(target) in ENTITY_TYPES:
                classes[URIRef(src)] = URIRef(target)
        for entry in unique_entries("property_mappings"):
            src, target = entry.get("source_uri"), entry.get("target_uri")
            if URIRef(src) in source_properties and isinstance(target, str) and URIRef(target) in property_targets:
                properties[URIRef(src)] = (URIRef(target), entry.get("direction"))
        for entry in unique_entries("individual_mappings"):
            src, target = entry.get("source_uri"), entry.get("target_uri")
            if URIRef(src) in source_individuals and isinstance(target, str) and URIRef(target) in enum_values:
                values[URIRef(src)] = URIRef(target)
    # These are task identifiers explicitly present in the problem, not guessed synonyms.
    values.update({URIRef(namespace + name): EX[name] for name in allowed_topics | allowed_series})

    def entity(node):
        if isinstance(node, URIRef) and str(node).startswith(namespace) and str(node) != namespace:
            return EX[str(node)[len(namespace):]]
        return node

    def issue(kind, subject, predicate, actual=None, expected=None):
        issues.append({"error_type": kind, "subject": str(subject), "property": str(predicate),
                       "actual": [v.n3() for v in (actual or [])], "expected": [v.n3() for v in (expected or [])]})

    for subject, predicate, obj in graph:
        if predicate == RDF.type:
            if obj in classes:
                normalized.add((entity(subject), RDF.type, classes[obj]))
            elif not fixed and obj in source_classes and obj not in mapped_classes and subject not in source_individuals:
                unresolved.append({"subject": str(subject), "property": str(predicate),
                                   "reason": "Asserted instance type has no usable class mapping"})
            continue
        if str(predicate).startswith("http://www.w3.org/"):
            continue
        if predicate not in properties or properties[predicate][0] is None or properties[predicate][1] not in ("same", "inverse"):
            unresolved.append({"subject": str(subject), "property": str(predicate), "reason": "Asserted predicate has no unique usable fact mapping"})
            continue
        target, direction = properties[predicate]
        if direction == "inverse":
            subject, obj = obj, subject
        value = values.get(obj, entity(obj)) if target in (EX.storedOn, EX.ParentTopic, EX.bookTopic, EX.series) else values.get(obj, obj)
        if not fixed and target in (EX.bookSize, EX.shelfSize, EX.collection) and isinstance(obj, URIRef) and obj not in values:
            unresolved_values.add((entity(subject), target, value))
            unresolved.append({"subject": str(subject), "property": str(predicate), "value": str(obj),
                               "reason": "Asserted categorical value has no usable individual mapping"})
        normalized.add((entity(subject), target, value))
    # Attribute-bearing nodes count even if they have no type or placement.
    roles = {"book": set(normalized.subjects(RDF.type, EX.Book)),
             "shelf": set(normalized.subjects(RDF.type, EX.Shelf)),
             "topic": set(normalized.subjects(RDF.type, EX.Topic))}
    for _, (predicate, _) in book_fields.items():
        roles["book"].update(normalized.subjects(predicate))
    for _, (predicate, _) in shelf_fields.items():
        roles["shelf"].update(normalized.subjects(predicate))
    roles["book"].update(normalized.subjects(EX.storedOn))
    roles["shelf"].update(normalized.objects(None, EX.storedOn))
    roles["topic"].update(normalized.objects(None, EX.bookTopic))
    roles["topic"].update(normalized.subjects(EX.ParentTopic))
    roles["topic"].update(normalized.objects(None, EX.ParentTopic))
    allowed = {"book": {EX[k] for k in facts["books"]}, "shelf": {EX[k] for k in facts["shelves"]},
               "topic": {EX[k] for k in allowed_topics}}
    for role, nodes in roles.items():
        for node in sorted(nodes - allowed[role], key=str):
            issue("invented_" + role, node, RDF.type, [EX[role.capitalize()]])
    for kind, fields in (("books", book_fields), ("shelves", shelf_fields)):
        for name, attributes in facts[kind].items():
            for attribute, (predicate, default) in fields.items():
                actual = list(normalized.objects(EX[name], predicate))
                if not actual:
                    continue  # Do not impose a new requirement to repeat every fact.
                unique = []
                for value in actual:
                    if not any(same_value(value, previous) for previous in unique):
                        unique.append(value)
                expected = to_rdf(attributes[attribute], attribute) if attribute in attributes else default
                if len(unique) > 1:
                    issue("multiple_values", EX[name], predicate, unique, [expected] if expected is not None else [])
                if any((EX[name], predicate, value) not in unresolved_values
                       and (expected is None or not same_value(value, expected)) for value in unique):
                    issue("changed_fact", EX[name], predicate, unique, [expected] if expected is not None else [])
    for child, parent in normalized.subject_objects(EX.ParentTopic):
        name, parent_name = str(child).removeprefix(str(EX)), str(parent).removeprefix(str(EX))
        if ancestors is not None:
            permitted = ancestors(name, facts.get("topics", {}))
        else:
            permitted, todo = set(), list(facts.get("topics", {}).get(name, []))
            while todo:
                value = todo.pop()
                if value not in permitted:
                    permitted.add(value)
                    todo.extend(facts.get("topics", {}).get(value, []))
        if parent_name not in permitted:
            issue("changed_hierarchy", child, EX.ParentTopic, [parent])
    status = "fail" if issues else "uncheckable" if unresolved else "pass"
    return {"policy": POLICY, "status": status, "issues": issues, "unresolved_mappings": unresolved,
            "checked_triples": len(normalized)}, normalized
