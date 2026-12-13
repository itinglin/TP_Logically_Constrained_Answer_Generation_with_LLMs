#### Rule 1 valid
```turtle
@prefix book: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

book:book1 a book:Book ;
    book:bookTopic book:topic1 ;
    book:storedOn book:shelf1 .

book:shelf1 a book:Shelf ;
    book:capacity "1"^^xsd:nonNegativeInteger .

book:topic1 a book:Topic .
```

#### Rule 1 invalid
```turtle
@prefix book: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

book:book1 a book:Book ;
    book:bookTopic book:topic1 ;
    book:bookTopic book:topic2 ;
    book:storedOn book:shelf1 .

book:shelf1 a book:Shelf ;
    book:capacity "1"^^xsd:nonNegativeInteger .

book:topic1 a book:Topic .
book:topic2 a book:Topic .
```

#### Rule 2 valid
```turtle
@prefix book: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

book:book1 a book:Book ;
    book:bookTopic book:topic1 ;
    book:storedOn book:shelf1 .

book:shelf1 a book:Shelf ;
    book:capacity "1"^^xsd:nonNegativeInteger .

book:topic1 a book:Topic .
```

#### Rule 2 invalid
```turtle
@prefix book: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

book:book1 a book:Book ;
    book:bookTopic book:topic1 ;
    book:storedOn book:shelf1 ;
    book:storedOn book:shelf2 .

book:shelf1 a book:Shelf ;
    book:capacity "1"^^xsd:nonNegativeInteger .

book:shelf2 a book:Shelf ;
    book:capacity "1"^^xsd:nonNegativeInteger .

book:topic1 a book:Topic .
```

#### Rule 3 valid
```turtle
@prefix book: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

# This test case specifically addresses the reviewer's concern:
# Two books with the SAME topic that has NO parent.
book:book1 a book:Book ;
    book:bookTopic book:Chemistry ;
    book:storedOn book:shelf1 .

book:book2 a book:Book ;
    book:bookTopic book:Chemistry ;
    book:storedOn book:shelf1 .

book:shelf1 a book:Shelf ;
    book:capacity "2"^^xsd:nonNegativeInteger .

book:Chemistry a book:Topic .
```

#### Rule 3 invalid
```turtle
@prefix book: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

# Two books with DIFFERENT topics that are NOT compatible (no parent link, different parents)
book:book1 a book:Book ;
    book:bookTopic book:Chemistry ;
    book:storedOn book:shelf1 .

book:book2 a book:Book ;
    book:bookTopic book:Physics ;
    book:storedOn book:shelf1 .

book:shelf1 a book:Shelf ;
    book:capacity "2"^^xsd:nonNegativeInteger .

book:Chemistry a book:Topic .
book:Physics a book:Topic .
```

#### Rule 4 valid
```turtle
@prefix book: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

book:book1 a book:Book ;
    book:bookTopic book:topic1 ;
    book:storedOn book:shelf1 .

book:shelf1 a book:Shelf ;
    book:capacity "1"^^xsd:nonNegativeInteger .

book:topic1 a book:Topic .
```

#### Rule 4 invalid
```turtle
@prefix book: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

book:book1 a book:Book ;
    book:bookTopic book:topic1 ;
    book:storedOn book:shelf1 .

book:book2 a book:Book ;
    book:bookTopic book:topic1 ;
    book:storedOn book:shelf1 .

book:shelf1 a book:Shelf ;
    book:capacity "1"^^xsd:nonNegativeInteger .

book:topic1 a book:Topic .
```

#### Rule 5 valid
```turtle
@prefix book: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

book:book1 a book:Book ;
    book:bookTopic book:topic1 ;
    book:bookSize book:Large ;
    book:storedOn book:shelf1 .

book:shelf1 a book:Shelf ;
    book:capacity "1"^^xsd:nonNegativeInteger ;
    book:shelfSize book:Oversized .

book:topic1 a book:Topic .
```

#### Rule 5 invalid
```turtle
@prefix book: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

book:book1 a book:Book ;
    book:bookTopic book:topic1 ;
    book:bookSize book:Large ;
    book:storedOn book:shelf1 .

book:shelf1 a book:Shelf ;
    book:capacity "1"^^xsd:nonNegativeInteger ;
    book:shelfSize book:Normal .

book:topic1 a book:Topic .
```

#### Rule 6 valid
```turtle
@prefix book: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

book:book1 a book:Book ;
    book:bookTopic book:topic1 ;
    book:isRare true ;
    book:storedOn book:shelf1 .

book:shelf1 a book:Shelf ;
    book:capacity "1"^^xsd:nonNegativeInteger ;
    book:collection book:Special .

book:topic1 a book:Topic .
```

#### Rule 6 invalid
```turtle
@prefix book: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

book:book1 a book:Book ;
    book:bookTopic book:topic1 ;
    book:isRare true ;
    book:storedOn book:shelf1 .

book:shelf1 a book:Shelf ;
    book:capacity "1"^^xsd:nonNegativeInteger ;
    book:collection book:General .

book:topic1 a book:Topic .
```

#### Rule 7 valid
```turtle
@prefix book: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

book:book1 a book:Book ;
    book:bookTopic book:topic1 ;
    book:series book:series1 ;
    book:storedOn book:shelf1 .

book:book2 a book:Book ;
    book:bookTopic book:topic1 ;
    book:series book:series1 ;
    book:storedOn book:shelf1 .

book:shelf1 a book:Shelf ;
    book:capacity "2"^^xsd:nonNegativeInteger .

book:topic1 a book:Topic .
book:series1 a book:Series .
```

#### Rule 7 invalid
```turtle
@prefix book: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

book:book1 a book:Book ;
    book:bookTopic book:topic1 ;
    book:series book:series1 ;
    book:storedOn book:shelf1 .

book:book2 a book:Book ;
    book:bookTopic book:topic1 ;
    book:series book:series1 ;
    book:storedOn book:shelf2 .

book:shelf1 a book:Shelf ;
    book:capacity "1"^^xsd:nonNegativeInteger .

book:shelf2 a book:Shelf ;
    book:capacity "1"^^xsd:nonNegativeInteger .

book:topic1 a book:Topic .
book:series1 a book:Series .
```

#### Rule 9 valid
```turtle
@prefix book: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

book:book1 a book:Book ;
    book:bookTopic book:topic1 ;
    book:storedOn book:shelf1 .

book:shelf1 a book:Shelf ;
    book:capacity "1"^^xsd:nonNegativeInteger .

book:topic1 a book:Topic ;
    book:parentTopic book:topic2 .

book:topic2 a book:Topic .
```

#### Rule 9 invalid
```turtle
@prefix book: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

book:book1 a book:Book ;
    book:bookTopic book:topic1 ;
    book:storedOn book:shelf1 .

book:shelf1 a book:Shelf ;
    book:capacity "1"^^xsd:nonNegativeInteger .

book:topic1 a book:Topic ;
    book:parentTopic book:series1 .

book:series1 a book:Series .
```
