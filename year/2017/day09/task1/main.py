# Copyright (c) 2017 - Jose A. Romero (jromero132)

"""Advent of Code 2017 - Day 9, Task 1.

URL: https://adventofcode.com/2017/day/9
Author: Jose A. Romero
"""

import sys


def main() -> None:
    """Main entry point.

    Reads input from standard input, processes the stream to calculate the total score of all
    groups.
    Ignores garbage sections and handles escape characters.
    Finally, prints the total score.
    """
    ans = 0
    for line in sys.stdin:
        brackets, garbage, i = 0, False, 0
        while i < len(line.strip()):
            match line[i]:
                case "<":
                    garbage = True

                case ">":
                    garbage = False

                case "!":
                    i += 1

                case "{":
                    brackets += not garbage

                case "}":
                    if not garbage:
                        ans += brackets
                        brackets -= 1

            i += 1
    print(ans)


if __name__ == "__main__":
    main()
