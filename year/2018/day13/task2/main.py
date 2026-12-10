# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2018 - Day 13, Task 2.

URL: https://adventofcode.com/2018/day/13
Author: Jose A. Romero
"""

import sys

TURN_RIGHT = 2


def main() -> None:  # noqa: C901
    """Main entry point.

    Print the position of the final surviving cart.
    """
    rows = [list(line) for line in sys.stdin.read().splitlines()]
    carts = {}
    for y, row in enumerate(rows):
        for x, tile in enumerate(row):
            if tile in "^v<>":
                carts[(x, y)] = [tile, 0]
                row[x] = "|" if tile in "^v" else "-"
    steps = {"^": (0, -1), ">": (1, 0), "v": (0, 1), "<": (-1, 0)}
    left = {"^": "<", "<": "v", "v": ">", ">": "^"}
    right = {value: key for key, value in left.items()}
    while len(carts) > 1:
        occupied = set(carts)
        for position in sorted(carts, key=lambda point: (point[1], point[0])):
            if position not in carts:
                continue
            direction, turn = carts.pop(position)
            occupied.remove(position)
            dx, dy = steps[direction]
            destination = position[0] + dx, position[1] + dy
            if destination in occupied:
                occupied.remove(destination)
                carts.pop(destination)
                continue
            track = rows[destination[1]][destination[0]]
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
    x, y = next(iter(carts))
    print(f"{x},{y}")


if __name__ == "__main__":
    main()
