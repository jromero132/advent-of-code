# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2017 - Day 24, Task 1.

URL: https://adventofcode.com/2017/day/24
Author: Jose A. Romero
"""

import sys
from functools import cache


def strongest_and_longest(components: list[tuple[int, int]]) -> tuple[int, int]:
    """Return strongest bridge strength and strongest strength among longest bridges."""

    @cache
    def search(open_port: int, used: int) -> tuple[int, int, int]:
        """Return max strength, max length, and strength at that max length."""
        strongest = longest = longest_strength = 0
        for index, (first, second) in enumerate(components):
            if used & (1 << index) or open_port not in (first, second):
                continue
            next_port = second if first == open_port else first
            strength, length, long_strength = search(next_port, used | (1 << index))
            strength += first + second
            length += 1
            long_strength += first + second
            strongest = max(strongest, strength)
            if length > longest:
                longest, longest_strength = length, long_strength
            elif length == longest:
                longest_strength = max(longest_strength, long_strength)
        return strongest, longest, longest_strength

    strongest, _, longest_strength = search(0, 0)
    return strongest, longest_strength


def main() -> None:
    """Main entry point.

    Find and print the strength of the strongest bridge from the available components.
    """
    components = [tuple(map(int, line.split("/"))) for line in sys.stdin.read().splitlines() if line.strip()]
    print(strongest_and_longest(components)[0])


if __name__ == "__main__":
    main()
