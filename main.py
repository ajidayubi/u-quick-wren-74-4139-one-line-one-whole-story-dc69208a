"""One Line, One Whole Story: write a single-line tiny story.

The line carries a character (Mina, the translator), a quiet change
worked a little at a time (every threat softened in translation), and
an ending that re-reads the beginning: the peace both generals sign
turns out to be the text she had been writing all along.
"""

import os

STORY = (
    "All war long, Mina translated each side's threats a little softer "
    "than they were sent; the morning both generals read mercy neither "
    "had ordered, they signed the peace she had been writing for them."
)


def main():
    # Gate: UTF-8 text of 1 to 240 characters, not only white space.
    assert 1 <= len(STORY) <= 240 and STORY.strip() and "\n" not in STORY
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(STORY + "\n")
    print(STORY)


if __name__ == "__main__":
    main()
