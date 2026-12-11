#### Rule 1 valid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix ex: <http://example.org/test#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:book1 a :Book .
ex:book1 :bookTopic ex:topic1 .
ex:book1 :storedOn ex:shelf1 .

ex:topic1 a :Topic .

ex:shelf1 a :Shelf .
ex:shelf1 :capacity "1"^^xsd:nonNegativeInteger .
```

#### Rule 1 invalid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix ex: <http://example.org/test#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:book1 a :Book .
ex:book1 :bookTopic ex:topic1 .
ex:book1 :bookTopic ex:topic2 .
ex:book1 :storedOn ex:shelf1 .

ex:topic1 a :Topic .
ex:topic2 a :Topic .

ex:shelf1 a :Shelf .
ex:shelf1 :capacity "1"^^xsd:nonNegativeInteger .
```

#### Rule 2 valid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix ex: <http://example.org/test#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:book1 a :Book .
ex:book1 :bookTopic ex:topic1 .
ex:book1 :storedOn ex:shelf1 .

ex:topic1 a :Topic .

ex:shelf1 a :Shelf .
ex:shelf1 :capacity "1"^^xsd:nonNegativeInteger .
```

#### Rule 2 invalid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix ex: <http://example.org/test#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:book1 a :Book .
ex:book1 :bookTopic ex:topic1 .
ex:book1 :storedOn ex:shelf1 .
ex:book1 :storedOn ex:shelf2 .

ex:topic1 a :Topic .

ex:shelf1 a :Shelf .
ex:shelf1 :capacity "1"^^xsd:nonNegativeInteger .

ex:shelf2 a :Shelf .
ex:shelf2 :capacity "1"^^xsd:nonNegativeInteger .
```

#### Rule 3 valid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix ex: <http://example.org/test#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:book1 a :Book .
ex:book1 :bookTopic ex:molbio .
ex:book1 :storedOn ex:shelf1 .

ex:book2 a :Book .
ex:book2 :bookTopic ex:genetics .
ex:book2 :storedOn ex:shelf1 .

ex:molbio a :Topic .
ex:molbio :parentTopic ex:biology .

ex:genetics a :Topic .
ex:genetics :parentTopic ex:biology .

ex:biology a :Topic .

ex:shelf1 a :Shelf .
ex:shelf1 :capacity "2"^^xsd:nonNegativeInteger .
```

#### Rule 3 invalid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix ex: <http://example.org/test#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:book1 a :Book .
ex:book1 :bookTopic ex:biology .
ex:book1 :storedOn ex:shelf1 .

ex:book2 a :Book .
ex:book2 :bookTopic ex:physics .
ex:book2 :storedOn ex:shelf1 .

ex:biology a :Topic .
ex:physics a :Topic .

ex:shelf1 a :Shelf .
ex:shelf1 :capacity "2"^^xsd:nonNegativeInteger .
```

#### Rule 4 valid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix ex: <http://example.org/test#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:book1 a :Book .
ex:book1 :bookTopic ex:biology .
ex:book1 :storedOn ex:shelf1 .

ex:book2 a :Book .
ex:book2 :bookTopic ex:biology .
ex:book2 :storedOn ex:shelf1 .

ex:biology a :Topic .

ex:shelf1 a :Shelf .
ex:shelf1 :capacity "2"^^xsd:nonNegativeInteger .
```

#### Rule 4 invalid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix ex: <http://example.org/test#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:book1 a :Book .
ex:book1 :bookTopic ex:biology .
ex:book1 :storedOn ex:shelf1 .

ex:book2 a :Book .
ex:book2 :bookTopic ex:biology .
ex:book2 :storedOn ex:shelf1 .

ex:book3 a :Book .
ex:book3 :bookTopic ex:biology .
ex:book3 :storedOn ex:shelf1 .

ex:biology a :Topic .

ex:shelf1 a :Shelf .
ex:shelf1 :capacity "2"^^xsd:nonNegativeInteger .
```

