#### Rule 1 valid
```turtle
@prefix lib: <http://example.org/library#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
@prefix ex: <http://example.org/test#> .

ex:book1 a lib:Book ;
    lib:bookTopic ex:topic1 ;
    lib:storedOn ex:shelf1 .

ex:shelf1 a lib:Shelf ;
    lib:capacity 1 .

ex:topic1 a lib:Topic .
```

#### Rule 1 invalid
```turtle
@prefix lib: <http://example.org/library#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
@prefix ex: <http://example.org/test#> .

ex:book1 a lib:Book ;
    lib:bookTopic ex:topic1 ;
    lib:bookTopic ex:topic2 ;
    lib:storedOn ex:shelf1 .

ex:shelf1 a lib:Shelf ;
    lib:capacity 1 .

ex:topic1 a lib:Topic .
ex:topic2 a lib:Topic .
```

#### Rule 2 valid
```turtle
@prefix lib: <http://example.org/library#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
@prefix ex: <http://example.org/test#> .

ex:book1 a lib:Book ;
    lib:bookTopic ex:topic1 ;
    lib:storedOn ex:shelf1 .

ex:shelf1 a lib:Shelf ;
    lib:capacity 1 .

ex:topic1 a lib:Topic .
```

#### Rule 2 invalid
```turtle
@prefix lib: <http://example.org/library#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
@prefix ex: <http://example.org/test#> .

ex:book1 a lib:Book ;
    lib:bookTopic ex:topic1 ;
    lib:storedOn ex:shelf1 ;
    lib:storedOn ex:shelf2 .

ex:shelf1 a lib:Shelf ;
    lib:capacity 1 .

ex:shelf2 a lib:Shelf ;
    lib:capacity 1 .

ex:topic1 a lib:Topic .
```

#### Rule 3 valid
```turtle
@prefix lib: <http://example.org/library#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
@prefix ex: <http://example.org/test#> .

ex:book1 a lib:Book ;
    lib:bookTopic ex:topic1 ;
    lib:storedOn ex:shelf1 .

ex:book2 a lib:Book ;
    lib:bookTopic ex:topic2 ;
    lib:storedOn ex:shelf1 .

ex:shelf1 a lib:Shelf ;
    lib:capacity 2 .

ex:topic1 a lib:Topic ;
    lib:parentTopic ex:topicParent .

ex:topic2 a lib:Topic ;
    lib:parentTopic ex:topicParent .

ex:topicParent a lib:Topic .
```

#### Rule 3 invalid
```turtle
@prefix lib: <http://example.org/library#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
@prefix ex: <http://example.org/test#> .

ex:book1 a lib:Book ;
    lib:bookTopic ex:topic1 ;
    lib:storedOn ex:shelf1 .

ex:book2 a lib:Book ;
    lib:bookTopic ex:topic2 ;
    lib:storedOn ex:shelf1 .

ex:shelf1 a lib:Shelf ;
    lib:capacity 2 .

ex:topic1 a lib:Topic ;
    lib:parentTopic ex:topicParent1 .

ex:topic2 a lib:Topic ;
    lib:parentTopic ex:topicParent2 .

ex:topicParent1 a lib:Topic .
ex:topicParent2 a lib:Topic .
```

#### Rule 4 valid
```turtle
@prefix lib: <http://example.org/library#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
@prefix ex: <http://example.org/test#> .

ex:book1 a lib:Book ;
    lib:bookTopic ex:topic1 ;
    lib:storedOn ex:shelf1 .

ex:book2 a lib:Book ;
    lib:bookTopic ex:topic1 ;
    lib:storedOn ex:shelf1 .

ex:shelf1 a lib:Shelf ;
    lib:capacity 2 .

ex:topic1 a lib:Topic .
```

#### Rule 4 invalid
```turtle
@prefix lib: <http://example.org/library#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
@prefix ex: <http://example.org/test#> .

ex:book1 a lib:Book ;
    lib:bookTopic ex:topic1 ;
    lib:storedOn ex:shelf1 .

ex:book2 a lib:Book ;
    lib:bookTopic ex:topic1 ;
    lib:storedOn ex:shelf1 .

ex:shelf1 a lib:Shelf ;
    lib:capacity 1 .

ex:topic1 a lib:Topic .
```

