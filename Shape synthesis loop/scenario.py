"""Random book-assignment scenarios in the rules' own vocabulary (Hard level).

A World is the problem plus a solution: books, shelves, the topic hierarchy of
Rule 9, and which shelf each book is on. The generator builds worlds that satisfy
every rule by construction; the checker confirms it.

to_triples(world) turns a world into two triple lists, still in rules vocabulary:
  answer   - what a correct LLM answer would contain
  problem  - the given facts (problem:ExpectedBook, problem:expectedTopic, ...)
            that the fact-consistency shapes compare the answer against

Triples are (subject, predicate, object). Names that are not rules vocabulary
(B1, S2, Genetics, SeriesA) are instance names. Literals are Lit objects.
"""
import copy
import random
from dataclasses import dataclass, field
from typing import Optional

RDF_TYPE = "a"

# Rule 9 (rules_hard): child -> parent, None for top-level topics
HIERARCHY = {
    "Biology": None, "MolecularBiology": "Biology", "Genetics": "Biology",
    "Chemistry": None, "OrganicChemistry": "Chemistry", "InorganicChemistry": "Chemistry",
    "Physics": None, "Mechanics": "Physics", "Optics": "Physics",
}
ROOTS = [t for t, p in HIERARCHY.items() if p is None]


def family(root):
    return [t for t in HIERARCHY if t == root or HIERARCHY[t] == root]


def root_of(topic):
    while HIERARCHY.get(topic):
        topic = HIERARCHY[topic]
    return topic


def ancestors(topic):
    out = []
    while HIERARCHY.get(topic):
        topic = HIERARCHY[topic]
        out.append(topic)
    return out


@dataclass(frozen=True)
class Lit:
    value: object
    dtype: str  # "xsd:integer", "xsd:boolean", "xsd:string"

    def __repr__(self):
        return f"{self.value!r}^^{self.dtype}"


def int_lit(v):
    return Lit(v, "xsd:integer")


def bool_lit(v):
    return Lit(bool(v), "xsd:boolean")


@dataclass
class Book:
    id: str
    topic: str
    shelf: str
    size: Optional[str] = None      # None, "Normal", "Large" (or an invalid value in mutations)
    rare: Optional[bool] = None     # None, True, False
    series: Optional[str] = None


@dataclass
class Shelf:
    id: str
    capacity: int
    size: Optional[str] = None        # None, "Normal", "Oversized"
    collection: Optional[str] = None  # None, "General", "Special"


@dataclass
class World:
    books: dict = field(default_factory=dict)     # id -> Book
    shelves: dict = field(default_factory=dict)   # id -> Shelf
    hierarchy: dict = field(default_factory=lambda: dict(HIERARCHY))

    def copy(self):
        return copy.deepcopy(self)

    def books_on(self, shelf_id):
        return [b for b in self.books.values() if b.shelf == shelf_id]

    def series_ids(self):
        return sorted({b.series for b in self.books.values() if b.series})


LEVEL = {"Easy": 0, "Medium": 1, "Hard": 2}


def generate_world(rng: random.Random, difficulty: str = "Hard") -> World:
    """A random world that satisfies the rules of the difficulty by construction.

    Easy    Rules 1-4: topics, shelves, capacities only
    Medium  Rules 1-7: + book sizes, rarity, series, shelf sizes, collections
    Hard    Rules 1-7 and 9: + the topic hierarchy (books of one top-level topic may share a shelf)
    Easy and Medium have no hierarchy: every topic is top-level, so a shelf holds one topic.
    """
    level = LEVEL[difficulty]
    w = World()
    if level < 2:
        w.hierarchy = {t: None for t in ROOTS}
    n_shelves = rng.randint(3, 5)
    series_counter = iter("ABCDEFGH")
    book_specs = []
    for i in range(1, n_shelves + 1):
        sid = f"S{i}"
        oversized = level >= 1 and rng.random() < 0.4
        special = level >= 1 and rng.random() < 0.35
        series_shelf = level >= 1 and rng.random() < 0.35
        root = rng.choice(ROOTS)
        shelf = Shelf(
            id=sid, capacity=0,
            size=None if level < 1 else "Oversized" if oversized else rng.choice([None, None, "Normal"]),
            collection=None if level < 1 else "Special" if special else rng.choice([None, None, "General"]),
        )
        w.shelves[sid] = shelf
        n_books = rng.choice([0, 1, 2, 2, 3, 3, 4])
        shelf_series = [f"Series{next(series_counter)}" for _ in range(rng.choice([1, 1, 2]))] if series_shelf and n_books else []
        for _ in range(n_books):
            book_specs.append(dict(
                topic=rng.choice(family(root)) if level >= 2 else root,
                shelf=sid,
                size=None if level < 1 else rng.choice([None, "Normal", "Large"] if oversized else [None, None, "Normal"]),
                rare=None if level < 1 else rng.choice([None, True, False] if special else [None, None, False]),
                series=rng.choice(shelf_series) if shelf_series else None,
            ))
        shelf.capacity = n_books + rng.choice([0, 0, 1, 2])
    if len(book_specs) < 3:          # make sure there is something to test
        return generate_world(rng, difficulty)
    rng.shuffle(book_specs)          # book numbers do not reveal the shelf
    for i, spec in enumerate(book_specs, start=1):
        w.books[f"B{i}"] = Book(id=f"B{i}", **spec)
    return w


def to_triples(w: World):
    """Return (answer, problem) triple lists in rules vocabulary."""
    answer, problem = [], []
    for t, parent in w.hierarchy.items():
        answer.append((t, RDF_TYPE, "Topic"))
        problem.append((t, RDF_TYPE, "problem:ExpectedTopic"))
        if parent:
            answer.append((t, "ParentTopic", parent))
            problem.append((t, "problem:expectedParent", parent))
        a = t
        while w.hierarchy.get(a):
            a = w.hierarchy[a]
            problem.append((t, "problem:allowedAncestor", a))
    for s in w.series_ids():
        answer.append((s, RDF_TYPE, "Series"))
    for s in w.shelves.values():
        answer += [(s.id, RDF_TYPE, "Shelf"), (s.id, "capacity", int_lit(s.capacity))]
        problem += [(s.id, RDF_TYPE, "problem:ExpectedShelf"), (s.id, "problem:expectedCapacity", int_lit(s.capacity))]
        if s.size is not None:
            answer.append((s.id, "shelfSize", s.size))
            problem.append((s.id, "problem:expectedShelfSize", s.size))
        if s.collection is not None:
            answer.append((s.id, "collection", s.collection))
            problem.append((s.id, "problem:expectedCollection", s.collection))
    for b in w.books.values():
        answer += [(b.id, RDF_TYPE, "Book"), (b.id, "bookTopic", b.topic), (b.id, "storedOn", b.shelf)]
        problem += [(b.id, RDF_TYPE, "problem:ExpectedBook"), (b.id, "problem:expectedTopic", b.topic)]
        if b.size is not None:
            answer.append((b.id, "bookSize", b.size))
            problem.append((b.id, "problem:expectedSize", b.size))
        if b.rare is not None:
            answer.append((b.id, "isRare", bool_lit(b.rare)))
            problem.append((b.id, "problem:expectedRare", bool_lit(b.rare)))
        if b.series is not None:
            answer.append((b.id, "series", b.series))
            problem.append((b.id, "problem:expectedSeries", b.series))
    return answer, problem
