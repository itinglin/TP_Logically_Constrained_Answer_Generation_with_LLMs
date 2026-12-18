#### Rule 1 valid
```turtle
@prefix bs: <http://example.org/bookshelf#> .
bs:exB1 a bs:Book ; bs:bookTopic bs:exT1 ; bs:storedOn bs:exS1 .
bs:exS1 a bs:Shelf ; bs:capacity 1 .
bs:exT1 a bs:Topic .
```

#### Rule 1 invalid
```turtle
@prefix bs: <http://example.org/bookshelf#> .
bs:exB1 a bs:Book ; bs:bookTopic bs:exT1 ; bs:bookTopic bs:exT2 ; bs:storedOn bs:exS1 .
bs:exS1 a bs:Shelf ; bs:capacity 2 .
bs:exT1 a bs:Topic .
bs:exT2 a bs:Topic .
```

#### Rule 2 valid
```turtle
@prefix bs: <http://example.org/bookshelf#> .
bs:exB1 a bs:Book ; bs:bookTopic bs:exT1 ; bs:storedOn bs:exS1 .
bs:exS1 a bs:Shelf ; bs:capacity 1 .
bs:exT1 a bs:Topic .
```

#### Rule 2 invalid
```turtle
@prefix bs: <http://example.org/bookshelf#> .
bs:exB1 a bs:Book ; bs:bookTopic bs:exT1 ; bs:storedOn bs:exS1 ; bs:storedOn bs:exS2 .
bs:exS1 a bs:Shelf ; bs:capacity 1 .
bs:exS2 a bs:Shelf ; bs:capacity 1 .
bs:exT1 a bs:Topic .
```

#### Rule 3 valid
```turtle
@prefix bs: <http://example.org/bookshelf#> .
bs:exB1 a bs:Book ; bs:bookTopic bs:exT1 ; bs:storedOn bs:exS1 .
bs:exB2 a bs:Book ; bs:bookTopic bs:exT2 ; bs:storedOn bs:exS1 .
bs:exS1 a bs:Shelf ; bs:capacity 2 .
bs:exT1 a bs:Topic ; bs:hasParent bs:exTP .
bs:exT2 a bs:Topic ; bs:hasParent bs:exTP .
bs:exTP a bs:Topic .
```

#### Rule 3 invalid
```turtle
@prefix bs: <http://example.org/bookshelf#> .
bs:exB1 a bs:Book ; bs:bookTopic bs:exT1 ; bs:storedOn bs:exS1 .
bs:exB2 a bs:Book ; bs:bookTopic bs:exT2 ; bs:storedOn bs:exS1 .
bs:exS1 a bs:Shelf ; bs:capacity 2 .
bs:exT1 a bs:Topic ; bs:hasParent bs:exTP1 .
bs:exT2 a bs:Topic ; bs:hasParent bs:exTP2 .
bs:exTP1 a bs:Topic .
bs:exTP2 a bs:Topic .
```

#### Rule 4 valid
```turtle
@prefix bs: <http://example.org/bookshelf#> .
bs:exB1 a bs:Book ; bs:bookTopic bs:exT1 ; bs:storedOn bs:exS1 .
bs:exB2 a bs:Book ; bs:bookTopic bs:exT1 ; bs:storedOn bs:exS1 .
bs:exS1 a bs:Shelf ; bs:capacity 2 .
bs:exT1 a bs:Topic .
```

#### Rule 4 invalid
```turtle
@prefix bs: <http://example.org/bookshelf#> .
bs:exB1 a bs:Book ; bs:bookTopic bs:exT1 ; bs:storedOn bs:exS1 .
bs:exB2 a bs:Book ; bs:bookTopic bs:exT1 ; bs:storedOn bs:exS1 .
bs:exB3 a bs:Book ; bs:bookTopic bs:exT1 ; bs:storedOn bs:exS1 .
bs:exS1 a bs:Shelf ; bs:capacity 2 .
bs:exT1 a bs:Topic .
```

#### Rule 5 valid
```turtle
@prefix bs: <http://example.org/bookshelf#> .
bs:exB1 a bs:Book ; bs:bookTopic bs:exT1 ; bs:storedOn bs:exS1 ; bs:bookSize bs:LargeBook .
bs:exS1 a bs:Shelf ; bs:capacity 1 ; bs:shelfSize bs:OversizedShelf .
bs:exT1 a bs:Topic .
```

#### Rule 5 invalid
```turtle
@prefix bs: <http://example.org/bookshelf#> .
bs:exB1 a bs:Book ; bs:bookTopic bs:exT1 ; bs:storedOn bs:exS1 ; bs:bookSize bs:LargeBook .
bs:exS1 a bs:Shelf ; bs:capacity 1 ; bs:shelfSize bs:NormalShelf .
bs:exT1 a bs:Topic .
```

#### Rule 6 valid
```turtle
@prefix bs: <http://example.org/bookshelf#> .
bs:exB1 a bs:Book ; bs:bookTopic bs:exT1 ; bs:storedOn bs:exS1 ; bs:isRare true .
bs:exS1 a bs:Shelf ; bs:capacity 1 ; bs:collection bs:Special .
bs:exT1 a bs:Topic .
```

#### Rule 6 invalid
```turtle
@prefix bs: <http://example.org/bookshelf#> .
bs:exB1 a bs:Book ; bs:bookTopic bs:exT1 ; bs:storedOn bs:exS1 ; bs:isRare true .
bs:exS1 a bs:Shelf ; bs:capacity 1 ; bs:collection bs:General .
bs:exT1 a bs:Topic .
```

#### Rule 7 valid
```turtle
@prefix bs: <http://example.org/bookshelf#> .
bs:exB1 a bs:Book ; bs:bookTopic bs:exT1 ; bs:storedOn bs:exS1 ; bs:series bs:exSer1 .
bs:exB2 a bs:Book ; bs:bookTopic bs:exT1 ; bs:storedOn bs:exS1 ; bs:series bs:exSer1 .
bs:exS1 a bs:Shelf ; bs:capacity 2 .
bs:exT1 a bs:Topic .
bs:exSer1 a bs:Series .
```

#### Rule 7 invalid
```turtle
@prefix bs: <http://example.org/bookshelf#> .
bs:exB1 a bs:Book ; bs:bookTopic bs:exT1 ; bs:storedOn bs:exS1 ; bs:series bs:exSer1 .
bs:exB2 a bs:Book ; bs:bookTopic bs:exT1 ; bs:storedOn bs:exS2 ; bs:series bs:exSer1 .
bs:exS1 a bs:Shelf ; bs:capacity 1 .
bs:exS2 a bs:Shelf ; bs:capacity 1 .
bs:exT1 a bs:Topic .
bs:exSer1 a bs:Series .
```

#### Rule 9 valid
```turtle
@prefix bs: <http://example.org/bookshelf#> .
bs:exB1 a bs:Book ; bs:bookTopic bs:exT1 ; bs:storedOn bs:exS1 .
bs:exS1 a bs:Shelf ; bs:capacity 1 .
bs:exT1 a bs:Topic ; bs:hasParent bs:exTP .
bs:exTP a bs:Topic .
```

#### Rule 9 invalid
```turtle
@prefix bs: <http://example.org/bookshelf#> .
bs:exB1 a bs:Book ; bs:bookTopic bs:exT1 ; bs:storedOn bs:exS1 .
bs:exS1 a bs:Shelf ; bs:capacity 1 .
bs:exT1 a bs:Topic ; bs:hasParent bs:exTP1 ; bs:hasParent bs:exTP2 .
bs:exTP1 a bs:Topic .
bs:exTP2 a bs:Topic .
```
