### EXAMPLES

#### Rule 1 valid
```turtle
@prefix : <http://example.org/answer#> .
@prefix bs: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .

:book1 a bs:Book ;
    bs:bookTopic :biology ;
    bs:storedOn :shelf1 .

:shelf1 a bs:Shelf ;
    bs:capacity 1 .

:biology a bs:Topic .
```

#### Rule 1 invalid (no topic)
```turtle
@prefix : <http://example.org/answer#> .
@prefix bs: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .

:book1 a bs:Book ;
    bs:storedOn :shelf1 .

:shelf1 a bs:Shelf ;
    bs:capacity 1 .
```

#### Rule 1 invalid (two topics)
```turtle
@prefix : <http://example.org/answer#> .
@prefix bs: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .

:book1 a bs:Book ;
    bs:bookTopic :biology ;
    bs:bookTopic :chemistry ;
    bs:storedOn :shelf1 .

:shelf1 a bs:Shelf ;
    bs:capacity 1 .

:biology a bs:Topic .
:chemistry a bs:Topic .
```

#### Rule 2 valid
```turtle
@prefix : <http://example.org/answer#> .
@prefix bs: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .

:book1 a bs:Book ;
    bs:bookTopic :biology ;
    bs:storedOn :shelf1 .

:shelf1 a bs:Shelf ;
    bs:capacity 1 .

:biology a bs:Topic .
```

#### Rule 2 invalid (no shelf)
```turtle
@prefix : <http://example.org/answer#> .
@prefix bs: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .

:book1 a bs:Book ;
    bs:bookTopic :biology .

:shelf1 a bs:Shelf ;
    bs:capacity 1 .

:biology a bs:Topic .
```

#### Rule 2 invalid (two shelves)
```turtle
@prefix : <http://example.org/answer#> .
@prefix bs: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .

:book1 a bs:Book ;
    bs:bookTopic :biology ;
    bs:storedOn :shelf1 ;
    bs:storedOn :shelf2 .

:shelf1 a bs:Shelf ;
    bs:capacity 1 .

:shelf2 a bs:Shelf ;
    bs:capacity 1 .

:biology a bs:Topic .
```

#### Rule 3 valid
```turtle
@prefix : <http://example.org/answer#> .
@prefix bs: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .

:book1 a bs:Book ;
    bs:bookTopic :molbio ;
    bs:storedOn :shelf1 .

:book2 a bs:Book ;
    bs:bookTopic :biology ;
    bs:storedOn :shelf1 .

:shelf1 a bs:Shelf ;
    bs:capacity 2 .

:biology a bs:Topic .
:molbio a bs:Topic ;
    bs:ParentTopic :biology .
```

#### Rule 3 invalid
```turtle
@prefix : <http://example.org/answer#> .
@prefix bs: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .

:book1 a bs:Book ;
    bs:bookTopic :biology ;
    bs:storedOn :shelf1 .

:book2 a bs:Book ;
    bs:bookTopic :chemistry ;
    bs:storedOn :shelf1 .

:shelf1 a bs:Shelf ;
    bs:capacity 2 .

:biology a bs:Topic .
:chemistry a bs:Topic .
```

#### Rule 4 valid
```turtle
@prefix : <http://example.org/answer#> .
@prefix bs: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .

:book1 a bs:Book ;
    bs:bookTopic :biology ;
    bs:storedOn :shelf1 .

:book2 a bs:Book ;
    bs:bookTopic :biology ;
    bs:storedOn :shelf1 .

:shelf1 a bs:Shelf ;
    bs:capacity 2 .

:biology a bs:Topic .
```

#### Rule 4 invalid
```turtle
@prefix : <http://example.org/answer#> .
@prefix bs: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .

:book1 a bs:Book ;
    bs:bookTopic :biology ;
    bs:storedOn :shelf1 .

:book2 a bs:Book ;
    bs:bookTopic :biology ;
    bs:storedOn :shelf1 .

:book3 a bs:Book ;
    bs:bookTopic :biology ;
    bs:storedOn :shelf1 .

:shelf1 a bs:Shelf ;
    bs:capacity 2 .

:biology a bs:Topic .
```

#### Rule 5 valid
```turtle
@prefix : <http://example.org/answer#> .
@prefix bs: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .

:book1 a bs:Book ;
    bs:bookTopic :biology ;
    bs:storedOn :shelf1 ;
    bs:bookSize bs:Large .

:shelf1 a bs:Shelf ;
    bs:capacity 1 ;
    bs:shelfSize bs:Oversized .

:biology a bs:Topic .
```

