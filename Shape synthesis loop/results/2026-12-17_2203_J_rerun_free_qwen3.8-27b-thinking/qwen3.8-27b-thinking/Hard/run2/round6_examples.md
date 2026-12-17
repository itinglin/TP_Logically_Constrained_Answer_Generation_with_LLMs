### EXAMPLES

#### Rule 1 valid
```turtle
@prefix : <http://example.org/answer#> .
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:book1 a ex:Book ;
    ex:bookTopic :bio ;
    ex:storedOn :shelf1 .

:shelf1 a ex:Shelf ;
    ex:capacity 5 .

:bio a ex:Topic .
```

#### Rule 1 invalid (clause 1)
```turtle
@prefix : <http://example.org/answer#> .
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:book1 a ex:Book ;
    ex:storedOn :shelf1 .

:shelf1 a ex:Shelf ;
    ex:capacity 5 .
```

#### Rule 1 invalid (clause 2)
```turtle
@prefix : <http://example.org/answer#> .
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:book1 a ex:Book ;
    ex:bookTopic :bio ;
    ex:bookTopic :chem ;
    ex:storedOn :shelf1 .

:shelf1 a ex:Shelf ;
    ex:capacity 5 .

:bio a ex:Topic .

:chem a ex:Topic .
```

#### Rule 2 valid
```turtle
@prefix : <http://example.org/answer#> .
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:book1 a ex:Book ;
    ex:bookTopic :bio ;
    ex:storedOn :shelf1 .

:shelf1 a ex:Shelf ;
    ex:capacity 5 .

:bio a ex:Topic .
```

#### Rule 2 invalid (clause 1)
```turtle
@prefix : <http://example.org/answer#> .
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:book1 a ex:Book ;
    ex:bookTopic :bio .

:shelf1 a ex:Shelf ;
    ex:capacity 5 .

:bio a ex:Topic .
```

#### Rule 2 invalid (clause 2)
```turtle
@prefix : <http://example.org/answer#> .
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:book1 a ex:Book ;
    ex:bookTopic :bio ;
    ex:storedOn :shelf1 ;
    ex:storedOn :shelf2 .

:shelf1 a ex:Shelf ;
    ex:capacity 5 .

:shelf2 a ex:Shelf ;
    ex:capacity 5 .

:bio a ex:Topic .
```

#### Rule 3 valid
```turtle
@prefix : <http://example.org/answer#> .
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:book1 a ex:Book ;
    ex:bookTopic :bio ;
    ex:storedOn :shelf1 .

:book2 a ex:Book ;
    ex:bookTopic :molbio ;
    ex:storedOn :shelf1 .

:shelf1 a ex:Shelf ;
    ex:capacity 5 .

:bio a ex:Topic .

:molbio a ex:Topic ;
    ex:ParentTopic :bio .
```

#### Rule 3 invalid
```turtle
@prefix : <http://example.org/answer#> .
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:book1 a ex:Book ;
    ex:bookTopic :bio ;
    ex:storedOn :shelf1 .

:book2 a ex:Book ;
    ex:bookTopic :chem ;
    ex:storedOn :shelf1 .

:shelf1 a ex:Shelf ;
    ex:capacity 5 .

:bio a ex:Topic .

:chem a ex:Topic .
```

#### Rule 4 valid
```turtle
@prefix : <http://example.org/answer#> .
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:book1 a ex:Book ;
    ex:bookTopic :bio ;
    ex:storedOn :shelf1 .

:book2 a ex:Book ;
    ex:bookTopic :bio ;
    ex:storedOn :shelf1 .

:shelf1 a ex:Shelf ;
    ex:capacity 3 .

:bio a ex:Topic .
```

#### Rule 4 invalid
```turtle
@prefix : <http://example.org/answer#> .
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:book1 a ex:Book ;
    ex:bookTopic :bio ;
    ex:storedOn :shelf1 .

:book2 a ex:Book ;
    ex:bookTopic :bio ;
    ex:storedOn :shelf1 .

:book3 a ex:Book ;
    ex:bookTopic :bio ;
    ex:storedOn :shelf1 .

:book4 a ex:Book ;
    ex:bookTopic :bio ;
    ex:storedOn :shelf1 .

:shelf1 a ex:Shelf ;
    ex:capacity 3 .

:bio a ex:Topic .
```

