#### Rule 1 valid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:book1 a :Book ;
    :bookTopic :Biology ;
    :storedOn :shelf1 .

:shelf1 a :Shelf ;
    :capacity 1 .

:Biology a :Topic .
```

#### Rule 1 invalid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:book1 a :Book ;
    :bookTopic :Biology ;
    :bookTopic :Chemistry ;
    :storedOn :shelf1 .

:shelf1 a :Shelf ;
    :capacity 1 .

:Biology a :Topic .
:Chemistry a :Topic .
```

#### Rule 2 valid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:book1 a :Book ;
    :bookTopic :Biology ;
    :storedOn :shelf1 .

:shelf1 a :Shelf ;
    :capacity 1 .

:Biology a :Topic .
```

#### Rule 2 invalid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:book1 a :Book ;
    :bookTopic :Biology ;
    :storedOn :shelf1 ;
    :storedOn :shelf2 .

:shelf1 a :Shelf ;
    :capacity 1 .

:shelf2 a :Shelf ;
    :capacity 1 .

:Biology a :Topic .
```

#### Rule 3 valid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:book1 a :Book ;
    :bookTopic :Biology ;
    :storedOn :shelf1 .

:book2 a :Book ;
    :bookTopic :Genetics ;
    :storedOn :shelf1 .

:shelf1 a :Shelf ;
    :capacity 2 .

:Biology a :Topic .
:Genetics a :Topic ;
    :ParentTopic :Biology .
```

#### Rule 3 invalid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:book1 a :Book ;
    :bookTopic :Biology ;
    :storedOn :shelf1 .

:book2 a :Book ;
    :bookTopic :Chemistry ;
    :storedOn :shelf1 .

:shelf1 a :Shelf ;
    :capacity 2 .

:Biology a :Topic .
:Chemistry a :Topic .
```

#### Rule 4 valid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:book1 a :Book ;
    :bookTopic :Biology ;
    :storedOn :shelf1 .

:book2 a :Book ;
    :bookTopic :Biology ;
    :storedOn :shelf1 .

:shelf1 a :Shelf ;
    :capacity 2 .

:Biology a :Topic .
```

#### Rule 4 invalid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:book1 a :Book ;
    :bookTopic :Biology ;
    :storedOn :shelf1 .

:book2 a :Book ;
    :bookTopic :Biology ;
    :storedOn :shelf1 .

:shelf1 a :Shelf ;
    :capacity 1 .

:Biology a :Topic .
```

#### Rule 5 valid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:book1 a :Book ;
    :bookTopic :Biology ;
    :bookSize :Large ;
    :storedOn :shelf1 .

:shelf1 a :Shelf ;
    :capacity 1 ;
    :shelfSize :Oversized .

:Biology a :Topic .
```

#### Rule 5 invalid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:book1 a :Book ;
    :bookTopic :Biology ;
    :bookSize :Large ;
    :storedOn :shelf1 .

:shelf1 a :Shelf ;
    :capacity 1 ;
    :shelfSize :Normal .

:Biology a :Topic .
```

#### Rule 6 valid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:book1 a :Book ;
    :bookTopic :Biology ;
    :isRare true ;
    :storedOn :shelf1 .

:shelf1 a :Shelf ;
    :capacity 1 ;
    :collection :Special .

:Biology a :Topic .
```

#### Rule 6 invalid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:book1 a :Book ;
    :bookTopic :Biology ;
    :isRare true ;
    :storedOn :shelf1 .

:shelf1 a :Shelf ;
    :capacity 1 ;
    :collection :General .

:Biology a :Topic .
```

#### Rule 7 valid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:book1 a :Book ;
    :bookTopic :Biology ;
    :series :Series1 ;
    :storedOn :shelf1 .

:book2 a :Book ;
    :bookTopic :Biology ;
    :series :Series1 ;
    :storedOn :shelf1 .

:shelf1 a :Shelf ;
    :capacity 2 .

:Biology a :Topic .
:Series1 a :Series .
```

#### Rule 7 invalid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:book1 a :Book ;
    :bookTopic :Biology ;
    :series :Series1 ;
    :storedOn :shelf1 .

:book2 a :Book ;
    :bookTopic :Biology ;
    :series :Series1 ;
    :storedOn :shelf2 .

:shelf1 a :Shelf ;
    :capacity 1 .

:shelf2 a :Shelf ;
    :capacity 1 .

:Biology a :Topic .
:Series1 a :Series .
```

#### Rule 9 valid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:book1 a :Book ;
    :bookTopic :Biology ;
    :storedOn :shelf1 .

:book2 a :Book ;
    :bookTopic :Genetics ;
    :storedOn :shelf1 .

:shelf1 a :Shelf ;
    :capacity 2 .

:Biology a :Topic .
:Genetics a :Topic ;
    :ParentTopic :Biology .
```

#### Rule 9 invalid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:book1 a :Book ;
    :bookTopic :Biology ;
    :storedOn :shelf1 .

:book2 a :Book ;
    :bookTopic :Genetics ;
    :storedOn :shelf1 .

:shelf1 a :Shelf ;
    :capacity 2 .

:Biology a :Topic .
:Genetics a :Topic .
```
