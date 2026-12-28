#### Rule 1 valid
```turtle
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#>
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#>
@prefix xsd: <http://www.w3.org/2001/XMLSchema#>
@prefix sh: <http://www.pyshacl.org/shapes/>
@prefix : <http://example.org/library#>

:b1 a :Book ;
    :bookTopic :Biology .
:b2 a :Book ;
    :bookTopic :Chemistry .
```

#### Rule 1 invalid (clause 1)
```turtle
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#>
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#>
@prefix xsd: <http://www.w3.org/2001/XMLSchema#>
@prefix sh: <http://www.pyshacl.org/shapes/>
@prefix : <http://example.org/library#>

:b1 a :Book .
```

#### Rule 1 invalid (clause 2)
```turtle
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#>
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#>
@prefix xsd: <http://www.w3.org/2001/XMLSchema#>
@prefix sh: <http://www.pyshacl.org/shapes/>
@prefix : <http://example.org/library#>

:b1 a :Book ;
    :bookTopic :Biology ;
    :bookTopic :Chemistry .
```

#### Rule 2 valid
```turtle
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#>
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#>
@prefix xsd: <http://www.w3.org/2001/XMLSchema#>
@prefix sh: <http://www.pyshacl.org/shapes/>
@prefix : <http://example.org/library#>

:b1 a :Book ;
    :storedOn :s1 .
:b2 a :Book ;
    :storedOn :s2 .
```

#### Rule 2 invalid (clause 1)
```turtle
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#>
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#>
@prefix xsd: <http://www.w3.org/2001/XMLSchema#>
@prefix sh: <http://www.pyshacl.org/shapes/>
@prefix : <http://example.org/library#>

:b1 a :Book .
```

#### Rule 2 invalid (clause 2)
```turtle
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#>
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#>
@prefix xsd: <http://www.w3.org/2001/XMLSchema#>
@prefix sh: <http://www.pyshacl.org/shapes/>
@prefix : <http://example.org/library#>

:b1 a :Book ;
    :storedOn :s1 ;
    :storedOn :s2 .
```

#### Rule 3 valid
```turtle
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#>
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#>
@prefix xsd: <http://www.w3.org/2001/XMLSchema#>
@prefix sh: <http://www.pyshacl.org/shapes/>
@prefix : <http://example.org/library#>

:s1 a :Shelf ;
    :storedOn :b1 ;
    :storedOn :b2 .
:b1 a :Book ;
    :bookTopic :Biology .
:b2 a :Book ;
    :bookTopic :MolecularBiology .
```

#### Rule 3 invalid
```turtle
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#>
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#>
@prefix xsd: <http://www.w3.org/2001/XMLSchema#>
@prefix sh: <http://www.pyshacl.org/shapes/>
@prefix : <http://example.org/library#>

:s1 a :Shelf ;
    :storedOn :b1 ;
    :storedOn :b2 .
:b1 a :Book ;
    :bookTopic :Biology .
:b2 a :Book ;
    :bookTopic :Genetics .
```

#### Rule 4 valid
```turtle
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#>
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#>
@prefix xsd: <http://www.w3.org/2001/XMLSchema#>
@prefix sh: <http://www.pyshacl.org/shapes/>
@prefix : <http://example.org/library#>

:s1 a :Shelf ;
    :capacity 2 .
:b1 a :Book ;
    :storedOn :s1 .
:b2 a :Book ;
    :storedOn :s1 .
```

#### Rule 4 invalid
```turtle
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#>
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#>
@prefix xsd: <http://www.w3.org/2001/XMLSchema#>
@prefix sh: <http://www.pyshacl.org/shapes/>
@prefix : <http://example.org/library#>

:s1 a :Shelf ;
    :capacity 1 .
:b1 a :Book ;
    :storedOn :s1 .
:b2 a :Book ;
    :storedOn :s1 .
```

#### Rule 5 valid
```turtle
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#>
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#>
@prefix xsd: <http://www.w3.org/2001/XMLSchema#>
@prefix sh: <http://www.pyshacl.org/shapes/>
@prefix : <http://example.org/library#>

:b1 a :Book ;
    :bookSize :Large ;
    :storedOn :s1 .
:s1 a :Shelf ;
    :shelfSize :Oversized .
```

