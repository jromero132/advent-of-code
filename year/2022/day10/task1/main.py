# Copyright (c) 2022 - Jose A. Romero (jromero132)

"""Advent of Code 2022 - Day 10, Task 1.

URL: https://adventofcode.com/2022/day/10
Author: Jose A. Romero
"""

import sys

FIRST_SAMPLE_CYCLE = 20
LAST_SAMPLE_CYCLE = 220


def main() -> None:
    """Main entry point.

    Simulate CPU instruction cycles and sum the requested signal strengths.
    """
    cycles = {  # amount of cycles for each command
        "noop": 1,
        "addx": 2,
    }

    ans = 0
    cycle = 0
    x = 1
    for cmd in (line.strip().split() for line in sys.stdin):
        for _ in range(cycles[cmd[0]]):
            cycle += 1
            if cycle <= LAST_SAMPLE_CYCLE and cycle % 40 == FIRST_SAMPLE_CYCLE:
                ans += cycle * x

        if cmd[0] == "addx":
            x += int(cmd[1])

    print(ans)


if __name__ == "__main__":
    main()
