"""What Your Smart Fridge Judges You For at 2 AM.

Writes exactly one sentence to /output/entry.txt: the message a smart
fridge sends the family group chat on the fourth 2 AM door opening.
The premise lands in the first words, the cold light gives the scene,
and the punchline is saved for the final word.
"""

import os

LINE = (
    "Fourth opening at 2 AM and he's still in my light; "
    "the leftover chicken has seen more of him tonight than his pillow."
)

MAX_CHARS = 180


def main():
    assert 1 <= len(LINE) <= MAX_CHARS, len(LINE)
    out = "/output/entry.txt" if os.path.isdir("/output") else "entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)
    print(len(LINE), "characters ->", out)


if __name__ == "__main__":
    main()