#### Rule 5 invalid (clause 1)
```turtle
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#>
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#>
@prefix xsd: <http://www.w3.org/2001/XMLSchema#>
@prefix sh: <http://www.pyshacl.org/shapes/>
@prefix : <http://example.org/library#>

:b1 a :Book ;
    :bookSize :Large ;
    :storedOn :s1 .
:s1 a :Shelf ;
    :shelfSize :Normal .
```

#### Rule 5 valid (value left out)
```turtle
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#>
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#>
@prefix xsd: <http://www.w3.org/2001/XMLSchema#>
@prefix sh: <http://www.pyshacl.org/shapes/>
@prefix : <http://example.org/library#>

:b1 a :Book .
:s1 a :Shelf ;
    :shelfSize :Oversized .
```

#### Rule 5 invalid (value left out)
```turtle
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#>
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#>
@prefix xsd: <http://www.w3.org/2001/XMLSchema#>
@prefix sh: <http://www.pyshacl.org/shapes/>
@prefix : <http://example.org/library#>

:b1 a :Book .
:s1 a :Shelf .
```

#### Rule 6 valid
```turtle
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#>
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#>
@prefix xsd: <http://www.w3.org/2001/XMLSchema#>
@prefix sh: <http://www.pyshacl.org/shapes/>
@prefix : <http://example.org/library#>

:b1 a :Book ;
    :isRare :true ;
    :storedOn :s1 .
:s1 a :Shelf ;
    :collection :Special .
```

#### Rule 6 invalid (clause 1)
```turtle
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#>
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#>
@prefix xsd: <http://www.w3.org/2001/XMLSchema#>
@prefix sh: <http://www.pyshacl.org/shapes/>
@prefix : <http://example.org/library#>

:b1 a :Book ;
    :isRare :true ;
    :storedOn :s1 .
:s1 a :Shelf ;
    :collection :General .
```

#### Rule 6 valid (value left out)
```turtle
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#>
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#>
@prefix xsd: <http://www.w3.org/2001/XMLSchema#>
@prefix sh: <http://www.pyshacl.org/shapes/>
@prefix : <http://example.org/library#>

:b1 a :Book .
:s1 a :Shelf .
```

#### Rule 6 invalid (value left out)
```turtle
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#>
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#>
@prefix xsd: <http://www.w3.org/2001/XMLSchema#>
@prefix sh: <http://www.pyshacl.org/shapes/>
@prefix : <http://example.org/library#>

:b1 a :Book .
:s1 a :Shelf ;
    :collection .
```

#### Rule 7 valid
```turtle
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#>
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#>
@prefix xsd: <http://www.w3.org/2001/XMLSchema#>
@prefix sh: <http://www.pyshacl.org/shapes/>
@prefix : <http://example.org/library#>

:s1 a :Shelf ;
    :storedOn :b1 .
:b1 a :Book ;
    :series :ser .
:b2 a :Book ;
    :series :ser ;
    :storedOn :s1 .
```

#### Rule 7 invalid (clause 1)
```turtle
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#>
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#>
@prefix xsd: <http://www.w3.org/2001/XMLSchema#>
@prefix sh: <http://www.pyshacl.org/shapes/>
@prefix : <http://example.org/library#>

:s1 a :Shelf ;
    :storedOn :b1 .
:b1 a :Book ;
    :series :ser .
:b2 a :Book ;
    :series :ser ;
    :storedOn :s2 .
```

#### Rule 7 invalid (clause 2)
```turtle
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#>
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#>
@prefix xsd: <http://www.w3.org/2001/XMLSchema#>
@prefix sh: <http://www.pyshacl.org/shapes/>
@prefix : <http://example.org/library#>

:s1 a :Shelf ;
    :storedOn :b1 .
:b1 a :Book ;
    :series :ser .
:s2 a :Shelf ;
    :storedOn :b2 .
:b2 a :Book ;
    :series :other .
```
