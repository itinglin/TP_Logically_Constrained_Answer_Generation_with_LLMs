#### Rule 1 valid
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:book1 a ex:Book ;
    ex:bookTopic ex:topic1 ;
    ex:storedOn ex:shelf1 .

ex:shelf1 a ex:Shelf ;
    ex:capacity 1^^xsd:nonNegativeInteger .

ex:topic1 a ex:Topic .
```

#### Rule 1 invalid
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:book1 a ex:Book ;
    ex:bookTopic ex:topic1 ;
    ex:bookTopic ex:topic2 ;
    ex:storedOn ex:shelf1 .

ex:shelf1 a ex:Shelf ;
    ex:capacity 1^^xsd:nonNegativeInteger .

ex:topic1 a ex:Topic .
ex:topic2 a ex:Topic .
```

#### Rule 2 valid
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:book1 a ex:Book ;
    ex:bookTopic ex:topic1 ;
    ex:storedOn ex:shelf1 .

ex:shelf1 a ex:Shelf ;
    ex:capacity 1^^xsd:nonNegativeInteger .

ex:topic1 a ex:Topic .
```

#### Rule 2 invalid
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:book1 a ex:Book ;
    ex:bookTopic ex:topic1 ;
    ex:storedOn ex:shelf1 ;
    ex:storedOn ex:shelf2 .

ex:shelf1 a ex:Shelf ;
    ex:capacity 1^^xsd:nonNegativeInteger .

ex:shelf2 a ex:Shelf ;
    ex:capacity 1^^xsd:nonNegativeInteger .

ex:topic1 a ex:Topic .
```

#### Rule 3 valid
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:book1 a ex:Book ;
    ex:bookTopic ex:topic1 ;
    ex:storedOn ex:shelf1 .

ex:book2 a ex:Book ;
    ex:bookTopic ex:topic2 ;
    ex:storedOn ex:shelf1 .

ex:shelf1 a ex:Shelf ;
    ex:capacity 2^^xsd:nonNegativeInteger .

ex:topic1 a ex:Topic .
ex:topic2 a ex:Topic ;
    ex:parentTopic ex:topic1 .
```

#### Rule 3 invalid
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:book1 a ex:Book ;
    ex:bookTopic ex:topic1 ;
    ex:storedOn ex:shelf1 .

ex:book2 a ex:Book ;
    ex:bookTopic ex:topic2 ;
    ex:storedOn ex:shelf1 .

ex:shelf1 a ex:Shelf ;
    ex:capacity 2^^xsd:nonNegativeInteger .

ex:topic1 a ex:Topic .
ex:topic2 a ex:Topic .
```

#### Rule 4 valid
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:book1 a ex:Book ;
    ex:bookTopic ex:topic1 ;
    ex:storedOn ex:shelf1 .

ex:shelf1 a ex:Shelf ;
    ex:capacity 1^^xsd:nonNegativeInteger .

ex:topic1 a ex:Topic .
```

#### Rule 4 invalid
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:book1 a ex:Book ;
    ex:bookTopic ex:topic1 ;
    ex:storedOn ex:shelf1 .

ex:book2 a ex:Book ;
    ex:bookTopic ex:topic1 ;
    ex:storedOn ex:shelf1 .

ex:shelf1 a ex:Shelf ;
    ex:capacity 1^^xsd:nonNegativeInteger .

ex:topic1 a ex:Topic .
```

#### Rule 5 valid
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:book1 a ex:Book ;
    ex:bookTopic ex:topic1 ;
    ex:bookSize ex:Large ;
    ex:storedOn ex:shelf1 .

ex:shelf1 a ex:Shelf ;
    ex:capacity 1^^xsd:nonNegativeInteger ;
    ex:shelfSize ex:Oversized .

ex:topic1 a ex:Topic .
```

#### Rule 5 invalid
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:book1 a ex:Book ;
    ex:bookTopic ex:topic1 ;
    ex:bookSize ex:Large ;
    ex:storedOn ex:shelf1 .

ex:shelf1 a ex:Shelf ;
    ex:capacity 1^^xsd:nonNegativeInteger ;
    ex:shelfSize ex:Normal .

ex:topic1 a ex:Topic .
```

#### Rule 6 valid
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:book1 a ex:Book ;
    ex:bookTopic ex:topic1 ;
    ex:isRare true ;
    ex:storedOn ex:shelf1 .

ex:shelf1 a ex:Shelf ;
    ex:capacity 1^^xsd:nonNegativeInteger ;
    ex:collection ex:Special .

ex:topic1 a ex:Topic .
```

#### Rule 6 invalid
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:book1 a ex:Book ;
    ex:bookTopic ex:topic1 ;
    ex:isRare true ;
    ex:storedOn ex:shelf1 .

ex:shelf1 a ex:Shelf ;
    ex:capacity 1^^xsd:nonNegativeInteger ;
    ex:collection ex:General .

ex:topic1 a ex:Topic .
```

#### Rule 7 valid
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:book1 a ex:Book ;
    ex:bookTopic ex:topic1 ;
    ex:series ex:series1 ;
    ex:storedOn ex:shelf1 .

ex:book2 a ex:Book ;
    ex:bookTopic ex:topic1 ;
    ex:series ex:series1 ;
    ex:storedOn ex:shelf1 .

ex:shelf1 a ex:Shelf ;
    ex:capacity 2^^xsd:nonNegativeInteger .

ex:topic1 a ex:Topic .
ex:series1 a ex:Series .
```

#### Rule 7 invalid
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:book1 a ex:Book ;
    ex:bookTopic ex:topic1 ;
    ex:series ex:series1 ;
    ex:storedOn ex:shelf1 .

ex:book2 a ex:Book ;
    ex:bookTopic ex:topic1 ;
    ex:series ex:series1 ;
    ex:storedOn ex:shelf2 .

ex:shelf1 a ex:Shelf ;
    ex:capacity 1^^xsd:nonNegativeInteger .

ex:shelf2 a ex:Shelf ;
    ex:capacity 1^^xsd:nonNegativeInteger .

ex:topic1 a ex:Topic .
ex:series1 a ex:Series .
```

#### Rule 9 valid
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:book1 a ex:Book ;
    ex:bookTopic ex:topic1 ;
    ex:storedOn ex:shelf1 .

ex:shelf1 a ex:Shelf ;
    ex:capacity 1^^xsd:nonNegativeInteger .

ex:topic1 a ex:Topic ;
    ex:parentTopic ex:topic2 .

ex:topic2 a ex:Topic .
```

#### Rule 9 invalid
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:book1 a ex:Book ;
    ex:bookTopic ex:topic1 ;
    ex:storedOn ex:shelf1 .

ex:shelf1 a ex:Shelf ;
    ex:capacity 1^^xsd:nonNegativeInteger .

ex:topic1 a ex:Topic ;
    ex:parentTopic ex:topic2 .

ex:topic2 a ex:Series .
```
