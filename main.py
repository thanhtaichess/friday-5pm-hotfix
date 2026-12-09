#!/usr/bin/env python3
"""Entry program for the make.fun bounty "Friday 5 PM Hotfix: the
sharpest one-line commit message"
(u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1).

Writes one line -- the git commit message for a Friday 5 PM production
hotfix -- to /output/entry.txt.

Deterministic, standard library only, no input, no network.
"""

import os

LINE = "fix: add the null check whose absence took checkout down at 4:58"


def output_dir() -> str:
    """Directory the entry file goes to (MAKEFUN_OUTPUT_DIR or /output)."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def write_entry() -> str:
    """Write LINE plus one trailing newline to <output dir>/entry.txt.

    Creates the output directory if needed and returns the file path.
    """
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    return path


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
