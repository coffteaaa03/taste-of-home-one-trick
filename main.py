"""Taste of Home: One Line, One Trick - make.fun bounty entry.

Writes the single home recipe line to /output/entry.txt. The line is
192 characters, inside the 1-200 character gate, and names one dish
(Mom's banana bread) with one trick (browning the butter first).
Pathlib keeps the write identical in the sandbox and locally.
"""

from pathlib import Path

ENTRY = (
    "Mom's banana bread: brown a whole stick of butter till it smells like "
    "toffee before it meets three black bananas; the crust crackles, and "
    "Dad slices the end piece 'uneven' to even it up twice."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
