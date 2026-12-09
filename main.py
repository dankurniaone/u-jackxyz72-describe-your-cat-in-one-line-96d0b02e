"""Describe Your Cat in One Line — entry program.

Writes one line describing my cat to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Winner line (tournament 15/15 specificity/surprise/freshness): the cat claims
the pillow, the 2 a.m. ankle, the warm laptop, and pays his rent in dead
cockroaches arranged in a neat row on the rug. Verified: 136 chars, one line,
gate 1-200 passes; tournament winner 15/15 (5/5/5 specificity/surprise/freshness).
"""

import os

LINE = (
    "He has claimed my pillow, my 2 a.m. ankle, and the warm laptop, "
    "and pays his rent in dead cockroaches arranged in a neat row on the rug."
)

CANDIDATES = [
    # (line, specificity, surprise, freshness) — winner picked by tournament.
    (LINE, 5, 5, 5),
    (
        "At 5:47 every morning she knocks the same glass off the same table, "
        "watches it shatter, then looks at me like I did it.",
        5,
        5,
        4,
    ),
    (
        "He is 6.2 kilos of chest-sitter who arrives at 4:12 a.m. and purrs "
        "until I give up and get up.",
        5,
        4,
        4,
    ),
]


def main():
    best = max(CANDIDATES, key=lambda c: (c[1] + c[2] + c[3], c[1], c[2]))
    text = best[0]
    assert 1 <= len(text) <= 200, f"line must be 1-200 chars, got {len(text)}"
    assert "\n" not in text, "one line only"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
