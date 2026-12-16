#### Rule 1 valid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:b1 a :Book ;
    :bookTopic :Chemistry ;
    :storedOn :s1 .

:s1 a :Shelf ;
    :capacity 1 .

:Chemistry a :Topic .
```

#### Rule 1 invalid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:b1 a :Book ;
    :bookTopic :Chemistry ;
    :bookTopic :Physics ;
    :storedOn :s1 .

:s1 a :Shelf ;
    :capacity 1 .

:Chemistry a :Topic .
:Physics a :Topic .
```

#### Rule 2 valid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:b1 a :Book ;
    :bookTopic :Chemistry ;
    :storedOn :s1 .

:s1 a :Shelf ;
    :capacity 1 .

:Chemistry a :Topic .
```

#### Rule 2 invalid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:b1 a :Book ;
    :bookTopic :Chemistry ;
    :storedOn :s1 ;
    :storedOn :s2 .

:s1 a :Shelf ;
    :capacity 1 .

:s2 a :Shelf ;
    :capacity 1 .

:Chemistry a :Topic .
```

#### Rule 3 valid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:b1 a :Book ;
    :bookTopic :Chemistry ;
    :storedOn :s1 .

:b2 a :Book ;
    :bookTopic :OrganicChemistry ;
    :storedOn :s1 .

:s1 a :Shelf ;
    :capacity 2 .

:Chemistry a :Topic .
:OrganicChemistry a :Topic ;
    :ParentTopic :Chemistry .
```

#### Rule 3 invalid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:b1 a :Book ;
    :bookTopic :Chemistry ;
    :storedOn :s1 .

:b2 a :Book ;
    :bookTopic :Physics ;
    :storedOn :s1 .

:s1 a :Shelf ;
    :capacity 2 .

:Chemistry a :Topic .
:Physics a :Topic .
```

#### Rule 4 valid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:b1 a :Book ;
    :bookTopic :Chemistry ;
    :storedOn :s1 .

:s1 a :Shelf ;
    :capacity 1 .

:Chemistry a :Topic .
```

#### Rule 4 invalid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:b1 a :Book ;
    :bookTopic :Chemistry ;
    :storedOn :s1 .

:b2 a :Book ;
    :bookTopic :Chemistry ;
    :storedOn :s1 .

:s1 a :Shelf ;
    :capacity 1 .

:Chemistry a :Topic .
```

#### Rule 5 valid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:b1 a :Book ;
    :bookTopic :Chemistry ;
    :bookSize :Large ;
    :storedOn :s1 .

:s1 a :Shelf ;
    :capacity 1 ;
    :shelfSize :Oversized .

:Chemistry a :Topic .
```

#### Rule 5 invalid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:b1 a :Book ;
    :bookTopic :Chemistry ;
    :bookSize :Large ;
    :storedOn :s1 .

:s1 a :Shelf ;
    :capacity 1 ;
    :shelfSize :Normal .

:Chemistry a :Topic .
```

#### Rule 6 valid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:b1 a :Book ;
    :bookTopic :Chemistry ;
    :isRare true ;
    :storedOn :s1 .

:s1 a :Shelf ;
    :capacity 1 ;
    :collection :Special .

:Chemistry a :Topic .
```

#### Rule 6 invalid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:b1 a :Book ;
    :bookTopic :Chemistry ;
    :isRare true ;
    :storedOn :s1 .

:s1 a :Shelf ;
    :capacity 1 ;
    :collection :General .

:Chemistry a :Topic .
```

#### Rule 7 valid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:b1 a :Book ;
    :bookTopic :Chemistry ;
    :series :S1 ;
    :storedOn :s1 .

:b2 a :Book ;
    :bookTopic :Chemistry ;
    :series :S1 ;
    :storedOn :s1 .

:s1 a :Shelf ;
    :capacity 2 .

:Chemistry a :Topic .
:S1 a :Series .
```

#### Rule 7 invalid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:b1 a :Book ;
    :bookTopic :Chemistry ;
    :series :S1 ;
    :storedOn :s1 .

:b2 a :Book ;
    :bookTopic :Chemistry ;
    :series :S1 ;
    :storedOn :s2 .

:s1 a :Shelf ;
    :capacity 1 .

:s2 a :Shelf ;
    :capacity 1 .

:Chemistry a :Topic .
:S1 a :Series .
```
