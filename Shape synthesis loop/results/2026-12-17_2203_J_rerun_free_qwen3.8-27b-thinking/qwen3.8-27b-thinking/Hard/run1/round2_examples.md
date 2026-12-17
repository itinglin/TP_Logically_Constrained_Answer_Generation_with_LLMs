### EXAMPLES

#### Rule 1 valid
```turtle
@prefix bs: <http://example.org/bookshelf#> .
@prefix ex: <http://example.org/answer#> .

ex:b1 a bs:Book ;
    bs:bookTopic ex:bio ;
    bs:storedOn ex:s1 .

ex:s1 a bs:Shelf ;
    bs:capacity 5 .

ex:bio a bs:Topic .
```

#### Rule 1 invalid (no topic)
```turtle
@prefix bs: <http://example.org/bookshelf#> .
@prefix ex: <http://example.org/answer#> .

ex:b1 a bs:Book ;
    bs:storedOn ex:s1 .

ex:s1 a bs:Shelf ;
    bs:capacity 5 .
```

#### Rule 1 invalid (two topics)
```turtle
@prefix bs: <http://example.org/bookshelf#> .
@prefix ex: <http://example.org/answer#> .

ex:b1 a bs:Book ;
    bs:bookTopic ex:bio ;
    bs:bookTopic ex:chem ;
    bs:storedOn ex:s1 .

ex:s1 a bs:Shelf ;
    bs:capacity 5 .

ex:bio a bs:Topic .
ex:chem a bs:Topic .
```

#### Rule 2 valid
```turtle
@prefix bs: <http://example.org/bookshelf#> .
@prefix ex: <http://example.org/answer#> .

ex:b1 a bs:Book ;
    bs:bookTopic ex:bio ;
    bs:storedOn ex:s1 .

ex:s1 a bs:Shelf ;
    bs:capacity 5 .

ex:bio a bs:Topic .
```

#### Rule 2 invalid (no shelf)
```turtle
@prefix bs: <http://example.org/bookshelf#> .
@prefix ex: <http://example.org/answer#> .

ex:b1 a bs:Book ;
    bs:bookTopic ex:bio .

ex:bio a bs:Topic .
```

#### Rule 2 invalid (two shelves)
```turtle
@prefix bs: <http://example.org/bookshelf#> .
@prefix ex: <http://example.org/answer#> .

ex:b1 a bs:Book ;
    bs:bookTopic ex:bio ;
    bs:storedOn ex:s1 ;
    bs:storedOn ex:s2 .

ex:s1 a bs:Shelf ;
    bs:capacity 5 .

ex:s2 a bs:Shelf ;
    bs:capacity 5 .

ex:bio a bs:Topic .
```

#### Rule 3 valid
```turtle
@prefix bs: <http://example.org/bookshelf#> .
@prefix ex: <http://example.org/answer#> .

ex:b1 a bs:Book ;
    bs:bookTopic ex:bio ;
    bs:storedOn ex:s1 .

ex:b2 a bs:Book ;
    bs:bookTopic ex:molbio ;
    bs:storedOn ex:s1 .

ex:s1 a bs:Shelf ;
    bs:capacity 5 .

ex:bio a bs:Topic .
ex:molbio a bs:Topic ;
    bs:parentTopic ex:bio .
```

#### Rule 3 invalid
```turtle
@prefix bs: <http://example.org/bookshelf#> .
@prefix ex: <http://example.org/answer#> .

ex:b1 a bs:Book ;
    bs:bookTopic ex:bio ;
    bs:storedOn ex:s1 .

ex:b2 a bs:Book ;
    bs:bookTopic ex:chem ;
    bs:storedOn ex:s1 .

ex:s1 a bs:Shelf ;
    bs:capacity 5 .

ex:bio a bs:Topic .
ex:chem a bs:Topic .
```

#### Rule 4 valid
```turtle
@prefix bs: <http://example.org/bookshelf#> .
@prefix ex: <http://example.org/answer#> .

ex:b1 a bs:Book ;
    bs:bookTopic ex:bio ;
    bs:storedOn ex:s1 .

ex:s1 a bs:Shelf ;
    bs:capacity 1 .

ex:bio a bs:Topic .
```

#### Rule 4 invalid
```turtle
@prefix bs: <http://example.org/bookshelf#> .
@prefix ex: <http://example.org/answer#> .

ex:b1 a bs:Book ;
    bs:bookTopic ex:bio ;
    bs:storedOn ex:s1 .

ex:b2 a bs:Book ;
    bs:bookTopic ex:molbio ;
    bs:storedOn ex:s1 .

ex:s1 a bs:Shelf ;
    bs:capacity 1 .

ex:bio a bs:Topic .
ex:molbio a bs:Topic ;
    bs:parentTopic ex:bio .
```

#### Rule 5 valid
```turtle
@prefix bs: <http://example.org/bookshelf#> .
@prefix ex: <http://example.org/answer#> .

ex:b1 a bs:Book ;
    bs:bookTopic ex:bio ;
    bs:bookSize bs:Large ;
    bs:storedOn ex:s1 .

ex:s1 a bs:Shelf ;
    bs:capacity 5 ;
    bs:shelfSize bs:Oversized .

ex:bio a bs:Topic .
```

