# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2018 - Day 13, Task 1.

URL: https://adventofcode.com/2018/day/13
Author: Jose A. Romero
"""

import sys

TURN_RIGHT = 2


def run(text: str, *, remove_crashes: bool) -> str:  # noqa: C901, PLR0912
    """Simulate carts until the first collision or one cart remains.

    Args:
        text: The map and initial cart positions.
        remove_crashes: Whether collided carts should be removed immediately.

    Returns:
        The collision or surviving cart coordinate.
    """
    rows = [list(line) for line in text.splitlines()]
    carts = {}
    tracks = [row.copy() for row in rows]
    for y, row in enumerate(rows):
        for x, tile in enumerate(row):
            if tile in "^v<>":
                carts[(x, y)] = [tile, 0]
                tracks[y][x] = "|" if tile in "^v" else "-"
    turns = {"^": (0, -1), ">": (1, 0), "v": (0, 1), "<": (-1, 0)}
    left = {"^": "<", "<": "v", "v": ">", ">": "^"}
    right = {value: key for key, value in left.items()}
    while True:
        occupied = set(carts)
        for position in sorted(carts, key=lambda point: (point[1], point[0])):
            if position not in carts:
                continue
            direction, turn = carts.pop(position)
            occupied.remove(position)
            dx, dy = turns[direction]
            destination = (position[0] + dx, position[1] + dy)
            if destination in occupied:
                if not remove_crashes:
                    return f"{destination[0]},{destination[1]}"
                occupied.remove(destination)
                carts.pop(destination)
                continue
            track = tracks[destination[1]][destination[0]]
            if track == "/":
                direction = {">": "^", "^": ">", "<": "v", "v": "<"}[direction]
            elif track == "\\":
                direction = {">": "v", "v": ">", "<": "^", "^": "<"}[direction]
            elif track == "+":
                if turn == 0:
                    direction = left[direction]
                elif turn == TURN_RIGHT:
                    direction = right[direction]
                turn = (turn + 1) % 3
            carts[destination] = [direction, turn]
            occupied.add(destination)
        if remove_crashes and len(carts) == 1:
            x, y = next(iter(carts))
            return f"{x},{y}"


def main() -> None:
    """Main entry point.

    Find the first crash in reading order.
    """
    print(run(sys.stdin.read(), remove_crashes=False))


if __name__ == "__main__":
    main()
