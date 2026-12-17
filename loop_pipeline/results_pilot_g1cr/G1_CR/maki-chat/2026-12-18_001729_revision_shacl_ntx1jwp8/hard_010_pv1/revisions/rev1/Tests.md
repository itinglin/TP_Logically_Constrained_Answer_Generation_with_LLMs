#### Rule 1 valid
```turtle
@prefix lib: <http://example.org/library#> .
@prefix ex: <http://example.org/test#> .

ex:B1 a lib:Book ;
    lib:bookTopic ex:T1 ;
    lib:storedOn ex:S1 .

ex:T1 a lib:Topic .
ex:S1 a lib:Shelf ;
    lib:capacity 1 .
```

#### Rule 1 invalid
```turtle
@prefix lib: <http://example.org/library#> .
@prefix ex: <http://example.org/test#> .

ex:B1 a lib:Book ;
    lib:bookTopic ex:T1 , ex:T2 ;
    lib:storedOn ex:S1 .

ex:T1 a lib:Topic .
ex:T2 a lib:Topic .
ex:S1 a lib:Shelf ;
    lib:capacity 1 .
```

#### Rule 2 valid
```turtle
@prefix lib: <http://example.org/library#> .
@prefix ex: <http://example.org/test#> .

ex:B1 a lib:Book ;
    lib:bookTopic ex:T1 ;
    lib:storedOn ex:S1 .

ex:T1 a lib:Topic .
ex:S1 a lib:Shelf ;
    lib:capacity 1 .
```

#### Rule 2 invalid
```turtle
@prefix lib: <http://example.org/library#> .
@prefix ex: <http://example.org/test#> .

ex:B1 a lib:Book ;
    lib:bookTopic ex:T1 ;
    lib:storedOn ex:S1 , ex:S2 .

ex:T1 a lib:Topic .
ex:S1 a lib:Shelf ;
    lib:capacity 1 .
ex:S2 a lib:Shelf ;
    lib:capacity 1 .
```

#### Rule 3 valid
```turtle
@prefix lib: <http://example.org/library#> .
@prefix ex: <http://example.org/test#> .

ex:B1 a lib:Book ;
    lib:bookTopic ex:Biology ;
    lib:storedOn ex:S1 .

ex:B2 a lib:Book ;
    lib:bookTopic ex:Genetics ;
    lib:storedOn ex:S1 .

ex:Biology a lib:Topic .
ex:Genetics a lib:Topic ;
    lib:parentTopic ex:Biology .

ex:S1 a lib:Shelf ;
    lib:capacity 2 .
```

#### Rule 3 invalid
```turtle
@prefix lib: <http://example.org/library#> .
@prefix ex: <http://example.org/test#> .

ex:B1 a lib:Book ;
    lib:bookTopic ex:Biology ;
    lib:storedOn ex:S1 .

ex:B2 a lib:Book ;
    lib:bookTopic ex:Physics ;
    lib:storedOn ex:S1 .

ex:Biology a lib:Topic .
ex:Physics a lib:Topic .

ex:S1 a lib:Shelf ;
    lib:capacity 2 .
```

#### Rule 4 valid
```turtle
@prefix lib: <http://example.org/library#> .
@prefix ex: <http://example.org/test#> .

ex:B1 a lib:Book ;
    lib:bookTopic ex:T1 ;
    lib:storedOn ex:S1 .

ex:B2 a lib:Book ;
    lib:bookTopic ex:T1 ;
    lib:storedOn ex:S1 .

ex:T1 a lib:Topic .
ex:S1 a lib:Shelf ;
    lib:capacity 2 .
```

#### Rule 4 invalid
```turtle
@prefix lib: <http://example.org/library#> .
@prefix ex: <http://example.org/test#> .

ex:B1 a lib:Book ;
    lib:bookTopic ex:T1 ;
    lib:storedOn ex:S1 .

ex:B2 a lib:Book ;
    lib:bookTopic ex:T1 ;
    lib:storedOn ex:S1 .

ex:T1 a lib:Topic .
ex:S1 a lib:Shelf ;
    lib:capacity 1 .
```

