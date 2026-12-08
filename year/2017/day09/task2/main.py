# Copyright (c) 2017 - Jose A. Romero (jromero132)

"""Advent of Code 2017 - Day 9, Task 2.

URL: https://adventofcode.com/2017/day/9
Author: Jose A. Romero
"""

import sys


def main() -> None:
    """Main entry point.

    Reads input from standard input, counts the number of non-canceled characters within garbage
    sections.
    Finally, prints the total count.
    """
    ans = 0
    for line in sys.stdin:
        garbage, i = False, 0
        while i < len(line.strip()):
            match line[i]:
                case "<":
                    ans += garbage
                    garbage = True

                case ">":
                    garbage = False

                case "!":
                    i += 1

                case _:
                    ans += garbage

            i += 1
    print(ans)


if __name__ == "__main__":
    main()
