#### Rule 1 valid
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book2 a ex:Book ;
    ex:bookTopic ex:Chemistry .

ex:Shelf1 a ex:Shelf ;
    ex:capacity 2 .

ex:Shelf2 a ex:Shelf ;
    ex:capacity 1 .

ex:Book1 ex:storedOn ex:Shelf1 .
ex:Book2 ex:storedOn ex:Shelf2 .
```

#### Rule 1 invalid (clause 1)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book .

ex:Shelf1 a ex:Shelf ;
    ex:capacity 1 .

ex:Book1 ex:storedOn ex:Shelf1 .
```

#### Rule 1 invalid (clause 2)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology ;
    ex:bookTopic ex:Chemistry .

ex:Shelf1 a ex:Shelf ;
    ex:capacity 1 .

ex:Book1 ex:storedOn ex:Shelf1 .
```

#### Rule 2 valid
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:capacity 1 .

ex:Book2 a ex:Book ;
    ex:bookTopic ex:Chemistry .

ex:Book2 ex:storedOn ex:Shelf1 .
```

#### Rule 2 invalid (clause 1)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .
ex:Book1 ex:storedOn ex:Shelf2 .

ex:Shelf1 a ex:Shelf ;
    ex:capacity 1 .

ex:Shelf2 a ex:Shelf ;
    ex:capacity 1 .
```

#### Rule 2 invalid (clause 2)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:capacity 1 .

ex:Book1 ex:storedOn ex:Shelf2 .

ex:Shelf2 a ex:Shelf ;
    ex:capacity 1 .
```

#### Rule 3 valid
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Book2 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book2 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:capacity 2 .
```

#### Rule 3 invalid (clause 1)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Book2 a ex:Book ;
    ex:bookTopic ex:Chemistry .

ex:Book2 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:capacity 2 .
```

#### Rule 3 invalid (clause 2)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Book2 a ex:Book ;
    ex:bookTopic ex:Chemistry .

ex:Book2 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:capacity 2 .
```

#### Rule 4 valid
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Book2 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book2 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:capacity 2 .
```

#### Rule 4 invalid
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Book2 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book2 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:capacity 1 .
```

#### Rule 5 valid
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:shelfSize ex:NormalSize .

ex:Shelf1 ex:capacity 1 .
```

#### Rule 5 invalid (clause 3)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:capacity 1 .

ex:Book1 ex:bookSize ex:Large .
```

#### Rule 5 valid (value left out)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:shelfSize ex:NormalSize .

ex:Shelf1 ex:capacity 1 .
```

#### Rule 5 invalid (value left out)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:capacity 1 .

ex:Book1 ex:bookSize ex:Large .
```

#### Rule 6 valid
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:collection ex:General .

ex:Shelf1 ex:capacity 1 .
```

#### Rule 6 invalid (clause 3)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:capacity 1 .

ex:Book1 ex:isRare ex:false .
```

#### Rule 6 valid (value left out)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:collection ex:General .

ex:Shelf1 ex:capacity 1 .
```

#### Rule 6 invalid (value left out)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:capacity 1 .

ex:Book1 ex:isRare ex:true .
```

#### Rule 7 valid
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology ;
    ex:series ex:Series1 .

ex:Book2 a ex:Book ;
    ex:bookTopic ex:Biology ;
    ex:series ex:Series1 .

ex:Shelf1 a ex:Shelf ;
    ex:capacity 2 .

ex:Book1 ex:storedOn ex:Shelf1 .
ex:Book2 ex:storedOn ex:Shelf1 .
```

#### Rule 7 invalid (clause 1)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology ;
    ex:series ex:Series1 .

ex:Book2 a ex:Book ;
    ex:bookTopic ex:Biology ;
    ex:series ex:Series1 .

ex:Shelf1 a ex:Shelf ;
    ex:capacity 2 .

ex:Book1 ex:storedOn ex:Shelf1 .
ex:Book2 ex:storedOn ex:Shelf2 .
```

#### Rule 7 invalid (clause 2)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology ;
    ex:series ex:Series1 .

ex:Book2 a ex:Book ;
    ex:bookTopic ex:Biology ;
    ex:series ex:Series1 .

ex:Shelf1 a ex:Shelf ;
    ex:capacity 2 .

ex:Book1 ex:storedOn ex:Shelf1 .
ex:Book2 ex:storedOn ex:Shelf1 .

ex:Book3 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book3 ex:storedOn ex:Shelf1 .
```

#### Rule 5 invalid (clause 2)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:shelfSize ex:NormalSize .

ex:Book1 ex:bookSize ex:Large .
```

#### Rule 5 invalid (clause 1)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:shelfSize ex:NormalSize .

ex:Book1 ex:bookSize ex:Large .
```

