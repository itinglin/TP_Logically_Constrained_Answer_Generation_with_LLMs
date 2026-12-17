### EXAMPLES

#### Rule 1 valid
```turtle
@prefix lib: <http://example.org/library#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

lib:B1 a lib:Book ;
    lib:bookTopic lib:T1 ;
    lib:storedOn lib:S1 .

lib:S1 a lib:Shelf ;
    lib:capacity 5 .

lib:T1 a lib:Topic .
```

#### Rule 1 invalid (clause 1)
```turtle
@prefix lib: <http://example.org/library#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

lib:B1 a lib:Book ;
    lib:storedOn lib:S1 .

lib:S1 a lib:Shelf ;
    lib:capacity 5 .
```

#### Rule 1 invalid (clause 2)
```turtle
@prefix lib: <http://example.org/library#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

lib:B1 a lib:Book ;
    lib:bookTopic lib:T1 ;
    lib:bookTopic lib:T2 ;
    lib:storedOn lib:S1 .

lib:S1 a lib:Shelf ;
    lib:capacity 5 .

lib:T1 a lib:Topic .
lib:T2 a lib:Topic .
```

#### Rule 2 valid
```turtle
@prefix lib: <http://example.org/library#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

lib:B1 a lib:Book ;
    lib:bookTopic lib:T1 ;
    lib:storedOn lib:S1 .

lib:S1 a lib:Shelf ;
    lib:capacity 5 .

lib:T1 a lib:Topic .
```

#### Rule 2 invalid (clause 1)
```turtle
@prefix lib: <http://example.org/library#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

lib:B1 a lib:Book ;
    lib:bookTopic lib:T1 .

lib:T1 a lib:Topic .
```

#### Rule 2 invalid (clause 2)
```turtle
@prefix lib: <http://example.org/library#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

lib:B1 a lib:Book ;
    lib:bookTopic lib:T1 ;
    lib:storedOn lib:S1 ;
    lib:storedOn lib:S2 .

lib:S1 a lib:Shelf ;
    lib:capacity 5 .

lib:S2 a lib:Shelf ;
    lib:capacity 5 .

lib:T1 a lib:Topic .
```

#### Rule 3 valid
```turtle
@prefix lib: <http://example.org/library#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

lib:B1 a lib:Book ;
    lib:bookTopic lib:Genetics ;
    lib:storedOn lib:S1 .

lib:B2 a lib:Book ;
    lib:bookTopic lib:Biology ;
    lib:storedOn lib:S1 .

lib:S1 a lib:Shelf ;
    lib:capacity 5 .

lib:Biology a lib:Topic .
lib:Genetics a lib:Topic ;
    lib:ParentTopic lib:Biology .
```

#### Rule 3 invalid
```turtle
@prefix lib: <http://example.org/library#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

lib:B1 a lib:Book ;
    lib:bookTopic lib:Genetics ;
    lib:storedOn lib:S1 .

lib:B2 a lib:Book ;
    lib:bookTopic lib:Physics ;
    lib:storedOn lib:S1 .

lib:S1 a lib:Shelf ;
    lib:capacity 5 .

lib:Biology a lib:Topic .
lib:Genetics a lib:Topic ;
    lib:ParentTopic lib:Biology .

lib:Physics a lib:Topic .
```

#### Rule 4 valid
```turtle
@prefix lib: <http://example.org/library#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

lib:B1 a lib:Book ;
    lib:bookTopic lib:T1 ;
    lib:storedOn lib:S1 .

lib:B2 a lib:Book ;
    lib:bookTopic lib:T1 ;
    lib:storedOn lib:S1 .

lib:S1 a lib:Shelf ;
    lib:capacity 2 .

lib:T1 a lib:Topic .
```

#### Rule 4 invalid
```turtle
@prefix lib: <http://example.org/library#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

lib:B1 a lib:Book ;
    lib:bookTopic lib:T1 ;
    lib:storedOn lib:S1 .

lib:B2 a lib:Book ;
    lib:bookTopic lib:T1 ;
    lib:storedOn lib:S1 .

lib:B3 a lib:Book ;
    lib:bookTopic lib:T1 ;
    lib:storedOn lib:S1 .

lib:S1 a lib:Shelf ;
    lib:capacity 2 .

lib:T1 a lib:Topic .
```

#### Rule 5 valid
```turtle
@prefix lib: <http://example.org/library#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

lib:B1 a lib:Book ;
    lib:bookTopic lib:T1 ;
    lib:storedOn lib:S1 ;
    lib:bookSize lib:Large .

lib:S1 a lib:Shelf ;
    lib:capacity 5 ;
    lib:shelfSize lib:Oversized .

lib:T1 a lib:Topic .
```

