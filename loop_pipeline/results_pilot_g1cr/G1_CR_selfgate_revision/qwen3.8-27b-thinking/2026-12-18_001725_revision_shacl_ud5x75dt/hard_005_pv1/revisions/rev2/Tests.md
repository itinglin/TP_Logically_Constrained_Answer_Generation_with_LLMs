#### Rule 1 valid
```turtle
@prefix ex: <http://example.org/test#> .
@prefix bs: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:b1 a bs:Book ;
    bs:bookTopic ex:t1 ;
    bs:storedOn ex:s1 .

ex:t1 a bs:Topic .

ex:s1 a bs:Shelf ;
    bs:capacity 1 .
```

#### Rule 1 invalid
```turtle
@prefix ex: <http://example.org/test#> .
@prefix bs: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:b1 a bs:Book ;
    bs:bookTopic ex:t1 ;
    bs:bookTopic ex:t2 ;
    bs:storedOn ex:s1 .

ex:t1 a bs:Topic .
ex:t2 a bs:Topic .

ex:s1 a bs:Shelf ;
    bs:capacity 2 .
```

#### Rule 2 valid
```turtle
@prefix ex: <http://example.org/test#> .
@prefix bs: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:b1 a bs:Book ;
    bs:bookTopic ex:t1 ;
    bs:storedOn ex:s1 .

ex:t1 a bs:Topic .

ex:s1 a bs:Shelf ;
    bs:capacity 1 .
```

#### Rule 2 invalid
```turtle
@prefix ex: <http://example.org/test#> .
@prefix bs: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:b1 a bs:Book ;
    bs:bookTopic ex:t1 ;
    bs:storedOn ex:s1 ;
    bs:storedOn ex:s2 .

ex:t1 a bs:Topic .

ex:s1 a bs:Shelf ;
    bs:capacity 1 .

ex:s2 a bs:Shelf ;
    bs:capacity 1 .
```

#### Rule 3 valid
```turtle
@prefix ex: <http://example.org/test#> .
@prefix bs: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:b1 a bs:Book ;
    bs:bookTopic ex:t1 ;
    bs:storedOn ex:s1 .

ex:b2 a bs:Book ;
    bs:bookTopic ex:t2 ;
    bs:storedOn ex:s1 .

ex:t1 a bs:Topic ;
    bs:hasParent ex:t0 .

ex:t2 a bs:Topic ;
    bs:hasParent ex:t0 .

ex:t0 a bs:Topic .

ex:s1 a bs:Shelf ;
    bs:capacity 2 .
```

#### Rule 3 invalid
```turtle
@prefix ex: <http://example.org/test#> .
@prefix bs: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:b1 a bs:Book ;
    bs:bookTopic ex:t1 ;
    bs:storedOn ex:s1 .

ex:b2 a bs:Book ;
    bs:bookTopic ex:t2 ;
    bs:storedOn ex:s1 .

ex:t1 a bs:Topic .
ex:t2 a bs:Topic .

ex:s1 a bs:Shelf ;
    bs:capacity 2 .
```

#### Rule 4 valid
```turtle
@prefix ex: <http://example.org/test#> .
@prefix bs: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:b1 a bs:Book ;
    bs:bookTopic ex:t1 ;
    bs:storedOn ex:s1 .

ex:b2 a bs:Book ;
    bs:bookTopic ex:t1 ;
    bs:storedOn ex:s1 .

ex:t1 a bs:Topic .

ex:s1 a bs:Shelf ;
    bs:capacity 2 .
```

#### Rule 4 invalid
```turtle
@prefix ex: <http://example.org/test#> .
@prefix bs: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:b1 a bs:Book ;
    bs:bookTopic ex:t1 ;
    bs:storedOn ex:s1 .

ex:b2 a bs:Book ;
    bs:bookTopic ex:t1 ;
    bs:storedOn ex:s1 .

ex:t1 a bs:Topic .

ex:s1 a bs:Shelf ;
    bs:capacity 1 .
```

