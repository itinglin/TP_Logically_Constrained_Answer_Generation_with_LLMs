### EXAMPLES

#### Rule 1 valid
```turtle
@prefix lib: <http://example.org/library#> .
@prefix ex: <http://example.org/ex#> .

ex:book1 a lib:Book ;
    lib:bookTopic ex:topic1 ;
    lib:storedOn ex:shelf1 .

ex:shelf1 a lib:Shelf ;
    lib:capacity 5 .

ex:topic1 a lib:Topic .
```

#### Rule 1 invalid (clause 1)
```turtle
@prefix lib: <http://example.org/library#> .
@prefix ex: <http://example.org/ex#> .

ex:book1 a lib:Book ;
    lib:storedOn ex:shelf1 .

ex:shelf1 a lib:Shelf ;
    lib:capacity 5 .
```

#### Rule 1 invalid (clause 2)
```turtle
@prefix lib: <http://example.org/library#> .
@prefix ex: <http://example.org/ex#> .

ex:book1 a lib:Book ;
    lib:bookTopic ex:topic1 ;
    lib:bookTopic ex:topic2 ;
    lib:storedOn ex:shelf1 .

ex:shelf1 a lib:Shelf ;
    lib:capacity 5 .

ex:topic1 a lib:Topic .
ex:topic2 a lib:Topic .
```

#### Rule 2 valid
```turtle
@prefix lib: <http://example.org/library#> .
@prefix ex: <http://example.org/ex#> .

ex:book1 a lib:Book ;
    lib:bookTopic ex:topic1 ;
    lib:storedOn ex:shelf1 .

ex:shelf1 a lib:Shelf ;
    lib:capacity 5 .

ex:topic1 a lib:Topic .
```

#### Rule 2 invalid (clause 1)
```turtle
@prefix lib: <http://example.org/library#> .
@prefix ex: <http://example.org/ex#> .

ex:book1 a lib:Book ;
    lib:bookTopic ex:topic1 .

ex:topic1 a lib:Topic .
```

#### Rule 2 invalid (clause 2)
```turtle
@prefix lib: <http://example.org/library#> .
@prefix ex: <http://example.org/ex#> .

ex:book1 a lib:Book ;
    lib:bookTopic ex:topic1 ;
    lib:storedOn ex:shelf1 ;
    lib:storedOn ex:shelf2 .

ex:shelf1 a lib:Shelf ;
    lib:capacity 5 .

ex:shelf2 a lib:Shelf ;
    lib:capacity 5 .

ex:topic1 a lib:Topic .
```

#### Rule 3 valid
```turtle
@prefix lib: <http://example.org/library#> .
@prefix ex: <http://example.org/ex#> .

ex:book1 a lib:Book ;
    lib:bookTopic ex:topic1 ;
    lib:storedOn ex:shelf1 .

ex:book2 a lib:Book ;
    lib:bookTopic ex:topic2 ;
    lib:storedOn ex:shelf1 .

ex:shelf1 a lib:Shelf ;
    lib:capacity 5 .

ex:topic1 a lib:Topic .
ex:topic2 a lib:Topic ;
    lib:ParentTopic ex:topic1 .
```

#### Rule 3 invalid
```turtle
@prefix lib: <http://example.org/library#> .
@prefix ex: <http://example.org/ex#> .

ex:book1 a lib:Book ;
    lib:bookTopic ex:topic1 ;
    lib:storedOn ex:shelf1 .

ex:book2 a lib:Book ;
    lib:bookTopic ex:topic3 ;
    lib:storedOn ex:shelf1 .

ex:shelf1 a lib:Shelf ;
    lib:capacity 5 .

ex:topic1 a lib:Topic .
ex:topic2 a lib:Topic ;
    lib:ParentTopic ex:topic1 .
ex:topic3 a lib:Topic .
```

#### Rule 4 valid
```turtle
@prefix lib: <http://example.org/library#> .
@prefix ex: <http://example.org/ex#> .

ex:book1 a lib:Book ;
    lib:bookTopic ex:topic1 ;
    lib:storedOn ex:shelf1 .

ex:shelf1 a lib:Shelf ;
    lib:capacity 1 .

ex:topic1 a lib:Topic .
```

#### Rule 4 invalid
```turtle
@prefix lib: <http://example.org/library#> .
@prefix ex: <http://example.org/ex#> .

ex:book1 a lib:Book ;
    lib:bookTopic ex:topic1 ;
    lib:storedOn ex:shelf1 .

ex:book2 a lib:Book ;
    lib:bookTopic ex:topic1 ;
    lib:storedOn ex:shelf1 .

ex:shelf1 a lib:Shelf ;
    lib:capacity 1 .

ex:topic1 a lib:Topic .
```

#### Rule 5 valid
```turtle
@prefix lib: <http://example.org/library#> .
@prefix ex: <http://example.org/ex#> .

ex:book1 a lib:Book ;
    lib:bookTopic ex:topic1 ;
    lib:storedOn ex:shelf1 ;
    lib:bookSize lib:Large .

ex:shelf1 a lib:Shelf ;
    lib:capacity 5 ;
    lib:shelfSize lib:Oversized .

ex:topic1 a lib:Topic .
```

