"""Black Opium inspired kitchen perfume, first draft after team review.

Gemini supplied the structure, Nemotron flagged safety first, so the
batch is a moderate 15 percent fragrance load with patch-test notes.
"""

import os

ENTRY = """Black Opium-inspired perfume, 100 g beginner batch
Fragrance oils: black coffee 3 g, vanilla 4 g, jasmine 2 g,
orange blossom 1.5 g, pear 1.5 g, pink pepper 0.5 g, patchouli 1.5 g,
cedar 1 g. Perfumer's alcohol 85 g.
Mixing: stir patchouli, cedar, coffee and vanilla into the alcohol
first, then jasmine and orange blossom, and pear and pink pepper last
so the bright opening stays lively. Seal in clean dark glass.
Maceration: rest 21 days in a cool dark cupboard, shake gently daily,
then rest 2 days and filter if cloudy before bottling.
Safety: patch-test one spray on the inner elbow, wait 24 hours, and
stop if it itches or reddens. Flammable: keep from flame, eyes,
children and broken skin; never ingest."""

def main() -> None:
    # Revised guard: the recipe must fit the 1000-character gate.
    assert len(ENTRY) <= 1000, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
