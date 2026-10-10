import json
import csv
import random
from pathlib import Path


# Main topics used for shelves
PARENT_TOPICS = [
    "Biology",
    "Chemistry",
    "Physics"
]

# Used only for hard instances (R9)
TOPIC_HIERARCHY = {
    "Molecular Biology": "Biology",
    "Genetics": "Biology",
    "Organic Chemistry": "Chemistry",
    "Inorganic Chemistry": "Chemistry",
    "Mechanics": "Physics",
    "Optics": "Physics"
}

def get_parent_topic(topic):
    return TOPIC_HIERARCHY.get(topic, topic)
def generate_shelves(books, rng, use_hierarchy=False):

    shelves = []
    topic_info = {}

    # First check what kinds of books each topic has
    for topic in PARENT_TOPICS:

        topic_books = [
            book for book in books
            if (
                get_parent_topic(book["topic"])
                if use_hierarchy
                else book["topic"]
            ) == topic
        ]

        has_large_book = any(
            book["size"] == "Large"
            for book in topic_books
        )

        has_rare_book = any(
            book["isRare"]
            for book in topic_books
        )

        topic_info[topic] = {
            "has_large": has_large_book,
            "has_rare": has_rare_book
        }

    # Only duplicate topics where an extra shelf can provide
    # a meaningful alternative
    duplicate_candidates = [
        topic
        for topic in PARENT_TOPICS
        if (
            topic_info[topic]["has_large"]
            or topic_info[topic]["has_rare"]
        )
    ]

    # Add 1 or 2 extra shelves depending on available candidates
    number_of_extra_shelves = min(
        rng.randint(1, 2),
        len(duplicate_candidates)
    )

    duplicated_topics = rng.sample(
        duplicate_candidates,
        number_of_extra_shelves
    )

    for topic in PARENT_TOPICS:

        has_large_book = topic_info[topic]["has_large"]
        has_rare_book = topic_info[topic]["has_rare"]

        # Basic shelf
        if topic in duplicated_topics:
            shelves.append({
                "topic": topic,
                "supportedSize": "Normal",
                "collection": "General"
            })

        # More capable shelf
        shelves.append({
            "topic": topic,
            "supportedSize": (
                "Oversized"
                if has_large_book
                else "Normal"
            ),
            "collection": (
                "Special"
                if has_rare_book
                else "General"
            )
        })

    # Add IDs
    for i, shelf in enumerate(shelves):
        shelf["id"] = f"S{i + 1}"

    return shelves

# Medium instances (R1-R8), for details pls see rule catalogue on google drive
def generate_medium_instance(seed=None):
    rng = random.Random(seed)

    number_of_books = rng.randint(9, 12)

    books = []

    for i in range(number_of_books):
        topic = rng.choice(PARENT_TOPICS)

        books.append({
            "id": f"B{i + 1}",
            "topic": topic,
            "size": rng.choice(["Normal", "Large"]),
            "isRare": rng.choice([True, False]),
            "series": None
        })

    # Randomly create series within the same topic
    for topic in PARENT_TOPICS:
        topic_books = [
            book for book in books
            if book["topic"] == topic
        ]

        if len(topic_books) >= 2 and rng.random() < 0.7:
            selected_books = rng.sample(
                topic_books,
                2
            )

            for book in selected_books:
                book["series"] = f"Series_{topic}"

    shelves = generate_shelves(
    books,
    rng,
    use_hierarchy=False
)

    rng.shuffle(books)
    rng.shuffle(shelves)

    return {
        "difficulty": "Medium",
        "seed": seed,
        "books": books,
        "shelves": shelves
    }


# Hard instances (R1-R9), for details pls see rule catalogue on google drive
def generate_hard_instance(seed=None):
    rng = random.Random(seed)

    number_of_books = rng.randint(12, 15)

    all_topics = PARENT_TOPICS + list(TOPIC_HIERARCHY.keys())

    books = []

    for i in range(number_of_books):
        books.append({
            "id": f"B{i + 1}",
            "topic": rng.choice(all_topics),
            "size": rng.choice(["Normal", "Large"]),
            "isRare": rng.choice([True, False]),
            "series": None
        })

    # Make sure R9 is actually used:
    # at least one book must have a child topic
    if not any(
        book["topic"] in TOPIC_HIERARCHY
        for book in books
    ):
        rng.choice(books)["topic"] = rng.choice(
            list(TOPIC_HIERARCHY.keys())
        )

    # Randomly create series among books that can share
    # the same parent-topic shelf
    series_number = 1

    for parent_topic in PARENT_TOPICS:

        compatible_books = [
            book for book in books
            if get_parent_topic(book["topic"]) == parent_topic
        ]

        if (
            len(compatible_books) >= 2
            and rng.random() < 0.7
        ):
            selected_books = rng.sample(
                compatible_books,
                2
            )

            for book in selected_books:
                book["series"] = f"Series_{series_number}"

            series_number += 1

    shelves = generate_shelves(
    books,
    rng,
    use_hierarchy=True
)

    rng.shuffle(books)
    rng.shuffle(shelves)

    return {
        "difficulty": "Hard",
        "seed": seed,
        "books": books,
        "shelves": shelves,
        "topic_hierarchy": TOPIC_HIERARCHY
    }

# generate a dataset of problem instances based on the specified difficulty and number of cases
def generate_dataset(difficulty, number_of_cases, seed=42):
    rng = random.Random(seed)
    dataset = []

    for i in range(number_of_cases):
        case_seed = rng.randint(0, 1_000_000)

        if difficulty == "Medium":
            instance = generate_medium_instance(case_seed)

        elif difficulty == "Hard":
            instance = generate_hard_instance(case_seed)

        else:
            raise ValueError(
                "Difficulty must be 'Medium' or 'Hard'."
            )

        instance["case_id"] = (
            f"{difficulty.lower()}_{i + 1:03d}"
        )

        dataset.append(instance)

    return dataset

# Output the generated problem dataset into a CSV file
def save_to_csv(dataset, filename):

    output_folder = Path(__file__).parent / "generated_data"
    output_folder.mkdir(exist_ok=True)

    output_path = output_folder / filename

    # Write dataset into CSV
    with open(output_path, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=[
                "case_id",
                "difficulty",
                "seed",
                "books",
                "shelves",
                "topic_hierarchy"
            ]
        )

        writer.writeheader()

        for instance in dataset:
            writer.writerow({
                "case_id": instance["case_id"],
                "difficulty": instance["difficulty"],
                "seed": instance["seed"],
                "books": json.dumps(instance["books"]),
                "shelves": json.dumps(instance["shelves"]),
                "topic_hierarchy": json.dumps(
                    instance.get("topic_hierarchy", {})
                )
            })

if __name__ == "__main__":

    medium_dataset = generate_dataset(
        difficulty="Medium",
        number_of_cases=10,
        seed=42
    )

    hard_dataset = generate_dataset(
        difficulty="Hard",
        number_of_cases=10,
        seed=42
    )

    save_to_csv(
        medium_dataset,
        "medium_instances.csv"
    )

    save_to_csv(
        hard_dataset,
        "hard_instances.csv"
    )
