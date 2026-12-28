#### Rule 1 valid
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:book1 a ex:Book ;
    ex:bookTopic ex:topic1 ;
    ex:storedOn ex:shelf1 .

ex:shelf1 a ex:Shelf ;
    ex:capacity 1 .

ex:topic1 a ex:Topic .
```

#### Rule 1 invalid (clause 1)
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:book1 a ex:Book ;
    ex:storedOn ex:shelf1 .

ex:shelf1 a ex:Shelf ;
    ex:capacity 1 .
```

#### Rule 1 invalid (clause 2)
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:book1 a ex:Book ;
    ex:bookTopic ex:topic1 ;
    ex:bookTopic ex:topic2 ;
    ex:storedOn ex:shelf1 .

ex:shelf1 a ex:Shelf ;
    ex:capacity 1 .

ex:topic1 a ex:Topic .
ex:topic2 a ex:Topic .
```

#### Rule 2 valid
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:book1 a ex:Book ;
    ex:bookTopic ex:topic1 ;
    ex:storedOn ex:shelf1 .

ex:shelf1 a ex:Shelf ;
    ex:capacity 1 .

ex:topic1 a ex:Topic .
```

#### Rule 2 invalid (clause 1)
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:book1 a ex:Book ;
    ex:bookTopic ex:topic1 .

ex:shelf1 a ex:Shelf ;
    ex:capacity 1 .

ex:topic1 a ex:Topic .
```

#### Rule 2 invalid (clause 2)
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:book1 a ex:Book ;
    ex:bookTopic ex:topic1 ;
    ex:storedOn ex:shelf1 ;
    ex:storedOn ex:shelf2 .

ex:shelf1 a ex:Shelf ;
    ex:capacity 1 .

ex:shelf2 a ex:Shelf ;
    ex:capacity 1 .

ex:topic1 a ex:Topic .
```

#### Rule 3 valid
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:book1 a ex:Book ;
    ex:bookTopic ex:topic1 ;
    ex:storedOn ex:shelf1 .

ex:book2 a ex:Book ;
    ex:bookTopic ex:topic2 ;
    ex:storedOn ex:shelf1 .

ex:shelf1 a ex:Shelf ;
    ex:capacity 2 .

ex:topic1 a ex:Topic .
ex:topic2 a ex:Topic ;
    ex:parentTopic ex:topic1 .
```

#### Rule 3 invalid
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:book1 a ex:Book ;
    ex:bookTopic ex:topic1 ;
    ex:storedOn ex:shelf1 .

ex:book2 a ex:Book ;
    ex:bookTopic ex:topic3 ;
    ex:storedOn ex:shelf1 .

ex:shelf1 a ex:Shelf ;
    ex:capacity 2 .

ex:topic1 a ex:Topic .
ex:topic2 a ex:Topic ;
    ex:parentTopic ex:topic1 .
ex:topic3 a ex:Topic .
```

#### Rule 4 valid
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:book1 a ex:Book ;
    ex:bookTopic ex:topic1 ;
    ex:storedOn ex:shelf1 .

ex:shelf1 a ex:Shelf ;
    ex:capacity 1 .

ex:topic1 a ex:Topic .
```

#### Rule 4 invalid
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:book1 a ex:Book ;
    ex:bookTopic ex:topic1 ;
    ex:storedOn ex:shelf1 .

ex:book2 a ex:Book ;
    ex:bookTopic ex:topic1 ;
    ex:storedOn ex:shelf1 .

ex:shelf1 a ex:Shelf ;
    ex:capacity 1 .

ex:topic1 a ex:Topic .
```

#### Rule 5 valid
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:book1 a ex:Book ;
    ex:bookTopic ex:topic1 ;
    ex:storedOn ex:shelf1 ;
    ex:bookSize ex:Large .

ex:shelf1 a ex:Shelf ;
    ex:capacity 1 ;
    ex:shelfSize ex:Oversized .

