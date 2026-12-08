#!/usr/bin/env python3
"""Write the houseplant's one-line review to entry.txt.

Deterministic: running this script any number of times produces a
byte-identical entry.txt (fixed string + one trailing newline).
"""

import os

LINE = "He waters me like a rumor: rarely, in a panic, always when guests are coming. I've died twice and forgiven him both times. The sunbeam is mine; the neglect is his."


def output_path():
    # In the grading sandbox the program writes to /output/entry.txt;
    # run locally it writes entry.txt next to this script.
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "entry.txt")


def main():
    with open(output_path(), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
