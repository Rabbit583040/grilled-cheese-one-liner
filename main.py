"""One-Line Recipe for the Perfect Grilled Cheese Sandwich.

Writes the single-sentence recipe (197 characters) to entry.txt in
the output directory.
"""

import os

LINE = (
    "Mayo the outer sides of thick sourdough, stack sharp cheddar and "
    "Gruyère with a whisper of Dijon, grill low and slow 4 minutes a "
    "side under a lid, rest 1 minute so the pull stays molten, not runny."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # Gate check: one line, 200 characters or fewer, no newline.
    assert 1 <= len(LINE) <= 200 and "\n" not in LINE, "line breaks the gate"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