#### Rule 6 invalid (clause 1)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:collection ex:General .

ex:Book1 ex:isRare ex:true .
```

#### Rule 6 invalid (clause 2)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:collection ex:General .

ex:Book1 ex:isRare ex:false .
```

#### Rule 6 invalid (clause 3)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:capacity 1 .

ex:Book1 ex:isRare ex:false .
```

#### Rule 6 invalid (clause 1)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:collection ex:General .

ex:Book1 ex:isRare ex:true .
```

#### Rule 6 invalid (clause 2)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:collection ex:General .

ex:Book1 ex:isRare ex:false .
```

#### Rule 6 invalid (clause 3)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:capacity 1 .

ex:Book1 ex:isRare ex:false .
```

#### Rule 6 invalid (clause 1)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:collection ex:General .

ex:Book1 ex:isRare ex:true .
```

#### Rule 6 invalid (clause 2)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:collection ex:General .

ex:Book1 ex:isRare ex:false .
```

#### Rule 6 invalid (clause 3)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:capacity 1 .

ex:Book1 ex:isRare ex:false .
```

#### Rule 6 invalid (clause 1)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:collection ex:General .

ex:Book1 ex:isRare ex:true .
```

#### Rule 6 invalid (clause 2)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:collection ex:General .

ex:Book1 ex:isRare ex:false .
```

#### Rule 6 invalid (clause 3)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:capacity 1 .

ex:Book1 ex:isRare ex:false .
```

#### Rule 6 invalid (clause 1)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:collection ex:General .

ex:Book1 ex:isRare ex:true .
```

#### Rule 6 invalid (clause 2)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:collection ex:General .

ex:Book1 ex:isRare ex:false .
```

#### Rule 6 invalid (clause 3)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:capacity 1 .

ex:Book1 ex:isRare ex:false .
```

#### Rule 6 invalid (clause 1)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:collection ex:General .

ex:Book1 ex:isRare ex:true .
```

#### Rule 6 invalid (clause 2)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:collection ex:General .

ex:Book1 ex:isRare ex:false .
```

#### Rule 6 invalid (clause 3)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:capacity 1 .

ex:Book1 ex:isRare ex:false .
```

#### Rule 6 invalid (clause 1)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:collection ex:General .

ex:Book1 ex:isRare ex:true .
```

#### Rule 6 invalid (clause 2)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:collection ex:General .

ex:Book1 ex:isRare ex:false .
```

#### Rule 6 invalid (clause 3)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:capacity 1 .

ex:Book1 ex:isRare ex:false .
```

#### Rule 6 invalid (clause 1)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:collection ex:General .

ex:Book1 ex:isRare ex:true .
```

#### Rule 6 invalid (clause 2)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:collection ex:General .

ex:Book1 ex:isRare ex:false .
```

#### Rule 6 invalid (clause 3)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:capacity 1 .

ex:Book1 ex:isRare ex:false .
```

#### Rule 6 invalid (clause 1)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:collection ex:General .

ex:Book1 ex:isRare ex:true .
```

#### Rule 6 invalid (clause 2)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:collection ex:General .

ex:Book1 ex:isRare ex:false .
```

#### Rule 6 invalid (clause 3)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:capacity 1 .

ex:Book1 ex:isRare ex:false .
```

#### Rule 6 invalid (clause 1)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:collection ex:General .

ex:Book1 ex:isRare ex:true .
```

#### Rule 6 invalid (clause 2)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:collection ex:General .

ex:Book1 ex:isRare ex:false .
```

#### Rule 6 invalid (clause 3)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:capacity 1 .

ex:Book1 ex:isRare ex:false .
```

#### Rule 6 invalid (clause 1)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:collection ex:General .

ex:Book1 ex:isRare ex:true .
```

#### Rule 6 invalid (clause 2)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:collection ex:General .

ex:Book1 ex:isRare ex:false .
```

#### Rule 6 invalid (clause 3)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:capacity 1 .

ex:Book1 ex:isRare ex:false .
```

#### Rule 6 invalid (clause 1)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:collection ex:General .

ex:Book1 ex:isRare ex:true .
```

#### Rule 6 invalid (clause 2)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:collection ex:General .

ex:Book1 ex:isRare ex:false .
```

#### Rule 6 invalid (clause 3)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:capacity 1 .

ex:Book1 ex:isRare ex:false .
```

#### Rule 6 invalid (clause 1)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:collection ex:General .

ex:Book1 ex:isRare ex:true .
```

#### Rule 6 invalid (clause 2)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:collection ex:General .

ex:Book1 ex:isRare ex:false .
```

#### Rule 6 invalid (clause 3)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:capacity 1 .

