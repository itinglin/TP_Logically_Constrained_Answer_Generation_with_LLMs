#### Rule 1 valid
```turtle
@prefix lib: <http://example.org/library#> .
@prefix ex: <http://example.org/test#> .

ex:B1 a lib:Book ;
    lib:bookTopic ex:T1 ;
    lib:storedOn ex:S1 .

ex:S1 a lib:Shelf ;
    lib:capacity 1 .

ex:T1 a lib:Topic .
```

#### Rule 1 invalid
```turtle
@prefix lib: <http://example.org/library#> .
@prefix ex: <http://example.org/test#> .

ex:B1 a lib:Book ;
    lib:bookTopic ex:T1 ;
    lib:bookTopic ex:T2 ;
    lib:storedOn ex:S1 .

ex:S1 a lib:Shelf ;
    lib:capacity 1 .

ex:T1 a lib:Topic .
ex:T2 a lib:Topic .
```

#### Rule 2 valid
```turtle
@prefix lib: <http://example.org/library#> .
@prefix ex: <http://example.org/test#> .

ex:B1 a lib:Book ;
    lib:bookTopic ex:T1 ;
    lib:storedOn ex:S1 .

ex:S1 a lib:Shelf ;
    lib:capacity 1 .

ex:T1 a lib:Topic .
```

#### Rule 2 invalid
```turtle
@prefix lib: <http://example.org/library#> .
@prefix ex: <http://example.org/test#> .

ex:B1 a lib:Book ;
    lib:bookTopic ex:T1 ;
    lib:storedOn ex:S1 ;
    lib:storedOn ex:S2 .

ex:S1 a lib:Shelf ;
    lib:capacity 1 .

ex:S2 a lib:Shelf ;
    lib:capacity 1 .

ex:T1 a lib:Topic .
```

#### Rule 3 valid
```turtle
@prefix lib: <http://example.org/library#> .
@prefix ex: <http://example.org/test#> .

ex:B1 a lib:Book ;
    lib:bookTopic ex:T1 ;
    lib:storedOn ex:S1 .

ex:B2 a lib:Book ;
    lib:bookTopic ex:T2 ;
    lib:storedOn ex:S1 .

ex:S1 a lib:Shelf ;
    lib:capacity 2 .

ex:T1 a lib:Topic .
ex:T2 a lib:Topic ;
    lib:parentTopic ex:T1 .
```

#### Rule 3 invalid
```turtle
@prefix lib: <http://example.org/library#> .
@prefix ex: <http://example.org/test#> .

ex:B1 a lib:Book ;
    lib:bookTopic ex:T1 ;
    lib:storedOn ex:S1 .

ex:B2 a lib:Book ;
    lib:bookTopic ex:T3 ;
    lib:storedOn ex:S1 .

ex:S1 a lib:Shelf ;
    lib:capacity 2 .

ex:T1 a lib:Topic .
ex:T3 a lib:Topic .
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

ex:S1 a lib:Shelf ;
    lib:capacity 2 .

ex:T1 a lib:Topic .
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

ex:B3 a lib:Book ;
    lib:bookTopic ex:T1 ;
    lib:storedOn ex:S1 .

ex:S1 a lib:Shelf ;
    lib:capacity 2 .

ex:T1 a lib:Topic .
```

#### Rule 5 valid
```turtle
@prefix lib: <http://example.org/library#> .
@prefix ex: <http://example.org/test#> .

ex:B1 a lib:Book ;
    lib:bookTopic ex:T1 ;
    lib:storedOn ex:S1 ;
    lib:bookSize lib:Large .

ex:S1 a lib:Shelf ;
    lib:capacity 1 ;
    lib:shelfSize lib:Oversized .

ex:T1 a lib:Topic .
```

#### Rule 5 invalid
```turtle
@prefix lib: <http://example.org/library#> .
@prefix ex: <http://example.org/test#> .

ex:B1 a lib:Book ;
    lib:bookTopic ex:T1 ;
    lib:storedOn ex:S1 ;
    lib:bookSize lib:Large .

ex:S1 a lib:Shelf ;
    lib:capacity 1 ;
    lib:shelfSize lib:Normal .

ex:T1 a lib:Topic .
```

#### Rule 6 valid
```turtle
@prefix lib: <http://example.org/library#> .
@prefix ex: <http://example.org/test#> .

ex:B1 a lib:Book ;
    lib:bookTopic ex:T1 ;
    lib:storedOn ex:S1 ;
    lib:isRare true .

ex:S1 a lib:Shelf ;
    lib:capacity 1 ;
    lib:collection lib:Special .

ex:T1 a lib:Topic .
```

#### Rule 6 invalid
```turtle
@prefix lib: <http://example.org/library#> .
@prefix ex: <http://example.org/test#> .

ex:B1 a lib:Book ;
    lib:bookTopic ex:T1 ;
    lib:storedOn ex:S1 ;
    lib:isRare true .

ex:S1 a lib:Shelf ;
    lib:capacity 1 ;
    lib:collection lib:General .

ex:T1 a lib:Topic .
```

#### Rule 7 valid
```turtle
@prefix lib: <http://example.org/library#> .
@prefix ex: <http://example.org/test#> .

ex:B1 a lib:Book ;
    lib:bookTopic ex:T1 ;
    lib:storedOn ex:S1 ;
    lib:series ex:Ser1 .

ex:B2 a lib:Book ;
    lib:bookTopic ex:T1 ;
    lib:storedOn ex:S1 ;
    lib:series ex:Ser1 .

ex:S1 a lib:Shelf ;
    lib:capacity 2 .

ex:T1 a lib:Topic .
ex:Ser1 a lib:Series .
```

#### Rule 7 invalid
```turtle
@prefix lib: <http://example.org/library#> .
@prefix ex: <http://example.org/test#> .

ex:B1 a lib:Book ;
    lib:bookTopic ex:T1 ;
    lib:storedOn ex:S1 ;
    lib:series ex:Ser1 .

ex:B2 a lib:Book ;
    lib:bookTopic ex:T1 ;
    lib:storedOn ex:S2 ;
    lib:series ex:Ser1 .

ex:S1 a lib:Shelf ;
    lib:capacity 1 .

ex:S2 a lib:Shelf ;
    lib:capacity 1 .

ex:T1 a lib:Topic .
ex:Ser1 a lib:Series .
```

#### Rule 9 valid
```turtle
@prefix lib: <http://example.org/library#> .
@prefix ex: <http://example.org/test#> .

ex:B1 a lib:Book ;
    lib:bookTopic ex:T1 ;
    lib:storedOn ex:S1 .

ex:B2 a lib:Book ;
    lib:bookTopic ex:T2 ;
    lib:storedOn ex:S1 .

ex:S1 a lib:Shelf ;
    lib:capacity 2 .

ex:T1 a lib:Topic .
ex:T2 a lib:Topic ;
    lib:parentTopic ex:T1 .
```

#### Rule 9 invalid
```turtle
@prefix lib: <http://example.org/library#> .
@prefix ex: <http://example.org/test#> .

ex:B1 a lib:Book ;
    lib:bookTopic ex:T1 ;
    lib:storedOn ex:S1 .

ex:B2 a lib:Book ;
    lib:bookTopic ex:T3 ;
    lib:storedOn ex:S1 .

ex:S1 a lib:Shelf ;
    lib:capacity 2 .

ex:T1 a lib:Topic .
ex:T3 a lib:Topic .
```
