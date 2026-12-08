# Copyright (c) 2023 - Jose A. Romero (jromero132)

"""Advent of Code 2023 - Day 17, Task 2.

URL: https://adventofcode.com/2023/day/17
Author: Jose A. Romero
"""

import heapq
import sys


def get_heat_loss(
    grid: list[list[int]],
    src: tuple[int, int],
    dst: tuple[int, int],
    min_steps: int,
    max_steps: int,
) -> int:
    """Find a minimum-heat route with constrained straight segments.

    Args:
        grid: Heat costs for entering each cell.
        src: The starting coordinates.
        dst: The destination coordinates.
        min_steps: The minimum straight distance before turning.
        max_steps: The maximum allowed straight distance.

    Returns:
        The route's heat cost, or -1 if no route exists.
    """
    dirs = [(-1, 0), (0, 1), (1, 0), (0, -1)]
    queue = [(0, src, d) for d in dirs]
    visited = set()
    n, m = len(grid), len(grid[0])

    while queue:
        heat, (r, c), old_dir = heapq.heappop(queue)

        if (r, c) == dst:
            return heat

        if ((r, c), old_dir) in visited:
            continue

        visited.add(((r, c), old_dir))
        for dr, dc in dirs:
            if old_dir[0] + dr != 0 and old_dir[1] + dc != 0:  # turning left or right
                nr, nc = r + dr * (min_steps - 1), c + dc * (min_steps - 1)
                if 0 <= nr < n and 0 <= nc < m:  # inside grid
                    path_heat = heat + sum(grid[r + i * dr][c + i * dc] for i in range(1, min_steps))
                    for _ in range(min_steps, max_steps + 1):
                        nr, nc = nr + dr, nc + dc
                        if nr in (-1, n) or nc in (-1, m):
                            break

                        path_heat += grid[nr][nc]
                        heapq.heappush(queue, (path_heat, (nr, nc), (dr, dc)))

    return -1


def main() -> None:
    """Main entry point.

    Find the minimum heat-loss path with the ultra-crucible's straight-run limits.
    """
    grid = [[int(x) for x in line] for line in sys.stdin.read().strip().split("\n")]
    print(get_heat_loss(grid, (0, 0), (len(grid) - 1, len(grid[0]) - 1), 4, 10))


if __name__ == "__main__":
    main()
