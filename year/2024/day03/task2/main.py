# Copyright (c) 2024 - Jose A. Romero (jromero132)

"""Advent of Code 2024 - Day 3, Task 2.

URL: https://adventofcode.com/2024/day/3
Author: Jose A. Romero
"""

import re
import sys


def main() -> None:
    """Main entry point.

    Track enable and disable instructions while summing multiplication results.
    """
    ans = 0
    enabled = True
    for line in sys.stdin:
        for m in re.finditer(r"mul\((?P<num1>\d{1,3}),(?P<num2>\d{1,3})\)|do\(\)|don't\(\)", line):
            match m.group(0):
                case "do()":
                    enabled = True

                case "don't()":
                    enabled = False

                case _:
                    if enabled:
                        ans += int(m.group("num1")) * int(m.group("num2"))

    print(ans)


if __name__ == "__main__":
    main()
