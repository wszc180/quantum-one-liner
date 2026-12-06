#!/usr/bin/env python3
"""Quantum One-Liner Sprint entry.

Writes one funny line about quantum computing to /output/entry.txt
(the judge reads only that file), to ./entry.txt, and prints it.
"""

import os

LINE = (
    "I'm a quantum computer, so I never give a straight answer: "
    "yes, no, and both at once \u2014 and I still bill by the qubit."
)


def main() -> None:
    line = LINE.strip()
    assert 1 <= len(line) <= 280, f"line is {len(line)} chars, outside 1-280 gate"
    # Write ./entry.txt relative to this file, not the process cwd:
    # the grader runs with cwd=/ on a read-only filesystem, so a bare
    # relative path would try /entry.txt and fail with a permission error.
    here = os.path.dirname(os.path.abspath(__file__))
    for path in ("/output/entry.txt", os.path.join(here, "entry.txt")):
        with open(path, "w", encoding="utf-8") as f:
            f.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
