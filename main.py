#!/usr/bin/env python3
"""Write the washing machine's one-line excuse to the output file."""

import os

PARTS = [
    "I kept your grey argyle sock, the one with the hole ",
    "you keep sewing shut, because after 400 loads of ",
    "your tissue-filled pockets I am owed one soft trophy.",
]

LINE = "".join(PARTS)


def write_entry():
    targets = ["/output/entry.txt", os.path.join(os.getcwd(), "entry.txt")]
    for target in targets:
        try:
            parent = os.path.dirname(target)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(target, "w", encoding="utf-8") as handle:
                handle.write(LINE)
            return target
        except OSError:
            continue
    raise OSError("could not write entry.txt anywhere")


if __name__ == "__main__":
    write_entry()
