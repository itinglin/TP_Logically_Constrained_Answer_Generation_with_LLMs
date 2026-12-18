#### Rule 1 valid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix bs: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .

:book1 a bs:Book ;
    bs:bookTopic :topic1 ;
    bs:storedOn :shelf1 .

:topic1 a bs:Topic .

:shelf1 a bs:Shelf ;
    bs:capacity 1 .
```

#### Rule 1 invalid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix bs: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .

:book1 a bs:Book ;
    bs:bookTopic :topic1 ;
    bs:bookTopic :topic2 ;
    bs:storedOn :shelf1 .

:topic1 a bs:Topic .
:topic2 a bs:Topic .

:shelf1 a bs:Shelf ;
    bs:capacity 1 .
```

#### Rule 2 valid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix bs: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .

:book1 a bs:Book ;
    bs:bookTopic :topic1 ;
    bs:storedOn :shelf1 .

:topic1 a bs:Topic .

:shelf1 a bs:Shelf ;
    bs:capacity 1 .
```

#### Rule 2 invalid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix bs: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .

:book1 a bs:Book ;
    bs:bookTopic :topic1 ;
    bs:storedOn :shelf1 ;
    bs:storedOn :shelf2 .

:topic1 a bs:Topic .

:shelf1 a bs:Shelf ;
    bs:capacity 1 .

:shelf2 a bs:Shelf ;
    bs:capacity 1 .
```

#### Rule 3 valid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix bs: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .

:book1 a bs:Book ;
    bs:bookTopic :topic1 ;
    bs:storedOn :shelf1 .

:book2 a bs:Book ;
    bs:bookTopic :topic2 ;
    bs:storedOn :shelf1 .

:topic1 a bs:Topic ;
    bs:hasParent :parent .

:topic2 a bs:Topic ;
    bs:hasParent :parent .

:parent a bs:Topic .

:shelf1 a bs:Shelf ;
    bs:capacity 2 .
```

#### Rule 3 invalid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix bs: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .

:book1 a bs:Book ;
    bs:bookTopic :topic1 ;
    bs:storedOn :shelf1 .

:book2 a bs:Book ;
    bs:bookTopic :topic2 ;
    bs:storedOn :shelf1 .

:topic1 a bs:Topic ;
    bs:hasParent :parent1 .

:topic2 a bs:Topic ;
    bs:hasParent :parent2 .

:parent1 a bs:Topic .
:parent2 a bs:Topic .

:shelf1 a bs:Shelf ;
    bs:capacity 2 .
```

#### Rule 4 valid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix bs: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .

:book1 a bs:Book ;
    bs:bookTopic :topic1 ;
    bs:storedOn :shelf1 .

:book2 a bs:Book ;
    bs:bookTopic :topic1 ;
    bs:storedOn :shelf1 .

:topic1 a bs:Topic .

:shelf1 a bs:Shelf ;
    bs:capacity 2 .
```

#### Rule 4 invalid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix bs: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .

:book1 a bs:Book ;
    bs:bookTopic :topic1 ;
    bs:storedOn :shelf1 .

:book2 a bs:Book ;
    bs:bookTopic :topic1 ;
    bs:storedOn :shelf1 .

:topic1 a bs:Topic .

:shelf1 a bs:Shelf ;
    bs:capacity 1 .
```

#### Rule 5 valid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix bs: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .

:book1 a bs:Book ;
    bs:bookTopic :topic1 ;
    bs:bookSize bs:LargeBook ;
    bs:storedOn :shelf1 .

:topic1 a bs:Topic .

:shelf1 a bs:Shelf ;
    bs:capacity 1 ;
    bs:shelfSize bs:OversizedShelf .
```

#### Rule 5 invalid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix bs: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .

:book1 a bs:Book ;
    bs:bookTopic :topic1 ;
    bs:bookSize bs:LargeBook ;
    bs:storedOn :shelf1 .

:topic1 a bs:Topic .

:shelf1 a bs:Shelf ;
    bs:capacity 1 ;
    bs:shelfSize bs:NormalShelf .
```

#### Rule 6 valid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix bs: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .

:book1 a bs:Book ;
    bs:bookTopic :topic1 ;
    bs:isRare true ;
    bs:storedOn :shelf1 .

:topic1 a bs:Topic .

:shelf1 a bs:Shelf ;
    bs:capacity 1 ;
    bs:collection bs:Special .
```

#### Rule 6 invalid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix bs: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .

:book1 a bs:Book ;
    bs:bookTopic :topic1 ;
    bs:isRare true ;
    bs:storedOn :shelf1 .

:topic1 a bs:Topic .

:shelf1 a bs:Shelf ;
    bs:capacity 1 ;
    bs:collection bs:General .
```

#### Rule 7 valid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix bs: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .

:book1 a bs:Book ;
    bs:bookTopic :topic1 ;
    bs:series :series1 ;
    bs:storedOn :shelf1 .

:book2 a bs:Book ;
    bs:bookTopic :topic1 ;
    bs:series :series1 ;
    bs:storedOn :shelf1 .

:topic1 a bs:Topic .
:series1 a bs:Series .

:shelf1 a bs:Shelf ;
    bs:capacity 2 .
```

#### Rule 7 invalid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix bs: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .

:book1 a bs:Book ;
    bs:bookTopic :topic1 ;
    bs:series :series1 ;
    bs:storedOn :shelf1 .

:book2 a bs:Book ;
    bs:bookTopic :topic1 ;
    bs:series :series1 ;
    bs:storedOn :shelf2 .

:topic1 a bs:Topic .
:series1 a bs:Series .

:shelf1 a bs:Shelf ;
    bs:capacity 1 .

:shelf2 a bs:Shelf ;
    bs:capacity 1 .
```

#### Rule 9 valid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix bs: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .

:book1 a bs:Book ;
    bs:bookTopic :topic1 ;
    bs:storedOn :shelf1 .

:topic1 a bs:Topic ;
    bs:hasParent :topic2 .

:topic2 a bs:Topic .

:shelf1 a bs:Shelf ;
    bs:capacity 1 .
```

#### Rule 9 invalid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix bs: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .

:book1 a bs:Book ;
    bs:bookTopic :topic1 ;
    bs:storedOn :shelf1 .

:topic1 a bs:Topic ;
    bs:hasParent :topic2 .

:topic2 a bs:Topic ;
    bs:hasParent :topic1 .

:shelf1 a bs:Shelf ;
    bs:capacity 1 .
```