ex:topic1 a ex:Topic .
```

#### Rule 5 invalid
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:book1 a ex:Book ;
    ex:bookTopic ex:topic1 ;
    ex:storedOn ex:shelf1 ;
    ex:bookSize ex:Large .

ex:shelf1 a ex:Shelf ;
    ex:capacity 1 ;
    ex:shelfSize ex:NormalShelf .

ex:topic1 a ex:Topic .
```

#### Rule 5 valid (value left out)
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:book1 a ex:Book ;
    ex:bookTopic ex:topic1 ;
    ex:storedOn ex:shelf1 .

ex:shelf1 a ex:Shelf ;
    ex:capacity 1 ;
    ex:shelfSize ex:NormalShelf .

ex:topic1 a ex:Topic .
```

#### Rule 5 invalid (value left out)
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:book1 a ex:Book ;
    ex:bookTopic ex:topic1 ;
    ex:storedOn ex:shelf1 ;
    ex:bookSize ex:Large .

ex:shelf1 a ex:Shelf ;
    ex:capacity 1 .

ex:topic1 a ex:Topic .
```

#### Rule 6 valid
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:book1 a ex:Book ;
    ex:bookTopic ex:topic1 ;
    ex:storedOn ex:shelf1 ;
    ex:isRare true .

ex:shelf1 a ex:Shelf ;
    ex:capacity 1 ;
    ex:collection ex:Special .

ex:topic1 a ex:Topic .
```

#### Rule 6 invalid
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:book1 a ex:Book ;
    ex:bookTopic ex:topic1 ;
    ex:storedOn ex:shelf1 ;
    ex:isRare true .

ex:shelf1 a ex:Shelf ;
    ex:capacity 1 ;
    ex:collection ex:General .

ex:topic1 a ex:Topic .
```

#### Rule 6 valid (value left out)
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:book1 a ex:Book ;
    ex:bookTopic ex:topic1 ;
    ex:storedOn ex:shelf1 .

ex:shelf1 a ex:Shelf ;
    ex:capacity 1 ;
    ex:collection ex:General .

ex:topic1 a ex:Topic .
```

#### Rule 6 invalid (value left out)
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:book1 a ex:Book ;
    ex:bookTopic ex:topic1 ;
    ex:storedOn ex:shelf1 ;
    ex:isRare true .

ex:shelf1 a ex:Shelf ;
    ex:capacity 1 .

ex:topic1 a ex:Topic .
```

#### Rule 7 valid
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:book1 a ex:Book ;
    ex:bookTopic ex:topic1 ;
    ex:storedOn ex:shelf1 ;
    ex:series ex:series1 .

ex:book2 a ex:Book ;
    ex:bookTopic ex:topic1 ;
    ex:storedOn ex:shelf1 ;
    ex:series ex:series1 .

ex:shelf1 a ex:Shelf ;
    ex:capacity 2 .

ex:topic1 a ex:Topic .
ex:series1 a ex:Series .
```

#### Rule 7 invalid (clause 1)
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:book1 a ex:Book ;
    ex:bookTopic ex:topic1 ;
    ex:storedOn ex:shelf1 ;
    ex:series ex:series1 .

ex:book2 a ex:Book ;
    ex:bookTopic ex:topic1 ;
    ex:storedOn ex:shelf2 ;
    ex:series ex:series1 .

ex:shelf1 a ex:Shelf ;
    ex:capacity 1 .

ex:shelf2 a ex:Shelf ;
    ex:capacity 1 .

ex:topic1 a ex:Topic .
ex:series1 a ex:Series .
```

#### Rule 7 invalid (clause 2)
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:book1 a ex:Book ;
    ex:bookTopic ex:topic1 ;
    ex:storedOn ex:shelf1 ;
    ex:series ex:series1 .

ex:book2 a ex:Book ;
    ex:bookTopic ex:topic1 ;
    ex:storedOn ex:shelf1 .

ex:shelf1 a ex:Shelf ;
    ex:capacity 2 .

ex:topic1 a ex:Topic .
ex:series1 a ex:Series .
```
