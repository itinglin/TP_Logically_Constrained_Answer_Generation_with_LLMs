#### Rule 1 valid
```turtle
@prefix ex: <http://example.org/ontology#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:book1 a ex:Book ;
    ex:bookTopic ex:Biology ;
    ex:storedOn ex:shelf1 .

ex:shelf1 a ex:Shelf ;
    ex:capacity 1 .

ex:Biology a ex:Topic .
```

#### Rule 1 invalid
```turtle
@prefix ex: <http://example.org/ontology#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:book1 a ex:Book ;
    ex:bookTopic ex:Biology ;
    ex:bookTopic ex:Chemistry ;
    ex:storedOn ex:shelf1 .

ex:shelf1 a ex:Shelf ;
    ex:capacity 1 .

ex:Biology a ex:Topic .
ex:Chemistry a ex:Topic .
```

#### Rule 2 valid
```turtle
@prefix ex: <http://example.org/ontology#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:book1 a ex:Book ;
    ex:bookTopic ex:Biology ;
    ex:storedOn ex:shelf1 .

ex:shelf1 a ex:Shelf ;
    ex:capacity 1 .

ex:Biology a ex:Topic .
```

#### Rule 2 invalid
```turtle
@prefix ex: <http://example.org/ontology#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:book1 a ex:Book ;
    ex:bookTopic ex:Biology ;
    ex:storedOn ex:shelf1 ;
    ex:storedOn ex:shelf2 .

ex:shelf1 a ex:Shelf ;
    ex:capacity 1 .

ex:shelf2 a ex:Shelf ;
    ex:capacity 1 .

ex:Biology a ex:Topic .
```

#### Rule 3 valid
```turtle
@prefix ex: <http://example.org/ontology#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:book1 a ex:Book ;
    ex:bookTopic ex:Biology ;
    ex:storedOn ex:shelf1 .

ex:book2 a ex:Book ;
    ex:bookTopic ex:MolecularBiology ;
    ex:storedOn ex:shelf1 .

ex:shelf1 a ex:Shelf ;
    ex:capacity 2 .

ex:Biology a ex:Topic .
ex:MolecularBiology a ex:Topic ;
    ex:parentTopic ex:Biology .
```

#### Rule 3 invalid
```turtle
@prefix ex: <http://example.org/ontology#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:book1 a ex:Book ;
    ex:bookTopic ex:Biology ;
    ex:storedOn ex:shelf1 .

ex:book2 a ex:Book ;
    ex:bookTopic ex:Chemistry ;
    ex:storedOn ex:shelf1 .

ex:shelf1 a ex:Shelf ;
    ex:capacity 2 .

ex:Biology a ex:Topic .
ex:Chemistry a ex:Topic .
```

#### Rule 4 valid
```turtle
@prefix ex: <http://example.org/ontology#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:book1 a ex:Book ;
    ex:bookTopic ex:Biology ;
    ex:storedOn ex:shelf1 .

ex:shelf1 a ex:Shelf ;
    ex:capacity 1 .

ex:Biology a ex:Topic .
```

#### Rule 4 invalid
```turtle
@prefix ex: <http://example.org/ontology#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:book1 a ex:Book ;
    ex:bookTopic ex:Biology ;
    ex:storedOn ex:shelf1 .

ex:book2 a ex:Book ;
    ex:bookTopic ex:Biology ;
    ex:storedOn ex:shelf1 .

ex:shelf1 a ex:Shelf ;
    ex:capacity 1 .

ex:Biology a ex:Topic .
```

#### Rule 5 valid
```turtle
@prefix ex: <http://example.org/ontology#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:book1 a ex:Book ;
    ex:bookTopic ex:Biology ;
    ex:storedOn ex:shelf1 ;
    ex:bookSize ex:Large .

ex:shelf1 a ex:Shelf ;
    ex:capacity 1 ;
    ex:shelfSize ex:Oversized .

ex:Biology a ex:Topic .
```

#### Rule 5 invalid
```turtle
@prefix ex: <http://example.org/ontology#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:book1 a ex:Book ;
    ex:bookTopic ex:Biology ;
    ex:storedOn ex:shelf1 ;
    ex:bookSize ex:Large .

ex:shelf1 a ex:Shelf ;
    ex:capacity 1 ;
    ex:shelfSize ex:Normal .

ex:Biology a ex:Topic .
```

#### Rule 6 valid
```turtle
@prefix ex: <http://example.org/ontology#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:book1 a ex:Book ;
    ex:bookTopic ex:Biology ;
    ex:storedOn ex:shelf1 ;
    ex:isRare true .

ex:shelf1 a ex:Shelf ;
    ex:capacity 1 ;
    ex:collection ex:Special .

ex:Biology a ex:Topic .
```

#### Rule 6 invalid
```turtle
@prefix ex: <http://example.org/ontology#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:book1 a ex:Book ;
    ex:bookTopic ex:Biology ;
    ex:storedOn ex:shelf1 ;
    ex:isRare true .

ex:shelf1 a ex:Shelf ;
    ex:capacity 1 ;
    ex:collection ex:General .

ex:Biology a ex:Topic .
```

#### Rule 7 valid
```turtle
@prefix ex: <http://example.org/ontology#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:book1 a ex:Book ;
    ex:bookTopic ex:Biology ;
    ex:storedOn ex:shelf1 ;
    ex:series ex:series1 .

ex:book2 a ex:Book ;
    ex:bookTopic ex:Biology ;
    ex:storedOn ex:shelf1 ;
    ex:series ex:series1 .

ex:shelf1 a ex:Shelf ;
    ex:capacity 2 .

ex:Biology a ex:Topic .
ex:series1 a ex:Series .
```

#### Rule 7 invalid
```turtle
@prefix ex: <http://example.org/ontology#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:book1 a ex:Book ;
    ex:bookTopic ex:Biology ;
    ex:storedOn ex:shelf1 ;
    ex:series ex:series1 .

ex:book2 a ex:Book ;
    ex:bookTopic ex:Biology ;
    ex:storedOn ex:shelf2 ;
    ex:series ex:series1 .

ex:shelf1 a ex:Shelf ;
    ex:capacity 1 .

ex:shelf2 a ex:Shelf ;
    ex:capacity 1 .

ex:Biology a ex:Topic .
ex:series1 a ex:Series .
```

#### Rule 9 valid
```turtle
@prefix ex: <http://example.org/ontology#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:book1 a ex:Book ;
    ex:bookTopic ex:Biology ;
    ex:storedOn ex:shelf1 .

ex:shelf1 a ex:Shelf ;
    ex:capacity 1 .

ex:Biology a ex:Topic .
```

#### Rule 9 invalid
```turtle
@prefix ex: <http://example.org/ontology#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:book1 a ex:Book ;
    ex:bookTopic ex:InvalidTopic ;
    ex:storedOn ex:shelf1 .

ex:shelf1 a ex:Shelf ;
    ex:capacity 1 .

ex:InvalidTopic a ex:Topic .
```
