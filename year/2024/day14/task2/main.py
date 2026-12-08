# Copyright (c) 2024 - Jose A. Romero (jromero132)

"""Advent of Code 2024 - Day 14, Task 2.

URL: https://adventofcode.com/2024/day/14
Author: Jose A. Romero
"""

import math
import sys

MAX_SAMPLE_ROBOTS = 15


def main() -> None:
    """Main entry point.

    Search robot positions for the time at which the target picture appears.
    """
    robots = [[[int(x) for x in s[2:].split(",")] for s in line.strip().split(" ")] for line in sys.stdin]
    size = [11, 7] if len(robots) <= MAX_SAMPLE_ROBOTS else [101, 103]
    target_line = "O" * 4 if len(robots) <= MAX_SAMPLE_ROBOTS else "O" * 30
    for step in range(1, math.lcm(*size) + 1):
        grid = [["."] * size[0] for _ in range(size[1])]
        for p, v in robots:
            for i in range(len(size)):
                p[i] += v[i]
                if p[i] < 0 or p[i] >= size[i]:
                    p[i] %= size[i]

            grid[p[1]][p[0]] = "O"

        if any(target_line in "".join(row) for row in grid):
            print(step)
            return

    message = "No matching picture found within one grid period."
    raise SystemExit(message)


if __name__ == "__main__":
    main()