#### Rule 5 valid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix ex: <http://example.org/test#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:book1 a :Book .
ex:book1 :bookTopic ex:biology .
ex:book1 :bookSize :Large .
ex:book1 :storedOn ex:shelf1 .

ex:biology a :Topic .

ex:shelf1 a :Shelf .
ex:shelf1 :capacity "1"^^xsd:nonNegativeInteger .
ex:shelf1 :shelfSize :Oversized .
```

#### Rule 5 invalid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix ex: <http://example.org/test#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:book1 a :Book .
ex:book1 :bookTopic ex:biology .
ex:book1 :bookSize :Large .
ex:book1 :storedOn ex:shelf1 .

ex:biology a :Topic .

ex:shelf1 a :Shelf .
ex:shelf1 :capacity "1"^^xsd:nonNegativeInteger .
ex:shelf1 :shelfSize :Normal .
```

#### Rule 6 valid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix ex: <http://example.org/test#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:book1 a :Book .
ex:book1 :bookTopic ex:biology .
ex:book1 :isRare true .
ex:book1 :storedOn ex:shelf1 .

ex:biology a :Topic .

ex:shelf1 a :Shelf .
ex:shelf1 :capacity "1"^^xsd:nonNegativeInteger .
ex:shelf1 :collection :Special .
```

#### Rule 6 invalid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix ex: <http://example.org/test#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:book1 a :Book .
ex:book1 :bookTopic ex:biology .
ex:book1 :isRare true .
ex:book1 :storedOn ex:shelf1 .

ex:biology a :Topic .

ex:shelf1 a :Shelf .
ex:shelf1 :capacity "1"^^xsd:nonNegativeInteger .
ex:shelf1 :collection :General .
```

#### Rule 7 valid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix ex: <http://example.org/test#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:book1 a :Book .
ex:book1 :bookTopic ex:biology .
ex:book1 :series ex:series1 .
ex:book1 :storedOn ex:shelf1 .

ex:book2 a :Book .
ex:book2 :bookTopic ex:biology .
ex:book2 :series ex:series1 .
ex:book2 :storedOn ex:shelf1 .

ex:biology a :Topic .

ex:series1 a :Series .

ex:shelf1 a :Shelf .
ex:shelf1 :capacity "2"^^xsd:nonNegativeInteger .
```

#### Rule 7 invalid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix ex: <http://example.org/test#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:book1 a :Book .
ex:book1 :bookTopic ex:biology .
ex:book1 :series ex:series1 .
ex:book1 :storedOn ex:shelf1 .

ex:book2 a :Book .
ex:book2 :bookTopic ex:biology .
ex:book2 :series ex:series1 .
ex:book2 :storedOn ex:shelf2 .

ex:biology a :Topic .

ex:series1 a :Series .

ex:shelf1 a :Shelf .
ex:shelf1 :capacity "1"^^xsd:nonNegativeInteger .

ex:shelf2 a :Shelf .
ex:shelf2 :capacity "1"^^xsd:nonNegativeInteger .
```

#### Rule 9 valid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix ex: <http://example.org/test#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:book1 a :Book .
ex:book1 :bookTopic ex:molbio .
ex:book1 :storedOn ex:shelf1 .

ex:molbio a :Topic .
ex:molbio :parentTopic ex:biology .

ex:biology a :Topic .

ex:shelf1 a :Shelf .
ex:shelf1 :capacity "1"^^xsd:nonNegativeInteger .
```

#### Rule 9 invalid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix ex: <http://example.org/test#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:book1 a :Book .
ex:book1 :bookTopic ex:topic1 .
ex:book1 :storedOn ex:shelf1 .

ex:topic1 a :Topic .
ex:topic1 :parentTopic ex:topic2 .
ex:topic1 :parentTopic ex:topic3 .

ex:topic2 a :Topic .
ex:topic3 a :Topic .

ex:shelf1 a :Shelf .
ex:shelf1 :capacity "1"^^xsd:nonNegativeInteger .
```