#### Rule 5 valid
```turtle
@prefix ex: <http://example.org/test#> .
@prefix bs: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:b1 a bs:Book ;
    bs:bookTopic ex:t1 ;
    bs:storedOn ex:s1 ;
    bs:bookSize bs:LargeBook .

ex:t1 a bs:Topic .

ex:s1 a bs:Shelf ;
    bs:capacity 1 ;
    bs:shelfSize bs:OversizedShelf .
```

#### Rule 5 invalid
```turtle
@prefix ex: <http://example.org/test#> .
@prefix bs: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:b1 a bs:Book ;
    bs:bookTopic ex:t1 ;
    bs:storedOn ex:s1 ;
    bs:bookSize bs:LargeBook .

ex:t1 a bs:Topic .

ex:s1 a bs:Shelf ;
    bs:capacity 1 ;
    bs:shelfSize bs:NormalShelf .
```

#### Rule 6 valid
```turtle
@prefix ex: <http://example.org/test#> .
@prefix bs: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:b1 a bs:Book ;
    bs:bookTopic ex:t1 ;
    bs:storedOn ex:s1 ;
    bs:isRare true .

ex:t1 a bs:Topic .

ex:s1 a bs:Shelf ;
    bs:capacity 1 ;
    bs:collection bs:Special .
```

#### Rule 6 invalid
```turtle
@prefix ex: <http://example.org/test#> .
@prefix bs: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:b1 a bs:Book ;
    bs:bookTopic ex:t1 ;
    bs:storedOn ex:s1 ;
    bs:isRare true .

ex:t1 a bs:Topic .

ex:s1 a bs:Shelf ;
    bs:capacity 1 ;
    bs:collection bs:General .
```

#### Rule 7 valid
```turtle
@prefix ex: <http://example.org/test#> .
@prefix bs: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:b1 a bs:Book ;
    bs:bookTopic ex:t1 ;
    bs:storedOn ex:s1 ;
    bs:series ex:ser1 .

ex:b2 a bs:Book ;
    bs:bookTopic ex:t1 ;
    bs:storedOn ex:s1 ;
    bs:series ex:ser1 .

ex:t1 a bs:Topic .
ex:ser1 a bs:Series .

ex:s1 a bs:Shelf ;
    bs:capacity 2 .
```

#### Rule 7 invalid
```turtle
@prefix ex: <http://example.org/test#> .
@prefix bs: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:b1 a bs:Book ;
    bs:bookTopic ex:t1 ;
    bs:storedOn ex:s1 ;
    bs:series ex:ser1 .

ex:b2 a bs:Book ;
    bs:bookTopic ex:t1 ;
    bs:storedOn ex:s2 ;
    bs:series ex:ser1 .

ex:t1 a bs:Topic .
ex:ser1 a bs:Series .

ex:s1 a bs:Shelf ;
    bs:capacity 1 .

ex:s2 a bs:Shelf ;
    bs:capacity 1 .
```

#### Rule 9 valid
```turtle
@prefix ex: <http://example.org/test#> .
@prefix bs: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:b1 a bs:Book ;
    bs:bookTopic ex:t1 ;
    bs:storedOn ex:s1 .

ex:t1 a bs:Topic ;
    bs:hasParent ex:t0 .

ex:t0 a bs:Topic .

ex:s1 a bs:Shelf ;
    bs:capacity 1 .
```

#### Rule 9 invalid
```turtle
@prefix ex: <http://example.org/test#> .
@prefix bs: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:b1 a bs:Book ;
    bs:bookTopic ex:t2 ;
    bs:storedOn ex:s1 .

ex:t2 a bs:Topic ;
    bs:hasParent ex:t1 .

ex:t1 a bs:Topic ;
    bs:hasParent ex:t0 .

ex:t0 a bs:Topic .

ex:s1 a bs:Shelf ;
    bs:capacity 1 .
```
