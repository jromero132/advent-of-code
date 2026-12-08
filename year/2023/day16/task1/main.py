# Copyright (c) 2023 - Jose A. Romero (jromero132)

"""Advent of Code 2023 - Day 16, Task 1.

URL: https://adventofcode.com/2023/day/16
Author: Jose A. Romero
"""

import sys
from collections import defaultdict


def get_next_steps(
    cell: str,
    position: tuple[int, int],
    direction: tuple[int, int],
) -> list[tuple[tuple[int, int], tuple[int, int]]]:
    """Find outgoing beam states for a mirror, splitter or empty cell.

    Args:
        cell: The optical tile under the beam.
        position: The beam's current row and column.
        direction: The beam's current row and column increments.

    Returns:
        The next positions and directions before boundary checks.
    """
    r, c = position
    dr, dc = direction
    match cell:
        case "|" if dr == 0:
            return [((r - 1, c), (-1, 0)), ((r + 1, c), (1, 0))]
        case "-" if dc == 0:
            return [((r, c - 1), (0, -1)), ((r, c + 1), (0, 1))]
        case "/":
            return [((r - dc, c - dr), (-dc, -dr))]
        case "\\":
            return [((r + dc, c + dr), (dc, dr))]
        case "|" | "-" | ".":
            return [((r + dr, c + dc), (dr, dc))]
        case _:
            return []


def main() -> None:
    """Main entry point.

    Trace the beam from its starting tile and count energized tiles.
    """
    grid = sys.stdin.read().strip().split("\n")
    n, m = len(grid), len(grid[0])
    queue, i = [((0, 0), (0, 1))], 0
    visited = defaultdict(list)
    visited[queue[0][0]].append(queue[0][1])
    while i < len(queue):
        (r, c), (dr, dc) = queue[i]
        next_steps = get_next_steps(grid[r][c], (r, c), (dr, dc))

        for (nr, nc), nd in next_steps:
            if 0 <= nr < n and 0 <= nc < m and nd not in visited[nr, nc]:
                visited[nr, nc].append(nd)
                queue.append(((nr, nc), nd))

        i += 1

    print(len(visited))


if __name__ == "__main__":
    main()
