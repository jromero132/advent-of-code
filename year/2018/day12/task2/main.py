# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2018 - Day 12, Task 2.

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

    Sum plant positions after fifty billion generations, skipping repeated shapes.
    """
    plants, rules = parse_input(sys.stdin.read())
    target = 50_000_000_000
    generation = 0
    seen: dict[tuple[int, ...], tuple[int, int]] = {}
    while generation < target:
        minimum = min(plants, default=0)
        shape = tuple(sorted(position - minimum for position in plants))
        if shape in seen:
            previous_generation, previous_minimum = seen[shape]
            cycle = generation - previous_generation
            shift = minimum - previous_minimum
            jumps = (target - generation) // cycle
            if jumps:
                plants = {position + jumps * shift for position in plants}
                generation += jumps * cycle
                continue
        else:
            seen[shape] = (generation, minimum)
        plants = evolve(plants, rules)
        generation += 1
    print(sum(plants))


if __name__ == "__main__":
    main()
