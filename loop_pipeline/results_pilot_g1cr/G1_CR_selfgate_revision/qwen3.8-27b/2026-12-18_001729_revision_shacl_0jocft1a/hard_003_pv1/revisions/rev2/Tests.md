#### Rule 1 valid
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book .
ex:Shelf1 a ex:Shelf .
ex:Topic1 a ex:Topic .

ex:Book1 ex:bookTopic ex:Topic1 .
ex:Book1 ex:storedOn ex:Shelf1 .
ex:Shelf1 ex:capacity 1 .
```

#### Rule 1 invalid
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book .
ex:Shelf1 a ex:Shelf .

ex:Book1 ex:storedOn ex:Shelf1 .
ex:Shelf1 ex:capacity 1 .
```

#### Rule 2 valid
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book .
ex:Shelf1 a ex:Shelf .
ex:Topic1 a ex:Topic .

ex:Book1 ex:bookTopic ex:Topic1 .
ex:Book1 ex:storedOn ex:Shelf1 .
ex:Shelf1 ex:capacity 1 .
```

#### Rule 2 invalid
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book .
ex:Shelf1 a ex:Shelf .
ex:Topic1 a ex:Topic .

ex:Book1 ex:bookTopic ex:Topic1 .
ex:Shelf1 ex:capacity 1 .
```

#### Rule 3 valid
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book .
ex:Book2 a ex:Book .
ex:Shelf1 a ex:Shelf .
ex:Topic1 a ex:Topic .
ex:Topic2 a ex:Topic .

ex:Topic2 ex:parentTopic ex:Topic1 .

ex:Book1 ex:bookTopic ex:Topic1 .
ex:Book2 ex:bookTopic ex:Topic2 .
ex:Book1 ex:storedOn ex:Shelf1 .
ex:Book2 ex:storedOn ex:Shelf1 .
ex:Shelf1 ex:capacity 2 .
```

#### Rule 3 invalid
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book .
ex:Book2 a ex:Book .
ex:Shelf1 a ex:Shelf .
ex:Topic1 a ex:Topic .
ex:Topic2 a ex:Topic .

ex:Book1 ex:bookTopic ex:Topic1 .
ex:Book2 ex:bookTopic ex:Topic2 .
ex:Book1 ex:storedOn ex:Shelf1 .
ex:Book2 ex:storedOn ex:Shelf1 .
ex:Shelf1 ex:capacity 2 .
```

#### Rule 4 valid
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book .
ex:Book2 a ex:Book .
ex:Shelf1 a ex:Shelf .
ex:Topic1 a ex:Topic .

ex:Book1 ex:bookTopic ex:Topic1 .
ex:Book2 ex:bookTopic ex:Topic1 .
ex:Book1 ex:storedOn ex:Shelf1 .
ex:Book2 ex:storedOn ex:Shelf1 .
ex:Shelf1 ex:capacity 2 .
```

#### Rule 4 invalid
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book .
ex:Book2 a ex:Book .
ex:Shelf1 a ex:Shelf .
ex:Topic1 a ex:Topic .

ex:Book1 ex:bookTopic ex:Topic1 .
ex:Book2 ex:bookTopic ex:Topic1 .
ex:Book1 ex:storedOn ex:Shelf1 .
ex:Book2 ex:storedOn ex:Shelf1 .
ex:Shelf1 ex:capacity 1 .
```

#### Rule 5 valid
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book .
ex:Shelf1 a ex:Shelf .
ex:Topic1 a ex:Topic .

ex:Book1 ex:bookTopic ex:Topic1 .
ex:Book1 ex:bookSize ex:Large .
ex:Book1 ex:storedOn ex:Shelf1 .
ex:Shelf1 ex:capacity 1 .
ex:Shelf1 ex:shelfSize ex:Oversized .
```

#### Rule 5 invalid
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book .
ex:Shelf1 a ex:Shelf .
ex:Topic1 a ex:Topic .

ex:Book1 ex:bookTopic ex:Topic1 .
ex:Book1 ex:bookSize ex:Large .
ex:Book1 ex:storedOn ex:Shelf1 .
ex:Shelf1 ex:capacity 1 .
ex:Shelf1 ex:shelfSize ex:Normal .
```

