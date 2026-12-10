# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2017 - Day 19, Task 2.

URL: https://adventofcode.com/2017/day/19
Author: Jose A. Romero
"""

import sys


def follow_path(text: str) -> tuple[str, int]:
    """Follow the diagram from its top entrance and return letters and steps."""
    rows = text.splitlines()
    width = max(map(len, rows))
    grid = [row.ljust(width) for row in rows]
    column = grid[0].index("|")
    row = 0
    direction = (1, 0)
    letters: list[str] = []
    steps = 0

    while 0 <= row < len(grid) and 0 <= column < width and grid[row][column] != " ":
        cell = grid[row][column]
        steps += 1
        if cell.isalpha():
            letters.append(cell)
        if cell == "+":
            dy, dx = direction
            for next_direction in ((0, 1), (0, -1)) if dy else ((1, 0), (-1, 0)):
                next_row = row + next_direction[0]
                next_column = column + next_direction[1]
                if (
                    0 <= next_row < len(grid)
                    and 0 <= next_column < width
                    and grid[next_row][next_column] != " "
                    and next_direction != (-dy, -dx)
                ):
                    direction = next_direction
                    break
        row += direction[0]
        column += direction[1]
    return "".join(letters), steps


def main() -> None:
    """Main entry point.

    Follow the packet route and print the total number of steps before it exits.
    """
    print(follow_path(sys.stdin.read())[1])


if __name__ == "__main__":
    main()
