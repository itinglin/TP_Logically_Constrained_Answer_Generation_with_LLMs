#### Rule 1 valid
```turtle
@prefix ex:   <http://example.org/> .
@prefix rdf:  <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd:  <http://www.w3.org/2001/XMLSchema#> .

ex:book1 a ex:Book ;
    ex:bookTopic ex:topic1 ;
    ex:storedOn ex:shelf1 .

ex:topic1 a ex:Topic .

ex:shelf1 a ex:Shelf ;
    ex:capacity 1 .
```

#### Rule 1 invalid
```turtle
@prefix ex:   <http://example.org/> .
@prefix rdf:  <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd:  <http://www.w3.org/2001/XMLSchema#> .

ex:book1 a ex:Book ;
    ex:bookTopic ex:topic1 ;
    ex:bookTopic ex:topic2 ;
    ex:storedOn ex:shelf1 .

ex:topic1 a ex:Topic .
ex:topic2 a ex:Topic .

ex:shelf1 a ex:Shelf ;
    ex:capacity 1 .
```

#### Rule 2 valid
```turtle
@prefix ex:   <http://example.org/> .
@prefix rdf:  <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd:  <http://www.w3.org/2001/XMLSchema#> .

ex:book1 a ex:Book ;
    ex:bookTopic ex:topic1 ;
    ex:storedOn ex:shelf1 .

ex:topic1 a ex:Topic .

ex:shelf1 a ex:Shelf ;
    ex:capacity 1 .
```

#### Rule 2 invalid
```turtle
@prefix ex:   <http://example.org/> .
@prefix rdf:  <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd:  <http://www.w3.org/2001/XMLSchema#> .

ex:book1 a ex:Book ;
    ex:bookTopic ex:topic1 ;
    ex:storedOn ex:shelf1 ;
    ex:storedOn ex:shelf2 .

ex:topic1 a ex:Topic .

ex:shelf1 a ex:Shelf ;
    ex:capacity 1 .

ex:shelf2 a ex:Shelf ;
    ex:capacity 1 .
```

#### Rule 3 valid
```turtle
@prefix ex:   <http://example.org/> .
@prefix rdf:  <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd:  <http://www.w3.org/2001/XMLSchema#> .

ex:book1 a ex:Book ;
    ex:bookTopic ex:MolBio ;
    ex:storedOn ex:shelf1 .

ex:book2 a ex:Book ;
    ex:bookTopic ex:Gen ;
    ex:storedOn ex:shelf1 .

ex:Bio a ex:Topic .
ex:MolBio a ex:Topic ;
    ex:parentTopic ex:Bio .
ex:Gen a ex:Topic ;
    ex:parentTopic ex:Bio .

ex:shelf1 a ex:Shelf ;
    ex:capacity 2 .
```

#### Rule 3 invalid
```turtle
@prefix ex:   <http://example.org/> .
@prefix rdf:  <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd:  <http://www.w3.org/2001/XMLSchema#> .

ex:book1 a ex:Book ;
    ex:bookTopic ex:Bio ;
    ex:storedOn ex:shelf1 .

ex:book2 a ex:Book ;
    ex:bookTopic ex:Chem ;
    ex:storedOn ex:shelf1 .

ex:Bio a ex:Topic .
ex:Chem a ex:Topic .

ex:shelf1 a ex:Shelf ;
    ex:capacity 2 .
```

#### Rule 4 valid
```turtle
@prefix ex:   <http://example.org/> .
@prefix rdf:  <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd:  <http://www.w3.org/2001/XMLSchema#> .

ex:book1 a ex:Book ;
    ex:bookTopic ex:topic1 ;
    ex:storedOn ex:shelf1 .

ex:book2 a ex:Book ;
    ex:bookTopic ex:topic1 ;
    ex:storedOn ex:shelf1 .

ex:topic1 a ex:Topic .

ex:shelf1 a ex:Shelf ;
    ex:capacity 2 .
```

#### Rule 4 invalid
```turtle
@prefix ex:   <http://example.org/> .
@prefix rdf:  <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd:  <http://www.w3.org/2001/XMLSchema#> .

ex:book1 a ex:Book ;
    ex:bookTopic ex:topic1 ;
    ex:storedOn ex:shelf1 .

ex:book2 a ex:Book ;
    ex:bookTopic ex:topic1 ;
    ex:storedOn ex:shelf1 .

ex:topic1 a ex:Topic .

ex:shelf1 a ex:Shelf ;
    ex:capacity 1 .
```

