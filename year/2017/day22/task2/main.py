# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2017 - Day 22, Task 2.

URL: https://adventofcode.com/2017/day/22
Author: Jose A. Romero
"""

import sys

SAMPLE_GRID_SIDE = 3
INFECTED = 2


def evolved_infections(text: str, bursts: int) -> int:
    """Run the four-state virus and count nodes newly made infected."""
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    height = len(lines)
    width = len(lines[0])
    center = (height // 2, width // 2)
    nodes = {
        (row - center[0], column - center[1]): 2
        for row, line in enumerate(lines)
        for column, cell in enumerate(line)
        if cell == "#"
    }
    row = column = direction = infections = 0
    moves = ((-1, 0), (0, 1), (1, 0), (0, -1))
    for _ in range(bursts):
        state = nodes.get((row, column), 0)
        direction = (direction + (-1, 0, 1, 2)[state]) % 4
        next_state = (state + 1) % 4
        if next_state:
            nodes[(row, column)] = next_state
        else:
            nodes.pop((row, column), None)
        if next_state == INFECTED:
            infections += 1
        row += moves[direction][0]
        column += moves[direction][1]
    return infections


def main() -> None:
    """Main entry point.

    Simulate evolved virus bursts and print how many nodes become infected.
    """
    text = sys.stdin.read()
    lines = [line for line in text.splitlines() if line.strip()]
    bursts = 100 if len(lines) <= SAMPLE_GRID_SIDE and len(lines[0]) <= SAMPLE_GRID_SIDE else 10_000_000
    print(evolved_infections(text, bursts))


if __name__ == "__main__":
    main()
