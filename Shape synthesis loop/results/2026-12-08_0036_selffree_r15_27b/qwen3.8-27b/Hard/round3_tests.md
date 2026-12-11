#### Rule 1 valid
```turtle
@prefix ex: <http://example.org/ontology#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Topic1 ;
    ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:capacity 10 .

ex:Topic1 a ex:Topic .
```

#### Rule 1 invalid
```turtle
@prefix ex: <http://example.org/ontology#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Topic1 ;
    ex:bookTopic ex:Topic2 ;
    ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:capacity 10 .

ex:Topic1 a ex:Topic .
ex:Topic2 a ex:Topic .
```

#### Rule 2 valid
```turtle
@prefix ex: <http://example.org/ontology#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Topic1 ;
    ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:capacity 10 .

ex:Topic1 a ex:Topic .
```

#### Rule 2 invalid
```turtle
@prefix ex: <http://example.org/ontology#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Topic1 ;
    ex:storedOn ex:Shelf1 ;
    ex:storedOn ex:Shelf2 .

ex:Shelf1 a ex:Shelf ;
    ex:capacity 10 .

ex:Shelf2 a ex:Shelf ;
    ex:capacity 10 .

ex:Topic1 a ex:Topic .
```

#### Rule 3 valid
```turtle
@prefix ex: <http://example.org/ontology#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Topic1 ;
    ex:storedOn ex:Shelf1 .

ex:Book2 a ex:Book ;
    ex:bookTopic ex:Topic2 ;
    ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:capacity 10 .

ex:Topic1 a ex:Topic .
ex:Topic2 a ex:Topic ;
    ex:parentTopic ex:Topic1 .
```

#### Rule 3 invalid
```turtle
@prefix ex: <http://example.org/ontology#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Topic1 ;
    ex:storedOn ex:Shelf1 .

ex:Book2 a ex:Book ;
    ex:bookTopic ex:Topic2 ;
    ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:capacity 10 .

ex:Topic1 a ex:Topic .
ex:Topic2 a ex:Topic .
```

#### Rule 4 valid
```turtle
@prefix ex: <http://example.org/ontology#> .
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
@prefix ex: <http://example.org/ontology#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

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
@prefix ex: <http://example.org/ontology#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Topic1 ;
    ex:bookSize ex:Large ;
    ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:capacity 10 ;
    ex:shelfSize ex:Oversized .

ex:Topic1 a ex:Topic .
```

#### Rule 5 invalid
```turtle
@prefix ex: <http://example.org/ontology#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Topic1 ;
    ex:bookSize ex:Large ;
    ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:capacity 10 ;
    ex:shelfSize ex:Normal .

ex:Topic1 a ex:Topic .
```

#### Rule 6 valid
```turtle
@prefix ex: <http://example.org/ontology#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Topic1 ;
    ex:isRare true ;
    ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:capacity 10 ;
    ex:collection ex:Special .

ex:Topic1 a ex:Topic .
```

#### Rule 6 invalid
```turtle
@prefix ex: <http://example.org/ontology#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Topic1 ;
    ex:isRare true ;
    ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:capacity 10 ;
    ex:collection ex:General .

ex:Topic1 a ex:Topic .
```

#### Rule 7 valid
```turtle
@prefix ex: <http://example.org/ontology#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Topic1 ;
    ex:series ex:Series1 ;
    ex:storedOn ex:Shelf1 .

ex:Book2 a ex:Book ;
    ex:bookTopic ex:Topic1 ;
    ex:series ex:Series1 ;
    ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:capacity 10 .

ex:Topic1 a ex:Topic .
ex:Series1 a ex:Series .
```

#### Rule 7 invalid
```turtle
@prefix ex: <http://example.org/ontology#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Topic1 ;
    ex:series ex:Series1 ;
    ex:storedOn ex:Shelf1 .

ex:Book2 a ex:Book ;
    ex:bookTopic ex:Topic1 ;
    ex:series ex:Series1 ;
    ex:storedOn ex:Shelf2 .

ex:Shelf1 a ex:Shelf ;
    ex:capacity 10 .

ex:Shelf2 a ex:Shelf ;
    ex:capacity 10 .

ex:Topic1 a ex:Topic .
ex:Series1 a ex:Series .
```

#### Rule 9 valid
```turtle
@prefix ex: <http://example.org/ontology#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Topic1 ;
    ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:capacity 10 .

ex:Topic1 a ex:Topic ;
    ex:parentTopic ex:Topic2 .

ex:Topic2 a ex:Topic .
```

#### Rule 9 invalid
```turtle
@prefix ex: <http://example.org/ontology#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Topic1 ;
    ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:capacity 10 .

ex:Topic1 a ex:Topic ;
    ex:parentTopic ex:NotATopic .

ex:NotATopic a ex:Shelf .
```
