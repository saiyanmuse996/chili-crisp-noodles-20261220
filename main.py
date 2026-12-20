"""One packet, one genius upgrade: chili crisp, written verbatim.

Field note: off the heat keeps the garlic crunchy, not bitter.
"""

import os

ENTRY = (
    "Stir in a spoonful of chili crisp off the heat, and the salty broth "
    "turns glossy, smoky, and tingling, with crunchy garlic clinging to "
    "every springy strand."
)

assert 1 <= len(ENTRY) <= 180, len(ENTRY)


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = "output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    print(path, len(ENTRY))


if __name__ == "__main__":
    main()
