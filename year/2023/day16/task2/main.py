# Copyright (c) 2023 - Jose A. Romero (jromero132)

"""Advent of Code 2023 - Day 16, Task 2.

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


def get_energized_tiles(
    grid: list[str],
    start_pos: tuple[int, int],
    start_dir: tuple[int, int],
) -> int:
    """Trace beam states through mirrors and splitters without revisiting states.

    Args:
        grid: The optical grid.
        start_pos: The starting row and column.
        start_dir: The beam's initial row and column direction.

    Returns:
        The number of tiles reached by at least one beam.
    """
    n, m = len(grid), len(grid[0])
    queue, i = [(start_pos, start_dir)], 0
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

    return len(visited)


def main() -> None:
    """Main entry point.

    Try every edge entry and print the maximum number of energized tiles.
    """
    grid = sys.stdin.read().strip().split("\n")
    height, width = len(grid), len(grid[0])
    starts = [
        *((0, c, 1, 0) for c in range(width)),
        *((height - 1, c, -1, 0) for c in range(width)),
        *((r, 0, 0, 1) for r in range(height)),
        *((r, width - 1, 0, -1) for r in range(height)),
    ]
    print(max(get_energized_tiles(grid, (r, c), (dr, dc)) for r, c, dr, dc in starts))


if __name__ == "__main__":
    main()
