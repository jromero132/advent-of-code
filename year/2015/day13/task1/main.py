# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2015 - Day 13, Task 1.

URL: https://adventofcode.com/2015/day/13
Author: Jose A. Romero
"""

import re
import sys
from itertools import permutations


def best_happiness(text: str) -> int:
    """Return the greatest circular happiness total in the input."""
    gains = {}
    people = set()
    for line in text.splitlines():
        person, direction, amount, neighbor = re.fullmatch(
            r"(\w+) would (gain|lose) (\d+) happiness units by sitting next to (\w+)\.",
            line,
        ).groups()
        gains[person, neighbor] = int(amount) * (1 if direction == "gain" else -1)
        people.add(person)
        people.add(neighbor)
    first = min(people)
    return max(
        sum(gains[left, right] + gains[right, left] for left, right in zip(order, (*order[1:], order[0]), strict=True))
        for order in ((first, *rest) for rest in permutations(people - {first}))
    )


def main() -> None:
    """Main entry point.

    Maximize total happiness around the circular table.
    """
    print(best_happiness(sys.stdin.read()))


if __name__ == "__main__":
    main()
