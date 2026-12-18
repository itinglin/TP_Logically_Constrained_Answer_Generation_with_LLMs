#### Rule 1 valid
```turtle
@prefix bs: <http://example.org/bookshelf#> .
@prefix ex: <http://example.org/test#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:B1 a bs:Book ;
    bs:bookTopic ex:T1 ;
    bs:storedOn ex:S1 .

ex:T1 a bs:Topic .

ex:S1 a bs:Shelf ;
    bs:capacity 5 .
```

#### Rule 1 invalid
```turtle
@prefix bs: <http://example.org/bookshelf#> .
@prefix ex: <http://example.org/test#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:B1 a bs:Book ;
    bs:bookTopic ex:T1 ;
    bs:bookTopic ex:T2 ;
    bs:storedOn ex:S1 .

ex:T1 a bs:Topic .
ex:T2 a bs:Topic .

ex:S1 a bs:Shelf ;
    bs:capacity 5 .
```

#### Rule 2 valid
```turtle
@prefix bs: <http://example.org/bookshelf#> .
@prefix ex: <http://example.org/test#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:B1 a bs:Book ;
    bs:bookTopic ex:T1 ;
    bs:storedOn ex:S1 .

ex:T1 a bs:Topic .

ex:S1 a bs:Shelf ;
    bs:capacity 5 .
```

#### Rule 2 invalid
```turtle
@prefix bs: <http://example.org/bookshelf#> .
@prefix ex: <http://example.org/test#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:B1 a bs:Book ;
    bs:bookTopic ex:T1 ;
    bs:storedOn ex:S1 ;
    bs:storedOn ex:S2 .

ex:T1 a bs:Topic .

ex:S1 a bs:Shelf ;
    bs:capacity 5 .

ex:S2 a bs:Shelf ;
    bs:capacity 5 .
```

#### Rule 3 valid
```turtle
@prefix bs: <http://example.org/bookshelf#> .
@prefix ex: <http://example.org/test#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:B1 a bs:Book ;
    bs:bookTopic ex:T1 ;
    bs:storedOn ex:S1 .

ex:B2 a bs:Book ;
    bs:bookTopic ex:T2 ;
    bs:storedOn ex:S1 .

ex:T1 a bs:Topic ;
    bs:hasParent ex:T3 .

ex:T2 a bs:Topic ;
    bs:hasParent ex:T3 .

ex:T3 a bs:Topic .

ex:S1 a bs:Shelf ;
    bs:capacity 5 .
```

#### Rule 3 invalid
```turtle
@prefix bs: <http://example.org/bookshelf#> .
@prefix ex: <http://example.org/test#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:B1 a bs:Book ;
    bs:bookTopic ex:T1 ;
    bs:storedOn ex:S1 .

ex:B2 a bs:Book ;
    bs:bookTopic ex:T2 ;
    bs:storedOn ex:S1 .

ex:T1 a bs:Topic ;
    bs:hasParent ex:T3 .

ex:T2 a bs:Topic ;
    bs:hasParent ex:T4 .

ex:T3 a bs:Topic .
ex:T4 a bs:Topic .

ex:S1 a bs:Shelf ;
    bs:capacity 5 .
```

#### Rule 4 valid
```turtle
@prefix bs: <http://example.org/bookshelf#> .
@prefix ex: <http://example.org/test#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:B1 a bs:Book ;
    bs:bookTopic ex:T1 ;
    bs:storedOn ex:S1 .

ex:B2 a bs:Book ;
    bs:bookTopic ex:T1 ;
    bs:storedOn ex:S1 .

ex:T1 a bs:Topic .

ex:S1 a bs:Shelf ;
    bs:capacity 2 .
```

#### Rule 4 invalid
```turtle
@prefix bs: <http://example.org/bookshelf#> .
@prefix ex: <http://example.org/test#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:B1 a bs:Book ;
    bs:bookTopic ex:T1 ;
    bs:storedOn ex:S1 .

ex:B2 a bs:Book ;
    bs:bookTopic ex:T1 ;
    bs:storedOn ex:S1 .

ex:B3 a bs:Book ;
    bs:bookTopic ex:T1 ;
    bs:storedOn ex:S1 .

ex:T1 a bs:Topic .

ex:S1 a bs:Shelf ;
    bs:capacity 2 .
```

