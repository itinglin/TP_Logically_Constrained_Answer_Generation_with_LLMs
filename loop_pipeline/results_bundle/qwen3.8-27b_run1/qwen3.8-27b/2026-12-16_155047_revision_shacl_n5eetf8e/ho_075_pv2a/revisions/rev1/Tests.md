#### Rule 1 valid
```turtle
@prefix : <http://example.org/bookshelf#> .
:B1 a :Book .
:T1 a :Topic .
:B1 :bookTopic :T1 .
:S1 a :Shelf .
:B1 :storedOn :S1 .
:S1 :capacity 1 .
```

#### Rule 1 invalid
```turtle
@prefix : <http://example.org/bookshelf#> .
:B1 a :Book .
:T1 a :Topic .
:T2 a :Topic .
:B1 :bookTopic :T1 .
:B1 :bookTopic :T2 .
:S1 a :Shelf .
:B1 :storedOn :S1 .
:S1 :capacity 1 .
```

#### Rule 2 valid
```turtle
@prefix : <http://example.org/bookshelf#> .
:B1 a :Book .
:T1 a :Topic .
:B1 :bookTopic :T1 .
:S1 a :Shelf .
:B1 :storedOn :S1 .
:S1 :capacity 1 .
```

#### Rule 2 invalid
```turtle
@prefix : <http://example.org/bookshelf#> .
:B1 a :Book .
:T1 a :Topic .
:B1 :bookTopic :T1 .
:S1 a :Shelf .
:S2 a :Shelf .
:B1 :storedOn :S1 .
:B1 :storedOn :S2 .
:S1 :capacity 1 .
:S2 :capacity 1 .
```

#### Rule 3 valid
```turtle
@prefix : <http://example.org/bookshelf#> .
:B1 a :Book .
:B2 a :Book .
:T1 a :Topic .
:T2 a :Topic .
:T1 :ParentTopic :T2 .
:B1 :bookTopic :T1 .
:B2 :bookTopic :T2 .
:S1 a :Shelf .
:B1 :storedOn :S1 .
:B2 :storedOn :S1 .
:S1 :capacity 2 .
```

#### Rule 3 invalid
```turtle
@prefix : <http://example.org/bookshelf#> .
:B1 a :Book .
:B2 a :Book .
:T1 a :Topic .
:T2 a :Topic .
:B1 :bookTopic :T1 .
:B2 :bookTopic :T2 .
:S1 a :Shelf .
:B1 :storedOn :S1 .
:B2 :storedOn :S1 .
:S1 :capacity 2 .
```

#### Rule 4 valid
```turtle
@prefix : <http://example.org/bookshelf#> .
:B1 a :Book .
:T1 a :Topic .
:B1 :bookTopic :T1 .
:S1 a :Shelf .
:B1 :storedOn :S1 .
:S1 :capacity 1 .
```

#### Rule 4 invalid
```turtle
@prefix : <http://example.org/bookshelf#> .
:B1 a :Book .
:B2 a :Book .
:T1 a :Topic .
:B1 :bookTopic :T1 .
:B2 :bookTopic :T1 .
:S1 a :Shelf .
:B1 :storedOn :S1 .
:B2 :storedOn :S1 .
:S1 :capacity 1 .
```

#### Rule 5 valid
```turtle
@prefix : <http://example.org/bookshelf#> .
:B1 a :Book .
:T1 a :Topic .
:B1 :bookTopic :T1 .
:B1 :bookSize :Large .
:S1 a :Shelf .
:B1 :storedOn :S1 .
:S1 :shelfSize :Oversized .
:S1 :capacity 1 .
```

#### Rule 5 invalid
```turtle
@prefix : <http://example.org/bookshelf#> .
:B1 a :Book .
:T1 a :Topic .
:B1 :bookTopic :T1 .
:B1 :bookSize :Large .
:S1 a :Shelf .
:B1 :storedOn :S1 .
:S1 :shelfSize :Normal .
:S1 :capacity 1 .
```

#### Rule 6 valid
```turtle
@prefix : <http://example.org/bookshelf#> .
:B1 a :Book .
:T1 a :Topic .
:B1 :bookTopic :T1 .
:B1 :isRare true .
:S1 a :Shelf .
:B1 :storedOn :S1 .
:S1 :collection :Special .
:S1 :capacity 1 .
```

#### Rule 6 invalid
```turtle
@prefix : <http://example.org/bookshelf#> .
:B1 a :Book .
:T1 a :Topic .
:B1 :bookTopic :T1 .
:B1 :isRare true .
:S1 a :Shelf .
:B1 :storedOn :S1 .
:S1 :collection :General .
:S1 :capacity 1 .
```

#### Rule 7 valid
```turtle
@prefix : <http://example.org/bookshelf#> .
:B1 a :Book .
:B2 a :Book .
:T1 a :Topic .
:B1 :bookTopic :T1 .
:B2 :bookTopic :T1 .
:Ser1 a :Series .
:B1 :series :Ser1 .
:B2 :series :Ser1 .
:S1 a :Shelf .
:B1 :storedOn :S1 .
:B2 :storedOn :S1 .
:S1 :capacity 2 .
```

#### Rule 7 invalid
```turtle
@prefix : <http://example.org/bookshelf#> .
:B1 a :Book .
:B2 a :Book .
:T1 a :Topic .
:B1 :bookTopic :T1 .
:B2 :bookTopic :T1 .
:Ser1 a :Series .
:B1 :series :Ser1 .
:B2 :series :Ser1 .
:S1 a :Shelf .
:S2 a :Shelf .
:B1 :storedOn :S1 .
:B2 :storedOn :S2 .
:S1 :capacity 1 .
:S2 :capacity 1 .
```