#### Rule 5 invalid
```turtle
@prefix : <http://example.org/answer#> .
@prefix bs: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .

:book1 a bs:Book ;
    bs:bookTopic :biology ;
    bs:storedOn :shelf1 ;
    bs:bookSize bs:Large .

:shelf1 a bs:Shelf ;
    bs:capacity 1 ;
    bs:shelfSize bs:Normal .

:biology a bs:Topic .
```

#### Rule 5 valid (value left out)
```turtle
@prefix : <http://example.org/answer#> .
@prefix bs: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .

:book1 a bs:Book ;
    bs:bookTopic :biology ;
    bs:storedOn :shelf1 .

:shelf1 a bs:Shelf ;
    bs:capacity 1 .

:biology a bs:Topic .
```

#### Rule 5 invalid (value left out)
```turtle
@prefix : <http://example.org/answer#> .
@prefix bs: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .

:book1 a bs:Book ;
    bs:bookTopic :biology ;
    bs:storedOn :shelf1 ;
    bs:bookSize bs:Large .

:shelf1 a bs:Shelf ;
    bs:capacity 1 .

:biology a bs:Topic .
```

#### Rule 6 valid
```turtle
@prefix : <http://example.org/answer#> .
@prefix bs: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .

:book1 a bs:Book ;
    bs:bookTopic :biology ;
    bs:storedOn :shelf1 ;
    bs:isRare true .

:shelf1 a bs:Shelf ;
    bs:capacity 1 ;
    bs:collection bs:Special .

:biology a bs:Topic .
```

#### Rule 6 invalid
```turtle
@prefix : <http://example.org/answer#> .
@prefix bs: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .

:book1 a bs:Book ;
    bs:bookTopic :biology ;
    bs:storedOn :shelf1 ;
    bs:isRare true .

:shelf1 a bs:Shelf ;
    bs:capacity 1 ;
    bs:collection bs:General .

:biology a bs:Topic .
```

#### Rule 6 valid (value left out)
```turtle
@prefix : <http://example.org/answer#> .
@prefix bs: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .

:book1 a bs:Book ;
    bs:bookTopic :biology ;
    bs:storedOn :shelf1 .

:shelf1 a bs:Shelf ;
    bs:capacity 1 .

:biology a bs:Topic .
```

#### Rule 6 invalid (value left out)
```turtle
@prefix : <http://example.org/answer#> .
@prefix bs: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .

:book1 a bs:Book ;
    bs:bookTopic :biology ;
    bs:storedOn :shelf1 ;
    bs:isRare true .

:shelf1 a bs:Shelf ;
    bs:capacity 1 .

:biology a bs:Topic .
```

#### Rule 7 valid
```turtle
@prefix : <http://example.org/answer#> .
@prefix bs: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .

:book1 a bs:Book ;
    bs:bookTopic :biology ;
    bs:storedOn :shelf1 ;
    bs:series :seriesA .

:book2 a bs:Book ;
    bs:bookTopic :biology ;
    bs:storedOn :shelf1 ;
    bs:series :seriesA .

:shelf1 a bs:Shelf ;
    bs:capacity 2 .

:biology a bs:Topic .
:seriesA a bs:Series .
```

#### Rule 7 invalid (clause 1)
```turtle
@prefix : <http://example.org/answer#> .
@prefix bs: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .

:book1 a bs:Book ;
    bs:bookTopic :biology ;
    bs:storedOn :shelf1 ;
    bs:series :seriesA .

:book2 a bs:Book ;
    bs:bookTopic :biology ;
    bs:storedOn :shelf2 ;
    bs:series :seriesA .

:shelf1 a bs:Shelf ;
    bs:capacity 1 .

:shelf2 a bs:Shelf ;
    bs:capacity 1 .

:biology a bs:Topic .
:seriesA a bs:Series .
```

#### Rule 7 invalid (clause 2)
```turtle
@prefix : <http://example.org/answer#> .
@prefix bs: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .

:book1 a bs:Book ;
    bs:bookTopic :biology ;
    bs:storedOn :shelf1 ;
    bs:series :seriesA .

:book2 a bs:Book ;
    bs:bookTopic :biology ;
    bs:storedOn :shelf1 .

:shelf1 a bs:Shelf ;
    bs:capacity 2 .

:biology a bs:Topic .
:seriesA a bs:Series .
```