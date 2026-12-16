#### Rule 1 valid
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:B1 a ex:Book ;
    ex:bookTopic ex:Physics ;
    ex:storedOn ex:S1 .

ex:S1 a ex:Shelf ;
    ex:capacity 1 .

ex:Physics a ex:Topic .
```

#### Rule 1 invalid
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

# Book has no topic
ex:B1 a ex:Book ;
    ex:storedOn ex:S1 .

ex:S1 a ex:Shelf ;
    ex:capacity 1 .
```

#### Rule 2 valid
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:B1 a ex:Book ;
    ex:bookTopic ex:Physics ;
    ex:storedOn ex:S1 .

ex:S1 a ex:Shelf ;
    ex:capacity 1 .

ex:Physics a ex:Topic .
```

#### Rule 2 invalid
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

# Book has no storedOn
ex:B1 a ex:Book ;
    ex:bookTopic ex:Physics .

ex:S1 a ex:Shelf ;
    ex:capacity 1 .

ex:Physics a ex:Topic .
```

#### Rule 3 valid
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

# B1 (Mechanics) and B2 (Optics) are on S1.
# Mechanics and Optics have the same parent (Physics), so they are compatible.
ex:B1 a ex:Book ;
    ex:bookTopic ex:Mechanics ;
    ex:storedOn ex:S1 .

ex:B2 a ex:Book ;
    ex:bookTopic ex:Optics ;
    ex:storedOn ex:S1 .

ex:S1 a ex:Shelf ;
    ex:capacity 2 .

ex:Mechanics a ex:Topic ;
    ex:ParentTopic ex:Physics .

ex:Optics a ex:Topic ;
    ex:ParentTopic ex:Physics .

ex:Physics a ex:Topic .
```

#### Rule 3 invalid
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

# B1 (Physics) and B2 (Chemistry) are on S1.
# Physics and Chemistry are different top-level topics, so they are incompatible.
ex:B1 a ex:Book ;
    ex:bookTopic ex:Physics ;
    ex:storedOn ex:S1 .

ex:B2 a ex:Book ;
    ex:bookTopic ex:Chemistry ;
    ex:storedOn ex:S1 .

ex:S1 a ex:Shelf ;
    ex:capacity 2 .

ex:Physics a ex:Topic .
ex:Chemistry a ex:Topic .
```

#### Rule 4 valid
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:B1 a ex:Book ;
    ex:bookTopic ex:Physics ;
    ex:storedOn ex:S1 .

ex:S1 a ex:Shelf ;
    ex:capacity 1 .

ex:Physics a ex:Topic .
```

#### Rule 4 invalid
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

# 2 books on a shelf with capacity 1
ex:B1 a ex:Book ;
    ex:bookTopic ex:Physics ;
    ex:storedOn ex:S1 .

ex:B2 a ex:Book ;
    ex:bookTopic ex:Physics ;
    ex:storedOn ex:S1 .

ex:S1 a ex:Shelf ;
    ex:capacity 1 .

ex:Physics a ex:Topic .
```

#### Rule 5 valid
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

# Large book on Oversized shelf
ex:B1 a ex:Book ;
    ex:bookTopic ex:Physics ;
    ex:bookSize ex:Large ;
    ex:storedOn ex:S1 .

ex:S1 a ex:Shelf ;
    ex:capacity 1 ;
    ex:shelfSize ex:Oversized .

ex:Physics a ex:Topic .
```

#### Rule 5 invalid
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

# Large book on Normal shelf
ex:B1 a ex:Book ;
    ex:bookTopic ex:Physics ;
    ex:bookSize ex:Large ;
    ex:storedOn ex:S1 .

ex:S1 a ex:Shelf ;
    ex:capacity 1 ;
    ex:shelfSize ex:Normal .

ex:Physics a ex:Topic .
```

#### Rule 6 valid
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

# Rare book on Special shelf
ex:B1 a ex:Book ;
    ex:bookTopic ex:Physics ;
    ex:isRare true ;
    ex:storedOn ex:S1 .

ex:S1 a ex:Shelf ;
    ex:capacity 1 ;
    ex:collection ex:Special .

ex:Physics a ex:Topic .
```

#### Rule 6 invalid
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

# Rare book on General shelf
ex:B1 a ex:Book ;
    ex:bookTopic ex:Physics ;
    ex:isRare true ;
    ex:storedOn ex:S1 .

ex:S1 a ex:Shelf ;
    ex:capacity 1 ;
    ex:collection ex:General .

ex:Physics a ex:Topic .
```

#### Rule 7 valid
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

# Two books of the same series on the same shelf.
# No other books on the shelf.
ex:B1 a ex:Book ;
    ex:bookTopic ex:Physics ;
    ex:series ex:Ser1 ;
    ex:storedOn ex:S1 .

ex:B2 a ex:Book ;
    ex:bookTopic ex:Physics ;
    ex:series ex:Ser1 ;
    ex:storedOn ex:S1 .

ex:S1 a ex:Shelf ;
    ex:capacity 2 .

ex:Ser1 a ex:Series .
ex:Physics a ex:Topic .
```

#### Rule 7 invalid
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

# Two books of the same series on different shelves.
ex:B1 a ex:Book ;
    ex:bookTopic ex:Physics ;
    ex:series ex:Ser1 ;
    ex:storedOn ex:S1 .

ex:B2 a ex:Book ;
    ex:bookTopic ex:Physics ;
    ex:series ex:Ser1 ;
    ex:storedOn ex:S2 .

ex:S1 a ex:Shelf ;
    ex:capacity 1 .

ex:S2 a ex:Shelf ;
    ex:capacity 1 .

ex:Ser1 a ex:Series .
ex:Physics a ex:Topic .
```
