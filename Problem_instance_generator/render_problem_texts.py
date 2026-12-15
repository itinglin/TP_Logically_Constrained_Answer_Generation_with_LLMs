"""Write the problem text wordings PV1, PV2a and PV3b for every instance of an instance CSV.

The 120 committed texts in `Problem Sets/` were written by hand for the 20 dev problems. This
script produces the same three wordings automatically, so that a new problem set (for example the
held-out set from generate_heldout_set.py) can be worded without manual work:

- PV1  : one attribute list per book and shelf, every attribute that the instance gives (as in Sprint 1);
- PV2a : like PV1, but the defaults book size `Normal`, `rare false` and shelf size `Normal` are left out
         (the committed PV2a texts do the same; an explicit `collection General` is kept);
- PV3b : natural prose; books with shared attributes are described together.

Only sentence patterns that validate_problem_sets.py understands are used, so every text can be
audited against its source instance. Book and shelf IDs are kept; items are listed in ID order.
Only the facts of the problem are written: the solvability label and the solution never appear.

Run from the repository root:
    python Problem_instance_generator/render_problem_texts.py
    python Problem_instance_generator/render_problem_texts.py \
        --source Problem_instance_generator/generated_data/heldout_instances.csv \
        --out "Problem Sets Heldout" --variants pv1 pv2a pv3b
Files: <out>/<variant folder>/problem_<NNN>_<variant>.txt, where NNN is the number of the case id.
"""

import argparse
import re
from pathlib import Path

try:  # imported as a package (tests, loop_pipeline) or run as a script
    from .generate_instances import load_csv
    from .validate_problem_sets import DATASETS, VARIANTS
except ImportError:
    from generate_instances import load_csv
    from validate_problem_sets import DATASETS, VARIANTS

ROOT = Path(__file__).resolve().parents[1]
RENDERED_VARIANTS = ("pv1", "pv2a", "pv3b")


def id_number(item):
    return int(item["id"][1:])


def sorted_items(items):
    return sorted(items, key=id_number)


def article(word):
    return "an" if word[0].lower() in "aeiou" else "a"


def join_ids(ids):
    """B1 / B1 and B2 / B1, B2, and B3."""
    if len(ids) <= 2:
        return " and ".join(ids)
    return ", ".join(ids[:-1]) + ", and " + ids[-1]


# ---------------------------------------------------------------- structured wordings

def book_line(book, drop_defaults):
    parts = [f"topic {book['topic']}"]
    if book.get("size") is not None and not (drop_defaults and book["size"] == "Normal"):
        parts.append(f"size {book['size']}")
    if book.get("isRare") is not None and not (drop_defaults and book["isRare"] is False):
        parts.append(f"rare {'true' if book['isRare'] else 'false'}")
    if book.get("series") is not None:
        parts.append(f"series {book['series']}")
    return f"- {book['id']}: " + ", ".join(parts)


def shelf_line(shelf, drop_defaults):
    parts = [f"capacity {shelf['capacity']}"]
    if shelf.get("size") is not None and not (drop_defaults and shelf["size"] == "Normal"):
        parts.append(f"size {shelf['size']}")
    if shelf.get("collection") is not None:
        parts.append(f"collection {shelf['collection']}")
    return f"- {shelf['id']}: " + ", ".join(parts)


def render_structured(instance, drop_defaults):
    lines = ["Books:"]
    lines += [book_line(b, drop_defaults) for b in sorted_items(instance["books"])]
    lines += ["", "Shelves:"]
    lines += [shelf_line(s, drop_defaults) for s in sorted_items(instance["shelves"])]
    return "\n".join(lines) + "\n"


def render_pv1(instance):
    return render_structured(instance, drop_defaults=False)


def render_pv2a(instance):
    return render_structured(instance, drop_defaults=True)


# ---------------------------------------------------------------- natural language (PV3b)

def is_large(book):
    return book.get("size") == "Large"


def is_rare(book):
    return book.get("isRare") is True


def large_sentence(book):
    rare = ", rare" if is_rare(book) else ""
    series = f" in {book['series']}" if book.get("series") else ""
    return f"{book['id']} is a large{rare} {book['topic']} book{series}."


