#### Rule 1 valid
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:B1 a ex:Book ;
    ex:bookTopic ex:T1 ;
    ex:storedOn ex:S1 .

ex:S1 a ex:Shelf ;
    ex:capacity 1 .

ex:T1 a ex:Topic .
```

#### Rule 1 invalid
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

# B1 has no topic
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
    ex:bookTopic ex:T1 ;
    ex:storedOn ex:S1 .

ex:S1 a ex:Shelf ;
    ex:capacity 1 .

ex:T1 a ex:Topic .
```

#### Rule 2 invalid
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

# B1 has no storedOn
ex:B1 a ex:Book ;
    ex:bookTopic ex:T1 .

ex:S1 a ex:Shelf ;
    ex:capacity 1 .

ex:T1 a ex:Topic .
```

#### Rule 3 valid
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

# Biology and MolecularBiology are compatible (parent-child)
ex:B1 a ex:Book ;
    ex:bookTopic ex:Biology ;
    ex:storedOn ex:S1 .

ex:B2 a ex:Book ;
    ex:bookTopic ex:MolecularBiology ;
    ex:storedOn ex:S1 .

ex:S1 a ex:Shelf ;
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

# Biology and Chemistry are incompatible (different top-level)
ex:B1 a ex:Book ;
    ex:bookTopic ex:Biology ;
    ex:storedOn ex:S1 .

ex:B2 a ex:Book ;
    ex:bookTopic ex:Chemistry ;
    ex:storedOn ex:S1 .

ex:S1 a ex:Shelf ;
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

ex:B1 a ex:Book ;
    ex:bookTopic ex:T1 ;
    ex:storedOn ex:S1 .

ex:B2 a ex:Book ;
    ex:bookTopic ex:T1 ;
    ex:storedOn ex:S1 .

ex:S1 a ex:Shelf ;
    ex:capacity 2 .

ex:T1 a ex:Topic .
```

#### Rule 4 invalid
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

# 2 books on shelf with capacity 1
ex:B1 a ex:Book ;
    ex:bookTopic ex:T1 ;
    ex:storedOn ex:S1 .

ex:B2 a ex:Book ;
    ex:bookTopic ex:T1 ;
    ex:storedOn ex:S1 .

ex:S1 a ex:Shelf ;
    ex:capacity 1 .

ex:T1 a ex:Topic .
```

#### Rule 5 valid
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

# Large book on Oversized shelf
ex:B1 a ex:Book ;
    ex:bookTopic ex:T1 ;
    ex:bookSize ex:Large ;
    ex:storedOn ex:S1 .

ex:S1 a ex:Shelf ;
    ex:capacity 1 ;
    ex:shelfSize ex:Oversized .

ex:T1 a ex:Topic .
```

#### Rule 5 invalid
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

# Large book on Normal shelf
ex:B1 a ex:Book ;
    ex:bookTopic ex:T1 ;
    ex:bookSize ex:Large ;
    ex:storedOn ex:S1 .

ex:S1 a ex:Shelf ;
    ex:capacity 1 ;
    ex:shelfSize ex:Normal .

ex:T1 a ex:Topic .
```

#### Rule 6 valid
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

# Rare book on Special shelf
ex:B1 a ex:Book ;
    ex:bookTopic ex:T1 ;
    ex:isRare true ;
    ex:storedOn ex:S1 .

ex:S1 a ex:Shelf ;
    ex:capacity 1 ;
    ex:collection ex:Special .

ex:T1 a ex:Topic .
```

#### Rule 6 invalid
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

# Rare book on General shelf
ex:B1 a ex:Book ;
    ex:bookTopic ex:T1 ;
    ex:isRare true ;
    ex:storedOn ex:S1 .

ex:S1 a ex:Shelf ;
    ex:capacity 1 ;
    ex:collection ex:General .

ex:T1 a ex:Topic .
```

#### Rule 7 valid
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

# Two books of same series on same shelf, no non-series books on that shelf
ex:B1 a ex:Book ;
    ex:bookTopic ex:T1 ;
    ex:series ex:Ser1 ;
    ex:storedOn ex:S1 .

ex:B2 a ex:Book ;
    ex:bookTopic ex:T1 ;
    ex:series ex:Ser1 ;
    ex:storedOn ex:S1 .

ex:S1 a ex:Shelf ;
    ex:capacity 2 .

ex:T1 a ex:Topic .
ex:Ser1 a ex:Series .
```

#### Rule 7 invalid
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

# Two books of same series on different shelves
ex:B1 a ex:Book ;
    ex:bookTopic ex:T1 ;
    ex:series ex:Ser1 ;
    ex:storedOn ex:S1 .

ex:B2 a ex:Book ;
    ex:bookTopic ex:T1 ;
    ex:series ex:Ser1 ;
    ex:storedOn ex:S2 .

ex:S1 a ex:Shelf ;
    ex:capacity 1 .

ex:S2 a ex:Shelf ;
    ex:capacity 1 .

ex:T1 a ex:Topic .
ex:Ser1 a ex:Series .
```

#### Rule 9 valid
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

# Valid hierarchy: Biology -> MolecularBiology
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

# Invalid: Cycle in topic hierarchy
ex:TopicA a ex:Topic ;
    ex:ParentTopic ex:TopicB .

ex:TopicB a ex:Topic ;
    ex:ParentTopic ex:TopicA .
```
