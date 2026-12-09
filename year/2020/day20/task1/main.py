# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2020 - Day 20, Task 1.

URL: https://adventofcode.com/2020/day/20
Author: Jose A. Romero
"""

import sys
from collections import Counter, defaultdict
from math import isqrt, prod

Grid = tuple[str, ...]
Edges = tuple[str, str, str, str]
Tile = tuple[int, Grid, Edges]

MONSTER = (
    "                  # ",
    "#    ##    ##    ###",
    " #  #  #  #  #  #   ",
)


def orientations(grid: Grid) -> list[Grid]:
    """Generate the distinct rotations and reflections of a rectangular image.

    Args:
        grid: The image rows.

    Returns:
        Up to eight distinct orientations.
    """
    result = []
    for _ in range(4):
        for variant in (grid, grid[::-1]):
            if variant not in result:
                result.append(variant)
        grid = tuple("".join(row) for row in zip(*grid[::-1], strict=True))
    return result


def edges(grid: Grid) -> Edges:
    """Read an image's top, right, bottom and left edges.

    Args:
        grid: The image rows.

    Returns:
        Horizontal edges read left to right and vertical edges read top to bottom.
    """
    return grid[0], "".join(row[-1] for row in grid), grid[-1], "".join(row[0] for row in grid)


def parse_tiles(text: str) -> dict[int, Grid]:
    """Parse numbered image tiles.

    Args:
        text: The blank-line-separated tile blocks.

    Returns:
        Tile identifiers mapped to their image rows.
    """
    tiles = {}
    for block in text.strip().split("\n\n"):
        header, *rows = block.splitlines()
        tiles[int(header.removeprefix("Tile ").removesuffix(":"))] = tuple(rows)
    return tiles


def matching_tiles(board: list[Tile], side: int, variants: list[Tile], by_top: dict[str, list[Tile]]) -> list[Tile]:
    """Find orientations matching the next position's already placed neighbors.

    Args:
        board: The partially assembled square.
        side: The number of tiles per row.
        variants: Every available tile orientation.
        by_top: The orientations indexed by their top edges.

    Returns:
        Orientations matching the top and left edges, when present.
    """
    row, column = divmod(len(board), side)
    options = by_top.get(board[-side][2][2], []) if row else variants
    if not column:
        return options
    return [tile for tile in options if tile[2][3] == board[-1][2][1]]


def boundary_fits(tile_edges: Edges, row: int, column: int, side: int, unique_edges: set[str]) -> bool:
    """Reject unmatched interior edges and recognize conventional jigsaw borders.

    Args:
        tile_edges: The oriented tile's four edges.
        row: The tile row in the assembly.
        column: The tile column in the assembly.
        side: The number of tiles per row.
        unique_edges: Canonical edges occurring on only one tile side.

    Returns:
        Whether unmatched edges face outward, and fill a unique border when available.
    """
    unique = tuple(min(edge, edge[::-1]) in unique_edges for edge in tile_edges)
    outside = (row == 0, column == side - 1, row == side - 1, column == 0)
    if len(unique_edges) == 4 * side:
        return unique == outside
    return all(not single or boundary for single, boundary in zip(unique, outside, strict=True))


def assemble(tiles: dict[int, Grid]) -> list[Tile]:
    """Backtrack over indexed orientations until all neighboring edges agree.

    Args:
        tiles: The numbered tiles.

    Returns:
        The assembled square in row-major order.

    Raises:
        ValueError: If the tile count is not square or no assembly exists.
    """
    side = isqrt(len(tiles))
    if side * side != len(tiles) or not tiles:
        message = "The tile count must be a nonzero square"
        raise ValueError(message)

    counts = Counter(min(edge, edge[::-1]) for grid in tiles.values() for edge in edges(grid))
    unique_edges = {edge for edge, count in counts.items() if count == 1}
    variants = [(number, grid, edges(grid)) for number, tile in tiles.items() for grid in orientations(tile)]
    by_top = defaultdict(list)
    for tile in variants:
        by_top[tile[2][0]].append(tile)

    board: list[Tile] = []
    used = set()

    def place() -> bool:
        """Place the next tile and undo it if the remaining square cannot fit."""
        if len(board) == len(tiles):
            return True

        row, column = divmod(len(board), side)
        for tile in matching_tiles(board, side, variants, by_top):
            if tile[0] in used or not boundary_fits(tile[2], row, column, side, unique_edges):
                continue

            board.append(tile)
            used.add(tile[0])
            if place():
                return True

            used.remove(tile[0])
            board.pop()

        return False

    if not place():
        message = "No matching square tile assembly exists"
        raise ValueError(message)

    return board


def join_interiors(board: list[Tile]) -> Grid:
    """Remove tile borders and stitch the assembled interiors together.

    Args:
        board: The square assembly in row-major order.

    Returns:
        The complete image without tile borders.
    """
    side = isqrt(len(board))
    tile_size = len(board[0][1])
    return tuple(
        "".join(board[row * side + column][1][inner][1:-1] for column in range(side))
        for row in range(side)
        for inner in range(1, tile_size - 1)
    )


def roughness(image: Grid) -> int:
    """Count filled pixels outside every sea monster in the best image orientation.

    Args:
        image: The stitched image.

    Returns:
        Filled pixels not covered by monsters, counting overlaps only once.
    """
    if not image:
        return 0

    pattern = [(row, column) for row, line in enumerate(MONSTER) for column, cell in enumerate(line) if cell == "#"]
    most_covered = 0
    for variant in orientations(image):
        covered = set()
        for row in range(len(variant) - len(MONSTER) + 1):
            for column in range(len(variant[0]) - len(MONSTER[0]) + 1):
                pixels = {(row + dr, column + dc) for dr, dc in pattern}
                if all(variant[r][c] == "#" for r, c in pixels):
                    covered.update(pixels)
        most_covered = max(most_covered, len(covered))
    return sum(row.count("#") for row in image) - most_covered


def main() -> None:
    """Main entry point.

    Assemble matching tile edges and multiply the four corner identifiers.
    """
    board = assemble(parse_tiles(sys.stdin.read()))
    side = isqrt(len(board))
    corners = {0, side - 1, len(board) - side, len(board) - 1}
    print(prod(board[index][0] for index in corners))


if __name__ == "__main__":
    main()
