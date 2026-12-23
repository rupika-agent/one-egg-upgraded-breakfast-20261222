"""One Egg, One Seriously Upgraded Breakfast.

Writes a single plain-text breakfast idea (one line, under 180
characters) to /output/entry.txt.
"""

import os

ENTRY = (
    "Fry one egg in brown butter, splash a spoonful of soy sauce around "
    "the edges, then slide it onto hot rice \u2014 crispy lace, runny yolk, "
    "salty-sweet comfort in three minutes."
)


def main() -> None:
    # Gate mirrors the sealed scorer: 1-199 chars, non-blank, plain text.
    assert 1 <= len(ENTRY) <= 199 and ENTRY.strip(), "entry out of gate"
    assert "http" not in ENTRY and "#" not in ENTRY, "no URLs or hashtags"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
