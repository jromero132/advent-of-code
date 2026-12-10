# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2018 - Day 12, Task 1.

URL: https://adventofcode.com/2018/day/12
Author: Jose A. Romero
"""

import sys


def parse_input(text: str) -> tuple[set[int], set[str]]:
    """Parse the initial state and productive plant patterns.

    Args:
        text: Puzzle input text.

    Returns:
        Plant positions and patterns that produce a plant.
    """
    lines = text.splitlines()
    plants = {index for index, value in enumerate(lines[0].split(": ")[1]) if value == "#"}
    rules = {line[:5] for line in lines[2:] if line.endswith("#")}
    return plants, rules


def evolve(plants: set[int], rules: set[str]) -> set[int]:
    """Advance the plant state by one generation.

    Args:
        plants: Current plant positions.
        rules: Five-pot patterns that produce a plant.

    Returns:
        Plant positions in the next generation.
    """
    if not plants:
        return set()
    return {
        center
        for center in range(min(plants) - 2, max(plants) + 3)
        if "".join("#" if index in plants else "." for index in range(center - 2, center + 3)) in rules
    }


def main() -> None:
    """Main entry point.

    Sum plant positions after twenty generations.
    """
    plants, rules = parse_input(sys.stdin.read())
    for _ in range(20):
        plants = evolve(plants, rules)
    print(sum(plants))


if __name__ == "__main__":
    main()
