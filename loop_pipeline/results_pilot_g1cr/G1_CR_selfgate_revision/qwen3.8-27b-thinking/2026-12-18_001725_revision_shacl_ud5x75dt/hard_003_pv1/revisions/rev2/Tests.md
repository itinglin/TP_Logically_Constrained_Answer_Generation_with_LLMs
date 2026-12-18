#### Rule 1 valid
```turtle
@prefix bs: <http://example.org/bookshelf#> .
@prefix ex: <http://example.org/test/r1v#> .

ex:B1 a bs:Book ;
    bs:bookTopic ex:T1 ;
    bs:storedOn ex:S1 .

ex:T1 a bs:Topic .

ex:S1 a bs:Shelf ;
    bs:capacity 5 .
```

#### Rule 1 invalid
```turtle
@prefix bs: <http://example.org/bookshelf#> .
@prefix ex: <http://example.org/test/r1i#> .

ex:B1 a bs:Book ;
    bs:bookTopic ex:T1 ;
    bs:bookTopic ex:T2 ;
    bs:storedOn ex:S1 .

ex:T1 a bs:Topic .
ex:T2 a bs:Topic .

ex:S1 a bs:Shelf ;
    bs:capacity 5 .
```

#### Rule 2 valid
```turtle
@prefix bs: <http://example.org/bookshelf#> .
@prefix ex: <http://example.org/test/r2v#> .

ex:B1 a bs:Book ;
    bs:bookTopic ex:T1 ;
    bs:storedOn ex:S1 .

ex:T1 a bs:Topic .

ex:S1 a bs:Shelf ;
    bs:capacity 5 .
```

#### Rule 2 invalid
```turtle
@prefix bs: <http://example.org/bookshelf#> .
@prefix ex: <http://example.org/test/r2i#> .

ex:B1 a bs:Book ;
    bs:bookTopic ex:T1 ;
    bs:storedOn ex:S1 ;
    bs:storedOn ex:S2 .

ex:T1 a bs:Topic .

ex:S1 a bs:Shelf ;
    bs:capacity 5 .

ex:S2 a bs:Shelf ;
    bs:capacity 5 .
```

#### Rule 3 valid
```turtle
@prefix bs: <http://example.org/bookshelf#> .
@prefix ex: <http://example.org/test/r3v#> .

ex:B1 a bs:Book ;
    bs:bookTopic ex:MolBio ;
    bs:storedOn ex:S1 .

ex:B2 a bs:Book ;
    bs:bookTopic ex:Genetics ;
    bs:storedOn ex:S1 .

ex:MolBio a bs:Topic ;
    bs:hasParent ex:Biology .

ex:Genetics a bs:Topic ;
    bs:hasParent ex:Biology .

ex:Biology a bs:Topic .

ex:S1 a bs:Shelf ;
    bs:capacity 5 .
```

#### Rule 3 invalid
```turtle
@prefix bs: <http://example.org/bookshelf#> .
@prefix ex: <http://example.org/test/r3i#> .

ex:B1 a bs:Book ;
    bs:bookTopic ex:MolBio ;
    bs:storedOn ex:S1 .

ex:B2 a bs:Book ;
    bs:bookTopic ex:Mechanics ;
    bs:storedOn ex:S1 .

ex:MolBio a bs:Topic ;
    bs:hasParent ex:Biology .

ex:Mechanics a bs:Topic ;
    bs:hasParent ex:Physics .

ex:Biology a bs:Topic .
ex:Physics a bs:Topic .

ex:S1 a bs:Shelf ;
    bs:capacity 5 .
```

#### Rule 4 valid
```turtle
@prefix bs: <http://example.org/bookshelf#> .
@prefix ex: <http://example.org/test/r4v#> .

ex:B1 a bs:Book ;
    bs:bookTopic ex:T1 ;
    bs:storedOn ex:S1 .

ex:B2 a bs:Book ;
    bs:bookTopic ex:T1 ;
    bs:storedOn ex:S1 .

ex:T1 a bs:Topic .

ex:S1 a bs:Shelf ;
    bs:capacity 3 .
```

#### Rule 4 invalid
```turtle
@prefix bs: <http://example.org/bookshelf#> .
@prefix ex: <http://example.org/test/r4i#> .

ex:B1 a bs:Book ;
    bs:bookTopic ex:T1 ;
    bs:storedOn ex:S1 .

ex:B2 a bs:Book ;
    bs:bookTopic ex:T1 ;
    bs:storedOn ex:S1 .

ex:B3 a bs:Book ;
    bs:bookTopic ex:T1 ;
    bs:storedOn ex:S1 .

ex:T1 a bs:Topic .

ex:S1 a bs:Shelf ;
    bs:capacity 2 .
```

