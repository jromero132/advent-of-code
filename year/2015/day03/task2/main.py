# Copyright (c) 2015 - Jose A. Romero (jromero132)

"""Advent of Code 2015 - Day 3, Task 2.

URL: https://adventofcode.com/2015/day/3
Author: Jose A. Romero
"""

import sys


def main() -> None:
    """Main entry point.

    Compute the number of houses visited by Santa and Robo-Santa.
    """
    idx, santa = 0, [[0, 0], [0, 0]]
    visited = {tuple(santa[idx])}
    for c in sys.stdin.readline():
        match c:
            case "^":
                santa[idx][1] += 1

            case ">":
                santa[idx][0] += 1

            case "v":
                santa[idx][1] -= 1

            case "<":
                santa[idx][0] -= 1

            case _:  # Error
                pass

        visited.add(tuple(santa[idx]))
        idx = (idx + 1) % len(santa)

    print(len(visited))


if __name__ == "__main__":
    main()
