#### Rule 1 valid
```turtle
PREFIX bs: <http://example.org/bookshelf#>
PREFIX ex: <http://example.org/test#>
PREFIX rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
PREFIX xsd: <http://www.w3.org/2001/XMLSchema#>

ex:book1 a bs:Book ;
    bs:bookTopic ex:Biology ;
    bs:storedOn ex:shelf1 .

ex:shelf1 a bs:Shelf ;
    bs:capacity 5 .

ex:Biology a bs:Topic .
```

#### Rule 1 invalid (clause 1)
```turtle
PREFIX bs: <http://example.org/bookshelf#>
PREFIX ex: <http://example.org/test#>
PREFIX rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
PREFIX xsd: <http://www.w3.org/2001/XMLSchema#>

ex:book1 a bs:Book ;
    bs:storedOn ex:shelf1 .

ex:shelf1 a bs:Shelf ;
    bs:capacity 5 .
```

#### Rule 1 invalid (clause 2)
```turtle
PREFIX bs: <http://example.org/bookshelf#>
PREFIX ex: <http://example.org/test#>
PREFIX rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
PREFIX xsd: <http://www.w3.org/2001/XMLSchema#>

ex:book1 a bs:Book ;
    bs:bookTopic ex:Biology ;
    bs:bookTopic ex:Chemistry ;
    bs:storedOn ex:shelf1 .

ex:shelf1 a bs:Shelf ;
    bs:capacity 5 .

ex:Biology a bs:Topic .
ex:Chemistry a bs:Topic .
```

#### Rule 2 valid
```turtle
PREFIX bs: <http://example.org/bookshelf#>
PREFIX ex: <http://example.org/test#>
PREFIX rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
PREFIX xsd: <http://www.w3.org/2001/XMLSchema#>

ex:book1 a bs:Book ;
    bs:bookTopic ex:Biology ;
    bs:storedOn ex:shelf1 .

ex:shelf1 a bs:Shelf ;
    bs:capacity 5 .

ex:Biology a bs:Topic .
```

#### Rule 2 invalid (clause 1)
```turtle
PREFIX bs: <http://example.org/bookshelf#>
PREFIX ex: <http://example.org/test#>
PREFIX rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
PREFIX xsd: <http://www.w3.org/2001/XMLSchema#>

ex:book1 a bs:Book ;
    bs:bookTopic ex:Biology .

ex:shelf1 a bs:Shelf ;
    bs:capacity 5 .

ex:Biology a bs:Topic .
```

#### Rule 2 invalid (clause 2)
```turtle
PREFIX bs: <http://example.org/bookshelf#>
PREFIX ex: <http://example.org/test#>
PREFIX rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
PREFIX xsd: <http://www.w3.org/2001/XMLSchema#>

ex:book1 a bs:Book ;
    bs:bookTopic ex:Biology ;
    bs:storedOn ex:shelf1 ;
    bs:storedOn ex:shelf2 .

ex:shelf1 a bs:Shelf ;
    bs:capacity 5 .

ex:shelf2 a bs:Shelf ;
    bs:capacity 5 .

ex:Biology a bs:Topic .
```

#### Rule 3 valid
```turtle
PREFIX bs: <http://example.org/bookshelf#>
PREFIX ex: <http://example.org/test#>
PREFIX rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
PREFIX xsd: <http://www.w3.org/2001/XMLSchema#>

ex:book1 a bs:Book ;
    bs:bookTopic ex:Biology ;
    bs:storedOn ex:shelf1 .

ex:book2 a bs:Book ;
    bs:bookTopic ex:MolecularBiology ;
    bs:storedOn ex:shelf1 .

ex:shelf1 a bs:Shelf ;
    bs:capacity 5 .

ex:Biology a bs:Topic .
ex:MolecularBiology a bs:Topic ;
    bs:parentTopic ex:Biology .
```

#### Rule 3 invalid
```turtle
PREFIX bs: <http://example.org/bookshelf#>
PREFIX ex: <http://example.org/test#>
PREFIX rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
PREFIX xsd: <http://www.w3.org/2001/XMLSchema#>

ex:book1 a bs:Book ;
    bs:bookTopic ex:Biology ;
    bs:storedOn ex:shelf1 .

ex:book2 a bs:Book ;
    bs:bookTopic ex:Chemistry ;
    bs:storedOn ex:shelf1 .

ex:shelf1 a bs:Shelf ;
    bs:capacity 5 .

ex:Biology a bs:Topic .
ex:Chemistry a bs:Topic .
```