#### Rule 5 valid
```turtle
@prefix lib: <http://example.org/library#> .
@prefix ex: <http://example.org/test#> .

ex:B1 a lib:Book ;
    lib:bookTopic ex:T1 ;
    lib:bookSize lib:Large ;
    lib:storedOn ex:S1 .

ex:T1 a lib:Topic .
ex:S1 a lib:Shelf ;
    lib:capacity 1 ;
    lib:shelfSize lib:Oversized .
```

#### Rule 5 invalid
```turtle
@prefix lib: <http://example.org/library#> .
@prefix ex: <http://example.org/test#> .

ex:B1 a lib:Book ;
    lib:bookTopic ex:T1 ;
    lib:bookSize lib:Large ;
    lib:storedOn ex:S1 .

ex:T1 a lib:Topic .
ex:S1 a lib:Shelf ;
    lib:capacity 1 ;
    lib:shelfSize lib:Normal .
```

#### Rule 6 valid
```turtle
@prefix lib: <http://example.org/library#> .
@prefix ex: <http://example.org/test#> .

ex:B1 a lib:Book ;
    lib:bookTopic ex:T1 ;
    lib:isRare true ;
    lib:storedOn ex:S1 .

ex:T1 a lib:Topic .
ex:S1 a lib:Shelf ;
    lib:capacity 1 ;
    lib:collection lib:Special .
```

#### Rule 6 invalid
```turtle
@prefix lib: <http://example.org/library#> .
@prefix ex: <http://example.org/test#> .

ex:B1 a lib:Book ;
    lib:bookTopic ex:T1 ;
    lib:isRare true ;
    lib:storedOn ex:S1 .

ex:T1 a lib:Topic .
ex:S1 a lib:Shelf ;
    lib:capacity 1 ;
    lib:collection lib:General .
```

#### Rule 7 valid
```turtle
@prefix lib: <http://example.org/library#> .
@prefix ex: <http://example.org/test#> .

ex:B1 a lib:Book ;
    lib:bookTopic ex:T1 ;
    lib:series ex:Ser1 ;
    lib:storedOn ex:S1 .

ex:B2 a lib:Book ;
    lib:bookTopic ex:T1 ;
    lib:series ex:Ser1 ;
    lib:storedOn ex:S1 .

ex:T1 a lib:Topic .
ex:Ser1 a lib:Series .
ex:S1 a lib:Shelf ;
    lib:capacity 2 .
```

#### Rule 7 invalid
```turtle
@prefix lib: <http://example.org/library#> .
@prefix ex: <http://example.org/test#> .

ex:B1 a lib:Book ;
    lib:bookTopic ex:T1 ;
    lib:series ex:Ser1 ;
    lib:storedOn ex:S1 .

ex:B2 a lib:Book ;
    lib:bookTopic ex:T1 ;
    lib:series ex:Ser1 ;
    lib:storedOn ex:S2 .

ex:T1 a lib:Topic .
ex:Ser1 a lib:Series .
ex:S1 a lib:Shelf ;
    lib:capacity 1 .
ex:S2 a lib:Shelf ;
    lib:capacity 1 .
```

#### Rule 9 valid
```turtle
@prefix lib: <http://example.org/library#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix ex: <http://example.org/test#> .

ex:B1 a lib:Book ;
    lib:bookTopic ex:Genetics ;
    lib:storedOn ex:S1 .

ex:Genetics a lib:Topic ;
    rdfs:label "Genetics" ;
    lib:parentTopic ex:Biology .

ex:Biology a lib:Topic ;
    rdfs:label "Biology" .

ex:S1 a lib:Shelf ;
    lib:capacity 1 .
```

#### Rule 9 invalid
```turtle
@prefix lib: <http://example.org/library#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix ex: <http://example.org/test#> .

ex:B1 a lib:Book ;
    lib:bookTopic ex:Genetics ;
    lib:storedOn ex:S1 .

ex:Genetics a lib:Topic ;
    rdfs:label "Genetics" ;
    lib:parentTopic ex:Physics .

ex:Physics a lib:Topic ;
    rdfs:label "Physics" .

ex:S1 a lib:Shelf ;
    lib:capacity 1 .
```
