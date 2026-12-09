# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2026 - Day 9, Task 1.

URL: https://adventofcode.com/2026/day/9
Author: Jose A. Romero
"""

import sys
from collections import deque
from dataclasses import dataclass


@dataclass
class Tile:
    """Describe a trace shape, its connections and its print time."""

    symbol: str
    mask: int
    direction: int
    print_time: int


# Direction constants for tile connections
UP = 0b0001
DOWN = 0b0010
LEFT = 0b0100
RIGHT = 0b1000

# Each entry means: row change, column change, direction of current tile, opposite direction
DIRECTIONS = (
    (-1, 0, UP, DOWN),
    (1, 0, DOWN, UP),
    (0, -1, LEFT, RIGHT),
    (0, 1, RIGHT, LEFT),
)

# Tile definitions with their respective connection directions and print times
PIPE_TILE = Tile(symbol="|", mask=0b000001, direction=UP | DOWN, print_time=2)
HYPHEN_TILE = Tile(symbol="-", mask=0b000010, direction=LEFT | RIGHT, print_time=3)
F_TILE = Tile(symbol="F", mask=0b000100, direction=DOWN | RIGHT, print_time=5)
SEVEN_TILE = Tile(symbol="7", mask=0b001000, direction=DOWN | LEFT, print_time=7)
L_TILE = Tile(symbol="L", mask=0b010000, direction=UP | RIGHT, print_time=11)
J_TILE = Tile(symbol="J", mask=0b100000, direction=UP | LEFT, print_time=13)

TILES = (PIPE_TILE, HYPHEN_TILE, F_TILE, SEVEN_TILE, L_TILE, J_TILE)
CONNECTS = {
    direction: sum(tile.mask for tile in TILES if tile.direction & direction) for direction in (UP, DOWN, LEFT, RIGHT)
}
ALL_SHAPES = 0b111111
BY_SYMBOL = {tile.symbol: tile for tile in TILES}
BY_MASK = {tile.mask: tile for tile in TILES}


def _possible_shapes(grid: list[str], final_grid: list[list[int]], i: int, j: int) -> int:
    """Find shapes compatible with the neighboring tiles.

    Keep shapes whose connections can match every adjacent cell.

    Args:
        grid: The original board, including obstructions.
        final_grid: The current bitmask of possible shapes for each cell.
        i: The row of the cell being checked.
        j: The column of the cell being checked.

    Returns:
        A bitmask containing the remaining possible shapes.
    """
    n, m = len(grid), len(grid[0])
    old_mask = final_grid[i][j]
    new_mask = old_mask
    for tile in TILES:
        if not (old_mask & tile.mask):
            continue

        for di, dj, direction, opposite in DIRECTIONS:
            ni, nj = i + di, j + dj
            connects = bool(tile.direction & direction)

            if not (0 <= ni < n and 0 <= nj < m) or grid[ni][nj] == "#":
                if connects:
                    new_mask &= ~tile.mask
                    break
                continue

            allowed_neighbors = CONNECTS[opposite] if connects else ALL_SHAPES ^ CONNECTS[opposite]
            if not (final_grid[ni][nj] & allowed_neighbors):
                new_mask &= ~tile.mask
                break
    return new_mask


def propagate(grid: list[str], final_grid: list[list[int]], queue: deque[tuple[int, int]]) -> None:
    """Propagate shape restrictions across the damaged traces.

    Update the possible shapes in place and revisit damaged neighbors when they change.

    Args:
        grid: The original board, including known traces and obstructions.
        final_grid: The mutable bitmask of possible shapes for each cell.
        queue: The cells whose possibilities need to be checked.

    Raises:
        AssertionError: If a damaged cell has no possible shape.
    """
    n, m = len(grid), len(grid[0])
    while queue:
        i, j = queue.popleft()
        old_mask = final_grid[i][j]
        new_mask = _possible_shapes(grid, final_grid, i, j)

        if new_mask != old_mask:
            assert new_mask != 0, f"No possible shape at ({i}, {j})"

            final_grid[i][j] = new_mask
            for di, dj, _, _ in DIRECTIONS:
                ni, nj = i + di, j + dj
                if 0 <= ni < n and 0 <= nj < m and grid[ni][nj] == ".":
                    queue.append((ni, nj))


def main() -> None:
    """Main entry point.

    Deduce trace shapes and print the known weighted print time.
    """
    row_position_multiplier = 1
    col_position_multiplier = 1000

    grid = [line.rstrip(" \n") for line in sys.stdin]
    n, m = len(grid), len(grid[0])

    final_grid = [[0 for _ in range(m)] for _ in range(n)]
    queue = deque()
    for i in range(n):
        for j in range(m):
            if grid[i][j] == "#":
                continue

            if grid[i][j] == ".":
                queue.append((i, j))
                final_grid[i][j] = ALL_SHAPES

            else:
                final_grid[i][j] = BY_SYMBOL[grid[i][j]].mask

    propagate(grid, final_grid, queue)

    ans = 0
    for i in range(n):
        for j in range(m):
            tile = BY_MASK.get(final_grid[i][j])
            if tile is not None:
                factor = 1 + i * row_position_multiplier + j * col_position_multiplier
                ans += tile.print_time * factor
    print(ans)


if __name__ == "__main__":
    main()
