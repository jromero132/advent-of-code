# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2018 - Day 23, Task 1.

URL: https://adventofcode.com/2018/day/23
Author: Jose A. Romero
"""

import re
import sys


def main() -> None:
    """Main entry point.

    Count nanobots in range of the strongest nanobot.
    """
    bots = [tuple(map(int, re.findall(r"-?\d+", line))) for line in sys.stdin]
    strongest = max(bots, key=lambda bot: bot[3])
    print(sum(sum(abs(strongest[axis] - bot[axis]) for axis in range(3)) <= strongest[3] for bot in bots))


if __name__ == "__main__":
    main()
