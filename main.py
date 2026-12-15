"""Technically-true late excuse entry.

The joke mechanism is a bottleneck the speaker does not control:
arrival at the building was punctual, but a revolving door that
admits one person per push was monopolised by a man feeding a
6-foot Christmas tree through it branch by branch, so being on
time at the door still meant being late inside. The program
simply writes that one excuse line to /output/entry.txt.
"""

import os

# The exact entry line; kept as concatenated fragments so the
# wording and spacing stay readable without changing the output.
LINE = (
    "I reached Harrods at 8:52, but the revolving door admits one person "
    "per push, and the man ahead spent 9 pushes feeding a 6-foot "
    "Christmas tree through it, branch by branch."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