#### Rule 6 valid
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book .
ex:Shelf1 a ex:Shelf .
ex:Topic1 a ex:Topic .

ex:Book1 ex:bookTopic ex:Topic1 .
ex:Book1 ex:isRare true .
ex:Book1 ex:storedOn ex:Shelf1 .
ex:Shelf1 ex:capacity 1 .
ex:Shelf1 ex:collection ex:Special .
```

#### Rule 6 invalid
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book .
ex:Shelf1 a ex:Shelf .
ex:Topic1 a ex:Topic .

ex:Book1 ex:bookTopic ex:Topic1 .
ex:Book1 ex:isRare true .
ex:Book1 ex:storedOn ex:Shelf1 .
ex:Shelf1 ex:capacity 1 .
ex:Shelf1 ex:collection ex:General .
```

#### Rule 7 valid
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book .
ex:Book2 a ex:Book .
ex:Shelf1 a ex:Shelf .
ex:Topic1 a ex:Topic .
ex:Series1 a ex:Series .

ex:Book1 ex:bookTopic ex:Topic1 .
ex:Book2 ex:bookTopic ex:Topic1 .
ex:Book1 ex:series ex:Series1 .
ex:Book2 ex:series ex:Series1 .
ex:Book1 ex:storedOn ex:Shelf1 .
ex:Book2 ex:storedOn ex:Shelf1 .
ex:Shelf1 ex:capacity 2 .
```

#### Rule 7 invalid
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book .
ex:Book2 a ex:Book .
ex:Shelf1 a ex:Shelf .
ex:Shelf2 a ex:Shelf .
ex:Topic1 a ex:Topic .
ex:Series1 a ex:Series .

ex:Book1 ex:bookTopic ex:Topic1 .
ex:Book2 ex:bookTopic ex:Topic1 .
ex:Book1 ex:series ex:Series1 .
ex:Book2 ex:series ex:Series1 .
ex:Book1 ex:storedOn ex:Shelf1 .
ex:Book2 ex:storedOn ex:Shelf2 .
ex:Shelf1 ex:capacity 1 .
ex:Shelf2 ex:capacity 1 .
```

#### Rule 9 valid
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book .
ex:Book2 a ex:Book .
ex:Shelf1 a ex:Shelf .
ex:Shelf2 a ex:Shelf .
ex:Topic1 a ex:Topic .
ex:Topic2 a ex:Topic .

ex:Topic2 ex:parentTopic ex:Topic1 .

ex:Book1 ex:bookTopic ex:Topic2 .
ex:Book2 ex:bookTopic ex:Topic1 .
ex:Book1 ex:storedOn ex:Shelf1 .
ex:Book2 ex:storedOn ex:Shelf2 .
ex:Shelf1 ex:capacity 1 .
ex:Shelf2 ex:capacity 1 .
```

#### Rule 9 invalid
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book .
ex:Book2 a ex:Book .
ex:Shelf1 a ex:Shelf .
ex:Shelf2 a ex:Shelf .
ex:Topic1 a ex:Topic .
ex:Topic2 a ex:Topic .

ex:Topic1 ex:parentTopic ex:Topic2 .
ex:Topic2 ex:parentTopic ex:Topic1 .

ex:Book1 ex:bookTopic ex:Topic1 .
ex:Book2 ex:bookTopic ex:Topic2 .
ex:Book1 ex:storedOn ex:Shelf1 .
ex:Book2 ex:storedOn ex:Shelf2 .
ex:Shelf1 ex:capacity 1 .
ex:Shelf2 ex:capacity 1 .
```
