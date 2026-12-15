"""Mapping between the standard vocabulary and the ontology of a Loop 1 result.

A mapping ({"namespace": ..., "terms": {standard term: own term}}) only exists with free
naming. It is needed to translate the trusted facts into the model's vocabulary and the
answers back for the gold score. Two sources:

  call B (default)  the answering model writes a ### MAPPING section before its final
                    Turtle block (mapping_instructions, mapping_from_answer); a mapping that
                    fails the check is a violation of that round
  call C (variant)  a separate LLM call writes mapping.json once per Loop 1 result
                    (run_call_c); Loop 2 loads it with --mapping

The reply is checked only for structure and against the Loop 1 ontology itself (every key
answered, names unique, every name declared in the ontology with the right kind). Problems
are sent back for at most --max-rounds rounds. A concept the ontology does not model can
be answered with null; it is listed under "missing" and left untranslated.

    python -m loop_pipeline.answer_loop.mapping_call \
        --bundle "Shape synthesis loop/Loop1_output_self/qwen3.5-122b/free/Hard" --model maki-chat
"""

import argparse
import json
import os
import re
import time
from datetime import datetime
from pathlib import Path

from rdflib import Graph, URIRef
from rdflib.namespace import OWL, RDF, RDFS, XSD

from .problems import ROOT

CONCEPTS_DIR = ROOT / "Shape synthesis loop"
BASE_URL = "https://maki.uni-mannheim.de/v1"
PARTS = ("classes", "object_properties", "datatype_properties", "individuals")
KIND_OF_PART = {"classes": "class", "object_properties": "object property",
                "datatype_properties": "datatype property", "individuals": "individual"}

SYSTEM = """You align two vocabularies for a library book-assignment task.

Below is an OWL ontology (Turtle) written by another model, and a list of standard
concepts with their kind and meaning. For every standard concept, give the local name
(without prefix) of the term in the ontology that has the same meaning. Use each ontology
term at most once. If the ontology has no term with that meaning, answer null.

## Ontology
```turtle
{ontology}
```

## Standard concepts
{concepts}

## Output format
Reply with one JSON object and nothing else:
```json
{skeleton}
```
"namespace" is the full namespace IRI of the ontology terms."""


def concept_list(concepts):
    """Readable list of the standard concepts: kind, domain and range, value types."""
    lines = []
    for name in concepts["classes"]:
        lines.append(f"- {name}: class")
    for part in ("object_properties", "datatype_properties"):
        for name, spec in concepts[part].items():
            lines.append(f"- {name}: {KIND_OF_PART[part]}, from {spec['domain']} to {spec['range']}")
    for name, spec in concepts["individuals"].items():
        lines.append(f"- {name}: individual, a value of type {' and '.join(spec['types'])}")
    return "\n".join(lines)


def kinds_in_ontology(graph, namespace):
    """Local name -> kind for every term the ontology declares in its namespace."""
    kinds = {}
    classes = {s for t in (OWL.Class, RDFS.Class) for s in graph.subjects(RDF.type, t)}
    for s in classes:
        kinds[str(s)] = "class"
    for s in graph.subjects(RDF.type, OWL.ObjectProperty):
        kinds[str(s)] = "object property"
    for s in graph.subjects(RDF.type, OWL.DatatypeProperty):
        kinds[str(s)] = "datatype property"
    for s in graph.subjects(RDF.type, RDF.Property):
        if str(s) not in kinds:
            rng = graph.value(s, RDFS.range)
            kinds[str(s)] = ("datatype property" if rng is not None and str(rng).startswith(str(XSD))
                             else "object property")
    for s, t in graph.subject_objects(RDF.type):
        if str(s) not in kinds and (t in classes or t == OWL.NamedIndividual):
            kinds[str(s)] = "individual"
    return {iri[len(namespace):]: kind for iri, kind in kinds.items() if iri.startswith(namespace)}


def read_reply(text):
    """The JSON object of a reply (fenced or bare)."""
    text = re.sub(r"<think>.*?</think>", "", text or "", flags=re.DOTALL | re.IGNORECASE)
    fence = re.search(r"```(?:json)?\s*\n(.*?)```", text, re.DOTALL)
    body = fence.group(1) if fence else text[text.find("{"):text.rfind("}") + 1]
    return json.loads(body)


