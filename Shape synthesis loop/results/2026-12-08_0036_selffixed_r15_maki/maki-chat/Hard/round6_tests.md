#### Rule 1 valid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:b1 a :Book ;
    :bookTopic :T1 ;
    :storedOn :s1 .

:s1 a :Shelf ;
    :capacity 1 .

:T1 a :Topic .
```

#### Rule 1 invalid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:b1 a :Book ;
    :bookTopic :T1 ;
    :bookTopic :T2 ;
    :storedOn :s1 .

:s1 a :Shelf ;
    :capacity 1 .

:T1 a :Topic .
:T2 a :Topic .
```

#### Rule 2 valid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:b1 a :Book ;
    :bookTopic :T1 ;
    :storedOn :s1 .

:s1 a :Shelf ;
    :capacity 1 .

:T1 a :Topic .
```

#### Rule 2 invalid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:b1 a :Book ;
    :bookTopic :T1 ;
    :storedOn :s1 ;
    :storedOn :s2 .

:s1 a :Shelf ;
    :capacity 1 .

:s2 a :Shelf ;
    :capacity 1 .

:T1 a :Topic .
```

#### Rule 3 valid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:b1 a :Book ;
    :bookTopic :T1 ;
    :storedOn :s1 .

:b2 a :Book ;
    :bookTopic :T2 ;
    :storedOn :s1 .

:s1 a :Shelf ;
    :capacity 2 .

:T1 a :Topic .
:T2 a :Topic ;
    :ParentTopic :T1 .
```

#### Rule 3 invalid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:b1 a :Book ;
    :bookTopic :T1 ;
    :storedOn :s1 .

:b2 a :Book ;
    :bookTopic :T2 ;
    :storedOn :s1 .

:s1 a :Shelf ;
    :capacity 2 .

:T1 a :Topic .
:T2 a :Topic .
```

#### Rule 4 valid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:b1 a :Book ;
    :bookTopic :T1 ;
    :storedOn :s1 .

:s1 a :Shelf ;
    :capacity 1 .

:T1 a :Topic .
```

#### Rule 4 invalid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:b1 a :Book ;
    :bookTopic :T1 ;
    :storedOn :s1 .

:b2 a :Book ;
    :bookTopic :T1 ;
    :storedOn :s1 .

:s1 a :Shelf ;
    :capacity 1 .

:T1 a :Topic .
```

#### Rule 5 valid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:b1 a :Book ;
    :bookTopic :T1 ;
    :bookSize :Large ;
    :storedOn :s1 .

:s1 a :Shelf ;
    :capacity 1 ;
    :shelfSize :Oversized .

:T1 a :Topic .
```

#### Rule 5 invalid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:b1 a :Book ;
    :bookTopic :T1 ;
    :bookSize :Large ;
    :storedOn :s1 .

:s1 a :Shelf ;
    :capacity 1 ;
    :shelfSize :Normal .

:T1 a :Topic .
```

#### Rule 6 valid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:b1 a :Book ;
    :bookTopic :T1 ;
    :isRare true ;
    :storedOn :s1 .

:s1 a :Shelf ;
    :capacity 1 ;
    :collection :Special .

:T1 a :Topic .
```

#### Rule 6 invalid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:b1 a :Book ;
    :bookTopic :T1 ;
    :isRare true ;
    :storedOn :s1 .

:s1 a :Shelf ;
    :capacity 1 ;
    :collection :General .

:T1 a :Topic .
```

#### Rule 7 valid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:b1 a :Book ;
    :bookTopic :T1 ;
    :series :S1 ;
    :storedOn :s1 .

:b2 a :Book ;
    :bookTopic :T1 ;
    :series :S1 ;
    :storedOn :s1 .

:s1 a :Shelf ;
    :capacity 2 .

:T1 a :Topic .
:S1 a :Series .
```

#### Rule 7 invalid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:b1 a :Book ;
    :bookTopic :T1 ;
    :series :S1 ;
    :storedOn :s1 .

:b2 a :Book ;
    :bookTopic :T1 ;
    :storedOn :s1 .

:s1 a :Shelf ;
    :capacity 2 .

:T1 a :Topic .
:S1 a :Series .
```

#### Rule 9 valid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:T1 a :Topic .
:T2 a :Topic ;
    :ParentTopic :T1 .

:b1 a :Book ;
    :bookTopic :T2 ;
    :storedOn :s1 .

:s1 a :Shelf ;
    :capacity 1 .
```

#### Rule 9 invalid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:T1 a :Topic .
:T2 a :Topic ;
    :ParentTopic :T1 .
:T3 a :Topic ;
    :ParentTopic :T2 .

:b1 a :Book ;
    :bookTopic :T3 ;
    :storedOn :s1 .

:s1 a :Shelf ;
    :capacity 1 .
```
