#!/usr/bin/env python3
"""How to Make Madam Moiselle Perfume — make.fun entry.

Writes one short DIY recipe (1-280 characters) for an original
'inspired by' recreation of the Madam Moiselle scent from its public
notes: top orange, mandarin, bergamot, orange blossom; heart Turkish
rose, jasmine, ylang ylang, mimosa; base patchouli, white musk,
vanilla, vetiver, tonka, opoponax. The program builds the recipe from
the note groups and their drop counts, then validates the gate
(1-280 characters, UTF-8, not only whitespace) before writing it to
/output/entry.txt.
"""
import os

TOP = [("orange", 3), ("mandarin", 2), ("bergamot", 2), ("orange blossom", 2)]
HEART = [("Turkish rose", 3), ("jasmine", 2), ("ylang ylang", 2), ("mimosa", 1)]
BASE = [("patchouli", 2), ("white musk", 2), ("vanilla", 2),
        ("vetiver", 1), ("tonka", 1), ("opoponax", 1)]


def layer(name, notes):
    """Render one note layer as 'Name: note drops, note drops, ...'."""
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


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    recipe = build_recipe()
    if not (1 <= len(recipe) <= 280) or not recipe.strip():
        raise ValueError(f"recipe fails the gate: {len(recipe)} characters")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(recipe)


if __name__ == "__main__":
    main()
