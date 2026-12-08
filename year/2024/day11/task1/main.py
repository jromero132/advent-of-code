# Copyright (c) 2024 - Jose A. Romero (jromero132)

"""Advent of Code 2024 - Day 11, Task 1.

URL: https://adventofcode.com/2024/day/11
Author: Jose A. Romero
"""

import sys


def main() -> None:
    """Main entry point.

    Apply the stone-blinking rules and count the resulting stones.
    """
    total_blinks = 25
    stones = sys.stdin.read().strip().split()
    for _ in range(total_blinks):
        next_step = []
        for s in stones:
            if s == "0":
                next_step.append("1")

            elif len(s) % 2 == 0:
                mid = len(s) // 2
                next_step.extend((s[:mid], str(int(s[mid:]))))

            else:
                next_step.append(str(int(s) * 2024))

        stones = next_step

    print(len(stones))


if __name__ == "__main__":
    main()
