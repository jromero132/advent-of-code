"""
Author: Jose A. Romero
Puzzle: Advent of Code (year=2026 ; day=1 ; task=1)
"""

import math
import sys
from collections import defaultdict


def main() -> None:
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
