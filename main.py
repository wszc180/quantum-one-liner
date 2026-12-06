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
    # The repo dir itself is read-only in the grader, so this write must
    # be best-effort: failure here must not affect the exit code.
    here = os.path.dirname(os.path.abspath(__file__))
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")
    try:
        with open(os.path.join(here, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(line + "\n")
    except OSError:
        pass
    print(line)


if __name__ == "__main__":
    main()
