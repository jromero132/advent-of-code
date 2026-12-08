# Copyright (c) 2016 - Jose A. Romero (jromero132)

"""Advent of Code 2016 - Day 2, Task 1.

URL: https://adventofcode.com/2016/day/2
Author: Jose A. Romero
"""

import sys


def main() -> None:
    """Main entry point.

    Compute the bathroom code based on the sequence of movement commands.
    """
    code = ""
    r, c = 1, 1
    for line in sys.stdin:
        for i in line:
            match i:
                case "U":
                    r = max(0, r - 1)

                case "R":
                    c = min(2, c + 1)

                case "D":
                    r = min(2, r + 1)

                case "L":
                    c = max(0, c - 1)

                case _:  # Error
                    pass

        code += str(r * 3 + c + 1)

    print(code)


if __name__ == "__main__":
    main()
