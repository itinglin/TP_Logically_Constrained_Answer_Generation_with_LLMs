#### Rule 1 valid
```turtle
@prefix bs:   <http://example.org/bookshelf#> .
@prefix t:    <http://example.org/test#> .
@prefix rdf:  <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .

t:book1 a bs:Book ;
    bs:bookTopic t:Biology ;
    bs:storedOn t:shelf1 .

t:Biology a bs:Topic .

t:shelf1 a bs:Shelf ;
    bs:capacity 1 .
```

#### Rule 1 invalid (clause 1)
```turtle
@prefix bs:   <http://example.org/bookshelf#> .
@prefix t:    <http://example.org/test#> .
@prefix rdf:  <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .

t:book1 a bs:Book ;
    bs:storedOn t:shelf1 .

t:shelf1 a bs:Shelf ;
    bs:capacity 1 .
```

#### Rule 1 invalid (clause 2)
```turtle
@prefix bs:   <http://example.org/bookshelf#> .
@prefix t:    <http://example.org/test#> .
@prefix rdf:  <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .

t:book1 a bs:Book ;
    bs:bookTopic t:Biology ;
    bs:bookTopic t:Chemistry ;
    bs:storedOn t:shelf1 .

t:Biology a bs:Topic .
t:Chemistry a bs:Topic .

t:shelf1 a bs:Shelf ;
    bs:capacity 1 .
```

#### Rule 2 valid
```turtle
@prefix bs:   <http://example.org/bookshelf#> .
@prefix t:    <http://example.org/test#> .
@prefix rdf:  <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .

t:book1 a bs:Book ;
    bs:bookTopic t:Biology ;
    bs:storedOn t:shelf1 .

t:Biology a bs:Topic .

t:shelf1 a bs:Shelf ;
    bs:capacity 1 .
```

#### Rule 2 invalid (clause 1)
```turtle
@prefix bs:   <http://example.org/bookshelf#> .
@prefix t:    <http://example.org/test#> .
@prefix rdf:  <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .

t:book1 a bs:Book ;
    bs:bookTopic t:Biology .

t:Biology a bs:Topic .

t:shelf1 a bs:Shelf ;
    bs:capacity 1 .
```

#### Rule 2 invalid (clause 2)
```turtle
@prefix bs:   <http://example.org/bookshelf#> .
@prefix t:    <http://example.org/test#> .
@prefix rdf:  <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .

t:book1 a bs:Book ;
    bs:bookTopic t:Biology ;
    bs:storedOn t:shelf1 ;
    bs:storedOn t:shelf2 .

t:Biology a bs:Topic .

t:shelf1 a bs:Shelf ;
    bs:capacity 1 .

t:shelf2 a bs:Shelf ;
    bs:capacity 1 .
```

#### Rule 3 valid
```turtle
@prefix bs:   <http://example.org/bookshelf#> .
@prefix t:    <http://example.org/test#> .
@prefix rdf:  <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .

t:book1 a bs:Book ;
    bs:bookTopic t:Biology ;
    bs:storedOn t:shelf1 .

t:book2 a bs:Book ;
    bs:bookTopic t:MolecularBiology ;
    bs:storedOn t:shelf1 .

t:Biology a bs:Topic .
t:MolecularBiology a bs:Topic ;
    bs:hasParent t:Biology .

t:shelf1 a bs:Shelf ;
    bs:capacity 2 .
```

#### Rule 3 invalid
```turtle
@prefix bs:   <http://example.org/bookshelf#> .
@prefix t:    <http://example.org/test#> .
@prefix rdf:  <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .

t:book1 a bs:Book ;
    bs:bookTopic t:Biology ;
    bs:storedOn t:shelf1 .

t:book2 a bs:Book ;
    bs:bookTopic t:Chemistry ;
    bs:storedOn t:shelf1 .

t:Biology a bs:Topic .
t:Chemistry a bs:Topic .

t:shelf1 a bs:Shelf ;
    bs:capacity 2 .
```

