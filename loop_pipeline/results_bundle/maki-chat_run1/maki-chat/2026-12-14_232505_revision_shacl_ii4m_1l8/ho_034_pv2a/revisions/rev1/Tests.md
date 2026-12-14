#### Rule 1 valid
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:B1 a ex:Book ;
    ex:bookTopic ex:Bio ;
    ex:storedOn ex:S1 .

ex:S1 a ex:Shelf ;
    ex:capacity 1 .

ex:Bio a ex:Topic .
```

#### Rule 1 invalid
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:B1 a ex:Book ;
    ex:bookTopic ex:Bio ;
    ex:bookTopic ex:Chem ;
    ex:storedOn ex:S1 .

ex:S1 a ex:Shelf ;
    ex:capacity 1 .

ex:Bio a ex:Topic .
ex:Chem a ex:Topic .
```

#### Rule 2 valid
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:B1 a ex:Book ;
    ex:bookTopic ex:Bio ;
    ex:storedOn ex:S1 .

ex:S1 a ex:Shelf ;
    ex:capacity 1 .

ex:Bio a ex:Topic .
```

#### Rule 2 invalid
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:B1 a ex:Book ;
    ex:bookTopic ex:Bio ;
    ex:storedOn ex:S1 ;
    ex:storedOn ex:S2 .

ex:S1 a ex:Shelf ;
    ex:capacity 1 .
ex:S2 a ex:Shelf ;
    ex:capacity 1 .

ex:Bio a ex:Topic .
```

#### Rule 3 valid
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:B1 a ex:Book ;
    ex:bookTopic ex:Bio ;
    ex:storedOn ex:S1 .

ex:B2 a ex:Book ;
    ex:bookTopic ex:Gen ;
    ex:storedOn ex:S1 .

ex:S1 a ex:Shelf ;
    ex:capacity 2 .

ex:Bio a ex:Topic .
ex:Gen a ex:Topic ;
    ex:ParentTopic ex:Bio .
```

#### Rule 3 invalid
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:B1 a ex:Book ;
    ex:bookTopic ex:Bio ;
    ex:storedOn ex:S1 .

ex:B2 a ex:Book ;
    ex:bookTopic ex:Chem ;
    ex:storedOn ex:S1 .

ex:S1 a ex:Shelf ;
    ex:capacity 2 .

ex:Bio a ex:Topic .
ex:Chem a ex:Topic .
```

#### Rule 4 valid
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:B1 a ex:Book ;
    ex:bookTopic ex:Bio ;
    ex:storedOn ex:S1 .

ex:B2 a ex:Book ;
    ex:bookTopic ex:Bio ;
    ex:storedOn ex:S1 .

ex:S1 a ex:Shelf ;
    ex:capacity 2 .

ex:Bio a ex:Topic .
```

#### Rule 4 invalid
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:B1 a ex:Book ;
    ex:bookTopic ex:Bio ;
    ex:storedOn ex:S1 .

ex:B2 a ex:Book ;
    ex:bookTopic ex:Bio ;
    ex:storedOn ex:S1 .

ex:S1 a ex:Shelf ;
    ex:capacity 1 .

ex:Bio a ex:Topic .
```

#### Rule 5 valid
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:B1 a ex:Book ;
    ex:bookTopic ex:Bio ;
    ex:bookSize ex:Large ;
    ex:storedOn ex:S1 .

ex:S1 a ex:Shelf ;
    ex:capacity 1 ;
    ex:shelfSize ex:Oversized .

ex:Bio a ex:Topic .
```

#### Rule 5 invalid
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:B1 a ex:Book ;
    ex:bookTopic ex:Bio ;
    ex:bookSize ex:Large ;
    ex:storedOn ex:S1 .

ex:S1 a ex:Shelf ;
    ex:capacity 1 ;
    ex:shelfSize ex:Normal .

ex:Bio a ex:Topic .
```

#### Rule 6 valid
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:B1 a ex:Book ;
    ex:bookTopic ex:Bio ;
    ex:isRare true ;
    ex:storedOn ex:S1 .

ex:S1 a ex:Shelf ;
    ex:capacity 1 ;
    ex:collection ex:Special .

ex:Bio a ex:Topic .
```

#### Rule 6 invalid
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:B1 a ex:Book ;
    ex:bookTopic ex:Bio ;
    ex:isRare true ;
    ex:storedOn ex:S1 .

ex:S1 a ex:Shelf ;
    ex:capacity 1 ;
    ex:collection ex:General .

ex:Bio a ex:Topic .
```

#### Rule 7 valid
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:B1 a ex:Book ;
    ex:bookTopic ex:Bio ;
    ex:series ex:Ser1 ;
    ex:storedOn ex:S1 .

ex:B2 a ex:Book ;
    ex:bookTopic ex:Bio ;
    ex:series ex:Ser1 ;
    ex:storedOn ex:S1 .

ex:S1 a ex:Shelf ;
    ex:capacity 2 .

ex:Bio a ex:Topic .
ex:Ser1 a ex:Series .
```

#### Rule 7 invalid
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:B1 a ex:Book ;
    ex:bookTopic ex:Bio ;
    ex:series ex:Ser1 ;
    ex:storedOn ex:S1 .

ex:B2 a ex:Book ;
    ex:bookTopic ex:Bio ;
    ex:series ex:Ser1 ;
    ex:storedOn ex:S2 .

ex:S1 a ex:Shelf ;
    ex:capacity 1 .
ex:S2 a ex:Shelf ;
    ex:capacity 1 .

ex:Bio a ex:Topic .
ex:Ser1 a ex:Series .
```

#### Rule 9 valid
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:B1 a ex:Book ;
    ex:bookTopic ex:Bio ;
    ex:storedOn ex:S1 .

ex:S1 a ex:Shelf ;
    ex:capacity 1 .

ex:Bio a ex:Topic .
ex:Gen a ex:Topic ;
    ex:ParentTopic ex:Bio .
```

#### Rule 9 invalid
```turtle
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:B1 a ex:Book ;
    ex:bookTopic ex:Bio ;
    ex:storedOn ex:S1 .

ex:S1 a ex:Shelf ;
    ex:capacity 1 .

ex:Bio a ex:Topic .
ex:Gen a ex:Topic ;
    ex:ParentTopic ex:B1 .
```