#### Rule 5 invalid
```turtle
@prefix lib: <http://example.org/library#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

lib:B1 a lib:Book ;
    lib:bookTopic lib:T1 ;
    lib:storedOn lib:S1 ;
    lib:bookSize lib:Large .

lib:S1 a lib:Shelf ;
    lib:capacity 5 ;
    lib:shelfSize lib:NormalShelf .

lib:T1 a lib:Topic .
```

#### Rule 5 valid (value left out)
```turtle
@prefix lib: <http://example.org/library#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

lib:B1 a lib:Book ;
    lib:bookTopic lib:T1 ;
    lib:storedOn lib:S1 .

lib:S1 a lib:Shelf ;
    lib:capacity 5 .

lib:T1 a lib:Topic .
```

#### Rule 5 invalid (value left out)
```turtle
@prefix lib: <http://example.org/library#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

lib:B1 a lib:Book ;
    lib:bookTopic lib:T1 ;
    lib:storedOn lib:S1 ;
    lib:bookSize lib:Large .

lib:S1 a lib:Shelf ;
    lib:capacity 5 .

lib:T1 a lib:Topic .
```

#### Rule 6 valid
```turtle
@prefix lib: <http://example.org/library#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

lib:B1 a lib:Book ;
    lib:bookTopic lib:T1 ;
    lib:storedOn lib:S1 ;
    lib:isRare true .

lib:S1 a lib:Shelf ;
    lib:capacity 5 ;
    lib:collection lib:Special .

lib:T1 a lib:Topic .
```

#### Rule 6 invalid
```turtle
@prefix lib: <http://example.org/library#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

lib:B1 a lib:Book ;
    lib:bookTopic lib:T1 ;
    lib:storedOn lib:S1 ;
    lib:isRare true .

lib:S1 a lib:Shelf ;
    lib:capacity 5 ;
    lib:collection lib:General .

lib:T1 a lib:Topic .
```

#### Rule 6 valid (value left out)
```turtle
@prefix lib: <http://example.org/library#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

lib:B1 a lib:Book ;
    lib:bookTopic lib:T1 ;
    lib:storedOn lib:S1 .

lib:S1 a lib:Shelf ;
    lib:capacity 5 .

lib:T1 a lib:Topic .
```

#### Rule 6 invalid (value left out)
```turtle
@prefix lib: <http://example.org/library#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

lib:B1 a lib:Book ;
    lib:bookTopic lib:T1 ;
    lib:storedOn lib:S1 ;
    lib:isRare true .

lib:S1 a lib:Shelf ;
    lib:capacity 5 .

lib:T1 a lib:Topic .
```

#### Rule 7 valid
```turtle
@prefix lib: <http://example.org/library#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

lib:B1 a lib:Book ;
    lib:bookTopic lib:T1 ;
    lib:storedOn lib:S1 ;
    lib:series lib:Ser1 .

lib:B2 a lib:Book ;
    lib:bookTopic lib:T1 ;
    lib:storedOn lib:S1 ;
    lib:series lib:Ser1 .

lib:S1 a lib:Shelf ;
    lib:capacity 5 .

lib:T1 a lib:Topic .
lib:Ser1 a lib:Series .
```

#### Rule 7 invalid (clause 1)
```turtle
@prefix lib: <http://example.org/library#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

lib:B1 a lib:Book ;
    lib:bookTopic lib:T1 ;
    lib:storedOn lib:S1 ;
    lib:series lib:Ser1 .

lib:B2 a lib:Book ;
    lib:bookTopic lib:T1 ;
    lib:storedOn lib:S2 ;
    lib:series lib:Ser1 .

lib:S1 a lib:Shelf ;
    lib:capacity 5 .

lib:S2 a lib:Shelf ;
    lib:capacity 5 .

lib:T1 a lib:Topic .
lib:Ser1 a lib:Series .
```

#### Rule 7 invalid (clause 2)
```turtle
@prefix lib: <http://example.org/library#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

lib:B1 a lib:Book ;
    lib:bookTopic lib:T1 ;
    lib:storedOn lib:S1 ;
    lib:series lib:Ser1 .

lib:B2 a lib:Book ;
    lib:bookTopic lib:T1 ;
    lib:storedOn lib:S1 .

lib:S1 a lib:Shelf ;
    lib:capacity 5 .

lib:T1 a lib:Topic .
lib:Ser1 a lib:Series .
```