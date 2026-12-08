# Copyright (c) 2017 - Jose A. Romero (jromero132)

"""Advent of Code 2017 - Day 4, Task 2.

URL: https://adventofcode.com/2017/day/4
Author: Jose A. Romero
"""

import sys


def main() -> None:
    """Main entry point.

    Reads lines of space-separated words from standard input and counts how many lines contain all
    unique words, considering anagrams as duplicates.
    """
    ans = 0
    for line in sys.stdin:
        parts = line.split()
        ans += len(parts) == len({"".join(sorted(part)) for part in parts})

    print(ans)


if __name__ == "__main__":
    main()
