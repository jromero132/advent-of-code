# Copyright (c) 2016 - Jose A. Romero (jromero132)

"""Advent of Code 2016 - Day 7, Task 1.

URL: https://adventofcode.com/2016/day/7
Author: Jose A. Romero
"""

import sys


def main() -> None:
    """Main entry point.

    Count the number of IPs that support TLS (Transport-Layer Snooping) based on the given rules.
    """
    ans = 0
    for line in sys.stdin.read().splitlines():
        brackets, outside, inside = 0, False, False
        for i in range(len(line) - 3):
            if line[i] == "[":
                brackets += 1

            elif line[i] == "]":
                brackets -= 1

            elif line[i] != line[i + 1] and line[i : i + 2] == line[i + 3 : i + 1 : -1]:
                outside |= brackets == 0
                inside |= brackets > 0

        ans += outside and not inside
    print(ans)


if __name__ == "__main__":
    main()
