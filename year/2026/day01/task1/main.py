# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2026 - Day 1, Task 1.

URL: https://adventofcode.com/2026/day/1
Author: Jose A. Romero
"""

import math
import sys
from collections import defaultdict


def main() -> None:
    """Main entry point.

    Count item IDs and multiply the three most frequent IDs.
    """
    register = defaultdict(int)
    for line in sys.stdin:
        register[line.strip()] += 1

    # Get the top 3 most frequent items
    most_frequent = sorted(register.items(), key=lambda x: x[1], reverse=True)[:3]

    # Get the product of the top 3 most frequent IDs
    ans = math.prod(int(x) for x, _ in most_frequent)
    print(ans)


if __name__ == "__main__":
    main()
