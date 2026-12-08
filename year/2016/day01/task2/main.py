# Copyright (c) 2016 - Jose A. Romero (jromero132)

"""Advent of Code 2016 - Day 1, Task 2.

URL: https://adventofcode.com/2016/day/1
Author: Jose A. Romero
"""


def main() -> None:
    """Main entry point.

    Compute the Manhattan distance to the first location visited twice after following the
    sequence of movement commands.
    """
    line = input()
    x, y = 0, 0
    dx, dy = 0, 1
    visited = {(0, 0)}
    for cmd in line.split(", "):
        if not cmd:
            continue

        steps = int(cmd[1:])
        dx, dy = (dy, -dx) if cmd[0] == "R" else (-dy, dx)

        for _ in range(steps):
            x += dx
            y += dy

            if (x, y) in visited:
                print(abs(x) + abs(y))
                return

            visited.add((x, y))


if __name__ == "__main__":
    main()