#### Rule 5 valid
```turtle
@prefix : <http://example.org/answer#> .
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:book1 a ex:Book ;
    ex:bookTopic :bio ;
    ex:storedOn :shelf1 ;
    ex:bookSize ex:Large .

:shelf1 a ex:Shelf ;
    ex:capacity 5 ;
    ex:shelfSize ex:Oversized .

:bio a ex:Topic .
```

#### Rule 5 invalid (clause 1)
```turtle
@prefix : <http://example.org/answer#> .
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:book1 a ex:Book ;
    ex:bookTopic :bio ;
    ex:storedOn :shelf1 ;
    ex:bookSize ex:Large .

:shelf1 a ex:Shelf ;
    ex:capacity 5 ;
    ex:shelfSize ex:Normal .

:bio a ex:Topic .
```

#### Rule 5 valid (value left out)
```turtle
@prefix : <http://example.org/answer#> .
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:book1 a ex:Book ;
    ex:bookTopic :bio ;
    ex:storedOn :shelf1 .

:shelf1 a ex:Shelf ;
    ex:capacity 5 .

:bio a ex:Topic .
```

#### Rule 5 invalid (value left out)
```turtle
@prefix : <http://example.org/answer#> .
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:book1 a ex:Book ;
    ex:bookTopic :bio ;
    ex:storedOn :shelf1 ;
    ex:bookSize ex:Large .

:shelf1 a ex:Shelf ;
    ex:capacity 5 .

:bio a ex:Topic .
```

#### Rule 6 valid
```turtle
@prefix : <http://example.org/answer#> .
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:book1 a ex:Book ;
    ex:bookTopic :bio ;
    ex:storedOn :shelf1 ;
    ex:isRare true .

:shelf1 a ex:Shelf ;
    ex:capacity 5 ;
    ex:collection ex:Special .

:bio a ex:Topic .
```

#### Rule 6 invalid (clause 1)
```turtle
@prefix : <http://example.org/answer#> .
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:book1 a ex:Book ;
    ex:bookTopic :bio ;
    ex:storedOn :shelf1 ;
    ex:isRare true .

:shelf1 a ex:Shelf ;
    ex:capacity 5 ;
    ex:collection ex:General .

:bio a ex:Topic .
```

#### Rule 6 valid (value left out)
```turtle
@prefix : <http://example.org/answer#> .
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:book1 a ex:Book ;
    ex:bookTopic :bio ;
    ex:storedOn :shelf1 .

:shelf1 a ex:Shelf ;
    ex:capacity 5 .

:bio a ex:Topic .
```

#### Rule 6 invalid (value left out)
```turtle
@prefix : <http://example.org/answer#> .
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:book1 a ex:Book ;
    ex:bookTopic :bio ;
    ex:storedOn :shelf1 ;
    ex:isRare true .

:shelf1 a ex:Shelf ;
    ex:capacity 5 .

:bio a ex:Topic .
```

#### Rule 7 valid
```turtle
@prefix : <http://example.org/answer#> .
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:book1 a ex:Book ;
    ex:bookTopic :bio ;
    ex:storedOn :shelf1 ;
    ex:series :seriesA .

:book2 a ex:Book ;
    ex:bookTopic :bio ;
    ex:storedOn :shelf1 ;
    ex:series :seriesA .

:shelf1 a ex:Shelf ;
    ex:capacity 5 .

:bio a ex:Topic .

:seriesA a ex:Series .
```

#### Rule 7 invalid (clause 1)
```turtle
@prefix : <http://example.org/answer#> .
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:book1 a ex:Book ;
    ex:bookTopic :bio ;
    ex:storedOn :shelf1 ;
    ex:series :seriesA .

:book2 a ex:Book ;
    ex:bookTopic :bio ;
    ex:storedOn :shelf2 ;
    ex:series :seriesA .

:shelf1 a ex:Shelf ;
    ex:capacity 5 .

:shelf2 a ex:Shelf ;
    ex:capacity 5 .

:bio a ex:Topic .

:seriesA a ex:Series .
```

#### Rule 7 invalid (clause 2)
```turtle
@prefix : <http://example.org/answer#> .
@prefix ex: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:book1 a ex:Book ;
    ex:bookTopic :bio ;
    ex:storedOn :shelf1 ;
    ex:series :seriesA .

:book2 a ex:Book ;
    ex:bookTopic :bio ;
    ex:storedOn :shelf1 .

:shelf1 a ex:Shelf ;
    ex:capacity 5 .

:bio a ex:Topic .

:seriesA a ex:Series .
```