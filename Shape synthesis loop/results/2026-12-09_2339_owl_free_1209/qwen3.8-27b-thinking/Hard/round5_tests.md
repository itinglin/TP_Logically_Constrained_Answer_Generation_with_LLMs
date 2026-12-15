#### Rule 1 valid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix ex: <http://example.org/test#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:book1 a :Book ;
    :bookTopic ex:topic1 ;
    :storedOn ex:shelf1 .

ex:topic1 a :Topic .

ex:shelf1 a :Shelf ;
    :capacity 1^^xsd:nonNegativeInteger .
```

#### Rule 1 invalid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix ex: <http://example.org/test#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:book1 a :Book ;
    :bookTopic ex:topic1, ex:topic2 ;
    :storedOn ex:shelf1 .

ex:topic1 a :Topic .
ex:topic2 a :Topic .

ex:shelf1 a :Shelf ;
    :capacity 1^^xsd:nonNegativeInteger .
```

#### Rule 2 valid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix ex: <http://example.org/test#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:book1 a :Book ;
    :bookTopic ex:topic1 ;
    :storedOn ex:shelf1 .

ex:topic1 a :Topic .

ex:shelf1 a :Shelf ;
    :capacity 1^^xsd:nonNegativeInteger .
```

#### Rule 2 invalid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix ex: <http://example.org/test#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:book1 a :Book ;
    :bookTopic ex:topic1 ;
    :storedOn ex:shelf1, ex:shelf2 .

ex:topic1 a :Topic .

ex:shelf1 a :Shelf ;
    :capacity 1^^xsd:nonNegativeInteger .

ex:shelf2 a :Shelf ;
    :capacity 1^^xsd:nonNegativeInteger .
```

#### Rule 3 valid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix ex: <http://example.org/test#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:book1 a :Book ;
    :bookTopic ex:molbio ;
    :storedOn ex:shelf1 .

ex:book2 a :Book ;
    :bookTopic ex:genetics ;
    :storedOn ex:shelf1 .

ex:molbio a :Topic ;
    :parentTopic ex:biology .

ex:genetics a :Topic ;
    :parentTopic ex:biology .

ex:biology a :Topic .

ex:shelf1 a :Shelf ;
    :capacity 2^^xsd:nonNegativeInteger .
```

#### Rule 3 invalid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix ex: <http://example.org/test#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:book1 a :Book ;
    :bookTopic ex:biology ;
    :storedOn ex:shelf1 .

ex:book2 a :Book ;
    :bookTopic ex:physics ;
    :storedOn ex:shelf1 .

ex:biology a :Topic .
ex:physics a :Topic .

ex:shelf1 a :Shelf ;
    :capacity 2^^xsd:nonNegativeInteger .
```

#### Rule 4 valid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix ex: <http://example.org/test#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:book1 a :Book ;
    :bookTopic ex:biology ;
    :storedOn ex:shelf1 .

ex:book2 a :Book ;
    :bookTopic ex:biology ;
    :storedOn ex:shelf1 .

ex:biology a :Topic .

ex:shelf1 a :Shelf ;
    :capacity 2^^xsd:nonNegativeInteger .
```

#### Rule 4 invalid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix ex: <http://example.org/test#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:book1 a :Book ;
    :bookTopic ex:biology ;
    :storedOn ex:shelf1 .

ex:book2 a :Book ;
    :bookTopic ex:biology ;
    :storedOn ex:shelf1 .

ex:book3 a :Book ;
    :bookTopic ex:biology ;
    :storedOn ex:shelf1 .

ex:biology a :Topic .

ex:shelf1 a :Shelf ;
    :capacity 2^^xsd:nonNegativeInteger .
```

#### Rule 5 valid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix ex: <http://example.org/test#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:book1 a :Book ;
    :bookTopic ex:biology ;
    :bookSize :Large ;
    :storedOn ex:shelf1 .

ex:biology a :Topic .

ex:shelf1 a :Shelf ;
    :capacity 1^^xsd:nonNegativeInteger ;
    :shelfSize :Oversized .
```

#### Rule 5 invalid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix ex: <http://example.org/test#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:book1 a :Book ;
    :bookTopic ex:biology ;
    :bookSize :Large ;
    :storedOn ex:shelf1 .

ex:biology a :Topic .

ex:shelf1 a :Shelf ;
    :capacity 1^^xsd:nonNegativeInteger ;
    :shelfSize :Normal .
```

#### Rule 6 valid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix ex: <http://example.org/test#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:book1 a :Book ;
    :bookTopic ex:biology ;
    :isRare true ;
    :storedOn ex:shelf1 .

ex:biology a :Topic .

ex:shelf1 a :Shelf ;
    :capacity 1^^xsd:nonNegativeInteger ;
    :collection :Special .
```

#### Rule 6 invalid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix ex: <http://example.org/test#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:book1 a :Book ;
    :bookTopic ex:biology ;
    :isRare true ;
    :storedOn ex:shelf1 .

ex:biology a :Topic .

ex:shelf1 a :Shelf ;
    :capacity 1^^xsd:nonNegativeInteger ;
    :collection :General .
```

#### Rule 7 valid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix ex: <http://example.org/test#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:book1 a :Book ;
    :bookTopic ex:biology ;
    :series ex:series1 ;
    :storedOn ex:shelf1 .

ex:book2 a :Book ;
    :bookTopic ex:biology ;
    :series ex:series1 ;
    :storedOn ex:shelf1 .

ex:biology a :Topic .

ex:series1 a :Series .

ex:shelf1 a :Shelf ;
    :capacity 2^^xsd:nonNegativeInteger .
```

#### Rule 7 invalid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix ex: <http://example.org/test#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:book1 a :Book ;
    :bookTopic ex:biology ;
    :series ex:series1 ;
    :storedOn ex:shelf1 .

ex:book2 a :Book ;
    :bookTopic ex:biology ;
    :series ex:series1 ;
    :storedOn ex:shelf2 .

ex:biology a :Topic .

ex:series1 a :Series .

ex:shelf1 a :Shelf ;
    :capacity 1^^xsd:nonNegativeInteger .

ex:shelf2 a :Shelf ;
    :capacity 1^^xsd:nonNegativeInteger .
```

#### Rule 9 valid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix ex: <http://example.org/test#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:book1 a :Book ;
    :bookTopic ex:molbio ;
    :storedOn ex:shelf1 .

ex:molbio a :Topic ;
    :parentTopic ex:biology .

ex:biology a :Topic .

ex:shelf1 a :Shelf ;
    :capacity 1^^xsd:nonNegativeInteger .
```

#### Rule 9 invalid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix ex: <http://example.org/test#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:book1 a :Book ;
    :bookTopic ex:topic1 ;
    :storedOn ex:shelf1 .

ex:topic1 a :Topic ;
    :parentTopic ex:topic2, ex:topic3 .

ex:topic2 a :Topic .
ex:topic3 a :Topic .

ex:shelf1 a :Shelf ;
    :capacity 1^^xsd:nonNegativeInteger .
```
