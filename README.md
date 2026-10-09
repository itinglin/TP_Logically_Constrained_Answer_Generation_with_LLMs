\# OWL and SHACL Solution Validation



This project investigates the use of OWL ontologies and SHACL constraints to validate solutions provided by an LLM. It includes an ontology, SHACL validation rules, test cases, and experiments using multiple MAKI language models to generate RDF/Turtle solutions under different problem settings.



\## Project Structure


\* \*\*`solution Checker/`\*\* contains the OWL ontology, SHACL shapes, and written specification of the validation rules.

\* \*\*`tests/`\*\* contains Turtle (`.ttl`) test cases used to check whether solutions conform to the SHACL constraints.

\* \*\*`results/`\*\* stores the outputs of the experiments, organized by problem.

\* \*\*`maki\_models.py`\*\* contains the model-related functionality used by the experiment scripts.

\* \*\*`problem1.py`–`problem3.py`\*\* run experiments with different problem configurations.

\* \*\*`test.py`\*\* runs the validation test battery.



\## Requirements and Setup


Install the required dependencies:

pip install rdflib pyshacl openai



\## Solution Validator



The validator uses an OWL ontology to define the relevant concepts and relationships, and SHACL to check whether generated RDF solutions satisfy the specified rules.



The validation rules are documented in `solution Checker/RULES.md` and implemented in `solution Checker/shacl.ttl`. They cover requirements for books, shelves, topics, storage assignments, shelf capacities, and related consistency constraints.



\## Running the Test Battery



From the project root, run:



```powershell

python .\\test.py

```



The script loads the ontology and SHACL shapes, then runs the validation checks against the Turtle test files in the `tests` directory. It reports whether each test conforms to the constraints and displays validation messages for failed tests.



\## Running a Specific Test



To validate one test file directly with `pySHACL`, run:



```powershell

python -m pyshacl -s ".\\solution Checker\\shacl.ttl" -e ".\\solution Checker\\ontology\_owl.ttl" -f human ".\\tests\\Baseline\_test.ttl"

```



Replace `Baseline\_test.ttl` with the name of another test file in `tests` to validate that file instead.