#### Rule 4 valid
```turtle
PREFIX bs: <http://example.org/bookshelf#>
PREFIX ex: <http://example.org/test#>
PREFIX rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
PREFIX xsd: <http://www.w3.org/2001/XMLSchema#>

ex:book1 a bs:Book ;
    bs:bookTopic ex:Biology ;
    bs:storedOn ex:shelf1 .

ex:book2 a bs:Book ;
    bs:bookTopic ex:Genetics ;
    bs:storedOn ex:shelf1 .

ex:shelf1 a bs:Shelf ;
    bs:capacity 2 .

ex:Biology a bs:Topic .
ex:Genetics a bs:Topic ;
    bs:parentTopic ex:Biology .
```

#### Rule 4 invalid
```turtle
PREFIX bs: <http://example.org/bookshelf#>
PREFIX ex: <http://example.org/test#>
PREFIX rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
PREFIX xsd: <http://www.w3.org/2001/XMLSchema#>

ex:book1 a bs:Book ;
    bs:bookTopic ex:Biology ;
    bs:storedOn ex:shelf1 .

ex:book2 a bs:Book ;
    bs:bookTopic ex:Genetics ;
    bs:storedOn ex:shelf1 .

ex:shelf1 a bs:Shelf ;
    bs:capacity 1 .

ex:Biology a bs:Topic .
ex:Genetics a bs:Topic ;
    bs:parentTopic ex:Biology .
```

#### Rule 5 valid
```turtle
PREFIX bs: <http://example.org/bookshelf#>
PREFIX ex: <http://example.org/test#>
PREFIX rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
PREFIX xsd: <http://www.w3.org/2001/XMLSchema#>

ex:book1 a bs:Book ;
    bs:bookTopic ex:Biology ;
    bs:storedOn ex:shelf1 ;
    bs:bookSize bs:Large .

ex:shelf1 a bs:Shelf ;
    bs:capacity 5 ;
    bs:shelfSize bs:Oversized .

ex:Biology a bs:Topic .
```

#### Rule 5 invalid
```turtle
PREFIX bs: <http://example.org/bookshelf#>
PREFIX ex: <http://example.org/test#>
PREFIX rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
PREFIX xsd: <http://www.w3.org/2001/XMLSchema#>

ex:book1 a bs:Book ;
    bs:bookTopic ex:Biology ;
    bs:storedOn ex:shelf1 ;
    bs:bookSize bs:Large .

ex:shelf1 a bs:Shelf ;
    bs:capacity 5 ;
    bs:shelfSize bs:Normal .

ex:Biology a bs:Topic .
```

#### Rule 5 valid (value left out)
```turtle
PREFIX bs: <http://example.org/bookshelf#>
PREFIX ex: <http://example.org/test#>
PREFIX rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
PREFIX xsd: <http://www.w3.org/2001/XMLSchema#>

ex:book1 a bs:Book ;
    bs:bookTopic ex:Biology ;
    bs:storedOn ex:shelf1 .

ex:shelf1 a bs:Shelf ;
    bs:capacity 5 ;
    bs:shelfSize bs:Normal .

ex:Biology a bs:Topic .
```

#### Rule 5 invalid (value left out)
```turtle
PREFIX bs: <http://example.org/bookshelf#>
PREFIX ex: <http://example.org/test#>
PREFIX rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
PREFIX xsd: <http://www.w3.org/2001/XMLSchema#>

ex:book1 a bs:Book ;
    bs:bookTopic ex:Biology ;
    bs:storedOn ex:shelf1 ;
    bs:bookSize bs:Large .

ex:shelf1 a bs:Shelf ;
    bs:capacity 5 .

ex:Biology a bs:Topic .
```

#### Rule 6 valid
```turtle
PREFIX bs: <http://example.org/bookshelf#>
PREFIX ex: <http://example.org/test#>
PREFIX rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
PREFIX xsd: <http://www.w3.org/2001/XMLSchema#>

ex:book1 a bs:Book ;
    bs:bookTopic ex:Biology ;
    bs:storedOn ex:shelf1 ;
    bs:isRare true .

ex:shelf1 a bs:Shelf ;
    bs:capacity 5 ;
    bs:collection bs:Special .

ex:Biology a bs:Topic .
```