ex:Book1 ex:isRare ex:false .
```

#### Rule 6 invalid (clause 1)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:collection ex:General .

ex:Book1 ex:isRare ex:true .
```

#### Rule 6 invalid (clause 2)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:collection ex:General .

ex:Book1 ex:isRare ex:false .
```

#### Rule 6 invalid (clause 3)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:capacity 1 .

ex:Book1 ex:isRare ex:false .
```

#### Rule 6 invalid (clause 1)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:collection ex:General .

ex:Book1 ex:isRare ex:true .
```

#### Rule 6 invalid (clause 2)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:collection ex:General .

ex:Book1 ex:isRare ex:false .
```

#### Rule 6 invalid (clause 3)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:capacity 1 .

ex:Book1 ex:isRare ex:false .
```

#### Rule 6 invalid (clause 1)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:collection ex:General .

ex:Book1 ex:isRare ex:true .
```

#### Rule 6 invalid (clause 2)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:collection ex:General .

ex:Book1 ex:isRare ex:false .
```

#### Rule 6 invalid (clause 3)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:capacity 1 .

ex:Book1 ex:isRare ex:false .
```

#### Rule 6 invalid (clause 1)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:collection ex:General .

ex:Book1 ex:isRare ex:true .
```

#### Rule 6 invalid (clause 2)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:collection ex:General .

ex:Book1 ex:isRare ex:false .
```

#### Rule 6 invalid (clause 3)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:capacity 1 .

ex:Book1 ex:isRare ex:false .
```

#### Rule 6 invalid (clause 1)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:collection ex:General .

ex:Book1 ex:isRare ex:true .
```

#### Rule 6 invalid (clause 2)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:collection ex:General .

ex:Book1 ex:isRare ex:false .
```

#### Rule 6 invalid (clause 3)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:capacity 1 .

ex:Book1 ex:isRare ex:false .
```

#### Rule 6 invalid (clause 1)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:collection ex:General .

ex:Book1 ex:isRare ex:true .
```

#### Rule 6 invalid (clause 2)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:collection ex:General .

ex:Book1 ex:isRare ex:false .
```

#### Rule 6 invalid (clause 3)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:capacity 1 .

ex:Book1 ex:isRare ex:false .
```

#### Rule 6 invalid (clause 1)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:collection ex:General .

ex:Book1 ex:isRare ex:true .
```

#### Rule 6 invalid (clause 2)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:collection ex:General .

ex:Book1 ex:isRare ex:false .
```

#### Rule 6 invalid (clause 3)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:capacity 1 .

ex:Book1 ex:isRare ex:false .
```

#### Rule 6 invalid (clause 1)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:collection ex:General .

ex:Book1 ex:isRare ex:true .
```

#### Rule 6 invalid (clause 2)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:collection ex:General .

ex:Book1 ex:isRare ex:false .
```

#### Rule 6 invalid (clause 3)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:capacity 1 .

ex:Book1 ex:isRare ex:false .
```

#### Rule 6 invalid (clause 1)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:collection ex:General .

ex:Book1 ex:isRare ex:true .
```

#### Rule 6 invalid (clause 2)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:collection ex:General .

ex:Book1 ex:isRare ex:false .
```

#### Rule 6 invalid (clause 3)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:capacity 1 .

ex:Book1 ex:isRare ex:false .
```

#### Rule 6 invalid (clause 1)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:collection ex:General .

ex:Book1 ex:isRare ex:true .
```

#### Rule 6 invalid (clause 2)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:collection ex:General .

ex:Book1 ex:isRare ex:false .
```

#### Rule 6 invalid (clause 3)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:capacity 1 .

ex:Book1 ex:isRare ex:false .
```

#### Rule 6 invalid (clause 1)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:collection ex:General .

ex:Book1 ex:isRare ex:true .
```

#### Rule 6 invalid (clause 2)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:collection ex:General .

ex:Book1 ex:isRare ex:false .
```

#### Rule 6 invalid (clause 3)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:capacity 1 .

ex:Book1 ex:isRare ex:false .
```

#### Rule 6 invalid (clause 1)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:collection ex:General .

ex:Book1 ex:isRare ex:true .
```

#### Rule 6 invalid (clause 2)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:collection ex:General .

ex:Book1 ex:isRare ex:false .
```

#### Rule 6 invalid (clause 3)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:capacity 1 .

ex:Book1 ex:isRare ex:false .
```

#### Rule 6 invalid (clause 1)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:collection ex:General .

ex:Book1 ex:isRare ex:true .
```

#### Rule 6 invalid (clause 2)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:collection ex:General .

