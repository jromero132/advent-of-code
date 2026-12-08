# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2026 - Day 3, Task 2.

URL: https://adventofcode.com/2026/day/3
Author: Jose A. Romero
"""

import sys


def main() -> None:
    """Main entry point.

    Count marked-corner squares, including rotated squares, in the forest grid.
    """
    ans = 0
    grid = []

    for r1, line in enumerate(sys.stdin):
        grid.append(line.rstrip(" \n"))
        for c1 in range(len(grid[r1])):
            if grid[r1][c1] != "#":
                continue

            for r2 in range(r1):
                for c2 in range(c1):
                    if grid[r2][c2] != "#":
                        continue

                    if r2 - r1 == c2 - c1 and grid[r1][c2] == "#" and grid[r2][c1] == "#":
                        ans += 1

                    corner3_r, corner3_c = r1 - (c1 - c2), c1 + (r1 - r2)
                    corner4_r, corner4_c = r2 - (c1 - c2), c2 + (r1 - r2)
                    if (
                        corner3_r >= 0
                        and corner3_c < len(grid[r1])
                        and corner4_r >= 0
                        and corner4_c < len(grid[r2])
                        and grid[corner3_r][corner3_c] == "#"
                        and grid[corner4_r][corner4_c] == "#"
                    ):
                        ans += 1

    print(ans)


if __name__ == "__main__":
    main()
