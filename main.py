#!/usr/bin/env python3
"""Write the Madam Moiselle DIY perfume recipe to /output/entry.txt."""

import os

ENTRY = (
    "Madam Moiselle: mix 8 drops orange, 5 mandarin, 4 bergamot, "
    "3 orange blossom; 4 Turkish rose, 3 jasmine, 2 ylang-ylang, "
    "2 mimosa; 3 patchouli, 2 white musk, 2 vanilla, 1 vetiver, "
    "1 tonka, 1 opoponax in 30ml alcohol. Macerate 4 weeks, strain. "
    "Patch-test first; dilute before skin."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Read-back verification: the file must contain exactly the recipe.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        assert f.read() == ENTRY, "entry.txt does not match the recipe"


if __name__ == "__main__":
    main()
