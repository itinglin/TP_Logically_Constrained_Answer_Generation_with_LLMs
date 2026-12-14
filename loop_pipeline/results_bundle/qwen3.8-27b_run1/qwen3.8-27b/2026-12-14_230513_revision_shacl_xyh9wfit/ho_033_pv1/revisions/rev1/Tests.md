#### Rule 1 valid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:b1 a :Book ;
    :bookTopic :Biology ;
    :storedOn :s1 .

:s1 a :Shelf ;
    :capacity 1 .

:Biology a :Topic .
```

#### Rule 1 invalid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:b1 a :Book ;
    :bookTopic :Biology ;
    :bookTopic :Chemistry ;
    :storedOn :s1 .

:s1 a :Shelf ;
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

:b1 a :Book ;
    :bookTopic :Biology ;
    :storedOn :s1 .

:s1 a :Shelf ;
    :capacity 1 .

:Biology a :Topic .
```

#### Rule 2 invalid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:b1 a :Book ;
    :bookTopic :Biology ;
    :storedOn :s1 ;
    :storedOn :s2 .

:s1 a :Shelf ;
    :capacity 1 .

:s2 a :Shelf ;
    :capacity 1 .

:Biology a :Topic .
```

#### Rule 3 valid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:b1 a :Book ;
    :bookTopic :Biology ;
    :storedOn :s1 .

:b2 a :Book ;
    :bookTopic :Genetics ;
    :storedOn :s1 .

:s1 a :Shelf ;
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

:b1 a :Book ;
    :bookTopic :Biology ;
    :storedOn :s1 .

:b2 a :Book ;
    :bookTopic :Chemistry ;
    :storedOn :s1 .

:s1 a :Shelf ;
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

:b1 a :Book ;
    :bookTopic :Biology ;
    :storedOn :s1 .

:s1 a :Shelf ;
    :capacity 1 .

:Biology a :Topic .
```

#### Rule 4 invalid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:b1 a :Book ;
    :bookTopic :Biology ;
    :storedOn :s1 .

:b2 a :Book ;
    :bookTopic :Biology ;
    :storedOn :s1 .

:s1 a :Shelf ;
    :capacity 1 .

:Biology a :Topic .
```

#### Rule 5 valid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:b1 a :Book ;
    :bookTopic :Biology ;
    :storedOn :s1 ;
    :bookSize :Large .

:s1 a :Shelf ;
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

:b1 a :Book ;
    :bookTopic :Biology ;
    :storedOn :s1 ;
    :bookSize :Large .

:s1 a :Shelf ;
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

:b1 a :Book ;
    :bookTopic :Biology ;
    :storedOn :s1 ;
    :isRare true .

:s1 a :Shelf ;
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

:b1 a :Book ;
    :bookTopic :Biology ;
    :storedOn :s1 ;
    :isRare true .

:s1 a :Shelf ;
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

:b1 a :Book ;
    :bookTopic :Biology ;
    :storedOn :s1 ;
    :series :Ser1 .

:b2 a :Book ;
    :bookTopic :Biology ;
    :storedOn :s1 ;
    :series :Ser1 .

:s1 a :Shelf ;
    :capacity 2 .

:Biology a :Topic .
:Ser1 a :Series .
```

#### Rule 7 invalid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:b1 a :Book ;
    :bookTopic :Biology ;
    :storedOn :s1 ;
    :series :Ser1 .

:b2 a :Book ;
    :bookTopic :Biology ;
    :storedOn :s1 .

:s1 a :Shelf ;
    :capacity 2 .

:Biology a :Topic .
:Ser1 a :Series .
```

#### Rule 9 valid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:b1 a :Book ;
    :bookTopic :Genetics ;
    :storedOn :s1 .

:s1 a :Shelf ;
    :capacity 1 .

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

:b1 a :Book ;
    :bookTopic :Genetics ;
    :storedOn :s1 .

:s1 a :Shelf ;
    :capacity 1 .

:Biology a :Topic .
:Genetics a :Topic ;
    :ParentTopic :Biology .

:Biology :ParentTopic :NotATopic .
```