#### Rule 4 valid
```turtle
@prefix bs:   <http://example.org/bookshelf#> .
@prefix t:    <http://example.org/test#> .
@prefix rdf:  <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .

t:book1 a bs:Book ;
    bs:bookTopic t:Biology ;
    bs:storedOn t:shelf1 .

t:book2 a bs:Book ;
    bs:bookTopic t:Genetics ;
    bs:storedOn t:shelf1 .

t:Biology a bs:Topic .
t:Genetics a bs:Topic ;
    bs:hasParent t:Biology .

t:shelf1 a bs:Shelf ;
    bs:capacity 2 .
```

#### Rule 4 invalid
```turtle
@prefix bs:   <http://example.org/bookshelf#> .
@prefix t:    <http://example.org/test#> .
@prefix rdf:  <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .

t:book1 a bs:Book ;
    bs:bookTopic t:Biology ;
    bs:storedOn t:shelf1 .

t:book2 a bs:Book ;
    bs:bookTopic t:Genetics ;
    bs:storedOn t:shelf1 .

t:Biology a bs:Topic .
t:Genetics a bs:Topic ;
    bs:hasParent t:Biology .

t:shelf1 a bs:Shelf ;
    bs:capacity 1 .
```

#### Rule 4 invalid (datatype)
```turtle
@prefix bs:   <http://example.org/bookshelf#> .
@prefix t:    <http://example.org/test#> .
@prefix rdf:  <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .

t:book1 a bs:Book ;
    bs:bookTopic t:Biology ;
    bs:storedOn t:shelf1 .

t:Biology a bs:Topic .

t:shelf1 a bs:Shelf ;
    bs:capacity "two" .
```

#### Rule 5 valid
```turtle
@prefix bs:   <http://example.org/bookshelf#> .
@prefix t:    <http://example.org/test#> .
@prefix rdf:  <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .

t:book1 a bs:Book ;
    bs:bookTopic t:Biology ;
    bs:storedOn t:shelf1 ;
    bs:bookSize bs:BookLarge .

t:Biology a bs:Topic .

t:shelf1 a bs:Shelf ;
    bs:capacity 1 ;
    bs:shelfSize bs:ShelfOversized .
```

#### Rule 5 invalid (clause 1)
```turtle
@prefix bs:   <http://example.org/bookshelf#> .
@prefix t:    <http://example.org/test#> .
@prefix rdf:  <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .

t:book1 a bs:Book ;
    bs:bookTopic t:Biology ;
    bs:storedOn t:shelf1 ;
    bs:bookSize bs:BookLarge .

t:Biology a bs:Topic .

t:shelf1 a bs:Shelf ;
    bs:capacity 1 ;
    bs:shelfSize bs:ShelfNormal .
```

#### Rule 5 valid (value left out)
```turtle
@prefix bs:   <http://example.org/bookshelf#> .
@prefix t:    <http://example.org/test#> .
@prefix rdf:  <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .

t:book1 a bs:Book ;
    bs:bookTopic t:Biology ;
    bs:storedOn t:shelf1 .

t:Biology a bs:Topic .

t:shelf1 a bs:Shelf ;
    bs:capacity 1 ;
    bs:shelfSize bs:ShelfNormal .
```

#### Rule 5 invalid (value left out)
```turtle
@prefix bs:   <http://example.org/bookshelf#> .
@prefix t:    <http://example.org/test#> .
@prefix rdf:  <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .

t:book1 a bs:Book ;
    bs:bookTopic t:Biology ;
    bs:storedOn t:shelf1 ;
    bs:bookSize bs:BookLarge .

t:Biology a bs:Topic .

t:shelf1 a bs:Shelf ;
    bs:capacity 1 .
```

#### Rule 5 invalid (value not in list)
```turtle
@prefix bs:   <http://example.org/bookshelf#> .
@prefix t:    <http://example.org/test#> .
@prefix rdf:  <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .

t:book1 a bs:Book ;
    bs:bookTopic t:Biology ;
    bs:storedOn t:shelf1 ;
    bs:bookSize t:Huge .

t:Huge a bs:BookSize .

t:Biology a bs:Topic .

t:shelf1 a bs:Shelf ;
    bs:capacity 1 ;
    bs:shelfSize bs:ShelfOversized .
```

