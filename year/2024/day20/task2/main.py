# Copyright (c) 2024 - Jose A. Romero (jromero132)

"""Advent of Code 2024 - Day 20, Task 2.

URL: https://adventofcode.com/2024/day/20
Author: Jose A. Romero
"""

import sys

MAX_CHEAT_DURATION = 20
MAX_SAMPLE_ROWS = 15


def bfs(grid: list[list[str]], start: tuple[int, int]) -> dict[tuple[int, int], int]:
    """Perform a breadth-first search (BFS) traversal on a grid from a starting point.

    The function explores the grid by moving in four cardinal directions, tracking the minimum
    distance to each visited cell. It stops when no new cells can be reached.

    Args:
        grid (list[list[str]]): A 2D grid representing the map with traversable and blocked cells.
        start (tuple[int, int]): The starting coordinates (row, column) for the BFS traversal.

    Returns:
        dict[tuple[int, int], int]: A dictionary mapping grid coordinates to their minimum distance
            from the start.

    """
    dirs_to_move = ((-1, 0), (0, 1), (1, 0), (0, -1))
    r, c = start
    dist, queue, i = {(r, c): 0}, [(r, c)], 0
    while i < len(queue):
        r, c = queue[i]
        for dr, dc in dirs_to_move:
            nr, nc = r + dr, c + dc
            if grid[nr][nc] != "#" and (nr, nc) not in dist:
                dist[nr, nc] = dist[r, c] + 1
                queue.append((nr, nc))
        i += 1
    return dist


def main() -> None:
    """Main entry point.

    Count race cheats within the extended duration that meet the saving threshold.
    """
    grid = [line.strip() for line in sys.stdin]
    target = 50 if len(grid) <= MAX_SAMPLE_ROWS else 100  # For test cases
    start, end = None, None
    for i in range(len(grid)):
        for j in range(len(grid[0])):
            if grid[i][j] == "S":
                start = (i, j)
            elif grid[i][j] == "E":
                end = (i, j)

    dist_s = bfs(grid, start)  # Best path from start cell
    dist_e = bfs(grid, end)  # Best path from end cell
    total_dist = dist_s[end]
    # For any two cells, if:
    #   - best path from start cell + best from end cell + distance between the 2 cells + target <=
    #     total distance
    #     then we can cheat between these two cells if their distance is less than 20
    print(
        sum(
            d1 + d + d2 + target <= total_dist
            for (r1, c1), d1 in dist_s.items()
            for dr in range(-MAX_CHEAT_DURATION, MAX_CHEAT_DURATION + 1)
            for dc in range(-MAX_CHEAT_DURATION + abs(dr), MAX_CHEAT_DURATION - abs(dr) + 1)
            if (d := abs(dr) + abs(dc)) + d1 + target <= total_dist
            if (d2 := dist_e.get((r1 + dr, c1 + dc))) is not None
        ),
    )


if __name__ == "__main__":
    main()