def check_mapping(raw, concepts, ontology):
    """-> (mapping, problems). mapping = {"namespace", "terms", "missing"}."""
    problems = []
    if not isinstance(raw, dict):
        return None, ["The reply must be one JSON object."]
    namespace = str(raw.get("namespace") or "").strip()
    namespaces = {str(n) for _, n in ontology.namespaces()}
    if not namespace:
        problems.append('Give "namespace": the namespace IRI of the ontology terms.')
    elif namespace not in namespaces:
        problems.append(f'"namespace" {namespace} is not a namespace of the ontology.')
    declared = kinds_in_ontology(ontology, namespace) if namespace else {}
    terms, missing, used = {}, [], {}
    for part in PARTS:
        for key in concepts[part]:
            if key not in raw:
                problems.append(f'The key "{key}" is missing (use null if the ontology has no such term).')
                continue
            value = raw[key]
            if value is None:
                missing.append(key)
                continue
            name = str(value).strip().lstrip(":")
            if name.startswith(namespace) and namespace:
                name = name[len(namespace):]
            if name not in declared:
                problems.append(f'"{key}": the ontology does not declare :{name}.')
            elif declared[name] != KIND_OF_PART[part]:
                problems.append(f'"{key}" is a {KIND_OF_PART[part]}, but :{name} is a {declared[name]}.')
            if name in used:
                problems.append(f'"{key}" and "{used[name]}" both map to :{name}; use each term at most once.')
            used.setdefault(name, key)
            terms[key] = name
    extra = sorted(set(raw) - {"namespace"} - {k for part in PARTS for k in concepts[part]})
    if extra:
        problems.append("Remove keys that were not asked for: " + ", ".join(extra) + ".")
    return {"namespace": namespace, "terms": terms, "missing": missing}, problems


def load_concepts(difficulty):
    return json.loads((CONCEPTS_DIR / f"concepts_{difficulty.lower()}.json").read_text(encoding="utf-8"))


def mapping_instructions(concepts):
    """Prompt text for call B: answer in the ontology's own names and report the mapping."""
    skeleton = json.dumps({"namespace": "", **{k: "" for part in PARTS for k in concepts[part]}}, indent=1)
    return f"""## Vocabulary mapping
The rules, the problem and the answer format above use standard names (:Book, :bookTopic,
:storedOn, ...). The ontology may use other names. Write your Turtle graph with the terms of
the ontology that have the same meaning, in the ontology's namespace. Keep the book, shelf,
topic and series IDs of the problem.

Before your final Turtle block, add a section "### MAPPING" with one JSON object that gives,
for every standard name, the local name (without prefix) of the ontology term with that meaning, and
the ontology's namespace. Use null if the ontology has no term with that meaning.

Standard names:
{concept_list(concepts)}

```json
{skeleton}
```"""


_MAPPING_SECTION = re.compile(r"^#{2,4}\s*MAPPING\b[^\n]*$", re.IGNORECASE | re.MULTILINE)
_JSON_FENCE = re.compile(r"```json\s*\n(.*?)```", re.DOTALL | re.IGNORECASE)


def mapping_from_answer(answer, concepts, ontology):
    """Read and check the ### MAPPING section of a call B answer.

    Returns (mapping, problems). mapping = {"namespace", "terms", "missing"} or None.
    """
    text = re.sub(r"<think>.*?</think>", "", answer or "", flags=re.DOTALL | re.IGNORECASE)
    heads = list(_MAPPING_SECTION.finditer(text))
    fences = _JSON_FENCE.findall(text[heads[-1].end():]) if heads else _JSON_FENCE.findall(text)
    if not fences:
        return None, ['Your reply has no "### MAPPING" section with a ```json block. Give it before the '
                      "final Turtle block."]
    try:
        raw = json.loads(fences[0] if heads else fences[-1])
    except json.JSONDecodeError as exc:
        return None, [f"The MAPPING section is not valid JSON: {exc}"]
    return check_mapping(raw, concepts, ontology)


