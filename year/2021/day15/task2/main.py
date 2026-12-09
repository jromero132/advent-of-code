# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2021 - Day 15, Task 2.

URL: https://adventofcode.com/2021/day/15
Author: Jose A. Romero
"""

import sys
from heapq import heappop, heappush


def lowest_risk(grid: list[list[int]], tiles: int = 5) -> int:
    """Find a minimum-risk route with A-star search over a tiled risk map.

    Args:
        grid: The original rectangular risk map.
        tiles: The number of repetitions along each axis.

    Returns:
        The lowest risk excluding the starting cell.

    Raises:
        ValueError: If no route reaches the destination.
    """
    rows, columns = len(grid), len(grid[0])
    height, width = rows * tiles, columns * tiles
    risk = [
        [(grid[r % rows][c % columns] + r // rows + c // columns - 1) % 9 + 1 for c in range(width)]
        for r in range(height)
    ]
    distance = [[9 * height * width] * width for _ in range(height)]
    distance[0][0] = 0
    queue = [(height + width - 2, 0, 0, 0)]
    while queue:
        _, cost, r, c = heappop(queue)
        if cost != distance[r][c]:
            continue

        if (r, c) == (height - 1, width - 1):
            return cost

        for nr, nc in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)):
            if 0 <= nr < height and 0 <= nc < width:
                following = cost + risk[nr][nc]
                if following < distance[nr][nc]:
                    distance[nr][nc] = following
                    heappush(queue, (following + height + width - 2 - nr - nc, following, nr, nc))

    message = "No route reaches the destination"
    raise ValueError(message)


def main() -> None:
    """Main entry point.

    Extend the same search to the five-by-five tiled cavern.
    """
    grid = [[int(tile) for tile in line.strip()] for line in sys.stdin if line.strip()]
    print(lowest_risk(grid))


if __name__ == "__main__":
    main()
