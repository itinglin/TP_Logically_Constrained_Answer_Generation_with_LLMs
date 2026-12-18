#### Rule 1 valid
```turtle
@prefix ex: <http://example.org/test#> .
@prefix bs: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .

ex:B1 a bs:Book ;
    bs:bookTopic ex:T1 ;
    bs:storedOn ex:S1 .

ex:S1 a bs:Shelf ;
    bs:capacity 1 .

ex:T1 a bs:Topic .
```

#### Rule 1 invalid
```turtle
@prefix ex: <http://example.org/test#> .
@prefix bs: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .

ex:B1 a bs:Book ;
    bs:bookTopic ex:T1 ;
    bs:bookTopic ex:T2 ;
    bs:storedOn ex:S1 .

ex:S1 a bs:Shelf ;
    bs:capacity 1 .

ex:T1 a bs:Topic .
ex:T2 a bs:Topic .
```

#### Rule 2 valid
```turtle
@prefix ex: <http://example.org/test#> .
@prefix bs: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .

ex:B1 a bs:Book ;
    bs:bookTopic ex:T1 ;
    bs:storedOn ex:S1 .

ex:S1 a bs:Shelf ;
    bs:capacity 1 .

ex:T1 a bs:Topic .
```

#### Rule 2 invalid
```turtle
@prefix ex: <http://example.org/test#> .
@prefix bs: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .

ex:B1 a bs:Book ;
    bs:bookTopic ex:T1 ;
    bs:storedOn ex:S1 ;
    bs:storedOn ex:S2 .

ex:S1 a bs:Shelf ;
    bs:capacity 1 .

ex:S2 a bs:Shelf ;
    bs:capacity 1 .

ex:T1 a bs:Topic .
```

#### Rule 3 valid
```turtle
@prefix ex: <http://example.org/test#> .
@prefix bs: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .

ex:B1 a bs:Book ;
    bs:bookTopic ex:MolecularBiology ;
    bs:storedOn ex:S1 .

ex:B2 a bs:Book ;
    bs:bookTopic ex:Biology ;
    bs:storedOn ex:S1 .

ex:S1 a bs:Shelf ;
    bs:capacity 2 .

ex:Biology a bs:Topic .
ex:MolecularBiology a bs:Topic ;
    bs:hasParent ex:Biology .
```

#### Rule 3 invalid
```turtle
@prefix ex: <http://example.org/test#> .
@prefix bs: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .

ex:B1 a bs:Book ;
    bs:bookTopic ex:MolecularBiology ;
    bs:storedOn ex:S1 .

ex:B2 a bs:Book ;
    bs:bookTopic ex:OrganicChemistry ;
    bs:storedOn ex:S1 .

ex:S1 a bs:Shelf ;
    bs:capacity 2 .

ex:Biology a bs:Topic .
ex:MolecularBiology a bs:Topic ;
    bs:hasParent ex:Biology .
ex:Chemistry a bs:Topic .
ex:OrganicChemistry a bs:Topic ;
    bs:hasParent ex:Chemistry .
```

#### Rule 4 valid
```turtle
@prefix ex: <http://example.org/test#> .
@prefix bs: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .

ex:B1 a bs:Book ;
    bs:bookTopic ex:T1 ;
    bs:storedOn ex:S1 .

ex:B2 a bs:Book ;
    bs:bookTopic ex:T1 ;
    bs:storedOn ex:S1 .

ex:S1 a bs:Shelf ;
    bs:capacity 2 .

ex:T1 a bs:Topic .
```

#### Rule 4 invalid
```turtle
@prefix ex: <http://example.org/test#> .
@prefix bs: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .

ex:B1 a bs:Book ;
    bs:bookTopic ex:T1 ;
    bs:storedOn ex:S1 .

ex:B2 a bs:Book ;
    bs:bookTopic ex:T1 ;
    bs:storedOn ex:S1 .

ex:B3 a bs:Book ;
    bs:bookTopic ex:T1 ;
    bs:storedOn ex:S1 .

ex:S1 a bs:Shelf ;
    bs:capacity 2 .

ex:T1 a bs:Topic .
```

