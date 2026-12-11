#### Rule 1 valid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:b1 a :Book ; :bookTopic :T1 ; :storedOn :S1 .
:S1 a :Shelf ; :capacity 5 .
:T1 a :Topic .
```

#### Rule 1 invalid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:b1 a :Book ; :bookTopic :T1, :T2 ; :storedOn :S1 .
:S1 a :Shelf ; :capacity 5 .
:T1 a :Topic .
:T2 a :Topic .
```

#### Rule 2 valid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:b1 a :Book ; :bookTopic :T1 ; :storedOn :S1 .
:S1 a :Shelf ; :capacity 5 .
:T1 a :Topic .
```

#### Rule 2 invalid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:b1 a :Book ; :bookTopic :T1 .
:S1 a :Shelf ; :capacity 5 .
:T1 a :Topic .
```

#### Rule 3 valid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:b1 a :Book ; :bookTopic :T1 ; :storedOn :S1 .
:b2 a :Book ; :bookTopic :T2 ; :storedOn :S1 .
:S1 a :Shelf ; :capacity 5 .
:T1 a :Topic ; :ParentTopic :T3 .
:T2 a :Topic ; :ParentTopic :T3 .
:T3 a :Topic .
```

#### Rule 3 invalid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:b1 a :Book ; :bookTopic :T1 ; :storedOn :S1 .
:b2 a :Book ; :bookTopic :T2 ; :storedOn :S1 .
:S1 a :Shelf ; :capacity 5 .
:T1 a :Topic .
:T2 a :Topic .
```

#### Rule 4 valid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:b1 a :Book ; :bookTopic :T1 ; :storedOn :S1 .
:b2 a :Book ; :bookTopic :T1 ; :storedOn :S1 .
:S1 a :Shelf ; :capacity 2 .
:T1 a :Topic .
```

#### Rule 4 invalid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:b1 a :Book ; :bookTopic :T1 ; :storedOn :S1 .
:b2 a :Book ; :bookTopic :T1 ; :storedOn :S1 .
:S1 a :Shelf ; :capacity 1 .
:T1 a :Topic .
```

#### Rule 5 valid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:b1 a :Book ; :bookTopic :T1 ; :storedOn :S1 ; :bookSize :Large .
:S1 a :Shelf ; :capacity 5 ; :shelfSize :Oversized .
:T1 a :Topic .
```

#### Rule 5 invalid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:b1 a :Book ; :bookTopic :T1 ; :storedOn :S1 ; :bookSize :Large .
:S1 a :Shelf ; :capacity 5 ; :shelfSize :Normal .
:T1 a :Topic .
```

#### Rule 6 valid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:b1 a :Book ; :bookTopic :T1 ; :storedOn :S1 ; :isRare true .
:S1 a :Shelf ; :capacity 5 ; :collection :Special .
:T1 a :Topic .
```

#### Rule 6 invalid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:b1 a :Book ; :bookTopic :T1 ; :storedOn :S1 ; :isRare true .
:S1 a :Shelf ; :capacity 5 ; :collection :General .
:T1 a :Topic .
```

#### Rule 7 valid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:b1 a :Book ; :bookTopic :T1 ; :storedOn :S1 ; :series :Ser1 .
:b2 a :Book ; :bookTopic :T1 ; :storedOn :S1 ; :series :Ser1 .
:S1 a :Shelf ; :capacity 5 .
:T1 a :Topic .
:Ser1 a :Series .
```

#### Rule 7 invalid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:b1 a :Book ; :bookTopic :T1 ; :storedOn :S1 ; :series :Ser1 .
:b2 a :Book ; :bookTopic :T1 ; :storedOn :S2 ; :series :Ser1 .
:S1 a :Shelf ; :capacity 5 .
:S2 a :Shelf ; :capacity 5 .
:T1 a :Topic .
:Ser1 a :Series .
```

#### Rule 9 valid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:b1 a :Book ; :bookTopic :T1 ; :storedOn :S1 .
:S1 a :Shelf ; :capacity 5 .
:T1 a :Topic ; :ParentTopic :T2 .
:T2 a :Topic .
```

#### Rule 9 invalid
```turtle
@prefix : <http://example.org/bookshelf#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:b1 a :Book ; :bookTopic :T1 ; :storedOn :S1 .
:S1 a :Shelf ; :capacity 5 .
:T1 a :Topic ; :ParentTopic :T2 .
:T2 a :Topic ; :ParentTopic :T1 .
```
