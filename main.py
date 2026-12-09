#!/usr/bin/env python3
"""How to Make Madam Moiselle Perfume — make.fun entry.

Writes one short DIY recipe (1-280 characters) for an original
'inspired by' recreation of the Madam Moiselle scent from its public
notes: top orange, mandarin, bergamot, orange blossom; heart Turkish
rose, jasmine, ylang ylang, mimosa; base patchouli, white musk,
vanilla, vetiver, tonka, opoponax. The program builds the recipe from
the note groups and their drop counts, validates each note layer
(non-empty name, positive drop count) and the finished recipe
(single line, 1-280 characters, all three layers present), then
writes it to /output/entry.txt.
"""
import os

TOP = [("orange", 3), ("mandarin", 2), ("bergamot", 2), ("orange blossom", 2)]
HEART = [("Turkish rose", 3), ("jasmine", 2), ("ylang ylang", 2), ("mimosa", 1)]
BASE = [("patchouli", 2), ("white musk", 2), ("vanilla", 2),
        ("vetiver", 1), ("tonka", 1), ("opoponax", 1)]


def validate_notes(notes):
    """Each note needs a non-empty name and a positive drop count.

    A bad table (empty layer, blank name, zero or negative drops) must
    fail loudly here instead of silently producing a broken recipe.
    """
    if not notes:
        raise ValueError("a note layer must not be empty")
    for note, drops in notes:
        if not isinstance(note, str) or not note.strip():
            raise ValueError("a note name must be non-empty text")
        if not isinstance(drops, int) or drops <= 0:
            raise ValueError(f"drop count for {note!r} must be a positive integer")


def layer(name, notes):
    """Render one note layer as 'Name: note drops, note drops, ...'."""
    validate_notes(notes)
    parts = ", ".join(f"{note} {drops}" for note, drops in notes)
    return f"{name}: {parts}"


def build_recipe():
    """Assemble the recipe from its parts."""
    return " ".join([
        "Madam Moiselle: 10ml perfumer alcohol.",
        layer("Top", TOP) + ".",
        layer("Heart", HEART) + ".",
        layer("Base", BASE) + ".",
        "Macerate 4wk, shake daily.",
        "Patch-test; avoid sun.",
    ])


def validate_recipe(recipe):
    """Gate: one line, 1-280 characters, all three layers present.

    The gate counts characters, so check the string itself, and reject
    a multi-line recipe even if its total length happens to fit.
    """
    if "\n" in recipe or "\r" in recipe:
        raise ValueError("recipe must be a single line")
    if not (1 <= len(recipe) <= 280) or not recipe.strip():
        raise ValueError(f"recipe fails the gate: {len(recipe)} characters")
    for section in ("Top:", "Heart:", "Base:"):
        if section not in recipe:
            raise ValueError(f"recipe is missing its {section} layer")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    recipe = build_recipe()
    validate_recipe(recipe)
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(recipe)


if __name__ == "__main__":
    main()
