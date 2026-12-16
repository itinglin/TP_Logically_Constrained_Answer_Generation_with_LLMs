#### Rule 1 valid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:Book1 a :Book ;
    :bookTopic :Topic1 ;
    :storedOn :Shelf1 .

:Shelf1 a :Shelf ;
    :capacity 1 .

:Topic1 a :Topic .
```

#### Rule 1 invalid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:Book1 a :Book ;
    :bookTopic :Topic1 , :Topic2 ;
    :storedOn :Shelf1 .

:Shelf1 a :Shelf ;
    :capacity 1 .

:Topic1 a :Topic .
:Topic2 a :Topic .
```

#### Rule 2 valid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:Book1 a :Book ;
    :bookTopic :Topic1 ;
    :storedOn :Shelf1 .

:Shelf1 a :Shelf ;
    :capacity 1 .

:Topic1 a :Topic .
```

#### Rule 2 invalid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:Book1 a :Book ;
    :bookTopic :Topic1 ;
    :storedOn :Shelf1 , :Shelf2 .

:Shelf1 a :Shelf ;
    :capacity 1 .

:Shelf2 a :Shelf ;
    :capacity 1 .

:Topic1 a :Topic .
```

#### Rule 3 valid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:Book1 a :Book ;
    :bookTopic :Topic1 ;
    :storedOn :Shelf1 .

:Book2 a :Book ;
    :bookTopic :Topic2 ;
    :storedOn :Shelf1 .

:Shelf1 a :Shelf ;
    :capacity 2 .

:Topic1 a :Topic .
:Topic2 a :Topic ;
    :ParentTopic :Topic1 .
```

#### Rule 3 invalid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:Book1 a :Book ;
    :bookTopic :Topic1 ;
    :storedOn :Shelf1 .

:Book2 a :Book ;
    :bookTopic :Topic2 ;
    :storedOn :Shelf1 .

:Shelf1 a :Shelf ;
    :capacity 2 .

:Topic1 a :Topic .
:Topic2 a :Topic .
```

#### Rule 4 valid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:Book1 a :Book ;
    :bookTopic :Topic1 ;
    :storedOn :Shelf1 .

:Book2 a :Book ;
    :bookTopic :Topic1 ;
    :storedOn :Shelf1 .

:Shelf1 a :Shelf ;
    :capacity 2 .

:Topic1 a :Topic .
```

#### Rule 4 invalid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:Book1 a :Book ;
    :bookTopic :Topic1 ;
    :storedOn :Shelf1 .

:Book2 a :Book ;
    :bookTopic :Topic1 ;
    :storedOn :Shelf1 .

:Shelf1 a :Shelf ;
    :capacity 1 .

:Topic1 a :Topic .
```

#### Rule 5 valid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:Book1 a :Book ;
    :bookTopic :Topic1 ;
    :storedOn :Shelf1 ;
    :bookSize :Large .

:Shelf1 a :Shelf ;
    :capacity 1 ;
    :shelfSize :Oversized .

:Topic1 a :Topic .
```

#### Rule 5 invalid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:Book1 a :Book ;
    :bookTopic :Topic1 ;
    :storedOn :Shelf1 ;
    :bookSize :Large .

:Shelf1 a :Shelf ;
    :capacity 1 ;
    :shelfSize :Normal .

:Topic1 a :Topic .
```

#### Rule 6 valid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:Book1 a :Book ;
    :bookTopic :Topic1 ;
    :storedOn :Shelf1 ;
    :isRare true .

:Shelf1 a :Shelf ;
    :capacity 1 ;
    :collection :Special .

:Topic1 a :Topic .
```

#### Rule 6 invalid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:Book1 a :Book ;
    :bookTopic :Topic1 ;
    :storedOn :Shelf1 ;
    :isRare true .

:Shelf1 a :Shelf ;
    :capacity 1 ;
    :collection :General .

:Topic1 a :Topic .
```

#### Rule 7 valid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:Book1 a :Book ;
    :bookTopic :Topic1 ;
    :storedOn :Shelf1 ;
    :series :Series1 .

:Book2 a :Book ;
    :bookTopic :Topic1 ;
    :storedOn :Shelf1 ;
    :series :Series1 .

:Shelf1 a :Shelf ;
    :capacity 2 .

:Topic1 a :Topic .
:Series1 a :Series .
```

#### Rule 7 invalid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:Book1 a :Book ;
    :bookTopic :Topic1 ;
    :storedOn :Shelf1 ;
    :series :Series1 .

:Book2 a :Book ;
    :bookTopic :Topic1 ;
    :storedOn :Shelf2 ;
    :series :Series1 .

:Shelf1 a :Shelf ;
    :capacity 1 .

:Shelf2 a :Shelf ;
    :capacity 1 .

:Topic1 a :Topic .
:Series1 a :Series .
```
