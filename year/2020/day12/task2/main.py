# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2020 - Day 12, Task 2.

URL: https://adventofcode.com/2020/day/12
Author: Jose A. Romero
"""

import sys

DIRECTIONS = {"N": (0, 1), "S": (0, -1), "E": (1, 0), "W": (-1, 0)}


def navigate(text: str, *, waypoint: bool = False) -> int:
    """Follow navigation instructions using either a heading or relative waypoint.

    Args:
        text: The ordered movement and rotation instructions.
        waypoint: Whether cardinal instructions move a waypoint rather than the ship.

    Returns:
        The ship's final Manhattan distance from its starting point.
    """
    x, y = 0, 0
    dx, dy = (10, 1) if waypoint else (1, 0)
    for line in text.splitlines():
        if not line.strip():
            continue

        action, value = line[0], int(line[1:])
        if action in DIRECTIONS:
            mx, my = DIRECTIONS[action]
            if waypoint:
                dx, dy = dx + mx * value, dy + my * value

            else:
                x, y = x + mx * value, y + my * value

        elif action == "F":
            x, y = x + dx * value, y + dy * value

        else:
            for _ in range((value // 90 * (1 if action == "L" else -1)) % 4):
                dx, dy = -dy, dx

    return abs(x) + abs(y)


def main() -> None:
    """Main entry point.

    Reuse the vector navigation with a relative waypoint instead of a heading.
    """
    print(navigate(sys.stdin.read(), waypoint=True))


if __name__ == "__main__":
    main()