#### Rule 6 invalid
```turtle
PREFIX bs: <http://example.org/bookshelf#>
PREFIX ex: <http://example.org/test#>
PREFIX rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
PREFIX xsd: <http://www.w3.org/2001/XMLSchema#>

ex:book1 a bs:Book ;
    bs:bookTopic ex:Biology ;
    bs:storedOn ex:shelf1 ;
    bs:isRare true .

ex:shelf1 a bs:Shelf ;
    bs:capacity 5 ;
    bs:collection bs:General .

ex:Biology a bs:Topic .
```

#### Rule 6 valid (value left out)
```turtle
PREFIX bs: <http://example.org/bookshelf#>
PREFIX ex: <http://example.org/test#>
PREFIX rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
PREFIX xsd: <http://www.w3.org/2001/XMLSchema#>

ex:book1 a bs:Book ;
    bs:bookTopic ex:Biology ;
    bs:storedOn ex:shelf1 .

ex:shelf1 a bs:Shelf ;
    bs:capacity 5 .

ex:Biology a bs:Topic .
```

#### Rule 6 invalid (value left out)
```turtle
PREFIX bs: <http://example.org/bookshelf#>
PREFIX ex: <http://example.org/test#>
PREFIX rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
PREFIX xsd: <http://www.w3.org/2001/XMLSchema#>

ex:book1 a bs:Book ;
    bs:bookTopic ex:Biology ;
    bs:storedOn ex:shelf1 ;
    bs:isRare true .

ex:shelf1 a bs:Shelf ;
    bs:capacity 5 .

ex:Biology a bs:Topic .
```

#### Rule 7 valid
```turtle
PREFIX bs: <http://example.org/bookshelf#>
PREFIX ex: <http://example.org/test#>
PREFIX rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
PREFIX xsd: <http://www.w3.org/2001/XMLSchema#>

ex:book1 a bs:Book ;
    bs:bookTopic ex:Biology ;
    bs:storedOn ex:shelf1 ;
    bs:series ex:SeriesA .

ex:book2 a bs:Book ;
    bs:bookTopic ex:Genetics ;
    bs:storedOn ex:shelf1 ;
    bs:series ex:SeriesA .

ex:shelf1 a bs:Shelf ;
    bs:capacity 5 .

ex:Biology a bs:Topic .
ex:Genetics a bs:Topic ;
    bs:parentTopic ex:Biology .

ex:SeriesA a bs:Series .
```

#### Rule 7 invalid (clause 1)
```turtle
PREFIX bs: <http://example.org/bookshelf#>
PREFIX ex: <http://example.org/test#>
PREFIX rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
PREFIX xsd: <http://www.w3.org/2001/XMLSchema#>

ex:book1 a bs:Book ;
    bs:bookTopic ex:Biology ;
    bs:storedOn ex:shelf1 ;
    bs:series ex:SeriesA .

ex:book2 a bs:Book ;
    bs:bookTopic ex:Genetics ;
    bs:storedOn ex:shelf2 ;
    bs:series ex:SeriesA .

ex:shelf1 a bs:Shelf ;
    bs:capacity 5 .

ex:shelf2 a bs:Shelf ;
    bs:capacity 5 .

ex:Biology a bs:Topic .
ex:Genetics a bs:Topic ;
    bs:parentTopic ex:Biology .

ex:SeriesA a bs:Series .
```

#### Rule 7 invalid (clause 2)
```turtle
PREFIX bs: <http://example.org/bookshelf#>
PREFIX ex: <http://example.org/test#>
PREFIX rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
PREFIX xsd: <http://www.w3.org/2001/XMLSchema#>

ex:book1 a bs:Book ;
    bs:bookTopic ex:Biology ;
    bs:storedOn ex:shelf1 ;
    bs:series ex:SeriesA .

ex:book2 a bs:Book ;
    bs:bookTopic ex:Genetics ;
    bs:storedOn ex:shelf1 .

ex:shelf1 a bs:Shelf ;
    bs:capacity 5 .

ex:Biology a bs:Topic .
ex:Genetics a bs:Topic ;
    bs:parentTopic ex:Biology .

ex:SeriesA a bs:Series .
```
