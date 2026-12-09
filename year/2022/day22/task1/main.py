# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2022 - Day 22, Task 1.

URL: https://adventofcode.com/2022/day/22
Author: Jose A. Romero
"""

import re
import sys

Point = tuple[int, int]
Board = dict[Point, str]
DIRECTIONS = ((0, 1), (1, 0), (0, -1), (-1, 0))


def parse_map(text: str) -> tuple[Board, list[str]]:
    """Parse board tiles and movement instructions.

    Preserve leading spaces as absent tiles rather than shifting the map.

    Args:
        text: The map and path separated by a blank line.

    Returns:
        The occupied board tiles and movement tokens.
    """
    drawing, path = text.rstrip("\n").split("\n\n")
    board = {(r, c): tile for r, row in enumerate(drawing.splitlines()) for c, tile in enumerate(row) if tile != " "}
    return board, re.findall(r"\d+|[LR]", path)


def flat_wraps(board: Board) -> dict[tuple[Point, int], tuple[Point, int]]:
    """Connect opposite ends of each row and column.

    Wrapping preserves the direction, even when the destination is a wall.

    Args:
        board: The open and wall tiles of the map.

    Returns:
        The wrapped destination and direction for each move into empty space.
    """
    rows: dict[int, list[int]] = {}
    columns: dict[int, list[int]] = {}
    for r, c in board:
        rows.setdefault(r, []).append(c)
        columns.setdefault(c, []).append(r)

    wraps = {}
    for r, c in board:
        for direction, (dr, dc) in enumerate(DIRECTIONS):
            if (r + dr, c + dc) not in board:
                targets = (
                    (r, min(rows[r])),
                    (min(columns[c]), c),
                    (r, max(rows[r])),
                    (max(columns[c]), c),
                )
                wraps[((r, c), direction)] = targets[direction], direction
    return wraps


def walk(board: Board, instructions: list[str], wraps: dict[tuple[Point, int], tuple[Point, int]]) -> int:
    """Follow a path and calculate the final password.

    Use a wrapping table at missing tiles and retain the original direction when a wall blocks
    a wrapped move.

    Args:
        board: The open and wall tiles.
        instructions: The step counts and turn tokens.
        wraps: The destinations for moves across board boundaries.

    Returns:
        The password encoding the final row, column, and direction.
    """
    top = min(r for r, _ in board)
    position = min(point for point, tile in board.items() if point[0] == top and tile == ".")
    direction = 0
    for instruction in instructions:
        if instruction in ("L", "R"):
            direction = (direction + (1 if instruction == "R" else -1)) % len(DIRECTIONS)
            continue

        for _ in range(int(instruction)):
            dr, dc = DIRECTIONS[direction]
            target, facing = (position[0] + dr, position[1] + dc), direction
            if target not in board:
                target, facing = wraps[position, direction]

            if board[target] == "#":
                break

            position, direction = target, facing
    return 1000 * (position[0] + 1) + 4 * (position[1] + 1) + direction


def main() -> None:
    """Main entry point.

    Follow the map with flat wrapping and print the final password.
    """
    board, instructions = parse_map(sys.stdin.read())
    print(walk(board, instructions, flat_wraps(board)))


if __name__ == "__main__":
    main()
