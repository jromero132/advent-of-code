# Copyright (c) 2024 - Jose A. Romero (jromero132)

"""Advent of Code 2024 - Day 25, Task 1.

URL: https://adventofcode.com/2024/day/25
Author: Jose A. Romero
"""

import sys
from itertools import combinations


def main() -> None:
    """Main entry point.

    Count lock and key pairs whose column heights fit together.
    """
    schematics = sys.stdin.read().strip().split("\n\n")
    print(
        sum(
            not any(x1 == x2 == "#" for x1, x2 in zip(schematic1, schematic2, strict=False))
            for schematic1, schematic2 in combinations(schematics, 2)
        ),
    )


if __name__ == "__main__":
    main()
