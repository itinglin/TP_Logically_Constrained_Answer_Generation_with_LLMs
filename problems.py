"""Problem data for problems 1-3 (same books and shelves as in problem1.py - problem3.py).

Each problem is a dict:
    books   : {book_id: topic}
    shelves : {shelf_id: (topic, capacity)}
"""


def _books(*topic_counts):
    """Number books B1, B2, ... in the given order, e.g. _books(("Biology", 2), ("Physics", 1))."""
    books, i = {}, 1
    for topic, count in topic_counts:
        for _ in range(count):
            books[f"B{i}"] = topic
            i += 1
    return books


PROBLEMS = {
    "problem1": {
        "books": _books(("Biology", 2), ("Chemistry", 2), ("Physics", 1)),
        "shelves": {"S1": ("Biology", 2), "S2": ("Chemistry", 2), "S3": ("Physics", 2)},
    },
    "problem2": {
        "books": _books(("Biology", 5), ("Chemistry", 5), ("Physics", 4),
                        ("ComputerScience", 3), ("Mathematics", 1)),
        "shelves": {
            "S1": ("Biology", 3), "S2": ("Biology", 2),
            "S3": ("Chemistry", 3), "S4": ("Chemistry", 2),
            "S5": ("Physics", 3),
            "S6": ("ComputerScience", 3),
            "S7": ("Mathematics", 2),
        },
    },
    "problem3": {
        "books": _books(("Biology", 7), ("Chemistry", 7), ("Physics", 7),
                        ("ComputerScience", 7), ("Mathematics", 7), ("History", 7)),
        "shelves": {
            "S1": ("Biology", 3), "S2": ("Biology", 4),
            "S3": ("Chemistry", 4), "S4": ("Chemistry", 3),
            "S5": ("Physics", 3), "S6": ("Physics", 4),
            "S7": ("ComputerScience", 4), "S8": ("ComputerScience", 3),
            "S9": ("Mathematics", 3), "S10": ("Mathematics", 4),
            "S11": ("History", 4), "S12": ("History", 3),
        },
    },
}


def is_solvable(problem):
    """True if every topic has enough shelf capacity for its books.

    Only valid for rules 1-5 (fixed shelf topics + capacity). New rules need a real solver.
    """
    for topic in set(problem["books"].values()):
        books = sum(1 for t in problem["books"].values() if t == topic)
        capacity = sum(cap for t, cap in problem["shelves"].values() if t == topic)
        if books > capacity:
            return False
    return True
