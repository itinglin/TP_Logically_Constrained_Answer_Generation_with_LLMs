### EXAMPLES

#### Rule 1 valid
```turtle
@prefix lib: <http://example.org/library#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

lib:Bio a lib:Topic .
lib:Shelf1 a lib:Shelf ; lib:capacity 2 .
lib:Book1 a lib:Book ; lib:bookTopic lib:Bio ; lib:storedOn lib:Shelf1 .
```

#### Rule 1 invalid (clause 1)
```turtle
@prefix lib: <http://example.org/library#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

lib:Shelf1 a lib:Shelf ; lib:capacity 2 .
lib:Book1 a lib:Book ; lib:storedOn lib:Shelf1 .
```

#### Rule 1 invalid (clause 2)
```turtle
@prefix lib: <http://example.org/library#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

lib:Bio a lib:Topic .
lib:Chem a lib:Topic .
lib:Shelf1 a lib:Shelf ; lib:capacity 2 .
lib:Book1 a lib:Book ; lib:bookTopic lib:Bio ; lib:bookTopic lib:Chem ; lib:storedOn lib:Shelf1 .
```

#### Rule 2 valid
```turtle
@prefix lib: <http://example.org/library#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

lib:Bio a lib:Topic .
lib:Shelf1 a lib:Shelf ; lib:capacity 2 .
lib:Book1 a lib:Book ; lib:bookTopic lib:Bio ; lib:storedOn lib:Shelf1 .
```

#### Rule 2 invalid (clause 1)
```turtle
@prefix lib: <http://example.org/library#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

lib:Bio a lib:Topic .
lib:Book1 a lib:Book ; lib:bookTopic lib:Bio .
```

#### Rule 2 invalid (clause 2)
```turtle
@prefix lib: <http://example.org/library#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

lib:Bio a lib:Topic .
lib:Shelf1 a lib:Shelf ; lib:capacity 2 .
lib:Shelf2 a lib:Shelf ; lib:capacity 2 .
lib:Book1 a lib:Book ; lib:bookTopic lib:Bio ; lib:storedOn lib:Shelf1 ; lib:storedOn lib:Shelf2 .
```

#### Rule 3 valid
```turtle
@prefix lib: <http://example.org/library#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

lib:Bio a lib:Topic .
lib:MolBio a lib:Topic ; lib:ParentTopic lib:Bio .
lib:Genetics a lib:Topic ; lib:ParentTopic lib:Bio .
lib:Shelf1 a lib:Shelf ; lib:capacity 3 .
lib:Book1 a lib:Book ; lib:bookTopic lib:MolBio ; lib:storedOn lib:Shelf1 .
lib:Book2 a lib:Book ; lib:bookTopic lib:Genetics ; lib:storedOn lib:Shelf1 .
```

#### Rule 3 invalid
```turtle
@prefix lib: <http://example.org/library#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

lib:Bio a lib:Topic .
lib:Chem a lib:Topic .
lib:Shelf1 a lib:Shelf ; lib:capacity 3 .
lib:Book1 a lib:Book ; lib:bookTopic lib:Bio ; lib:storedOn lib:Shelf1 .
lib:Book2 a lib:Book ; lib:bookTopic lib:Chem ; lib:storedOn lib:Shelf1 .
```

#### Rule 4 valid
```turtle
@prefix lib: <http://example.org/library#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

lib:Bio a lib:Topic .
lib:Shelf1 a lib:Shelf ; lib:capacity 2 .
lib:Book1 a lib:Book ; lib:bookTopic lib:Bio ; lib:storedOn lib:Shelf1 .
lib:Book2 a lib:Book ; lib:bookTopic lib:Bio ; lib:storedOn lib:Shelf1 .
```

#### Rule 4 invalid
```turtle
@prefix lib: <http://example.org/library#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

lib:Bio a lib:Topic .
lib:Shelf1 a lib:Shelf ; lib:capacity 1 .
lib:Book1 a lib:Book ; lib:bookTopic lib:Bio ; lib:storedOn lib:Shelf1 .
lib:Book2 a lib:Book ; lib:bookTopic lib:Bio ; lib:storedOn lib:Shelf1 .
```

#### Rule 5 valid
```turtle
@prefix lib: <http://example.org/library#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

lib:Bio a lib:Topic .
lib:Shelf1 a lib:Shelf ; lib:capacity 2 ; lib:shelfSize lib:Oversized .
lib:Book1 a lib:Book ; lib:bookTopic lib:Bio ; lib:storedOn lib:Shelf1 ; lib:bookSize lib:Large .
```

