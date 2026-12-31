"""A working method for the answering model (--prompt-strategy).

A general way to approach the problem, written without any book, shelf or placement of a particular problem
and without a verdict on whether the problem has a solution. It is added after the problem text of the first
prompt (and after the digest, when both are on).
"""

STRATEGY_TEXT = """A way to work on this problem (a method, not a solution):
1. Treat all books of one series as one block that goes to one shelf together (Rule 7). A shelf that holds such a block can only hold books that belong to a series.
2. Place the most restricted blocks and books first: a Large book needs an Oversized shelf, a Rare book needs a Special shelf, a block or book with both needs a shelf that is both. All books on one shelf need the same top-level topic.
3. Place the remaining books on the places that are left.
4. Fix a book's shelf early only when a rule forces it. A choice you made yourself is not a rule: if you get stuck, undo it and try another shelf.
5. Answer UNSOLVABLE only when the rules themselves leave no way to place the books, not when your own choices ran out of room."""
