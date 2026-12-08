# Copyright (c) 2016 - Jose A. Romero (jromero132)

"""Advent of Code 2016 - Day 1, Task 1.

URL: https://adventofcode.com/2016/day/1
Author: Jose A. Romero
"""


def main() -> None:
    """Main entry point.

    Compute the Manhattan distance after following the sequence of movement commands.
    """
    line = input()
    x, y = 0, 0
    dx, dy = 0, 1
    for cmd in line.split(", "):
        if not cmd:
            continue

        steps = int(cmd[1:])
        dx, dy = (dy, -dx) if cmd[0] == "R" else (-dy, dx)
        x += dx * steps
        y += dy * steps

    print(abs(x) + abs(y))


if __name__ == "__main__":
    main()
