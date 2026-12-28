#### Rule 1 valid
```turtle
@prefix ex: <http://example.org/library#> .

ex:book1 a ex:Book ;
    ex:bookTopic ex:topic1 ;
    ex:storedOn ex:shelf1 .

ex:shelf1 a ex:Shelf ;
    ex:capacity 1 .
```

#### Rule 1 invalid (clause 1)
```turtle
@prefix ex: <http://example.org/library#> .

ex:book1 a ex:Book ;
    ex:storedOn ex:shelf1 .

ex:shelf1 a ex:Shelf ;
    ex:capacity 1 .
```

#### Rule 1 invalid (clause 2)
```turtle
@prefix ex: <http://example.org/library#> .

ex:book1 a ex:Book ;
    ex:bookTopic ex:topic1 ;
    ex:bookTopic ex:topic2 ;
    ex:storedOn ex:shelf1 .

ex:shelf1 a ex:Shelf ;
    ex:capacity 1 .
```

#### Rule 2 valid
```turtle
@prefix ex: <http://example.org/library#> .

ex:book1 a ex:Book ;
    ex:bookTopic ex:topic1 ;
    ex:storedOn ex:shelf1 .

ex:shelf1 a ex:Shelf ;
    ex:capacity 1 .
```

#### Rule 2 invalid (clause 1)
```turtle
@prefix ex: <http://example.org/library#> .

ex:book1 a ex:Book ;
    ex:bookTopic ex:topic1 .

ex:shelf1 a ex:Shelf ;
    ex:capacity 1 .
```

#### Rule 2 invalid (clause 2)
```turtle
@prefix ex: <http://example.org/library#> .

ex:book1 a ex:Book ;
    ex:bookTopic ex:topic1 ;
    ex:storedOn ex:shelf1 ;
    ex:storedOn ex:shelf2 .

ex:shelf1 a ex:Shelf ;
    ex:capacity 1 .

ex:shelf2 a ex:Shelf ;
    ex:capacity 1 .
```

#### Rule 3 valid
```turtle
@prefix ex: <http://example.org/library#> .

ex:book1 a ex:Book ;
    ex:bookTopic ex:topic1 ;
    ex:storedOn ex:shelf1 .

ex:book2 a ex:Book ;
    ex:bookTopic ex:topic1 ;
    ex:storedOn ex:shelf1 .

ex:shelf1 a ex:Shelf ;
    ex:capacity 2 .
```

#### Rule 3 invalid
```turtle
@prefix ex: <http://example.org/library#> .

ex:book1 a ex:Book ;
    ex:bookTopic ex:topic1 ;
    ex:storedOn ex:shelf1 .

ex:book2 a ex:Book ;
    ex:bookTopic ex:topic2 ;
    ex:storedOn ex:shelf1 .

ex:shelf1 a ex:Shelf ;
    ex:capacity 2 .
```

#### Rule 4 valid
```turtle
@prefix ex: <http://example.org/library#> .

ex:book1 a ex:Book ;
    ex:bookTopic ex:topic1 ;
    ex:storedOn ex:shelf1 .

ex:shelf1 a ex:Shelf ;
    ex:capacity 1 .
```

#### Rule 4 invalid
```turtle
@prefix ex: <http://example.org/library#> .

ex:book1 a ex:Book ;
    ex:bookTopic ex:topic1 ;
    ex:storedOn ex:shelf1 .

ex:book2 a ex:Book ;
    ex:bookTopic ex:topic1 ;
    ex:storedOn ex:shelf1 .

ex:shelf1 a ex:Shelf ;
    ex:capacity 1 .
```

#### Rule 5 valid
```turtle
@prefix ex: <http://example.org/library#> .

ex:book1 a ex:Book ;
    ex:bookTopic ex:topic1 ;
    ex:bookSize ex:Normal ;
    ex:storedOn ex:shelf1 .

ex:shelf1 a ex:Shelf ;
    ex:shelfSize ex:Normal ;
    ex:capacity 1 .
```

