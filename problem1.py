
import os
import json
from pathlib import Path
from openai import OpenAI

client = OpenAI(
    base_url="https://maki.uni-mannheim.de/v1",
    api_key=os.environ["MAKI_API_KEY"],
)

MODELS = [
    "ministral-3-14b",
    "qwen3.6-36b",
    "llama-3.3-70b",
    "gemma4-26b",
    "qwen3.5-122b",
]

PROMPT = """
You are managing a library. Assign each book to exactly one shelf.

Books:
- B1: Biology
- B2: Biology
- B3: Chemistry
- B4: Chemistry
- B5: Physics

Shelves:
- S1: Biology, capacity 2
- S2: Chemistry, capacity 2
- S3: Physics, capacity 2

Rules:
1. Every book must have exactly one topic.
2. Every book must be stored on exactly one shelf.
3. A book's topic must match its shelf's topic.
4. A shelf cannot exceed its capacity.
5. Every shelf must have exactly one topic.

Return a complete RDF graph in Turtle syntax.
Use the namespace http://example.org/bookshelf#.
Use :bookTopic for book topics, :shelfTopic for shelf
topics, :storedOn for assignments, and :capacity for capacity.
Do not explain your answer; return only Turtle RDF.
"""

# Save outputs in results/problem1, relative to this script
BASE_DIR = Path(__file__).resolve().parent
output_dir = BASE_DIR / "results" / "problem1"
output_dir.mkdir(parents=True, exist_ok=True)

results = []

for model in MODELS:
    print(f"Testing {model}...")

    try:
        response = client.chat.completions.create(
            model=model,
            messages=[{"role": "user", "content": PROMPT}],
            temperature=0.7,
        )

        output = response.choices[0].message.content or ""

        (output_dir / f"{model}.txt").write_text(
            output, encoding="utf-8"
        )

        results.append({
            "model": model,
            "status": "success",
            "output_file": f"{model}.txt",
            "response": output,
        })

        print("  Response saved.")

    except Exception as e:
        results.append({
            "model": model,
            "status": "error",
            "error": str(e),
        })
        print(f"  Error: {e}")

(output_dir / "results.json").write_text(
    json.dumps(results, indent=2, ensure_ascii=False),
    encoding="utf-8",
)

print(f"\nFinished. Results saved in {output_dir.resolve()}")