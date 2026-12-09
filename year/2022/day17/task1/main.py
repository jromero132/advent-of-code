# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2022 - Day 17, Task 1.

URL: https://adventofcode.com/2022/day/17
Author: Jose A. Romero
"""

import sys

Point = tuple[int, int]
CHAMBER_WIDTH = 7
SHAPES = (
    ((0, 0), (1, 0), (2, 0), (3, 0)),
    ((1, 0), (0, 1), (1, 1), (2, 1), (1, 2)),
    ((0, 0), (1, 0), (2, 0), (2, 1), (2, 2)),
    ((0, 0), (0, 1), (0, 2), (0, 3)),
    ((0, 0), (1, 0), (0, 1), (1, 1)),
)


def can_move(rock: list[Point], occupied: set[Point], dx: int, dy: int) -> bool:
    """Check whether a rock can move without hitting the chamber or settled rocks.

    Coordinates increase upward, with the chamber floor at height zero.

    Args:
        rock: The falling rock's occupied coordinates.
        occupied: The settled rock coordinates.
        dx: The horizontal displacement.
        dy: The vertical displacement.

    Returns:
        Whether every rock cell remains inside the chamber and avoids collisions.
    """
    return all(0 <= x + dx < CHAMBER_WIDTH and y + dy > 0 and (x + dx, y + dy) not in occupied for x, y in rock)


def tower_height(jets: str, rock_count: int = 2022) -> int:
    """Simulate falling rocks and measure the resulting tower.

    Cycle through the five shapes and jet pattern, applying each jet before gravity.

    Args:
        jets: The nonempty sequence of left and right jet directions.
        rock_count: The number of rocks to settle.

    Returns:
        The height of the highest settled rock above the floor.
    """
    occupied: set[Point] = set()
    height = 0
    jet_index = 0
    for index in range(rock_count):
        rock = [(x + 2, y + height + 4) for x, y in SHAPES[index % len(SHAPES)]]
        while True:
            dx = -1 if jets[jet_index] == "<" else 1
            jet_index = (jet_index + 1) % len(jets)
            if can_move(rock, occupied, dx, 0):
                rock = [(x + dx, y) for x, y in rock]

            if not can_move(rock, occupied, 0, -1):
                occupied.update(rock)
                height = max(height, *(y for _, y in rock))
                break

            rock = [(x, y - 1) for x, y in rock]
    return height


def main() -> None:
    """Main entry point.

    Read the repeating jet pattern and print the tower height after 2022 rocks.
    """
    print(tower_height(sys.stdin.read().strip()))


if __name__ == "__main__":
    main()