#### Rule 5 valid
```turtle
@prefix bs: <http://example.org/bookshelf#> .
@prefix ex: <http://example.org/test/r5v#> .

ex:B1 a bs:Book ;
    bs:bookTopic ex:T1 ;
    bs:storedOn ex:S1 .

ex:B2 a bs:Book ;
    bs:bookTopic ex:T1 ;
    bs:bookSize bs:Normal ;
    bs:storedOn ex:S1 .

ex:T1 a bs:Topic .

ex:S1 a bs:Shelf ;
    bs:capacity 5 ;
    bs:shelfSize bs:Normal .
```

#### Rule 5 invalid
```turtle
@prefix bs: <http://example.org/bookshelf#> .
@prefix ex: <http://example.org/test/r5i#> .

ex:B1 a bs:Book ;
    bs:bookTopic ex:T1 ;
    bs:bookSize bs:Large ;
    bs:storedOn ex:S1 .

ex:T1 a bs:Topic .

ex:S1 a bs:Shelf ;
    bs:capacity 5 ;
    bs:shelfSize bs:Normal .
```

#### Rule 6 valid
```turtle
@prefix bs: <http://example.org/bookshelf#> .
@prefix ex: <http://example.org/test/r6v#> .

ex:B1 a bs:Book ;
    bs:bookTopic ex:T1 ;
    bs:isRare true ;
    bs:storedOn ex:S1 .

ex:T1 a bs:Topic .

ex:S1 a bs:Shelf ;
    bs:capacity 5 ;
    bs:collection bs:Special .
```

#### Rule 6 invalid
```turtle
@prefix bs: <http://example.org/bookshelf#> .
@prefix ex: <http://example.org/test/r6i#> .

ex:B1 a bs:Book ;
    bs:bookTopic ex:T1 ;
    bs:isRare true ;
    bs:storedOn ex:S1 .

ex:T1 a bs:Topic .

ex:S1 a bs:Shelf ;
    bs:capacity 5 ;
    bs:collection bs:General .
```

#### Rule 7 valid
```turtle
@prefix bs: <http://example.org/bookshelf#> .
@prefix ex: <http://example.org/test/r7v#> .

ex:B1 a bs:Book ;
    bs:bookTopic ex:T1 ;
    bs:series ex:Ser1 ;
    bs:storedOn ex:S1 .

ex:B2 a bs:Book ;
    bs:bookTopic ex:T1 ;
    bs:series ex:Ser1 ;
    bs:storedOn ex:S1 .

ex:T1 a bs:Topic .
ex:Ser1 a bs:Series .

ex:S1 a bs:Shelf ;
    bs:capacity 5 .
```

#### Rule 7 invalid
```turtle
@prefix bs: <http://example.org/bookshelf#> .
@prefix ex: <http://example.org/test/r7i#> .

ex:B1 a bs:Book ;
    bs:bookTopic ex:T1 ;
    bs:series ex:Ser1 ;
    bs:storedOn ex:S1 .

ex:B2 a bs:Book ;
    bs:bookTopic ex:T1 ;
    bs:series ex:Ser1 ;
    bs:storedOn ex:S2 .

ex:T1 a bs:Topic .
ex:Ser1 a bs:Series .

ex:S1 a bs:Shelf ;
    bs:capacity 5 .

ex:S2 a bs:Shelf ;
    bs:capacity 5 .
```

#### Rule 9 valid
```turtle
@prefix bs: <http://example.org/bookshelf#> .
@prefix ex: <http://example.org/test/r9v#> .

ex:B1 a bs:Book ;
    bs:bookTopic ex:MolBio ;
    bs:storedOn ex:S1 .

ex:MolBio a bs:Topic ;
    bs:hasParent ex:Biology .

ex:Biology a bs:Topic .

ex:S1 a bs:Shelf ;
    bs:capacity 5 .
```

#### Rule 9 invalid
```turtle
@prefix bs: <http://example.org/bookshelf#> .
@prefix ex: <http://example.org/test/r9i#> .

ex:B1 a bs:Book ;
    bs:bookTopic ex:T1 ;
    bs:storedOn ex:S1 .

ex:T1 a bs:Topic ;
    bs:hasParent ex:T2 .

ex:T2 a bs:Topic ;
    bs:hasParent ex:T1 .

ex:S1 a bs:Shelf ;
    bs:capacity 5 .
```
