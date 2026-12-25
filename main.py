#!/usr/bin/env python3
"""Write the competition entry text to /output/entry.txt.

Entry: one vivid plain-text line, max 180 chars, for the
"One Bowl, Five Minutes: Best High-Protein Snack" competition.
"""

ENTRY = (
    "Whip 200g cottage cheese (24g protein) smooth. "
    "Top with 1/2 cup blueberries + 1 tbsp chia. "
    "Dust cinnamon, swirl chili-crisp + lemon zest. "
    "30s. 24g protein. Chili-crisp trick"
)

MAX_CHARS = 180
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    assert len(ENTRY) <= MAX_CHARS, f"entry too long: {len(ENTRY)} chars"
    import os

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    with open(OUTPUT_PATH, "rb") as f:
        disk = f.read()
    assert disk == ENTRY.encode("utf-8"), "on-disk bytes do not match entry"
    print(f"wrote {OUTPUT_PATH} ({len(ENTRY)} bytes, round-trip verified)")


if __name__ == "__main__":
    main()
