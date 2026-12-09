# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2022 - Day 22, Task 2.

URL: https://adventofcode.com/2022/day/22
Author: Jose A. Romero
"""

import re
import sys
from collections import deque
from math import isqrt

Point = tuple[int, int]
Vector = tuple[int, int, int]
Orientation = tuple[Vector, Vector, Vector]
Board = dict[Point, str]
DIRECTIONS = ((0, 1), (1, 0), (0, -1), (-1, 0))
CUBE_FACES = 6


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


def negative(vector: Vector) -> Vector:
    """Reverse a three-dimensional axis.

    Args:
        vector: An oriented cube axis.

    Returns:
        The opposite axis.
    """
    x, y, z = vector
    return -x, -y, -z


def orient_faces(faces: set[Point]) -> dict[Point, Orientation]:
    """Fold a connected two-dimensional net into cube-face orientations.

    Propagate each face's right, down, and outward axes through adjacent net faces.

    Args:
        faces: The row and column of each square face in the net.

    Returns:
        The three-dimensional axes of every face.
    """
    first = min(faces)
    orientations: dict[Point, Orientation] = {first: ((1, 0, 0), (0, 1, 0), (0, 0, 1))}
    queue = deque([first])
    while queue:
        face = queue.popleft()
        right, down, normal = orientations[face]
        folded = (
            (negative(normal), down, right),
            (right, negative(normal), down),
            (normal, down, negative(right)),
            (right, normal, negative(down)),
        )

        for direction, (dr, dc) in enumerate(DIRECTIONS):
            neighbor = face[0] + dr, face[1] + dc
            if neighbor in faces and neighbor not in orientations:
                orientations[neighbor] = folded[direction]
                queue.append(neighbor)

    assert len(orientations) == CUBE_FACES
    assert len({axes[2] for axes in orientations.values()}) == CUBE_FACES
    return orientations


def cube_wraps(board: Board) -> dict[tuple[Point, int], tuple[Point, int]]:
    """Connect cube edges for the net supplied by the input.

    Infer face size from tile count, then match edges by their three-dimensional orientations.
    Reverse edge offsets when the two faces' local axes point in opposite directions.

    Args:
        board: The open and wall tiles of a valid cube net.

    Returns:
        The destination tile and facing for each face-edge crossing.
    """
    size = isqrt(len(board) // CUBE_FACES)
    assert size > 0, "Expected a nonempty cube net"
    assert CUBE_FACES * size * size == len(board), "Expected six equal square faces"
    faces = {(r // size, c // size) for r, c in board}
    orientations = orient_faces(faces)
    by_normal = {axes[2]: face for face, axes in orientations.items()}
    wraps = {}
    for face, (right, down, normal) in orientations.items():
        outgoing = (right, down, negative(right), negative(down))
        for direction, destination_normal in enumerate(outgoing):
            destination = by_normal[destination_normal]
            next_right, next_down, _ = orientations[destination]
            next_axes = (next_right, next_down, negative(next_right), negative(next_down))
            facing = next_axes.index(negative(normal))
            source_axis = down if direction % 2 == 0 else right
            target_axis = next_down if facing % 2 == 0 else next_right
            for offset in range(size):
                mapped = offset if source_axis == target_axis else size - 1 - offset
                source_cells = ((offset, size - 1), (size - 1, offset), (offset, 0), (0, offset))
                target_cells = ((mapped, 0), (0, mapped), (mapped, size - 1), (size - 1, mapped))
                sr, sc = source_cells[direction]
                tr, tc = target_cells[facing]
                source = face[0] * size + sr, face[1] * size + sc
                target = destination[0] * size + tr, destination[1] * size + tc
                wraps[source, direction] = target, facing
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

    Fold the input map into a cube and print the password after following its path.
    """
    board, instructions = parse_map(sys.stdin.read())
    print(walk(board, instructions, cube_wraps(board)))


if __name__ == "__main__":
    main()