#### Rule 5 valid
```turtle
@prefix ex:   <http://example.org/> .
@prefix rdf:  <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd:  <http://www.w3.org/2001/XMLSchema#> .

ex:book1 a ex:Book ;
    ex:bookTopic ex:topic1 ;
    ex:bookSize ex:Large ;
    ex:storedOn ex:shelf1 .

ex:topic1 a ex:Topic .

ex:shelf1 a ex:Shelf ;
    ex:capacity 1 ;
    ex:shelfSize ex:Oversized .
```

#### Rule 5 invalid
```turtle
@prefix ex:   <http://example.org/> .
@prefix rdf:  <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd:  <http://www.w3.org/2001/XMLSchema#> .

ex:book1 a ex:Book ;
    ex:bookTopic ex:topic1 ;
    ex:bookSize ex:Large ;
    ex:storedOn ex:shelf1 .

ex:topic1 a ex:Topic .

ex:shelf1 a ex:Shelf ;
    ex:capacity 1 ;
    ex:shelfSize ex:Normal .
```

#### Rule 6 valid
```turtle
@prefix ex:   <http://example.org/> .
@prefix rdf:  <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd:  <http://www.w3.org/2001/XMLSchema#> .

ex:book1 a ex:Book ;
    ex:bookTopic ex:topic1 ;
    ex:isRare true ;
    ex:storedOn ex:shelf1 .

ex:topic1 a ex:Topic .

ex:shelf1 a ex:Shelf ;
    ex:capacity 1 ;
    ex:collection ex:Special .
```

#### Rule 6 invalid
```turtle
@prefix ex:   <http://example.org/> .
@prefix rdf:  <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd:  <http://www.w3.org/2001/XMLSchema#> .

ex:book1 a ex:Book ;
    ex:bookTopic ex:topic1 ;
    ex:isRare true ;
    ex:storedOn ex:shelf1 .

ex:topic1 a ex:Topic .

ex:shelf1 a ex:Shelf ;
    ex:capacity 1 ;
    ex:collection ex:General .
```

#### Rule 7 valid
```turtle
@prefix ex:   <http://example.org/> .
@prefix rdf:  <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd:  <http://www.w3.org/2001/XMLSchema#> .

ex:book1 a ex:Book ;
    ex:bookTopic ex:topic1 ;
    ex:series ex:series1 ;
    ex:storedOn ex:shelf1 .

ex:book2 a ex:Book ;
    ex:bookTopic ex:topic1 ;
    ex:series ex:series1 ;
    ex:storedOn ex:shelf1 .

ex:topic1 a ex:Topic .
ex:series1 a ex:Series .

ex:shelf1 a ex:Shelf ;
    ex:capacity 2 .
```

#### Rule 7 invalid
```turtle
@prefix ex:   <http://example.org/> .
@prefix rdf:  <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd:  <http://www.w3.org/2001/XMLSchema#> .

ex:book1 a ex:Book ;
    ex:bookTopic ex:topic1 ;
    ex:series ex:series1 ;
    ex:storedOn ex:shelf1 .

ex:book2 a ex:Book ;
    ex:bookTopic ex:topic1 ;
    ex:series ex:series1 ;
    ex:storedOn ex:shelf2 .

ex:topic1 a ex:Topic .
ex:series1 a ex:Series .

ex:shelf1 a ex:Shelf ;
    ex:capacity 1 .

ex:shelf2 a ex:Shelf ;
    ex:capacity 1 .
```

#### Rule 9 valid
```turtle
@prefix ex:   <http://example.org/> .
@prefix rdf:  <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd:  <http://www.w3.org/2001/XMLSchema#> .

ex:book1 a ex:Book ;
    ex:bookTopic ex:MolBio ;
    ex:storedOn ex:shelf1 .

ex:Bio a ex:Topic .
ex:MolBio a ex:Topic ;
    ex:parentTopic ex:Bio .

ex:shelf1 a ex:Shelf ;
    ex:capacity 1 .
```

#### Rule 9 invalid
```turtle
@prefix ex:   <http://example.org/> .
@prefix rdf:  <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd:  <http://www.w3.org/2001/XMLSchema#> .

ex:book1 a ex:Book ;
    ex:bookTopic ex:topicA ;
    ex:storedOn ex:shelf1 .

ex:topicA a ex:Topic ;
    ex:parentTopic ex:topicB .
ex:topicB a ex:Topic ;
    ex:parentTopic ex:topicA .

ex:shelf1 a ex:Shelf ;
    ex:capacity 1 .
```
