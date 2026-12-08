# Copyright (c) 2024 - Jose A. Romero (jromero132)

"""Advent of Code 2024 - Day 3, Task 1.

URL: https://adventofcode.com/2024/day/3
Author: Jose A. Romero
"""

import re
import sys


def main() -> None:
    """Main entry point.

    Find valid multiplication instructions and sum their products.
    """
    print(
        sum(
            int(m.group("num1")) * int(m.group("num2"))
            for line in sys.stdin
            for m in re.finditer(r"mul\((?P<num1>\d{1,3}),(?P<num2>\d{1,3})\)", line)
        ),
    )


if __name__ == "__main__":
    main()