#### Rule 5 valid
```turtle
@prefix ex: <http://example.org/test#> .
@prefix bs: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .

ex:B1 a bs:Book ;
    bs:bookTopic ex:T1 ;
    bs:bookSize bs:LargeBook ;
    bs:storedOn ex:S1 .

ex:S1 a bs:Shelf ;
    bs:capacity 1 ;
    bs:shelfSize bs:OversizedShelf .

ex:T1 a bs:Topic .
```

#### Rule 5 invalid
```turtle
@prefix ex: <http://example.org/test#> .
@prefix bs: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .

ex:B1 a bs:Book ;
    bs:bookTopic ex:T1 ;
    bs:bookSize bs:LargeBook ;
    bs:storedOn ex:S1 .

ex:S1 a bs:Shelf ;
    bs:capacity 1 ;
    bs:shelfSize bs:NormalShelf .

ex:T1 a bs:Topic .
```

#### Rule 6 valid
```turtle
@prefix ex: <http://example.org/test#> .
@prefix bs: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:B1 a bs:Book ;
    bs:bookTopic ex:T1 ;
    bs:isRare true ;
    bs:storedOn ex:S1 .

ex:S1 a bs:Shelf ;
    bs:capacity 1 ;
    bs:collection bs:Special .

ex:T1 a bs:Topic .
```

#### Rule 6 invalid
```turtle
@prefix ex: <http://example.org/test#> .
@prefix bs: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:B1 a bs:Book ;
    bs:bookTopic ex:T1 ;
    bs:isRare true ;
    bs:storedOn ex:S1 .

ex:S1 a bs:Shelf ;
    bs:capacity 1 ;
    bs:collection bs:General .

ex:T1 a bs:Topic .
```

#### Rule 7 valid
```turtle
@prefix ex: <http://example.org/test#> .
@prefix bs: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .

ex:B1 a bs:Book ;
    bs:bookTopic ex:T1 ;
    bs:series ex:Ser1 ;
    bs:storedOn ex:S1 .

ex:B2 a bs:Book ;
    bs:bookTopic ex:T1 ;
    bs:series ex:Ser1 ;
    bs:storedOn ex:S1 .

ex:S1 a bs:Shelf ;
    bs:capacity 2 .

ex:T1 a bs:Topic .
ex:Ser1 a bs:Series .
```

#### Rule 7 invalid
```turtle
@prefix ex: <http://example.org/test#> .
@prefix bs: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .

ex:B1 a bs:Book ;
    bs:bookTopic ex:T1 ;
    bs:series ex:Ser1 ;
    bs:storedOn ex:S1 .

ex:B2 a bs:Book ;
    bs:bookTopic ex:T1 ;
    bs:series ex:Ser1 ;
    bs:storedOn ex:S2 .

ex:S1 a bs:Shelf ;
    bs:capacity 1 .

ex:S2 a bs:Shelf ;
    bs:capacity 1 .

ex:T1 a bs:Topic .
ex:Ser1 a bs:Series .
```

#### Rule 9 valid
```turtle
@prefix ex: <http://example.org/test#> .
@prefix bs: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .

ex:B1 a bs:Book ;
    bs:bookTopic ex:Genetics ;
    bs:storedOn ex:S1 .

ex:S1 a bs:Shelf ;
    bs:capacity 1 .

ex:Biology a bs:Topic .
ex:Genetics a bs:Topic ;
    bs:hasParent ex:Biology .
```

#### Rule 9 invalid
```turtle
@prefix ex: <http://example.org/test#> .
@prefix bs: <http://example.org/bookshelf#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .

ex:B1 a bs:Book ;
    bs:bookTopic ex:Genetics ;
    bs:storedOn ex:S1 .

ex:S1 a bs:Shelf ;
    bs:capacity 1 .

ex:Genetics a bs:Topic ;
    bs:hasParent ex:Genetics .
```
