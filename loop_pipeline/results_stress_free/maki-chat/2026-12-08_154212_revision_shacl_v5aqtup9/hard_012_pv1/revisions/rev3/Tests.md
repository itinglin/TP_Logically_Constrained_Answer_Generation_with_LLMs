#### Rule 1 valid
```turtle
@prefix : <http://example.org/library#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:book1 a :Book ;
    :hasTopic :topic1 ;
    :storedOn :shelf1 .

:shelf1 a :Shelf ;
    :capacity 1 .

:topic1 a :Topic .
```

#### Rule 1 invalid
```turtle
@prefix : <http://example.org/library#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:book1 a :Book ;
    :hasTopic :topic1 ;
    :hasTopic :topic2 ;
    :storedOn :shelf1 .

:shelf1 a :Shelf ;
    :capacity 1 .

:topic1 a :Topic .
:topic2 a :Topic .
```

#### Rule 2 valid
```turtle
@prefix : <http://example.org/library#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:book1 a :Book ;
    :hasTopic :topic1 ;
    :storedOn :shelf1 .

:shelf1 a :Shelf ;
    :capacity 1 .

:topic1 a :Topic .
```

#### Rule 2 invalid
```turtle
@prefix : <http://example.org/library#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:book1 a :Book ;
    :hasTopic :topic1 ;
    :storedOn :shelf1 ;
    :storedOn :shelf2 .

:shelf1 a :Shelf ;
    :capacity 1 .

:shelf2 a :Shelf ;
    :capacity 1 .

:topic1 a :Topic .
```

#### Rule 3 valid
```turtle
@prefix : <http://example.org/library#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:book1 a :Book ;
    :hasTopic :topic1 ;
    :storedOn :shelf1 .

:book2 a :Book ;
    :hasTopic :topic2 ;
    :storedOn :shelf1 .

:shelf1 a :Shelf ;
    :capacity 2 .

:topic1 a :Topic ;
    :hasParentTopic :topic3 .

:topic2 a :Topic ;
    :hasParentTopic :topic3 .

:topic3 a :Topic .
```

#### Rule 3 invalid
```turtle
@prefix : <http://example.org/library#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:book1 a :Book ;
    :hasTopic :topic1 ;
    :storedOn :shelf1 .

:book2 a :Book ;
    :hasTopic :topic2 ;
    :storedOn :shelf1 .

:shelf1 a :Shelf ;
    :capacity 2 .

:topic1 a :Topic .
:topic2 a :Topic .
```

#### Rule 4 valid
```turtle
@prefix : <http://example.org/library#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:book1 a :Book ;
    :hasTopic :topic1 ;
    :storedOn :shelf1 .

:shelf1 a :Shelf ;
    :capacity 1 .

:topic1 a :Topic .
```

#### Rule 4 invalid
```turtle
@prefix : <http://example.org/library#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:book1 a :Book ;
    :hasTopic :topic1 ;
    :storedOn :shelf1 .

:book2 a :Book ;
    :hasTopic :topic1 ;
    :storedOn :shelf1 .

:shelf1 a :Shelf ;
    :capacity 1 .

:topic1 a :Topic .
```

#### Rule 5 valid
```turtle
@prefix : <http://example.org/library#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:book1 a :Book ;
    :hasTopic :topic1 ;
    :storedOn :shelf1 ;
    :bookSize :Large .

:shelf1 a :Shelf ;
    :capacity 1 ;
    :shelfSize :Oversized .

:topic1 a :Topic .
```

#### Rule 5 invalid
```turtle
@prefix : <http://example.org/library#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:book1 a :Book ;
    :hasTopic :topic1 ;
    :storedOn :shelf1 ;
    :bookSize :Large .

:shelf1 a :Shelf ;
    :capacity 1 ;
    :shelfSize :Normal .

:topic1 a :Topic .
```

#### Rule 6 valid
```turtle
@prefix : <http://example.org/library#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:book1 a :Book ;
    :hasTopic :topic1 ;
    :storedOn :shelf1 ;
    :isRare true .

:shelf1 a :Shelf ;
    :capacity 1 ;
    :collection :Special .

:topic1 a :Topic .
```

#### Rule 6 invalid
```turtle
@prefix : <http://example.org/library#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:book1 a :Book ;
    :hasTopic :topic1 ;
    :storedOn :shelf1 ;
    :isRare true .

:shelf1 a :Shelf ;
    :capacity 1 ;
    :collection :General .

:topic1 a :Topic .
```

#### Rule 7 valid
```turtle
@prefix : <http://example.org/library#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:book1 a :Book ;
    :hasTopic :topic1 ;
    :storedOn :shelf1 ;
    :hasSeries :series1 .

:book2 a :Book ;
    :hasTopic :topic2 ;
    :storedOn :shelf1 ;
    :hasSeries :series1 .

:shelf1 a :Shelf ;
    :capacity 2 .

:topic1 a :Topic ;
    :hasParentTopic :topic3 .

:topic2 a :Topic ;
    :hasParentTopic :topic3 .

:topic3 a :Topic .
:series1 a :Series .
```

#### Rule 7 invalid
```turtle
@prefix : <http://example.org/library#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:book1 a :Book ;
    :hasTopic :topic1 ;
    :storedOn :shelf1 ;
    :hasSeries :series1 .

:book2 a :Book ;
    :hasTopic :topic1 ;
    :storedOn :shelf2 ;
    :hasSeries :series1 .

:shelf1 a :Shelf ;
    :capacity 1 .

:shelf2 a :Shelf ;
    :capacity 1 .

:topic1 a :Topic .
:series1 a :Series .
```

#### Rule 9 valid
```turtle
@prefix : <http://example.org/library#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:topic1 a :Topic ;
    :hasParentTopic :topic2 .

:topic2 a :Topic .
```

#### Rule 9 invalid
```turtle
@prefix : <http://example.org/library#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:topic1 a :Topic ;
    :hasParentTopic :notATopic .

:notATopic a :Shelf .
```