#### Rule 5 invalid
```turtle
@prefix lib: <http://example.org/library#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

lib:Bio a lib:Topic .
lib:Shelf1 a lib:Shelf ; lib:capacity 2 ; lib:shelfSize lib:NormalShelf .
lib:Book1 a lib:Book ; lib:bookTopic lib:Bio ; lib:storedOn lib:Shelf1 ; lib:bookSize lib:Large .
```

#### Rule 5 valid (value left out)
```turtle
@prefix lib: <http://example.org/library#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

lib:Bio a lib:Topic .
lib:Shelf1 a lib:Shelf ; lib:capacity 2 .
lib:Book1 a lib:Book ; lib:bookTopic lib:Bio ; lib:storedOn lib:Shelf1 .
```

#### Rule 5 invalid (value left out)
```turtle
@prefix lib: <http://example.org/library#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

lib:Bio a lib:Topic .
lib:Shelf1 a lib:Shelf ; lib:capacity 2 ; lib:shelfSize lib:NormalShelf .
lib:Book1 a lib:Book ; lib:bookTopic lib:Bio ; lib:storedOn lib:Shelf1 ; lib:bookSize lib:Large .
```

#### Rule 6 valid
```turtle
@prefix lib: <http://example.org/library#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

lib:Bio a lib:Topic .
lib:Shelf1 a lib:Shelf ; lib:capacity 2 ; lib:collection lib:Special .
lib:Book1 a lib:Book ; lib:bookTopic lib:Bio ; lib:storedOn lib:Shelf1 ; lib:isRare true .
```

#### Rule 6 invalid
```turtle
@prefix lib: <http://example.org/library#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

lib:Bio a lib:Topic .
lib:Shelf1 a lib:Shelf ; lib:capacity 2 ; lib:collection lib:General .
lib:Book1 a lib:Book ; lib:bookTopic lib:Bio ; lib:storedOn lib:Shelf1 ; lib:isRare true .
```

#### Rule 6 valid (value left out)
```turtle
@prefix lib: <http://example.org/library#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

lib:Bio a lib:Topic .
lib:Shelf1 a lib:Shelf ; lib:capacity 2 .
lib:Book1 a lib:Book ; lib:bookTopic lib:Bio ; lib:storedOn lib:Shelf1 .
```

#### Rule 6 invalid (value left out)
```turtle
@prefix lib: <http://example.org/library#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

lib:Bio a lib:Topic .
lib:Shelf1 a lib:Shelf ; lib:capacity 2 .
lib:Book1 a lib:Book ; lib:bookTopic lib:Bio ; lib:storedOn lib:Shelf1 ; lib:isRare true .
```

#### Rule 7 valid
```turtle
@prefix lib: <http://example.org/library#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

lib:Bio a lib:Topic .
lib:Series1 a lib:Series .
lib:Shelf1 a lib:Shelf ; lib:capacity 3 .
lib:Book1 a lib:Book ; lib:bookTopic lib:Bio ; lib:storedOn lib:Shelf1 ; lib:series lib:Series1 .
lib:Book2 a lib:Book ; lib:bookTopic lib:Bio ; lib:storedOn lib:Shelf1 ; lib:series lib:Series1 .
```

#### Rule 7 invalid (clause 1)
```turtle
@prefix lib: <http://example.org/library#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

lib:Bio a lib:Topic .
lib:Series1 a lib:Series .
lib:Shelf1 a lib:Shelf ; lib:capacity 3 .
lib:Shelf2 a lib:Shelf ; lib:capacity 3 .
lib:Book1 a lib:Book ; lib:bookTopic lib:Bio ; lib:storedOn lib:Shelf1 ; lib:series lib:Series1 .
lib:Book2 a lib:Book ; lib:bookTopic lib:Bio ; lib:storedOn lib:Shelf2 ; lib:series lib:Series1 .
```

#### Rule 7 invalid (clause 2)
```turtle
@prefix lib: <http://example.org/library#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

lib:Bio a lib:Topic .
lib:Series1 a lib:Series .
lib:Shelf1 a lib:Shelf ; lib:capacity 3 .
lib:Book1 a lib:Book ; lib:bookTopic lib:Bio ; lib:storedOn lib:Shelf1 ; lib:series lib:Series1 .
lib:Book2 a lib:Book ; lib:bookTopic lib:Bio ; lib:storedOn lib:Shelf1 .
```