#### Rule 1 valid
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:book1 a ex:Book ;
    ex:bookTopic ex:Bio ;
    ex:storedOn ex:shelf1 .

ex:shelf1 a ex:Shelf ;
    ex:capacity 1 .

ex:Bio a ex:Topic .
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
    ex:bookTopic ex:Bio ;
    ex:bookTopic ex:Chem ;
    ex:storedOn ex:shelf1 .

ex:shelf1 a ex:Shelf ;
    ex:capacity 1 .

ex:Bio a ex:Topic .
ex:Chem a ex:Topic .
```

#### Rule 2 valid
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:book1 a ex:Book ;
    ex:bookTopic ex:Bio ;
    ex:storedOn ex:shelf1 .

ex:shelf1 a ex:Shelf ;
    ex:capacity 1 .

ex:Bio a ex:Topic .
```

#### Rule 2 invalid (clause 1)
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:book1 a ex:Book ;
    ex:bookTopic ex:Bio .

ex:shelf1 a ex:Shelf ;
    ex:capacity 1 .

ex:Bio a ex:Topic .
```

#### Rule 2 invalid (clause 2)
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:book1 a ex:Book ;
    ex:bookTopic ex:Bio ;
    ex:storedOn ex:shelf1 ;
    ex:storedOn ex:shelf2 .

ex:shelf1 a ex:Shelf ;
    ex:capacity 1 .

ex:shelf2 a ex:Shelf ;
    ex:capacity 1 .

ex:Bio a ex:Topic .
```

#### Rule 3 valid
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:book1 a ex:Book ;
    ex:bookTopic ex:Bio ;
    ex:storedOn ex:shelf1 .

ex:book2 a ex:Book ;
    ex:bookTopic ex:MolBio ;
    ex:storedOn ex:shelf1 .

ex:shelf1 a ex:Shelf ;
    ex:capacity 2 .

ex:Bio a ex:Topic .
ex:MolBio a ex:Topic ;
    ex:parentTopic ex:Bio .
```

#### Rule 3 invalid
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:book1 a ex:Book ;
    ex:bookTopic ex:Bio ;
    ex:storedOn ex:shelf1 .

ex:book2 a ex:Book ;
    ex:bookTopic ex:Chem ;
    ex:storedOn ex:shelf1 .

ex:shelf1 a ex:Shelf ;
    ex:capacity 2 .

ex:Bio a ex:Topic .
ex:Chem a ex:Topic .
```

#### Rule 4 valid
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:book1 a ex:Book ;
    ex:bookTopic ex:Bio ;
    ex:storedOn ex:shelf1 .

ex:shelf1 a ex:Shelf ;
    ex:capacity 1 .

ex:Bio a ex:Topic .
```

#### Rule 4 invalid
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:book1 a ex:Book ;
    ex:bookTopic ex:Bio ;
    ex:storedOn ex:shelf1 .

ex:book2 a ex:Book ;
    ex:bookTopic ex:Bio ;
    ex:storedOn ex:shelf1 .

ex:shelf1 a ex:Shelf ;
    ex:capacity 1 .

ex:Bio a ex:Topic .
```

#### Rule 5 valid
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:book1 a ex:Book ;
    ex:bookTopic ex:Bio ;
    ex:storedOn ex:shelf1 ;
    ex:bookSize ex:Large .

ex:shelf1 a ex:Shelf ;
    ex:capacity 1 ;
    ex:shelfSize ex:Oversized .

ex:Bio a ex:Topic .
```

#### Rule 5 invalid
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:book1 a ex:Book ;
    ex:bookTopic ex:Bio ;
    ex:storedOn ex:shelf1 ;
    ex:bookSize ex:Large .

ex:shelf1 a ex:Shelf ;
    ex:capacity 1 ;
    ex:shelfSize ex:NormalShelf .

ex:Bio a ex:Topic .
```

#### Rule 5 valid (value left out)
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:book1 a ex:Book ;
    ex:bookTopic ex:Bio ;
    ex:storedOn ex:shelf1 .

ex:shelf1 a ex:Shelf ;
    ex:capacity 1 .

ex:Bio a ex:Topic .
```

#### Rule 5 invalid (value left out)
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:book1 a ex:Book ;
    ex:bookTopic ex:Bio ;
    ex:storedOn ex:shelf1 ;
    ex:bookSize ex:Large .

ex:shelf1 a ex:Shelf ;
    ex:capacity 1 .

ex:Bio a ex:Topic .
```

#### Rule 6 valid
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:book1 a ex:Book ;
    ex:bookTopic ex:Bio ;
    ex:storedOn ex:shelf1 ;
    ex:isRare true .

ex:shelf1 a ex:Shelf ;
    ex:capacity 1 ;
    ex:collection ex:Special .

ex:Bio a ex:Topic .
```

#### Rule 6 invalid
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:book1 a ex:Book ;
    ex:bookTopic ex:Bio ;
    ex:storedOn ex:shelf1 ;
    ex:isRare true .

ex:shelf1 a ex:Shelf ;
    ex:capacity 1 ;
    ex:collection ex:General .

ex:Bio a ex:Topic .
```

#### Rule 6 valid (value left out)
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:book1 a ex:Book ;
    ex:bookTopic ex:Bio ;
    ex:storedOn ex:shelf1 .

ex:shelf1 a ex:Shelf ;
    ex:capacity 1 .

ex:Bio a ex:Topic .
```

#### Rule 6 invalid (value left out)
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:book1 a ex:Book ;
    ex:bookTopic ex:Bio ;
    ex:storedOn ex:shelf1 ;
    ex:isRare true .

ex:shelf1 a ex:Shelf ;
    ex:capacity 1 .

ex:Bio a ex:Topic .
```

#### Rule 7 valid
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:book1 a ex:Book ;
    ex:bookTopic ex:Bio ;
    ex:storedOn ex:shelf1 ;
    ex:series ex:Series1 .

ex:book2 a ex:Book ;
    ex:bookTopic ex:Bio ;
    ex:storedOn ex:shelf1 ;
    ex:series ex:Series1 .

ex:shelf1 a ex:Shelf ;
    ex:capacity 2 .

ex:Bio a ex:Topic .
ex:Series1 a ex:Series .
```

#### Rule 7 invalid (clause 1)
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:book1 a ex:Book ;
    ex:bookTopic ex:Bio ;
    ex:storedOn ex:shelf1 ;
    ex:series ex:Series1 .

ex:book2 a ex:Book ;
    ex:bookTopic ex:Bio ;
    ex:storedOn ex:shelf2 ;
    ex:series ex:Series1 .

ex:shelf1 a ex:Shelf ;
    ex:capacity 1 .

ex:shelf2 a ex:Shelf ;
    ex:capacity 1 .

ex:Bio a ex:Topic .
ex:Series1 a ex:Series .
```

#### Rule 7 invalid (clause 2)
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:book1 a ex:Book ;
    ex:bookTopic ex:Bio ;
    ex:storedOn ex:shelf1 ;
    ex:series ex:Series1 .

ex:book2 a ex:Book ;
    ex:bookTopic ex:Bio ;
    ex:storedOn ex:shelf1 .

ex:shelf1 a ex:Shelf ;
    ex:capacity 2 .

ex:Bio a ex:Topic .
ex:Series1 a ex:Series .
```
