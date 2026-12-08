# Copyright (c) 2024 - Jose A. Romero (jromero132)

"""Advent of Code 2024 - Day 15, Task 2.

URL: https://adventofcode.com/2024/day/15
Author: Jose A. Romero
"""

import itertools
import sys


def expand_grid(initial_grid: str) -> list[list[str]]:
    """Expand warehouse tiles so each box occupies two horizontal cells.

    Args:
        initial_grid: The unexpanded warehouse rows.

    Returns:
        The expanded mutable warehouse grid.
    """
    grid = []
    for row in initial_grid.split():
        grid.append([])
        for c in row.strip():
            match c:
                case "#":
                    grid[-1].extend(("#", "#"))

                case "O":
                    grid[-1].extend(("[", "]"))

                case ".":
                    grid[-1].extend((".", "."))

                case "@":
                    grid[-1].extend(("@", "."))

    return grid


def get_push_positions(
    grid: list[list[str]],
    position: tuple[int, int],
    direction: tuple[int, int],
) -> list[tuple[int, int]]:
    """Find cells to move for a push, or reject it when a wall blocks the chain.

    Args:
        grid: The expanded warehouse.
        position: The robot's current coordinates.
        direction: The movement's row and column increments.

    Returns:
        Cells ordered from the robot outward, or an empty list for a blocked push.
    """
    r, c = position
    dr, dc = direction
    # Try to push
    queue, i = [(r, c)], 0
    checked = set(queue)
    while i < len(queue):
        nr, nc = queue[i][0] + dr, queue[i][1] + dc

        if grid[nr][nc] == "#":  # Hit the wall, so we can't push
            return []

        if grid[nr][nc] in "[]" and (nr, nc) not in checked:
            q = [(nr, nc)]
            if dr != 0:
                q.append((nr, nc + (1 if grid[nr][nc] == "[" else -1)))

            queue.extend(q)
            checked.update(q)

        i += 1

    return queue


def main() -> None:
    """Main entry point.

    Expand the warehouse and simulate pushes of two-cell-wide boxes.
    """
    initial_grid, moves = sys.stdin.read().split("\n\n")
    grid = expand_grid(initial_grid)

    moves = moves.replace("\n", "")
    n, m = len(grid), len(grid[0])
    r, c = next(((i, row.index("@")) for i, row in enumerate(grid) if "@" in row))
    for move in moves:
        match move:
            case "^":
                dr, dc = -1, 0

            case ">":
                dr, dc = 0, 1

            case "v":
                dr, dc = 1, 0

            case "<":
                dr, dc = 0, -1

        queue = get_push_positions(grid, (r, c), (dr, dc))

        if queue:  # Move the boxes from the farthest first and finally move the robot
            for nr, nc in queue[::-1]:
                grid[nr][nc], grid[nr + dr][nc + dc] = (
                    grid[nr + dr][nc + dc],
                    grid[nr][nc],
                )  # Basic push/switching pos
            r, c = r + dr, c + dc

    print(sum(100 * i + j for i, j in itertools.product(range(n), range(m)) if grid[i][j] == "["))


if __name__ == "__main__":
    main()