#### Rule 5 valid
```turtle
@prefix bs: <http://example.org/bookshelf#> .
@prefix ex: <http://example.org/test#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:B1 a bs:Book ;
    bs:bookTopic ex:T1 ;
    bs:bookSize bs:LargeBook ;
    bs:storedOn ex:S1 .

ex:T1 a bs:Topic .

ex:S1 a bs:Shelf ;
    bs:capacity 5 ;
    bs:shelfSize bs:OversizedShelf .
```

#### Rule 5 invalid
```turtle
@prefix bs: <http://example.org/bookshelf#> .
@prefix ex: <http://example.org/test#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:B1 a bs:Book ;
    bs:bookTopic ex:T1 ;
    bs:bookSize bs:LargeBook ;
    bs:storedOn ex:S1 .

ex:T1 a bs:Topic .

ex:S1 a bs:Shelf ;
    bs:capacity 5 ;
    bs:shelfSize bs:NormalShelf .
```

#### Rule 6 valid
```turtle
@prefix bs: <http://example.org/bookshelf#> .
@prefix ex: <http://example.org/test#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:B1 a bs:Book ;
    bs:bookTopic ex:T1 ;
    bs:isRare true ;
    bs:storedOn ex:S1 .

ex:T1 a bs:Topic .

ex:S1 a bs:Shelf ;
    bs:capacity 5 ;
    bs:collection bs:Special .
```

#### Rule 6 invalid
```turtle
@prefix bs: <http://example.org/bookshelf#> .
@prefix ex: <http://example.org/test#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:B1 a bs:Book ;
    bs:bookTopic ex:T1 ;
    bs:isRare true ;
    bs:storedOn ex:S1 .

ex:T1 a bs:Topic .

ex:S1 a bs:Shelf ;
    bs:capacity 5 ;
    bs:collection bs:General .
```

#### Rule 7 valid
```turtle
@prefix bs: <http://example.org/bookshelf#> .
@prefix ex: <http://example.org/test#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:B1 a bs:Book ;
    bs:bookTopic ex:T1 ;
    bs:series ex:Ser1 ;
    bs:storedOn ex:S1 .

ex:B2 a bs:Book ;
    bs:bookTopic ex:T1 ;
    bs:series ex:Ser1 ;
    bs:storedOn ex:S1 .

ex:T1 a bs:Topic .
ex:Ser1 a bs:Series .

ex:S1 a bs:Shelf ;
    bs:capacity 5 .
```

#### Rule 7 invalid
```turtle
@prefix bs: <http://example.org/bookshelf#> .
@prefix ex: <http://example.org/test#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:B1 a bs:Book ;
    bs:bookTopic ex:T1 ;
    bs:series ex:Ser1 ;
    bs:storedOn ex:S1 .

ex:B2 a bs:Book ;
    bs:bookTopic ex:T1 ;
    bs:series ex:Ser1 ;
    bs:storedOn ex:S2 .

ex:T1 a bs:Topic .
ex:Ser1 a bs:Series .

ex:S1 a bs:Shelf ;
    bs:capacity 5 .

ex:S2 a bs:Shelf ;
    bs:capacity 5 .
```

#### Rule 9 valid
```turtle
@prefix bs: <http://example.org/bookshelf#> .
@prefix ex: <http://example.org/test#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:B1 a bs:Book ;
    bs:bookTopic ex:T1 ;
    bs:storedOn ex:S1 .

ex:T1 a bs:Topic ;
    bs:hasParent ex:T2 .

ex:T2 a bs:Topic .

ex:S1 a bs:Shelf ;
    bs:capacity 5 .
```

#### Rule 9 invalid
```turtle
@prefix bs: <http://example.org/bookshelf#> .
@prefix ex: <http://example.org/test#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:B1 a bs:Book ;
    bs:bookTopic ex:T1 ;
    bs:storedOn ex:S1 .

ex:T1 a bs:Topic ;
    bs:hasParent ex:T2 .

ex:T2 a bs:Topic ;
    bs:hasParent ex:T1 .

ex:S1 a bs:Shelf ;
    bs:capacity 5 .
```
