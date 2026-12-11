#### Rule 1 valid
```turtle
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
@prefix lib: <http://example.org/library#> .

lib:book1 a lib:Book ;
    lib:bookTopic lib:Biology ;
    lib:storedOn lib:shelf1 .

lib:shelf1 a lib:Shelf ;
    lib:capacity 1 .
```

#### Rule 1 invalid
```turtle
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
@prefix lib: <http://example.org/library#> .

lib:book1 a lib:Book ;
    lib:bookTopic lib:Biology ;
    lib:bookTopic lib:Chemistry ;
    lib:storedOn lib:shelf1 .

lib:shelf1 a lib:Shelf ;
    lib:capacity 1 .
```

#### Rule 2 valid
```turtle
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
@prefix lib: <http://example.org/library#> .

lib:book1 a lib:Book ;
    lib:bookTopic lib:Biology ;
    lib:storedOn lib:shelf1 .

lib:shelf1 a lib:Shelf ;
    lib:capacity 1 .
```

#### Rule 2 invalid
```turtle
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
@prefix lib: <http://example.org/library#> .

lib:book1 a lib:Book ;
    lib:bookTopic lib:Biology ;
    lib:storedOn lib:shelf1 ;
    lib:storedOn lib:shelf2 .

lib:shelf1 a lib:Shelf ;
    lib:capacity 1 .

lib:shelf2 a lib:Shelf ;
    lib:capacity 1 .
```

#### Rule 3 valid
```turtle
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
@prefix lib: <http://example.org/library#> .

lib:book1 a lib:Book ;
    lib:bookTopic lib:Biology ;
    lib:storedOn lib:shelf1 .

lib:book2 a lib:Book ;
    lib:bookTopic lib:Genetics ;
    lib:storedOn lib:shelf1 .

lib:shelf1 a lib:Shelf ;
    lib:capacity 2 .
```

#### Rule 3 invalid
```turtle
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
@prefix lib: <http://example.org/library#> .

lib:book1 a lib:Book ;
    lib:bookTopic lib:Biology ;
    lib:storedOn lib:shelf1 .

lib:book2 a lib:Book ;
    lib:bookTopic lib:Chemistry ;
    lib:storedOn lib:shelf1 .

lib:shelf1 a lib:Shelf ;
    lib:capacity 2 .
```

#### Rule 4 valid
```turtle
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
@prefix lib: <http://example.org/library#> .

lib:book1 a lib:Book ;
    lib:bookTopic lib:Biology ;
    lib:storedOn lib:shelf1 .

lib:shelf1 a lib:Shelf ;
    lib:capacity 1 .
```

#### Rule 4 invalid
```turtle
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
@prefix lib: <http://example.org/library#> .

lib:book1 a lib:Book ;
    lib:bookTopic lib:Biology ;
    lib:storedOn lib:shelf1 .

lib:book2 a lib:Book ;
    lib:bookTopic lib:Biology ;
    lib:storedOn lib:shelf1 .

lib:shelf1 a lib:Shelf ;
    lib:capacity 1 .
```

#### Rule 5 valid
```turtle
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
@prefix lib: <http://example.org/library#> .

lib:book1 a lib:Book ;
    lib:bookTopic lib:Biology ;
    lib:bookSize lib:Large ;
    lib:storedOn lib:shelf1 .

lib:shelf1 a lib:Shelf ;
    lib:capacity 1 ;
    lib:shelfSize lib:Oversized .
```

#### Rule 5 invalid
```turtle
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
@prefix lib: <http://example.org/library#> .

lib:book1 a lib:Book ;
    lib:bookTopic lib:Biology ;
    lib:bookSize lib:Large ;
    lib:storedOn lib:shelf1 .

lib:shelf1 a lib:Shelf ;
    lib:capacity 1 ;
    lib:shelfSize lib:Normal .
```

#### Rule 6 valid
```turtle
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
@prefix lib: <http://example.org/library#> .

lib:book1 a lib:Book ;
    lib:bookTopic lib:Biology ;
    lib:isRare true ;
    lib:storedOn lib:shelf1 .

lib:shelf1 a lib:Shelf ;
    lib:capacity 1 ;
    lib:collection lib:Special .
```

#### Rule 6 invalid
```turtle
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
@prefix lib: <http://example.org/library#> .

lib:book1 a lib:Book ;
    lib:bookTopic lib:Biology ;
    lib:isRare true ;
    lib:storedOn lib:shelf1 .

lib:shelf1 a lib:Shelf ;
    lib:capacity 1 ;
    lib:collection lib:General .
```

#### Rule 7 valid
```turtle
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
@prefix lib: <http://example.org/library#> .

lib:book1 a lib:Book ;
    lib:bookTopic lib:Biology ;
    lib:series lib:series1 ;
    lib:storedOn lib:shelf1 .

lib:book2 a lib:Book ;
    lib:bookTopic lib:Biology ;
    lib:series lib:series1 ;
    lib:storedOn lib:shelf1 .

lib:shelf1 a lib:Shelf ;
    lib:capacity 2 .

lib:series1 a lib:Series .
```

#### Rule 7 invalid
```turtle
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
@prefix lib: <http://example.org/library#> .

lib:book1 a lib:Book ;
    lib:bookTopic lib:Biology ;
    lib:series lib:series1 ;
    lib:storedOn lib:shelf1 .

lib:book2 a lib:Book ;
    lib:bookTopic lib:Biology ;
    lib:series lib:series1 ;
    lib:storedOn lib:shelf2 .

lib:shelf1 a lib:Shelf ;
    lib:capacity 1 .

lib:shelf2 a lib:Shelf ;
    lib:capacity 1 .

lib:series1 a lib:Series .
```

#### Rule 9 valid
```turtle
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
@prefix lib: <http://example.org/library#> .

lib:book1 a lib:Book ;
    lib:bookTopic lib:Genetics ;
    lib:storedOn lib:shelf1 .

lib:book2 a lib:Book ;
    lib:bookTopic lib:MolecularBiology ;
    lib:storedOn lib:shelf1 .

lib:shelf1 a lib:Shelf ;
    lib:capacity 2 .
```

#### Rule 9 invalid
```turtle
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
@prefix lib: <http://example.org/library#> .

lib:book1 a lib:Book ;
    lib:bookTopic lib:Genetics ;
    lib:storedOn lib:shelf1 .

lib:book2 a lib:Book ;
    lib:bookTopic lib:Optics ;
    lib:storedOn lib:shelf1 .

lib:shelf1 a lib:Shelf ;
    lib:capacity 2 .
```
