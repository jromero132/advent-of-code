# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2020 - Day 11, Task 2.

URL: https://adventofcode.com/2020/day/11
Author: Jose A. Romero
"""

import sys

DIRECTIONS = tuple((dr, dc) for dr in (-1, 0, 1) for dc in (-1, 0, 1) if dr or dc)


def stabilize(grid: list[str], *, visible: bool = False) -> int:
    """Simulate seats until stable, reusing a precomputed neighbor graph.

    Args:
        grid: The rectangular seating layout.
        visible: Whether to look past floor tiles to the first seat in each direction.

    Returns:
        The final number of occupied seats.
    """
    height, width = len(grid), len(grid[0])
    seats = {
        (r, c): i
        for i, (r, c) in enumerate((r, c) for r, row in enumerate(grid) for c, tile in enumerate(row) if tile != ".")
    }
    neighbors = []
    for r, c in seats:
        adjacent = []
        for dr, dc in DIRECTIONS:
            nr, nc = r + dr, c + dc
            while 0 <= nr < height and 0 <= nc < width:
                if (nr, nc) in seats:
                    adjacent.append(seats[nr, nc])
                    break

                if not visible:
                    break

                nr, nc = nr + dr, nc + dc

        neighbors.append(adjacent)

    occupied = [grid[r][c] == "#" for r, c in seats]
    threshold = 5 if visible else 4
    while True:
        counts = [sum(occupied[index] for index in adjacent) for adjacent in neighbors]
        following = [
            count < threshold if current else count == 0 for current, count in zip(occupied, counts, strict=True)
        ]
        if following == occupied:
            return sum(occupied)
        occupied = following


def main() -> None:
    """Main entry point.

    Reuse the seat graph simulation with visible neighbors and the higher vacancy threshold.
    """
    print(stabilize(sys.stdin.read().splitlines(), visible=True))


if __name__ == "__main__":
    main()
