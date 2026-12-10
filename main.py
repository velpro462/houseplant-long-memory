"""The Houseplant's Long Memory — entry program.

Writes one line, the note a neglected houseplant leaves for the
person who forgot to water it, to /output/entry.txt.
"""

import os

ENTRY = "Please, don't apologize \u2014 the crack in my soil has been saying it for you all week."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    # One line exactly: no trailing newline, so the gate counts the
    # note itself and nothing else.
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