#### Rule 5 invalid
```turtle
@prefix lib: <http://example.org/library#> .
@prefix ex: <http://example.org/ex#> .

ex:book1 a lib:Book ;
    lib:bookTopic ex:topic1 ;
    lib:storedOn ex:shelf1 ;
    lib:bookSize lib:Large .

ex:shelf1 a lib:Shelf ;
    lib:capacity 5 ;
    lib:shelfSize lib:Normal .

ex:topic1 a lib:Topic .
```

#### Rule 5 valid (value left out)
```turtle
@prefix lib: <http://example.org/library#> .
@prefix ex: <http://example.org/ex#> .

ex:book1 a lib:Book ;
    lib:bookTopic ex:topic1 ;
    lib:storedOn ex:shelf1 .

ex:shelf1 a lib:Shelf ;
    lib:capacity 5 ;
    lib:shelfSize lib:Normal .

ex:topic1 a lib:Topic .
```

#### Rule 5 invalid (value left out)
```turtle
@prefix lib: <http://example.org/library#> .
@prefix ex: <http://example.org/ex#> .

ex:book1 a lib:Book ;
    lib:bookTopic ex:topic1 ;
    lib:storedOn ex:shelf1 ;
    lib:bookSize lib:Large .

ex:shelf1 a lib:Shelf ;
    lib:capacity 5 .

ex:topic1 a lib:Topic .
```

#### Rule 6 valid
```turtle
@prefix lib: <http://example.org/library#> .
@prefix ex: <http://example.org/ex#> .

ex:book1 a lib:Book ;
    lib:bookTopic ex:topic1 ;
    lib:storedOn ex:shelf1 ;
    lib:isRare true .

ex:shelf1 a lib:Shelf ;
    lib:capacity 5 ;
    lib:collection lib:Special .

ex:topic1 a lib:Topic .
```

#### Rule 6 invalid
```turtle
@prefix lib: <http://example.org/library#> .
@prefix ex: <http://example.org/ex#> .

ex:book1 a lib:Book ;
    lib:bookTopic ex:topic1 ;
    lib:storedOn ex:shelf1 ;
    lib:isRare true .

ex:shelf1 a lib:Shelf ;
    lib:capacity 5 ;
    lib:collection lib:General .

ex:topic1 a lib:Topic .
```

#### Rule 6 valid (value left out)
```turtle
@prefix lib: <http://example.org/library#> .
@prefix ex: <http://example.org/ex#> .

ex:book1 a lib:Book ;
    lib:bookTopic ex:topic1 ;
    lib:storedOn ex:shelf1 .

ex:shelf1 a lib:Shelf ;
    lib:capacity 5 ;
    lib:collection lib:General .

ex:topic1 a lib:Topic .
```

#### Rule 6 invalid (value left out)
```turtle
@prefix lib: <http://example.org/library#> .
@prefix ex: <http://example.org/ex#> .

ex:book1 a lib:Book ;
    lib:bookTopic ex:topic1 ;
    lib:storedOn ex:shelf1 ;
    lib:isRare true .

ex:shelf1 a lib:Shelf ;
    lib:capacity 5 .

ex:topic1 a lib:Topic .
```

#### Rule 7 valid
```turtle
@prefix lib: <http://example.org/library#> .
@prefix ex: <http://example.org/ex#> .

ex:book1 a lib:Book ;
    lib:bookTopic ex:topic1 ;
    lib:storedOn ex:shelf1 ;
    lib:series ex:series1 .

ex:book2 a lib:Book ;
    lib:bookTopic ex:topic1 ;
    lib:storedOn ex:shelf1 ;
    lib:series ex:series1 .

ex:shelf1 a lib:Shelf ;
    lib:capacity 5 .

ex:topic1 a lib:Topic .
ex:series1 a lib:Series .
```

#### Rule 7 invalid (clause 1)
```turtle
@prefix lib: <http://example.org/library#> .
@prefix ex: <http://example.org/ex#> .

ex:book1 a lib:Book ;
    lib:bookTopic ex:topic1 ;
    lib:storedOn ex:shelf1 ;
    lib:series ex:series1 .

ex:book2 a lib:Book ;
    lib:bookTopic ex:topic1 ;
    lib:storedOn ex:shelf2 ;
    lib:series ex:series1 .

ex:shelf1 a lib:Shelf ;
    lib:capacity 5 .

ex:shelf2 a lib:Shelf ;
    lib:capacity 5 .

ex:topic1 a lib:Topic .
ex:series1 a lib:Series .
```

#### Rule 7 invalid (clause 2)
```turtle
@prefix lib: <http://example.org/library#> .
@prefix ex: <http://example.org/ex#> .

ex:book1 a lib:Book ;
    lib:bookTopic ex:topic1 ;
    lib:storedOn ex:shelf1 ;
    lib:series ex:series1 .

ex:book2 a lib:Book ;
    lib:bookTopic ex:topic1 ;
    lib:storedOn ex:shelf1 .

ex:shelf1 a lib:Shelf ;
    lib:capacity 5 .

ex:topic1 a lib:Topic .
ex:series1 a lib:Series .
```