#### Rule 5 valid
```turtle
@prefix lib: <http://example.org/library#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
@prefix ex: <http://example.org/test#> .

ex:book1 a lib:Book ;
    lib:bookTopic ex:topic1 ;
    lib:storedOn ex:shelf1 ;
    lib:bookSize lib:Large .

ex:shelf1 a lib:Shelf ;
    lib:capacity 1 ;
    lib:shelfSize lib:Oversized .

ex:topic1 a lib:Topic .
```

#### Rule 5 invalid
```turtle
@prefix lib: <http://example.org/library#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
@prefix ex: <http://example.org/test#> .

ex:book1 a lib:Book ;
    lib:bookTopic ex:topic1 ;
    lib:storedOn ex:shelf1 ;
    lib:bookSize lib:Large .

ex:shelf1 a lib:Shelf ;
    lib:capacity 1 ;
    lib:shelfSize lib:Normal .

ex:topic1 a lib:Topic .
```

#### Rule 6 valid
```turtle
@prefix lib: <http://example.org/library#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
@prefix ex: <http://example.org/test#> .

ex:book1 a lib:Book ;
    lib:bookTopic ex:topic1 ;
    lib:storedOn ex:shelf1 ;
    lib:isRare true .

ex:shelf1 a lib:Shelf ;
    lib:capacity 1 ;
    lib:collection lib:Special .

ex:topic1 a lib:Topic .
```

#### Rule 6 invalid
```turtle
@prefix lib: <http://example.org/library#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
@prefix ex: <http://example.org/test#> .

ex:book1 a lib:Book ;
    lib:bookTopic ex:topic1 ;
    lib:storedOn ex:shelf1 ;
    lib:isRare true .

ex:shelf1 a lib:Shelf ;
    lib:capacity 1 ;
    lib:collection lib:General .

ex:topic1 a lib:Topic .
```

#### Rule 7 valid
```turtle
@prefix lib: <http://example.org/library#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
@prefix ex: <http://example.org/test#> .

ex:book1 a lib:Book ;
    lib:bookTopic ex:topic1 ;
    lib:storedOn ex:shelf1 ;
    lib:series ex:series1 .

ex:book2 a lib:Book ;
    lib:bookTopic ex:topic1 ;
    lib:storedOn ex:shelf1 ;
    lib:series ex:series1 .

ex:shelf1 a lib:Shelf ;
    lib:capacity 2 .

ex:topic1 a lib:Topic .
ex:series1 a lib:Series .
```

#### Rule 7 invalid
```turtle
@prefix lib: <http://example.org/library#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
@prefix ex: <http://example.org/test#> .

ex:book1 a lib:Book ;
    lib:bookTopic ex:topic1 ;
    lib:storedOn ex:shelf1 ;
    lib:series ex:series1 .

ex:book2 a lib:Book ;
    lib:bookTopic ex:topic1 ;
    lib:storedOn ex:shelf2 ;
    lib:series ex:series1 .

ex:shelf1 a lib:Shelf ;
    lib:capacity 1 .

ex:shelf2 a lib:Shelf ;
    lib:capacity 1 .

ex:topic1 a lib:Topic .
ex:series1 a lib:Series .
```

#### Rule 9 valid
```turtle
@prefix lib: <http://example.org/library#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
@prefix ex: <http://example.org/test#> .

ex:book1 a lib:Book ;
    lib:bookTopic ex:topic1 ;
    lib:storedOn ex:shelf1 .

ex:shelf1 a lib:Shelf ;
    lib:capacity 1 .

ex:topic1 a lib:Topic ;
    lib:parentTopic ex:topicParent .

ex:topicParent a lib:Topic .
```

#### Rule 9 invalid
```turtle
@prefix lib: <http://example.org/library#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
@prefix ex: <http://example.org/test#> .

ex:book1 a lib:Book ;
    lib:bookTopic ex:topic1 ;
    lib:storedOn ex:shelf1 .

ex:shelf1 a lib:Shelf ;
    lib:capacity 1 .

ex:topic1 a lib:Topic ;
    lib:parentTopic ex:notATopic .

ex:notATopic a lib:Shelf .
```
