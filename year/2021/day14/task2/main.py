# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2021 - Day 14, Task 2.

URL: https://adventofcode.com/2021/day/14
Author: Jose A. Romero
"""

import sys
from collections import Counter
from itertools import pairwise


def polymer_score(text: str, steps: int) -> int:
    """Grow pair counts instead of constructing the exponentially growing polymer.

    Args:
        text: The starting polymer and insertion rules.
        steps: The number of simultaneous insertion rounds.

    Returns:
        The most common element count minus the least common count.
    """
    lines = text.strip().splitlines()
    template = lines[0].strip()
    rules = dict(line.split(" -> ") for line in lines[1:] if " -> " in line)
    pairs = Counter(a + b for a, b in pairwise(template))
    elements = Counter(template)
    for _ in range(steps):
        following = Counter()
        for pair, count in pairs.items():
            if pair in rules:
                middle = rules[pair]
                following[pair[0] + middle] += count
                following[middle + pair[1]] += count
                elements[middle] += count

            else:
                following[pair] += count

        pairs = following
    return max(elements.values()) - min(elements.values())


def main() -> None:
    """Main entry point.

    Use the same pair-count simulation for forty insertion rounds.
    """
    print(polymer_score(sys.stdin.read(), 40))


if __name__ == "__main__":
    main()
