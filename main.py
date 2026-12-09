"""Madam Moiselle inspired-by perfume recipe.

Writes one short DIY recipe (279 characters) to /output/entry.txt.
The recipe is an original recreation from the public scent notes:
a 100-drop concentrate (top 25 / heart 40 / base 35) at 20% EDP.

Recipe structure (three tiers, mirroring how the scent unfolds):
- Top (25 drops): bright citrus opening -- bergamot led, softened
  by orange, mandarin, and orange blossom.
- Heart (40 drops): the floral core -- Turkish rose and jasmine
  carry the weight, ylang ylang adds creaminess, mimosa powder.
- Base (35 drops): warm dry-down -- patchouli and white musk for
  body, vanilla/tonka for sweetness, vetiver and opoponax for depth.

The 100 drops of concentrate are diluted to 20% EDP strength in
ethanol, macerated three weeks so the tiers meld, then filtered.
"""

import os

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 280
TOP_TOTAL = 25
HEART_TOTAL = 40
BASE_TOTAL = 35
CONCENTRATE_TOTAL = TOP_TOTAL + HEART_TOTAL + BASE_TOTAL  # 100 drops

TOP = [("bergamot", 10), ("orange", 6), ("mandarin", 5), ("orange blossom", 4)]
HEART = [("Turkish rose", 18), ("jasmine", 13), ("ylang ylang", 4), ("mimosa", 5)]
BASE = [
    ("patchouli", 12),
    ("white musk", 9),
    ("vanilla", 5),
    ("vetiver", 4),
    ("tonka", 3),
    ("opoponax", 2),
]


def tier(label, notes):
    """Render one tier as ``Label:name<drops>/name<drops>/...``.

    Fidelity rationale: the compact name+drop-count form keeps all
    14 notes legible inside the 280-character budget without
    dropping any note or rounding any proportion -- a home maker
    can scale the 100-drop concentrate directly from these counts.
    """
    parts = [name + str(drops) for name, drops in notes]
    return label + ":" + "/".join(parts)


def recipe():
    """Assemble the six-line entry exactly as it will be written.

    Line order follows the wearer's experience: strength first,
    then top/heart/base in evaporation order, then the make
    instructions (ethanol, maceration, filtering), and finally the
    safety notes -- patch-test, flammability, eye avoidance --
    which must travel with any DIY fragrance recipe.
    """
    lines = [
        "Madam Moiselle inspired-by 20% EDP",
        tier("Top", TOP),
        tier("Velvet heart", HEART),
        tier("Warm base", BASE),
        "8ml ethanol; macerate 3wk; filter",
        "Patch-test; flammable; avoid eyes",
    ]
    return "\n".join(lines)


def validate(text):
    """Assert the bounty gate before anything is written.

    Gate: the entry is 1-280 characters, every one of the 14 scent
    notes appears in the text, and the tier drop counts sum to
    25 / 40 / 35 (100 drops of concentrate in total). A failure
    here means the recipe drifted from the brief, so we refuse to
    write rather than emit a non-conforming entry.
    """
    assert MIN_CHARS <= len(text) <= MAX_CHARS, len(text)
    notes = [name for name, _ in TOP + HEART + BASE]
    assert len(notes) == 14, len(notes)
    for name in notes:
        assert name in text, name
    assert sum(d for _, d in TOP) == TOP_TOTAL
    assert sum(d for _, d in HEART) == HEART_TOTAL
    assert sum(d for _, d in BASE) == BASE_TOTAL
    assert sum(d for _, d in TOP + HEART + BASE) == CONCENTRATE_TOTAL


def main():
    text = recipe()
    validate(text)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
