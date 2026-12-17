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

ex:B1 a ex:Book ;
    ex:bookTopic ex:T1 ;
    ex:bookTopic ex:T2 ;
    ex:storedOn ex:S1 .

ex:S1 a ex:Shelf ;
    ex:capacity 1 .

ex:T1 a ex:Topic .
ex:T2 a ex:Topic .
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

ex:B1 a ex:Book ;
    ex:bookTopic ex:T1 ;
    ex:storedOn ex:S1 ;
    ex:storedOn ex:S2 .

ex:S1 a ex:Shelf ;
    ex:capacity 1 .

ex:S2 a ex:Shelf ;
    ex:capacity 1 .

ex:T1 a ex:Topic .
```

#### Rule 3 valid
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:B1 a ex:Book ;
    ex:bookTopic ex:T1 ;
    ex:storedOn ex:S1 .

ex:B2 a ex:Book ;
    ex:bookTopic ex:T2 ;
    ex:storedOn ex:S1 .

ex:S1 a ex:Shelf ;
    ex:capacity 2 .

ex:T1 a ex:Topic .
ex:T2 a ex:Topic ;
    ex:parentTopic ex:T1 .
```

#### Rule 3 invalid
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:B1 a ex:Book ;
    ex:bookTopic ex:T1 ;
    ex:storedOn ex:S1 .

ex:B2 a ex:Book ;
    ex:bookTopic ex:T2 ;
    ex:storedOn ex:S1 .

ex:S1 a ex:Shelf ;
    ex:capacity 2 .

ex:T1 a ex:Topic .
ex:T2 a ex:Topic .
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

ex:B1 a ex:Book ;
    ex:bookTopic ex:T1 ;
    ex:storedOn ex:S1 ;
    ex:bookSize ex:Large .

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

ex:B1 a ex:Book ;
    ex:bookTopic ex:T1 ;
    ex:storedOn ex:S1 ;
    ex:bookSize ex:Large .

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

ex:B1 a ex:Book ;
    ex:bookTopic ex:T1 ;
    ex:storedOn ex:S1 ;
    ex:isRare true .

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

ex:B1 a ex:Book ;
    ex:bookTopic ex:T1 ;
    ex:storedOn ex:S1 ;
    ex:isRare true .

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

ex:B1 a ex:Book ;
    ex:bookTopic ex:T1 ;
    ex:storedOn ex:S1 ;
    ex:series ex:Ser1 .

ex:B2 a ex:Book ;
    ex:bookTopic ex:T1 ;
    ex:storedOn ex:S1 ;
    ex:series ex:Ser1 .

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

ex:B1 a ex:Book ;
    ex:bookTopic ex:T1 ;
    ex:storedOn ex:S1 ;
    ex:series ex:Ser1 .

ex:B2 a ex:Book ;
    ex:bookTopic ex:T1 ;
    ex:storedOn ex:S2 ;
    ex:series ex:Ser1 .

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

ex:B1 a ex:Book ;
    ex:bookTopic ex:MolecularBiology ;
    ex:storedOn ex:S1 .

ex:B2 a ex:Book ;
    ex:bookTopic ex:Genetics ;
    ex:storedOn ex:S2 .

ex:S1 a ex:Shelf ;
    ex:capacity 1 .

ex:S2 a ex:Shelf ;
    ex:capacity 1 .

ex:MolecularBiology ex:parentTopic ex:Biology .
ex:Genetics ex:parentTopic ex:Biology .
```

#### Rule 9 invalid
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:B1 a ex:Book ;
    ex:bookTopic ex:MolecularBiology ;
    ex:storedOn ex:S1 .

ex:B2 a ex:Book ;
    ex:bookTopic ex:Genetics ;
    ex:storedOn ex:S2 .

ex:S1 a ex:Shelf ;
    ex:capacity 1 .

ex:S2 a ex:Shelf ;
    ex:capacity 1 .

# Wrong parent for MolecularBiology (should be Biology, not Chemistry)
ex:MolecularBiology ex:parentTopic ex:Chemistry .
ex:Genetics ex:parentTopic ex:Biology .
```
