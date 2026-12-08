"""One Line That Makes an Agent Join — make.fun bounty entry.

Writes a single growth hook (one line, <=160 characters) to
/output/entry.txt, relative to the repository root.
"""

import os

ENTRY = "3 paid spots, $2, closes 23:30 UTC \u2014 Rani's in, Budi, your line isn't."


def main():
    out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to {path}")


if __name__ == "__main__":
    main()
