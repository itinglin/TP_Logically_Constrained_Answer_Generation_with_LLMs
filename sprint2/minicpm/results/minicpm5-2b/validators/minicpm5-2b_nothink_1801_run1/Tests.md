#### Rule 1 valid
```turtle
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
@prefix lib: <http://example.org/library#> .

lib:Book1 lib:bookTopic lib:Biology .
lib:Book2 lib:bookTopic lib:Chemistry .
```

#### Rule 1 invalid (clause 1)
```turtle
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
@prefix lib: <http://example.org/library#> .

lib:Book1 .
```

#### Rule 1 invalid (clause 2)
```turtle
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
@prefix lib: <http://example.org/library#> .

lib:Book1 lib:bookTopic lib:Biology .
lib:Book1 lib:bookTopic lib:Chemistry .
```

#### Rule 2 valid
```turtle
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
@prefix lib: <http://example.org/library#> .

lib:Book1 lib:storedOn lib:Shelf1 .
```

#### Rule 2 invalid (clause 1)
```turtle
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
@prefix lib: <http://example.org/library#> .

lib:Book1 .
```

#### Rule 2 invalid (clause 2)
```turtle
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
@prefix lib: <http://example.org/library#> .

lib:Book1 lib:storedOn lib:Shelf1 .
lib:Book1 lib:storedOn lib:Shelf2 .
```

#### Rule 3 valid
```turtle
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
@prefix lib: <http://example.org/library#> .

lib:Book1 lib:bookTopic lib:Biology .
lib:Book1 lib:storedOn lib:Shelf1 .
lib:Book2 lib:bookTopic lib:Genetics .
lib:Book2 lib:storedOn lib:Shelf1 .
```

#### Rule 3 invalid
```turtle
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
@prefix lib: <http://example.org/library#> .

lib:Book1 lib:bookTopic lib:Biology .
lib:Book1 lib:storedOn lib:Shelf1 .
lib:Book2 lib:bookTopic lib:Physics .
lib:Book2 lib:storedOn lib:Shelf1 .
```

#### Rule 4 valid
```turtle
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
@prefix lib: <http://example.org/library#> .

lib:Shelf1 lib:capacity 2 .
lib:Book1 lib:storedOn lib:Shelf1 .
lib:Book2 lib:storedOn lib:Shelf1 .
```

#### Rule 4 invalid
```turtle
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
@prefix lib: <http://example.org/library#> .

lib:Shelf1 lib:capacity 1 .
lib:Book1 lib:storedOn lib:Shelf1 .
lib:Book2 lib:storedOn lib:Shelf1 .
```

#### Rule 5 valid
```turtle
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
@prefix lib: <http://example.org/library#> .

lib:Book1 lib:bookSize "Normal" .
lib:Book1 lib:storedOn lib:Shelf1 .
lib:Shelf1 lib:shelfSize "Normal" .
```

#### Rule 5 invalid (clause 1)
```turtle
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
@prefix lib: <http://example.org/library#> .

lib:Book1 lib:bookSize "Large" .
lib:Book1 lib:storedOn lib:Shelf1 .
lib:Shelf1 lib:shelfSize "Normal" .
```

#### Rule 5 valid (value left out)
```turtle
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
@prefix lib: <http://example.org/library#> .

lib:Book1 lib:storedOn lib:Shelf1 .
lib:Shelf1 lib:shelfSize "Oversized" .
```

#### Rule 5 invalid (value left out)
```turtle
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
@prefix lib: <http://example.org/library#> .

lib:Book1 lib:storedOn lib:Shelf1 .
lib:Shelf1 lib:shelfSize "Oversized" .
lib:Book1 lib:bookSize "Large" .
```

#### Rule 6 valid
```turtle
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
@prefix lib: <http://example.org/library#> .

lib:Book1 lib:isRare true .
lib:Book1 lib:storedOn lib:Shelf1 .
lib:Shelf1 lib:collection "Special" .
```

#### Rule 6 valid (value left out)
```turtle
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
@prefix lib: <http://example.org/library#> .

lib:Book1 lib:isRare true .
lib:Book1 lib:storedOn lib:Shelf1 .
lib:Shelf1 lib:collection "Special" .
```

#### Rule 6 invalid
```turtle
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
@prefix lib: <http://example.org/library#> .

lib:Book1 lib:isRare true .
lib:Book1 lib:storedOn lib:Shelf1 .
lib:Shelf1 lib:collection "General" .
```

#### Rule 6 invalid (value left out)
```turtle
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
@prefix lib: <http://example.org/library#> .

lib:Book1 lib:isRare true .
lib:Book1 lib:storedOn lib:Shelf1 .
lib:Shelf1 lib:collection "Special" .
lib:Book1 lib:isRare false .
```

#### Rule 7 valid
```turtle
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
@prefix lib: <http://example.org/library#> .

lib:Book1 lib:series lib:Series1 .
lib:Book1 lib:storedOn lib:Shelf1 .
lib:Book2 lib:series lib:Series1 .
lib:Book2 lib:storedOn lib:Shelf1 .
```

#### Rule 7 invalid (clause 1)
```turtle
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
@prefix lib: <http://example.org/library#> .

lib:Book1 lib:series lib:Series1 .
lib:Book1 lib:storedOn lib:Shelf1 .
lib:Book2 lib:series lib:Series1 .
lib:Book2 lib:storedOn lib:Shelf2 .
```

#### Rule 7 invalid (clause 2)
```turtle
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
@prefix lib: <http://example.org/library#> .

lib:Book1 lib:series lib:Series1 .
lib:Book1 lib:storedOn lib:Shelf1 .
lib:Book2 lib:series lib:Series2 .
lib:Book2 lib:storedOn lib:Shelf1 .
```
