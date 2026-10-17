# THE RULES

## Required and Optional Properties

### Required properties

**Every book must have:**
- `:bookTopic` — exactly one topic, which must be a `:Topic`.
- `:storedOn` — exactly one shelf, which must be a `:Shelf`.

**Every shelf must have:**
- `:shelfTopic` — exactly one topic, which must be a `:Topic`.
- `:capacity` — exactly one non-negative integer representing the maximum number of books the shelf can contain.

### Optional properties

**A book may have:**
- `:bookSize` — the book's size. If specified, it must be a valid `:BookSize`, such as `:Normal` or `:Large`.
- `:isRare` — a Boolean indicating whether the book is rare. If specified, it must be `true` or `false`.
- `:series` — the series to which the book belongs. If specified, it must reference a `:Series`. A book may belong to at most one series.

**A shelf may have:**
- `:shelfSize` — the shelf's size. If specified, it must be a valid `:ShelfSize`, such as `:Normal` or `:Oversized`.
- `:collection` — the collection designation. If specified, it must be a valid `:Collection`, such as `:General` or `:Special`.

**Topic hierarchy:**
- A topic may have `:parentTopic` relationships to indicate its parent topic or topics. This property is optional; a top-level topic does not need a parent.
- Each parent topic referenced must be a valid `:Topic`.

## The Rules

### 1. Every book has exactly one topic
- A book must have a topic.
- A book cannot have more than one topic.

### 2. Every book must be stored exactly once on a shelf
- Each book must have exactly one `:storedOn` relationship.
- A book cannot be assigned to multiple shelves.

### 3. A shelf contains books of compatible topics
- The topic of every book stored on a shelf must match the shelf's `:shelfTopic`, or be a descendant of that topic in the topic hierarchy.
- A shelf cannot contain books whose topics are incompatible with its `:shelfTopic`.

### 4. Shelf capacity
- The number of books stored on a shelf must not exceed its `:capacity`.
- Every shelf must have exactly one non-negative integer capacity.

### 5. Every shelf has exactly one topic
- Each shelf must have exactly one `:shelfTopic` relationship.
- A shelf cannot have multiple topics.

### 6. Oversized books must be stored on oversized shelves
- Every book explicitly designated as `:Large` must be stored on a shelf explicitly designated as `:Oversized`.
- Normal books may be stored on either normal or oversized shelves.
- If a book's size is not specified, this rule does not impose a size-based restriction on its placement.

### 7. Rare books must be stored in a special collection
- Every book explicitly marked `true` for `:isRare` must be stored on a shelf designated as `:Special`.
- Ordinary books, including books explicitly marked `false`, may be stored on any type of shelf, subject to the other rules.
- If `:isRare` is not specified, this rule does not impose a collection-based restriction on the book's placement.

### 8. Books belonging to the same series must be shelved together
- All books belonging to the same series must be stored on the same shelf.
- A book may belong to at most one series.
- A book does not have to belong to a series.
- A series may contain books with different topics.
- If no shelf can accommodate the entire series while satisfying all applicable rules, the configuration is invalid.

### 9. A book may be stored on a shelf belonging to an ancestor topic
- A book may be stored on a shelf whose topic matches the book's own topic or any ancestor topic of the book.
- Ancestors may be direct or indirect; the rule is not limited to the immediate parent.
- A shelf whose topic is a descendant or unrelated topic is not permitted unless it also satisfies the rule above through the defined hierarchy.

## Constraint Interactions

A series may contain books with different topics. However, all books in the series must be placed on the same shelf, and every book must satisfy the topic compatibility, capacity, size, and collection rules.

These requirements can conflict. If no shelf placement satisfies all applicable constraints simultaneously, the configuration is invalid. This is intentional and can be used to test whether an LLM produces a logically consistent solution.