#### Rule 1 valid
```turtle
@prefix lib: <http://example.org/library#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .

lib:B1 a lib:Book ;
    lib:bookTopic lib:T1 ;
    lib:storedOn lib:S1 .

lib:T1 a lib:Topic .
lib:S1 a lib:Shelf ;
    lib:capacity 1 .
```

#### Rule 1 invalid
```turtle
@prefix lib: <http://example.org/library#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .

lib:B1 a lib:Book ;
    lib:bookTopic lib:T1 ;
    lib:bookTopic lib:T2 ;
    lib:storedOn lib:S1 .

lib:T1 a lib:Topic .
lib:T2 a lib:Topic .
lib:S1 a lib:Shelf ;
    lib:capacity 1 .
```

#### Rule 2 valid
```turtle
@prefix lib: <http://example.org/library#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .

lib:B1 a lib:Book ;
    lib:bookTopic lib:T1 ;
    lib:storedOn lib:S1 .

lib:T1 a lib:Topic .
lib:S1 a lib:Shelf ;
    lib:capacity 1 .
```

#### Rule 2 invalid
```turtle
@prefix lib: <http://example.org/library#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .

lib:B1 a lib:Book ;
    lib:bookTopic lib:T1 ;
    lib:storedOn lib:S1 ;
    lib:storedOn lib:S2 .

lib:T1 a lib:Topic .
lib:S1 a lib:Shelf ;
    lib:capacity 1 .
lib:S2 a lib:Shelf ;
    lib:capacity 1 .
```

#### Rule 3 valid
```turtle
@prefix lib: <http://example.org/library#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .

lib:B1 a lib:Book ;
    lib:bookTopic lib:T1 ;
    lib:storedOn lib:S1 .
lib:B2 a lib:Book ;
    lib:bookTopic lib:T2 ;
    lib:storedOn lib:S1 .

lib:T1 a lib:Topic ;
    lib:parentTopic lib:T3 .
lib:T2 a lib:Topic ;
    lib:parentTopic lib:T3 .
lib:T3 a lib:Topic .
lib:S1 a lib:Shelf ;
    lib:capacity 2 .
```

#### Rule 3 invalid
```turtle
@prefix lib: <http://example.org/library#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .

lib:B1 a lib:Book ;
    lib:bookTopic lib:T1 ;
    lib:storedOn lib:S1 .
lib:B2 a lib:Book ;
    lib:bookTopic lib:T2 ;
    lib:storedOn lib:S1 .

lib:T1 a lib:Topic ;
    lib:parentTopic lib:T3 .
lib:T2 a lib:Topic ;
    lib:parentTopic lib:T4 .
lib:T3 a lib:Topic .
lib:T4 a lib:Topic .
lib:S1 a lib:Shelf ;
    lib:capacity 2 .
```

#### Rule 4 valid
```turtle
@prefix lib: <http://example.org/library#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .

lib:B1 a lib:Book ;
    lib:bookTopic lib:T1 ;
    lib:storedOn lib:S1 .
lib:B2 a lib:Book ;
    lib:bookTopic lib:T1 ;
    lib:storedOn lib:S1 .

lib:T1 a lib:Topic .
lib:S1 a lib:Shelf ;
    lib:capacity 2 .
```

#### Rule 4 invalid
```turtle
@prefix lib: <http://example.org/library#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .

lib:B1 a lib:Book ;
    lib:bookTopic lib:T1 ;
    lib:storedOn lib:S1 .
lib:B2 a lib:Book ;
    lib:bookTopic lib:T1 ;
    lib:storedOn lib:S1 .

lib:T1 a lib:Topic .
lib:S1 a lib:Shelf ;
    lib:capacity 1 .
```

