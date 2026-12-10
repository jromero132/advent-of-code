# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2017 - Day 22, Task 1.

URL: https://adventofcode.com/2017/day/22
Author: Jose A. Romero
"""

import sys

SAMPLE_GRID_SIDE = 3


def infection_bursts(text: str, bursts: int) -> int:
    """Run the two-state virus and count bursts that infect a clean node."""
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    height = len(lines)
    width = len(lines[0])
    center = (height // 2, width // 2)
    infected = {
        (row - center[0], column - center[1])
        for row, line in enumerate(lines)
        for column, cell in enumerate(line)
        if cell == "#"
    }
    row = column = direction = infections = 0
    moves = ((-1, 0), (0, 1), (1, 0), (0, -1))
    for _ in range(bursts):
        if (row, column) in infected:
            direction = (direction + 1) % 4
            infected.remove((row, column))
        else:
            direction = (direction - 1) % 4
            infected.add((row, column))
            infections += 1
        row += moves[direction][0]
        column += moves[direction][1]
    return infections


def main() -> None:
    """Main entry point.

    Simulate the basic virus for the required burst count and print new infections.
    """
    text = sys.stdin.read()
    lines = [line for line in text.splitlines() if line.strip()]
    bursts = 70 if len(lines) <= SAMPLE_GRID_SIDE and len(lines[0]) <= SAMPLE_GRID_SIDE else 10_000
    print(infection_bursts(text, bursts))


if __name__ == "__main__":
    main()