ex:Book1 ex:isRare ex:false .
```

#### Rule 6 invalid (clause 3)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:capacity 1 .

ex:Book1 ex:isRare ex:false .
```

#### Rule 6 invalid (clause 1)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:collection ex:General .

ex:Book1 ex:isRare ex:true .
```

#### Rule 6 invalid (clause 2)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:collection ex:General .

ex:Book1 ex:isRare ex:false .
```

#### Rule 6 invalid (clause 3)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:capacity 1 .

ex:Book1 ex:isRare ex:false .
```

#### Rule 6 invalid (clause 1)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:collection ex:General .

ex:Book1 ex:isRare ex:true .
```

#### Rule 6 invalid (clause 2)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:collection ex:General .

ex:Book1 ex:isRare ex:false .
```

#### Rule 6 invalid (clause 3)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:capacity 1 .

ex:Book1 ex:isRare ex:false .
```

#### Rule 6 invalid (clause 1)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:collection ex:General .

ex:Book1 ex:isRare ex:true .
```

#### Rule 6 invalid (clause 2)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:collection ex:General .

ex:Book1 ex:isRare ex:false .
```

#### Rule 6 invalid (clause 3)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:capacity 1 .

ex:Book1 ex:isRare ex:false .
```

#### Rule 6 invalid (clause 1)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:collection ex:General .

ex:Book1 ex:isRare ex:true .
```

#### Rule 6 invalid (clause 2)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:collection ex:General .

ex:Book1 ex:isRare ex:false .
```

#### Rule 6 invalid (clause 3)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:capacity 1 .

ex:Book1 ex:isRare ex:false .
```

#### Rule 6 invalid (clause 1)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:collection ex:General .

ex:Book1 ex:isRare ex:true .
```

#### Rule 6 invalid (clause 2)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:collection ex:General .

ex:Book1 ex:isRare ex:false .
```

#### Rule 6 invalid (clause 3)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:capacity 1 .

ex:Book1 ex:isRare ex:false .
```

#### Rule 6 invalid (clause 1)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:collection ex:General .

ex:Book1 ex:isRare ex:true .
```

#### Rule 6 invalid (clause 2)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:collection ex:General .

ex:Book1 ex:isRare ex:false .
```

#### Rule 6 invalid (clause 3)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:capacity 1 .

ex:Book1 ex:isRare ex:false .
```

#### Rule 6 invalid (clause 1)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:collection ex:General .

ex:Book1 ex:isRare ex:true .
```

#### Rule 6 invalid (clause 2)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:collection ex:General .

ex:Book1 ex:isRare ex:false .
```

#### Rule 6 invalid (clause 3)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:capacity 1 .

ex:Book1 ex:isRare ex:false .
```

#### Rule 6 invalid (clause 1)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:collection ex:General .

ex:Book1 ex:isRare ex:true .
```

#### Rule 6 invalid (clause 2)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:collection ex:General .

ex:Book1 ex:isRare ex:false .
```

#### Rule 6 invalid (clause 3)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:capacity 1 .

ex:Book1 ex:isRare ex:false .
```

#### Rule 6 invalid (clause 1)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:collection ex:General .

ex:Book1 ex:isRare ex:true .
```

#### Rule 6 invalid (clause 2)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:collection ex:General .

ex:Book1 ex:isRare ex:false .
```

#### Rule 6 invalid (clause 3)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:capacity 1 .

ex:Book1 ex:isRare ex:false .
```

#### Rule 6 invalid (clause 1)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:collection ex:General .

ex:Book1 ex:isRare ex:true .
```

#### Rule 6 invalid (clause 2)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:collection ex:General .

ex:Book1 ex:isRare ex:false .
```

#### Rule 6 invalid (clause 3)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:capacity 1 .

ex:Book1 ex:isRare ex:false .
```

#### Rule 6 invalid (clause 1)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:collection ex:General .

ex:Book1 ex:isRare ex:true .
```

#### Rule 6 invalid (clause 2)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:collection ex:General .

ex:Book1 ex:isRare ex:false .
```

#### Rule 6 invalid (clause 3)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:capacity 1 .

ex:Book1 ex:isRare ex:false .
```

#### Rule 6 invalid (clause 1)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:collection ex:General .

ex:Book1 ex:isRare ex:true .
```

#### Rule 6 invalid (clause 2)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:collection ex:General .

ex:Book1 ex:isRare ex:false .
```

#### Rule 6 invalid (clause 3)
```turtle
@prefix ex: <http://example.org/book/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Book1 a ex:Book ;
    ex:bookTopic ex:Biology .

ex:Book1 ex:storedOn ex:Shelf1 .

ex:Shelf1 a ex:Shelf ;
    ex:capacity 1 .

ex:Book1 ex:isRare ex:false .
```