#### Rule 5 valid
```turtle
@prefix lib: <http://example.org/library#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .

lib:B1 a lib:Book ;
    lib:bookTopic lib:T1 ;
    lib:storedOn lib:S1 ;
    lib:bookSize lib:Large .

lib:T1 a lib:Topic .
lib:S1 a lib:Shelf ;
    lib:capacity 1 ;
    lib:shelfSize lib:Oversized .
```

#### Rule 5 invalid
```turtle
@prefix lib: <http://example.org/library#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .

lib:B1 a lib:Book ;
    lib:bookTopic lib:T1 ;
    lib:storedOn lib:S1 ;
    lib:bookSize lib:Large .

lib:T1 a lib:Topic .
lib:S1 a lib:Shelf ;
    lib:capacity 1 ;
    lib:shelfSize lib:Normal .
```

#### Rule 6 valid
```turtle
@prefix lib: <http://example.org/library#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .

lib:B1 a lib:Book ;
    lib:bookTopic lib:T1 ;
    lib:storedOn lib:S1 ;
    lib:isRare true .

lib:T1 a lib:Topic .
lib:S1 a lib:Shelf ;
    lib:capacity 1 ;
    lib:collection lib:Special .
```

#### Rule 6 invalid
```turtle
@prefix lib: <http://example.org/library#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .

lib:B1 a lib:Book ;
    lib:bookTopic lib:T1 ;
    lib:storedOn lib:S1 ;
    lib:isRare true .

lib:T1 a lib:Topic .
lib:S1 a lib:Shelf ;
    lib:capacity 1 ;
    lib:collection lib:General .
```

#### Rule 7 valid
```turtle
@prefix lib: <http://example.org/library#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .

lib:B1 a lib:Book ;
    lib:bookTopic lib:T1 ;
    lib:storedOn lib:S1 ;
    lib:series lib:Ser1 .
lib:B2 a lib:Book ;
    lib:bookTopic lib:T1 ;
    lib:storedOn lib:S1 ;
    lib:series lib:Ser1 .

lib:T1 a lib:Topic .
lib:Ser1 a lib:Series .
lib:S1 a lib:Shelf ;
    lib:capacity 2 .
```

#### Rule 7 invalid
```turtle
@prefix lib: <http://example.org/library#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .

lib:B1 a lib:Book ;
    lib:bookTopic lib:T1 ;
    lib:storedOn lib:S1 ;
    lib:series lib:Ser1 .
lib:B2 a lib:Book ;
    lib:bookTopic lib:T1 ;
    lib:storedOn lib:S2 ;
    lib:series lib:Ser1 .

lib:T1 a lib:Topic .
lib:Ser1 a lib:Series .
lib:S1 a lib:Shelf ;
    lib:capacity 1 .
lib:S2 a lib:Shelf ;
    lib:capacity 1 .
```

#### Rule 9 valid
```turtle
@prefix lib: <http://example.org/library#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .

lib:B1 a lib:Book ;
    lib:bookTopic lib:T1 ;
    lib:storedOn lib:S1 .
lib:B2 a lib:Book ;
    lib:bookTopic lib:T2 ;
    lib:storedOn lib:S1 .

lib:T1 a lib:Topic ;
    lib:parentTopic lib:T3 .
lib:T2 a lib:Topic ;
    lib:parentTopic lib:T3 .
lib:T3 a lib:Topic .
lib:S1 a lib:Shelf ;
    lib:capacity 2 .
```

#### Rule 9 invalid
```turtle
@prefix lib: <http://example.org/library#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .

lib:B1 a lib:Book ;
    lib:bookTopic lib:T1 ;
    lib:storedOn lib:S1 .
lib:B2 a lib:Book ;
    lib:bookTopic lib:T2 ;
    lib:storedOn lib:S1 .

lib:T1 a lib:Topic ;
    lib:parentTopic lib:T3 .
lib:T2 a lib:Topic ;
    lib:parentTopic lib:T4 .
lib:T3 a lib:Topic .
lib:T4 a lib:Topic .
lib:S1 a lib:Shelf ;
    lib:capacity 2 .
```
