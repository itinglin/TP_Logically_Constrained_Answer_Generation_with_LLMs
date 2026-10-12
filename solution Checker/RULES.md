The RULES are:

1. Every book has exactly one topic
    -A book must have a topic.
    -A book cannot have more than one topic.

2. Every book must be stored exactly once on a shelf
    -Each book must have exactly one `storedOn` relationship.
    -A book cannot be assigned to multiple shelves.

3. A shelf contains books of only one topic
    -The topic of every book stored on a shelf must match the shelf's `shelfTopic`.
    -Therefore, a shelf cannot contain books from different topics.

4. Shelf capacity
    -The number of books stored on a shelf must not exceed its capacity.
    -Each shelf has exactly one capacity, and it must be an integer (xsd:integer).

5. Every shelf has exactly one topic
    -Each shelf must have exactly one shelfTopic relationship.  
    -A shelf cannot have multiple topics.



Potential RULES to make the LLMs trip:

1. Each shelf has a minimum occupancy
-> Every shelf must contain at least n books

2. Some books must be stored together
-> B3 and B4 must be on the same shelf.

3. Some books cannot share a shelf
-> B3 and B5 must be on different shelf.

4. Certain shelves are reserved for specific books
-> S1 is reserved for B7 and B9

5. combined capacity constraint
-> S3 and S4 cannot exceed capacity 7