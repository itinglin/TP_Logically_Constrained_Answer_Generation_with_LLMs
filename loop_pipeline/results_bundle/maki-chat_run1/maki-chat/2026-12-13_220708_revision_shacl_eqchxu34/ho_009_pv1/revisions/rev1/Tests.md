#### Rule 1 valid
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Topic1 ;
    ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:capacity 1 .

ex:Topic1 a ex:Topic .
```

#### Rule 1 invalid
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

# Book1 has no topic
ex:Book1 a ex:Book ;
    ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:capacity 1 .
```

#### Rule 2 valid
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Topic1 ;
    ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:capacity 1 .

ex:Topic1 a ex:Topic .
```

#### Rule 2 invalid
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

# Book1 has no storedOn
ex:Book1 a ex:Book ;
    ex:bookTopic ex:Topic1 .

ex:Shelf1 a ex:Shelf ;
    ex:capacity 1 .

ex:Topic1 a ex:Topic .
```

#### Rule 3 valid
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

# Biology and MolecularBiology are compatible (parent/child)
ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology ;
    ex:storedOn ex:Shelf1 .

ex:Book2 a ex:Book ;
    ex:bookTopic ex:MolecularBiology ;
    ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:capacity 2 .

ex:Biology a ex:Topic .
ex:MolecularBiology a ex:Topic ;
    ex:ParentTopic ex:Biology .
```

#### Rule 3 invalid
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

# Biology and Chemistry are incompatible
ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology ;
    ex:storedOn ex:Shelf1 .

ex:Book2 a ex:Book ;
    ex:bookTopic ex:Chemistry ;
    ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:capacity 2 .

ex:Biology a ex:Topic .
ex:Chemistry a ex:Topic .
```

#### Rule 4 valid
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Topic1 ;
    ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:capacity 1 .

ex:Topic1 a ex:Topic .
```

#### Rule 4 invalid
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

# 2 books on shelf with capacity 1
ex:Book1 a ex:Book ;
    ex:bookTopic ex:Topic1 ;
    ex:storedOn ex:Shelf1 .

ex:Book2 a ex:Book ;
    ex:bookTopic ex:Topic1 ;
    ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:capacity 1 .

ex:Topic1 a ex:Topic .
```

#### Rule 5 valid
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

# Large book on Oversized shelf
ex:Book1 a ex:Book ;
    ex:bookTopic ex:Topic1 ;
    ex:bookSize ex:Large ;
    ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:capacity 1 ;
    ex:shelfSize ex:Oversized .

ex:Topic1 a ex:Topic .
```

#### Rule 5 invalid
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

# Large book on Normal shelf
ex:Book1 a ex:Book ;
    ex:bookTopic ex:Topic1 ;
    ex:bookSize ex:Large ;
    ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:capacity 1 ;
    ex:shelfSize ex:Normal .

ex:Topic1 a ex:Topic .
```

#### Rule 6 valid
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

# Rare book on Special shelf
ex:Book1 a ex:Book ;
    ex:bookTopic ex:Topic1 ;
    ex:isRare true ;
    ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:capacity 1 ;
    ex:collection ex:Special .

ex:Topic1 a ex:Topic .
```

#### Rule 6 invalid
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

# Rare book on General shelf
ex:Book1 a ex:Book ;
    ex:bookTopic ex:Topic1 ;
    ex:isRare true ;
    ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:capacity 1 ;
    ex:collection ex:General .

ex:Topic1 a ex:Topic .
```

#### Rule 7 valid
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

# Two books of same series on same shelf
ex:Book1 a ex:Book ;
    ex:bookTopic ex:Topic1 ;
    ex:series ex:Series1 ;
    ex:storedOn ex:Shelf1 .

ex:Book2 a ex:Book ;
    ex:bookTopic ex:Topic1 ;
    ex:series ex:Series1 ;
    ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:capacity 2 .

ex:Topic1 a ex:Topic .
ex:Series1 a ex:Series .
```

#### Rule 7 invalid
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

# Two books of same series on different shelves
ex:Book1 a ex:Book ;
    ex:bookTopic ex:Topic1 ;
    ex:series ex:Series1 ;
    ex:storedOn ex:Shelf1 .

ex:Book2 a ex:Book ;
    ex:bookTopic ex:Topic1 ;
    ex:series ex:Series1 ;
    ex:storedOn ex:Shelf2 .

ex:Shelf1 a ex:Shelf ;
    ex:capacity 1 .

ex:Shelf2 a ex:Shelf ;
    ex:capacity 1 .

ex:Topic1 a ex:Topic .
ex:Series1 a ex:Series .
```

#### Rule 9 valid
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

# Topic hierarchy is valid
ex:Biology a ex:Topic .
ex:MolecularBiology a ex:Topic ;
    ex:ParentTopic ex:Biology .
```

#### Rule 9 invalid
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

# Invalid: ParentTopic is a literal, not a Topic
ex:TopicA a ex:Topic ;
    ex:ParentTopic "NotATopic" .
```