#### Rule 6 valid
```turtle
@prefix bs:   <http://example.org/bookshelf#> .
@prefix t:    <http://example.org/test#> .
@prefix rdf:  <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd:  <http://www.w3.org/2001/XMLSchema#> .

t:book1 a bs:Book ;
    bs:bookTopic t:Biology ;
    bs:storedOn t:shelf1 ;
    bs:isRare true .

t:Biology a bs:Topic .

t:shelf1 a bs:Shelf ;
    bs:capacity 1 ;
    bs:collection bs:Special .
```

#### Rule 6 invalid (clause 1)
```turtle
@prefix bs:   <http://example.org/bookshelf#> .
@prefix t:    <http://example.org/test#> .
@prefix rdf:  <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd:  <http://www.w3.org/2001/XMLSchema#> .

t:book1 a bs:Book ;
    bs:bookTopic t:Biology ;
    bs:storedOn t:shelf1 ;
    bs:isRare true .

t:Biology a bs:Topic .

t:shelf1 a bs:Shelf ;
    bs:capacity 1 ;
    bs:collection bs:General .
```

#### Rule 6 valid (value left out)
```turtle
@prefix bs:   <http://example.org/bookshelf#> .
@prefix t:    <http://example.org/test#> .
@prefix rdf:  <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .

t:book1 a bs:Book ;
    bs:bookTopic t:Biology ;
    bs:storedOn t:shelf1 .

t:Biology a bs:Topic .

t:shelf1 a bs:Shelf ;
    bs:capacity 1 ;
    bs:collection bs:General .
```

#### Rule 6 invalid (value left out)
```turtle
@prefix bs:   <http://example.org/bookshelf#> .
@prefix t:    <http://example.org/test#> .
@prefix rdf:  <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd:  <http://www.w3.org/2001/XMLSchema#> .

t:book1 a bs:Book ;
    bs:bookTopic t:Biology ;
    bs:storedOn t:shelf1 ;
    bs:isRare true .

t:Biology a bs:Topic .

t:shelf1 a bs:Shelf ;
    bs:capacity 1 .
```

#### Rule 7 valid
```turtle
@prefix bs:   <http://example.org/bookshelf#> .
@prefix t:    <http://example.org/test#> .
@prefix rdf:  <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .

t:book1 a bs:Book ;
    bs:bookTopic t:Biology ;
    bs:storedOn t:shelf1 ;
    bs:series t:series1 .

t:book2 a bs:Book ;
    bs:bookTopic t:Genetics ;
    bs:storedOn t:shelf1 ;
    bs:series t:series1 .

t:Biology a bs:Topic .
t:Genetics a bs:Topic ;
    bs:hasParent t:Biology .

t:series1 a bs:Series .

t:shelf1 a bs:Shelf ;
    bs:capacity 2 .
```

#### Rule 7 invalid (clause 1)
```turtle
@prefix bs:   <http://example.org/bookshelf#> .
@prefix t:    <http://example.org/test#> .
@prefix rdf:  <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .

t:book1 a bs:Book ;
    bs:bookTopic t:Biology ;
    bs:storedOn t:shelf1 ;
    bs:series t:series1 .

t:book2 a bs:Book ;
    bs:bookTopic t:Genetics ;
    bs:storedOn t:shelf2 ;
    bs:series t:series1 .

t:Biology a bs:Topic .
t:Genetics a bs:Topic ;
    bs:hasParent t:Biology .

t:series1 a bs:Series .

t:shelf1 a bs:Shelf ;
    bs:capacity 1 .

t:shelf2 a bs:Shelf ;
    bs:capacity 1 .
```

#### Rule 7 invalid (clause 2)
```turtle
@prefix bs:   <http://example.org/bookshelf#> .
@prefix t:    <http://example.org/test#> .
@prefix rdf:  <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .

t:book1 a bs:Book ;
    bs:bookTopic t:Biology ;
    bs:storedOn t:shelf1 ;
    bs:series t:series1 .

t:book2 a bs:Book ;
    bs:bookTopic t:Genetics ;
    bs:storedOn t:shelf1 .

t:Biology a bs:Topic .
t:Genetics a bs:Topic ;
    bs:hasParent t:Biology .

t:series1 a bs:Series .

t:shelf1 a bs:Shelf ;
    bs:capacity 2 .
```