def run_call_c(bundle, model, client, *, max_rounds=3, temperature=0.2, max_tokens=None, out=None, log=print):
    """Ask `model` for the mapping of one Loop 1 result. Returns the run summary (also written to disk)."""
    bundle = Path(bundle)
    status = json.loads((bundle / "status.json").read_text(encoding="utf-8"))
    difficulty = status["difficulty"]
    concepts = load_concepts(difficulty)
    ontology_text = (bundle / "Ontology.ttl").read_text(encoding="utf-8")
    ontology = Graph().parse(data=ontology_text, format="turtle")
    skeleton = json.dumps({"namespace": "", **{k: "" for part in PARTS for k in concepts[part]}}, indent=1)
    system = SYSTEM.format(ontology=ontology_text.strip(), concepts=concept_list(concepts), skeleton=skeleton)
    messages = [{"role": "system", "content": system},
                {"role": "user", "content": "Map every standard concept to the ontology."}]
    out = Path(out or bundle / f"mapping_{re.sub(r'[^A-Za-z0-9._-]', '_', model)}.json")
    rounds, mapping, problems = [], None, ["no reply"]

    for round_no in range(1, max_rounds + 1):
        kwargs = {"model": model, "messages": messages, "temperature": temperature}
        if max_tokens:
            kwargs["max_tokens"] = max_tokens
        start = time.perf_counter()
        response = client.chat.completions.create(**kwargs)
        reply = response.choices[0].message.content or ""
        usage = response.usage
        try:
            mapping, problems = check_mapping(read_reply(reply), concepts, ontology)
        except (ValueError, json.JSONDecodeError) as exc:
            mapping, problems = None, [f"The reply is not valid JSON: {exc}"]
        rounds.append({"round": round_no, "seconds": round(time.perf_counter() - start, 2),
                       "prompt_tokens": getattr(usage, "prompt_tokens", None),
                       "completion_tokens": getattr(usage, "completion_tokens", None),
                       "problems": problems, "reply": reply})
        log(f"call C round {round_no}: {'OK' if not problems else '; '.join(problems)}")
        if not problems:
            break
        feedback = "Your mapping has these problems:\n" + "\n".join(f"- {p}" for p in problems) + \
                   "\nReply again with the complete JSON object."
        messages = messages[:2] + [{"role": "assistant", "content": reply}, {"role": "user", "content": feedback}]

    summary = {"bundle": str(bundle), "shape_model": status.get("model"), "mapping_model": model,
               "difficulty": difficulty, "valid": not problems, "rounds": len(rounds),
               "missing": mapping["missing"] if mapping else None, "output": str(out) if not problems else None,
               "created": datetime.now().isoformat(timespec="seconds")}
    if not problems:
        out.write_text(json.dumps({"namespace": mapping["namespace"], "terms": mapping["terms"],
                                   "missing": mapping["missing"], "mapping_model": model}, indent=2) + "\n",
                       encoding="utf-8")
    log_file = out.with_name(out.stem + "_call_c.json")
    log_file.write_text(json.dumps({**summary, "round_log": rounds}, indent=2, ensure_ascii=False) + "\n",
                        encoding="utf-8")
    return summary


def main(argv=None):
    parser = argparse.ArgumentParser(description="LLM call C: write mapping.json for a Loop 1 result.")
    parser.add_argument("--bundle", type=Path, required=True, help="Loop 1 result folder with Ontology.ttl")
    parser.add_argument("--model", required=True, help="Model that writes the mapping (may differ from the shape model)")
    parser.add_argument("--max-rounds", type=int, default=3)
    parser.add_argument("--temperature", type=float, default=0.2)
    parser.add_argument("--max-tokens", type=int)
    parser.add_argument("--out", type=Path, help="Default: <bundle>/mapping_<model>.json")
    args = parser.parse_args(argv)
    if not os.getenv("MAKI_API_KEY"):
        parser.error("Set MAKI_API_KEY.")
    from openai import OpenAI
    client = OpenAI(base_url=BASE_URL, api_key=os.environ["MAKI_API_KEY"], timeout=600)
    summary = run_call_c(args.bundle, args.model, client, max_rounds=args.max_rounds,
                         temperature=args.temperature, max_tokens=args.max_tokens, out=args.out)
    print(json.dumps(summary, indent=2))
    if not summary["valid"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