#### Rule 5 invalid (Large on Normal shelf)
```turtle
@prefix bs: <http://example.org/bookshelf#> .
@prefix ex: <http://example.org/answer#> .

ex:b1 a bs:Book ;
    bs:bookTopic ex:bio ;
    bs:bookSize bs:Large ;
    bs:storedOn ex:s1 .

ex:s1 a bs:Shelf ;
    bs:capacity 5 ;
    bs:shelfSize bs:Normal .

ex:bio a bs:Topic .
```

#### Rule 5 valid (value left out)
```turtle
@prefix bs: <http://example.org/bookshelf#> .
@prefix ex: <http://example.org/answer#> .

ex:b1 a bs:Book ;
    bs:bookTopic ex:bio ;
    bs:storedOn ex:s1 .

ex:s1 a bs:Shelf ;
    bs:capacity 5 .

ex:bio a bs:Topic .
```

#### Rule 5 invalid (value left out)
```turtle
@prefix bs: <http://example.org/bookshelf#> .
@prefix ex: <http://example.org/answer#> .

ex:b1 a bs:Book ;
    bs:bookTopic ex:bio ;
    bs:bookSize bs:Large ;
    bs:storedOn ex:s1 .

ex:s1 a bs:Shelf ;
    bs:capacity 5 .

ex:bio a bs:Topic .
```

#### Rule 6 valid
```turtle
@prefix bs: <http://example.org/bookshelf#> .
@prefix ex: <http://example.org/answer#> .

ex:b1 a bs:Book ;
    bs:bookTopic ex:bio ;
    bs:isRare true ;
    bs:storedOn ex:s1 .

ex:s1 a bs:Shelf ;
    bs:capacity 5 ;
    bs:collection bs:Special .

ex:bio a bs:Topic .
```

#### Rule 6 invalid (rare on General shelf)
```turtle
@prefix bs: <http://example.org/bookshelf#> .
@prefix ex: <http://example.org/answer#> .

ex:b1 a bs:Book ;
    bs:bookTopic ex:bio ;
    bs:isRare true ;
    bs:storedOn ex:s1 .

ex:s1 a bs:Shelf ;
    bs:capacity 5 ;
    bs:collection bs:General .

ex:bio a bs:Topic .
```

#### Rule 6 valid (value left out)
```turtle
@prefix bs: <http://example.org/bookshelf#> .
@prefix ex: <http://example.org/answer#> .

ex:b1 a bs:Book ;
    bs:bookTopic ex:bio ;
    bs:storedOn ex:s1 .

ex:s1 a bs:Shelf ;
    bs:capacity 5 .

ex:bio a bs:Topic .
```

#### Rule 6 invalid (value left out)
```turtle
@prefix bs: <http://example.org/bookshelf#> .
@prefix ex: <http://example.org/answer#> .

ex:b1 a bs:Book ;
    bs:bookTopic ex:bio ;
    bs:isRare true ;
    bs:storedOn ex:s1 .

ex:s1 a bs:Shelf ;
    bs:capacity 5 .

ex:bio a bs:Topic .
```

#### Rule 7 valid
```turtle
@prefix bs: <http://example.org/bookshelf#> .
@prefix ex: <http://example.org/answer#> .

ex:b1 a bs:Book ;
    bs:bookTopic ex:bio ;
    bs:series ex:ser1 ;
    bs:storedOn ex:s1 .

ex:b2 a bs:Book ;
    bs:bookTopic ex:molbio ;
    bs:series ex:ser1 ;
    bs:storedOn ex:s1 .

ex:s1 a bs:Shelf ;
    bs:capacity 5 .

ex:bio a bs:Topic .
ex:molbio a bs:Topic ;
    bs:parentTopic ex:bio .

ex:ser1 a bs:Series .
```

#### Rule 7 invalid (clause 1)
```turtle
@prefix bs: <http://example.org/bookshelf#> .
@prefix ex: <http://example.org/answer#> .

ex:b1 a bs:Book ;
    bs:bookTopic ex:bio ;
    bs:series ex:ser1 ;
    bs:storedOn ex:s1 .

ex:b2 a bs:Book ;
    bs:bookTopic ex:molbio ;
    bs:series ex:ser1 ;
    bs:storedOn ex:s2 .

ex:s1 a bs:Shelf ;
    bs:capacity 5 .

ex:s2 a bs:Shelf ;
    bs:capacity 5 .

ex:bio a bs:Topic .
ex:molbio a bs:Topic ;
    bs:parentTopic ex:bio .

ex:ser1 a bs:Series .
```

#### Rule 7 invalid (clause 2)
```turtle
@prefix bs: <http://example.org/bookshelf#> .
@prefix ex: <http://example.org/answer#> .

ex:b1 a bs:Book ;
    bs:bookTopic ex:bio ;
    bs:series ex:ser1 ;
    bs:storedOn ex:s1 .

ex:b2 a bs:Book ;
    bs:bookTopic ex:molbio ;
    bs:storedOn ex:s1 .

ex:s1 a bs:Shelf ;
    bs:capacity 5 .

ex:bio a bs:Topic .
ex:molbio a bs:Topic ;
    bs:parentTopic ex:bio .

ex:ser1 a bs:Series .
```