def rare_sentence(books, series=None):
    """Rare books that are not large, optionally all in one series."""
    if len(books) == 1:
        book = books[0]
        belongs = f" and belongs to {series}" if series else ""
        return f"{book['id']} is rare — it covers {book['topic']}{belongs}."
    left = join_ids([b["id"] for b in books]) + " are rare" + (f" {series} books" if series else "")
    right = join_ids([f"{b['id']} covers {b['topic']}" for b in books])
    return f"{left} — {right}."


def parenthetical(book):
    return f"{book['id']} ({book['topic']}{', large' if is_large(book) else ''})"


def series_sentence(books, series):
    """Series books that are not rare (large ones are marked in brackets)."""
    if len(books) == 1:
        book = books[0]
        if is_large(book):
            return large_sentence(book)
        return f"{book['id']} is {article(book['topic'])} {book['topic']} book in {series}."
    details = ", ".join(parenthetical(b) for b in books)
    return f"{join_ids([b['id'] for b in books])} are {series} books — {details}."


def remaining_sentence(books):
    details = ", ".join(parenthetical(b) for b in books)
    if len(books) == 1:
        return f"The remaining book — {details} — is standard."
    return f"The remaining books — {details} — are standard."


def shelf_sentence(shelf):
    oversized = shelf.get("size") == "Oversized"
    collection = shelf.get("collection")
    if not oversized and collection is None:
        return f"{shelf['id']} has capacity {shelf['capacity']}."
    words = (["oversized"] if oversized else []) + ([collection] if collection else [])
    return f"{shelf['id']} is {article(words[0])} {' '.join(words)} shelf with capacity {shelf['capacity']}."


def render_pv3b(instance):
    books = sorted_items(instance["books"])
    groups = []  # (series sentence?, smallest book number, sentence)

    def add(sentence, members):
        in_series = any(b.get("series") for b in members)
        groups.append((in_series, min(id_number(b) for b in members), sentence))

    series_names = sorted({b["series"] for b in books if b.get("series")}, key=lambda s: int(s[6:]))
    for series in series_names:
        members = [b for b in books if b.get("series") == series]
        plain = [b for b in members if not is_rare(b)]
        rare_small = [b for b in members if is_rare(b) and not is_large(b)]
        if plain:
            add(series_sentence(plain, series), plain)
        if rare_small:
            add(rare_sentence(rare_small, series), rare_small)
        for book in members:
            if is_rare(book) and is_large(book):
                add(large_sentence(book), [book])

    loose = [b for b in books if not b.get("series")]
    for book in loose:
        if is_large(book):
            add(large_sentence(book), [book])
    rare_small = [b for b in loose if is_rare(b) and not is_large(b)]
    if rare_small:
        add(rare_sentence(rare_small), rare_small)

    lines = [f"There are {len(books)} books and {len(instance['shelves'])} shelves."]
    # Books without a series first, then series books, then the standard books (similar to the committed PV3b texts)
    lines += [sentence for _, _, sentence in sorted(groups)]
    standard = [b for b in loose if not is_large(b) and not is_rare(b)]
    if standard:
        lines.append(remaining_sentence(standard))
    lines.append("")
    lines += [shelf_sentence(s) for s in sorted_items(instance["shelves"])]
    return "\n".join(lines) + "\n"


RENDERERS = {"pv1": render_pv1, "pv2a": render_pv2a, "pv3b": render_pv3b}


def text_path(out, case_id, variant):
    number = re.fullmatch(r"[a-z]+_(\d{3})", case_id).group(1)
    return Path(out) / VARIANTS[variant] / f"problem_{number}_{variant}.txt"


def render_all(source, out, variants=RENDERED_VARIANTS):
    """Write every requested wording of every instance in `source`. Returns the written paths."""
    written = []
    for instance in load_csv(source):
        for variant in variants:
            path = text_path(out, instance["case_id"], variant)
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(RENDERERS[variant](instance), encoding="utf-8", newline="\n")
            written.append(path)
    return written


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--source", type=Path, default=DATASETS["heldout"]["source"])
    parser.add_argument("--out", type=Path, default=DATASETS["heldout"]["problem_sets"])
    parser.add_argument("--variants", nargs="+", choices=RENDERED_VARIANTS, default=list(RENDERED_VARIANTS))
    args = parser.parse_args()
    paths = render_all(args.source, args.out, args.variants)
    print(f"Wrote {len(paths)} texts ({', '.join(args.variants)}) -> {args.out}")