#### Rule 5 invalid
```turtle
@prefix ex: <http://example.org/library#> .

ex:book1 a ex:Book ;
    ex:bookTopic ex:topic1 ;
    ex:bookSize ex:Large ;
    ex:storedOn ex:shelf1 .

ex:shelf1 a ex:Shelf ;
    ex:shelfSize ex:Normal ;
    ex:capacity 1 .
```

#### Rule 5 valid (value left out)
```turtle
@prefix ex: <http://example.org/library#> .

ex:book1 a ex:Book ;
    ex:bookTopic ex:topic1 ;
    ex:storedOn ex:shelf1 .

ex:shelf1 a ex:Shelf ;
    ex:shelfSize ex:Normal ;
    ex:capacity 1 .
```

#### Rule 5 invalid (value left out)
```turtle
@prefix ex: <http://example.org/library#> .

ex:book1 a ex:Book ;
    ex:bookTopic ex:topic1 ;
    ex:bookSize ex:Large ;
    ex:storedOn ex:shelf1 .

ex:shelf1 a ex:Shelf ;
    ex:shelfSize ex:Normal ;
    ex:capacity 1 .
```

#### Rule 6 valid
```turtle
@prefix ex: <http://example.org/library#> .

ex:book1 a ex:Book ;
    ex:bookTopic ex:topic1 ;
    ex:isRare true ;
    ex:storedOn ex:shelf1 .

ex:shelf1 a ex:Shelf ;
    ex:collection ex:Special ;
    ex:capacity 1 .
```

#### Rule 6 invalid
```turtle
@prefix ex: <http://example.org/library#> .

ex:book1 a ex:Book ;
    ex:bookTopic ex:topic1 ;
    ex:isRare true ;
    ex:storedOn ex:shelf1 .

ex:shelf1 a ex:Shelf ;
    ex:collection ex:General ;
    ex:capacity 1 .
```

#### Rule 6 valid (value left out)
```turtle
@prefix ex: <http://example.org/library#> .

ex:book1 a ex:Book ;
    ex:bookTopic ex:topic1 ;
    ex:storedOn ex:shelf1 .

ex:shelf1 a ex:Shelf ;
    ex:collection ex:General ;
    ex:capacity 1 .
```

#### Rule 6 invalid (value left out)
```turtle
@prefix ex: <http://example.org/library#> .

ex:book1 a ex:Book ;
    ex:bookTopic ex:topic1 ;
    ex:isRare true ;
    ex:storedOn ex:shelf1 .

ex:shelf1 a ex:Shelf ;
    ex:collection ex:General ;
    ex:capacity 1 .
```

#### Rule 7 valid
```turtle
@prefix ex: <http://example.org/library#> .

ex:book1 a ex:Book ;
    ex:bookTopic ex:topic1 ;
    ex:series ex:series1 ;
    ex:storedOn ex:shelf1 .

ex:book2 a ex:Book ;
    ex:bookTopic ex:topic1 ;
    ex:series ex:series1 ;
    ex:storedOn ex:shelf1 .

ex:shelf1 a ex:Shelf ;
    ex:capacity 2 .
```

#### Rule 7 invalid (clause 1)
```turtle
@prefix ex: <http://example.org/library#> .

ex:book1 a ex:Book ;
    ex:bookTopic ex:topic1 ;
    ex:series ex:series1 ;
    ex:storedOn ex:shelf1 .

ex:book2 a ex:Book ;
    ex:bookTopic ex:topic1 ;
    ex:series ex:series2 ;
    ex:storedOn ex:shelf2 .

ex:shelf1 a ex:Shelf ;
    ex:capacity 1 .

ex:shelf2 a ex:Shelf ;
    ex:capacity 1 .
```

#### Rule 7 invalid (clause 2)
```turtle
@prefix ex: <http://example.org/library#> .

ex:book1 a ex:Book ;
    ex:bookTopic ex:topic1 ;
    ex:series ex:series1 ;
    ex:storedOn ex:shelf1 .

ex:book2 a ex:Book ;
    ex:bookTopic ex:topic1 ;
    ex:storedOn ex:shelf1 .

ex:shelf1 a ex:Shelf ;
    ex:capacity 2 .
```
