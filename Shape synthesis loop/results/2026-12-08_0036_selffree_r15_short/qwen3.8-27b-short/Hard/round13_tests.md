#### Rule 1 valid
```turtle
@prefix lib: <http://example.org/library#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:book1 a lib:Book ;
    lib:bookTopic :topic1 ;
    lib:storedOn :shelf1 .

:shelf1 a lib:Shelf ;
    lib:capacity 1 .

:topic1 a lib:Topic .
```

#### Rule 1 invalid
```turtle
@prefix lib: <http://example.org/library#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:book1 a lib:Book ;
    lib:bookTopic :topic1 ;
    lib:bookTopic :topic2 ;
    lib:storedOn :shelf1 .

:shelf1 a lib:Shelf ;
    lib:capacity 1 .

:topic1 a lib:Topic .
:topic2 a lib:Topic .
```

#### Rule 2 valid
```turtle
@prefix lib: <http://example.org/library#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:book1 a lib:Book ;
    lib:bookTopic :topic1 ;
    lib:storedOn :shelf1 .

:shelf1 a lib:Shelf ;
    lib:capacity 1 .

:topic1 a lib:Topic .
```

#### Rule 2 invalid
```turtle
@prefix lib: <http://example.org/library#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:book1 a lib:Book ;
    lib:bookTopic :topic1 ;
    lib:storedOn :shelf1 ;
    lib:storedOn :shelf2 .

:shelf1 a lib:Shelf ;
    lib:capacity 1 .

:shelf2 a lib:Shelf ;
    lib:capacity 1 .

:topic1 a lib:Topic .
```

#### Rule 3 valid
```turtle
@prefix lib: <http://example.org/library#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:book1 a lib:Book ;
    lib:bookTopic :topic1 ;
    lib:storedOn :shelf1 .

:book2 a lib:Book ;
    lib:bookTopic :topic2 ;
    lib:storedOn :shelf1 .

:shelf1 a lib:Shelf ;
    lib:capacity 2 .

:topic1 a lib:Topic .
:topic2 a lib:Topic ;
    lib:parentTopic :topic1 .
```

#### Rule 3 invalid
```turtle
@prefix lib: <http://example.org/library#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:book1 a lib:Book ;
    lib:bookTopic :topic1 ;
    lib:storedOn :shelf1 .

:book2 a lib:Book ;
    lib:bookTopic :topic2 ;
    lib:storedOn :shelf1 .

:shelf1 a lib:Shelf ;
    lib:capacity 2 .

:topic1 a lib:Topic .
:topic2 a lib:Topic .
```

#### Rule 4 valid
```turtle
@prefix lib: <http://example.org/library#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:book1 a lib:Book ;
    lib:bookTopic :topic1 ;
    lib:storedOn :shelf1 .

:shelf1 a lib:Shelf ;
    lib:capacity 1 .

:topic1 a lib:Topic .
```

#### Rule 4 invalid
```turtle
@prefix lib: <http://example.org/library#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:book1 a lib:Book ;
    lib:bookTopic :topic1 ;
    lib:storedOn :shelf1 .

:book2 a lib:Book ;
    lib:bookTopic :topic1 ;
    lib:storedOn :shelf1 .

:shelf1 a lib:Shelf ;
    lib:capacity 1 .

:topic1 a lib:Topic .
```

#### Rule 5 valid
```turtle
@prefix lib: <http://example.org/library#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:book1 a lib:Book ;
    lib:bookTopic :topic1 ;
    lib:storedOn :shelf1 ;
    lib:bookSize lib:Large .

:shelf1 a lib:Shelf ;
    lib:capacity 1 ;
    lib:shelfSize lib:Oversized .

:topic1 a lib:Topic .
```

#### Rule 5 invalid
```turtle
@prefix lib: <http://example.org/library#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:book1 a lib:Book ;
    lib:bookTopic :topic1 ;
    lib:storedOn :shelf1 ;
    lib:bookSize lib:Large .

:shelf1 a lib:Shelf ;
    lib:capacity 1 ;
    lib:shelfSize lib:Normal .

:topic1 a lib:Topic .
```

#### Rule 6 valid
```turtle
@prefix lib: <http://example.org/library#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:book1 a lib:Book ;
    lib:bookTopic :topic1 ;
    lib:storedOn :shelf1 ;
    lib:isRare true .

:shelf1 a lib:Shelf ;
    lib:capacity 1 ;
    lib:shelfCollection lib:Special .

:topic1 a lib:Topic .
```

#### Rule 6 invalid
```turtle
@prefix lib: <http://example.org/library#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:book1 a lib:Book ;
    lib:bookTopic :topic1 ;
    lib:storedOn :shelf1 ;
    lib:isRare true .

:shelf1 a lib:Shelf ;
    lib:capacity 1 ;
    lib:shelfCollection lib:General .

:topic1 a lib:Topic .
```

#### Rule 7 valid
```turtle
@prefix lib: <http://example.org/library#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:book1 a lib:Book ;
    lib:bookTopic :topic1 ;
    lib:storedOn :shelf1 ;
    lib:series :series1 .

:book2 a lib:Book ;
    lib:bookTopic :topic1 ;
    lib:storedOn :shelf1 ;
    lib:series :series1 .

:shelf1 a lib:Shelf ;
    lib:capacity 2 .

:topic1 a lib:Topic .
:series1 a lib:Series .
```

#### Rule 7 invalid
```turtle
@prefix lib: <http://example.org/library#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:book1 a lib:Book ;
    lib:bookTopic :topic1 ;
    lib:storedOn :shelf1 ;
    lib:series :series1 .

:book2 a lib:Book ;
    lib:bookTopic :topic1 ;
    lib:storedOn :shelf2 ;
    lib:series :series1 .

:shelf1 a lib:Shelf ;
    lib:capacity 1 .

:shelf2 a lib:Shelf ;
    lib:capacity 1 .

:topic1 a lib:Topic .
:series1 a lib:Series .
```

#### Rule 9 valid
```turtle
@prefix lib: <http://example.org/library#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:book1 a lib:Book ;
    lib:bookTopic :topic1 ;
    lib:storedOn :shelf1 .

:shelf1 a lib:Shelf ;
    lib:capacity 1 .

:topic1 a lib:Topic ;
    lib:parentTopic :topic2 .

:topic2 a lib:Topic .
```

#### Rule 9 invalid
```turtle
@prefix lib: <http://example.org/library#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:book1 a lib:Book ;
    lib:bookTopic :topic1 ;
    lib:storedOn :shelf1 .

:shelf1 a lib:Shelf ;
    lib:capacity 1 .

:topic1 a lib:Topic ;
    lib:parentTopic :notATopic .

:notATopic a lib:Series .
```
