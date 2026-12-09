# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2026 - Day 9, Task 2.

URL: https://adventofcode.com/2026/day/9
Author: Jose A. Romero
"""

import sys
from collections import deque
from dataclasses import dataclass

UP, DOWN, LEFT, RIGHT = 1, 2, 4, 8
DIRECTIONS = (
    (-1, 0, UP, DOWN),
    (1, 0, DOWN, UP),
    (0, -1, LEFT, RIGHT),
    (0, 1, RIGHT, LEFT),
)


@dataclass(frozen=True)
class Tile:
    """Describe a trace shape, its connections and its print time."""

    symbol: str
    mask: int
    direction: int
    print_time: int


TILES = (
    Tile("|", 0b000001, UP | DOWN, 2),
    Tile("-", 0b000010, LEFT | RIGHT, 3),
    Tile("F", 0b000100, DOWN | RIGHT, 5),
    Tile("7", 0b001000, DOWN | LEFT, 7),
    Tile("L", 0b010000, UP | RIGHT, 11),
    Tile("J", 0b100000, UP | LEFT, 13),
)
ALL_SHAPES = 0b111111
BY_SYMBOL = {tile.symbol: tile for tile in TILES}
BY_MASK = {tile.mask: tile for tile in TILES}
CONNECTS = {
    direction: sum(tile.mask for tile in TILES if tile.direction & direction) for direction in (UP, DOWN, LEFT, RIGHT)
}


def _forces(mask: int, direction: int) -> bool:
    """Check whether a connection is forced.

    Compare the possible shapes with those that leave the direction unconnected.

    Args:
        mask: The bitmask of possible shapes for a cell.
        direction: The direction of the connection being checked.

    Returns:
        Whether every remaining shape connects in that direction.
    """
    return not (mask & (ALL_SHAPES ^ CONNECTS[direction]))


@dataclass
class _State:
    """Hold a board and its forced-edge components for one search branch."""

    masks: list[list[int]]
    parent: list[int]
    sizes: list[int]
    total: int

    def copy(self) -> _State:
        """Copy the state for a separate search branch.

        Clone the board and component arrays to isolate subsequent guesses.

        Returns:
            An independent copy of the board and connection components.
        """
        return _State([row[:] for row in self.masks], self.parent.copy(), self.sizes.copy(), self.total)

    def _root(self, node: int) -> int:
        """Find the representative of a forced-edge component.

        Follow parent links without modifying the component structure.

        Args:
            node: The flattened index of a board cell.

        Returns:
            The representative index of the cell's component.
        """
        while node != self.parent[node]:
            node = self.parent[node]
        return node

    def connect(self, first: int, second: int) -> bool:
        """Add a forced edge between two cells.

        Reject a closed cycle unless it includes every trace cell.

        Args:
            first: The flattened index of one endpoint.
            second: The flattened index of the other endpoint.

        Returns:
            Whether the edge can be added without closing a premature cycle.
        """
        first, second = self._root(first), self._root(second)
        if first == second:
            return self.sizes[first] == self.total

        if self.sizes[first] < self.sizes[second]:
            first, second = second, first

        self.parent[second] = first
        self.sizes[first] += self.sizes[second]
        return True


def _possible_shapes(grid: list[str], masks: list[list[int]], i: int, j: int) -> int:
    """Find shapes compatible with the neighboring tiles.

    Keep shapes whose connections can match every adjacent cell.

    Args:
        grid: The original board, including obstructions.
        masks: The current bitmask of possible shapes for each cell.
        i: The row of the cell being checked.
        j: The column of the cell being checked.

    Returns:
        A bitmask containing the remaining possible shapes.
    """
    n, m = len(grid), len(grid[0])
    possible = masks[i][j]
    for tile in TILES:
        if not (possible & tile.mask):
            continue

        for di, dj, direction, opposite in DIRECTIONS:
            ni, nj = i + di, j + dj
            connects = bool(tile.direction & direction)
            if not (0 <= ni < n and 0 <= nj < m) or grid[ni][nj] == "#":
                if connects:
                    possible &= ~tile.mask
                    break
                continue

            allowed = CONNECTS[opposite] if connects else ALL_SHAPES ^ CONNECTS[opposite]
            if not (masks[ni][nj] & allowed):
                possible &= ~tile.mask
                break
    return possible


def _set_mask(
    grid: list[str],
    state: _State,
    position: tuple[int, int],
    new_mask: int,
    queue: deque[tuple[int, int]],
) -> bool:
    """Apply a shape restriction and record its forced edges.

    The state may be partially updated when a contradiction is found.

    Args:
        grid: The original board, including obstructions.
        state: The mutable board and connection components for this branch.
        position: The row and column of the cell being updated.
        new_mask: The remaining possible shapes for the cell.
        queue: The cells to revisit after a change.

    Returns:
        Whether the restriction avoids contradictions and premature cycles.
    """
    if not new_mask:
        return False

    i, j = position
    old_mask = state.masks[i][j]
    if old_mask == new_mask:
        return True

    state.masks[i][j] = new_mask
    n, m = len(grid), len(grid[0])
    for di, dj, direction, opposite in DIRECTIONS:
        ni, nj = i + di, j + dj
        if not (0 <= ni < n and 0 <= nj < m) or grid[ni][nj] == "#":
            if _forces(new_mask, direction):
                return False
            continue

        # If the neighbor already forced this edge, it has already been recorded.
        if (
            _forces(new_mask, direction)
            and not _forces(old_mask, direction)
            and not _forces(state.masks[ni][nj], opposite)
            and not state.connect(i * m + j, ni * m + nj)
        ):
            return False
        queue.append((ni, nj))
    return True


def _propagate(grid: list[str], state: _State, queue: deque[tuple[int, int]]) -> bool:
    """Propagate local deductions until the board is stable.

    Revisit neighbors when a mask changes and record newly forced edges.

    Args:
        grid: The original board, including obstructions.
        state: The mutable board and connection components for this branch.
        queue: The cells whose possibilities need to be checked.

    Returns:
        Whether propagation finishes without a contradiction.
    """
    while queue:
        i, j = queue.popleft()
        possible = _possible_shapes(grid, state.masks, i, j)
        if not _set_mask(grid, state, (i, j), possible, queue):
            return False
    return True


def _initial_state(grid: list[str], cells: list[tuple[int, int]]) -> _State | None:
    """Initialize the board and its forced-edge components.

    Record edges required by the input, then propagate shape restrictions.

    Args:
        grid: The original board, including known traces and obstructions.
        cells: The row and column of each non-obstruction cell.

    Returns:
        The initial state after propagation, or None if it is contradictory.
    """
    n, m = len(grid), len(grid[0])
    masks = [[0 if c == "#" else ALL_SHAPES if c == "." else BY_SYMBOL[c].mask for c in row] for row in grid]
    state = _State(masks, list(range(n * m)), [1] * (n * m), len(cells))
    for i, j in cells:
        for di, dj, direction, opposite in (DIRECTIONS[1], DIRECTIONS[3]):
            ni, nj = i + di, j + dj
            if ni >= n or nj >= m or grid[ni][nj] == "#":
                continue

            if (_forces(masks[i][j], direction) or _forces(masks[ni][nj], opposite)) and not state.connect(
                i * m + j, ni * m + nj
            ):
                return None
    return state if _propagate(grid, state, deque(cells)) else None


def _is_single_loop(grid: list[str], state: _State, cells: list[tuple[int, int]]) -> bool:
    """Check whether a completed board forms one loop.

    Traverse confirmed connections and check that they cover every trace cell.

    Args:
        grid: The original board, including obstructions.
        state: The completed board and its connection components.
        cells: The row and column of each non-obstruction cell.

    Returns:
        Whether every trace connects back and belongs to one circuit.
    """
    if not cells:
        return False

    n, m = len(grid), len(grid[0])
    visited = {cells[0]}
    queue = deque([cells[0]])
    while queue:
        i, j = queue.popleft()
        tile = BY_MASK.get(state.masks[i][j])
        if tile is None:
            return False

        for di, dj, direction, opposite in DIRECTIONS:
            if not (tile.direction & direction):
                continue

            ni, nj = i + di, j + dj
            if not (0 <= ni < n and 0 <= nj < m) or grid[ni][nj] == "#":
                return False

            neighbor = BY_MASK.get(state.masks[ni][nj])
            if neighbor is None or not (neighbor.direction & opposite):
                return False

            if (ni, nj) not in visited:
                visited.add((ni, nj))
                queue.append((ni, nj))
    return len(visited) == len(cells)


def _choose_cell(state: _State, cells: list[tuple[int, int]]) -> tuple[int, int] | None:
    """Choose an unresolved cell with the fewest possible shapes.

    Prefer the smallest non-singleton domain to reduce branching.

    Args:
        state: The current board and connection components.
        cells: The row and column of each non-obstruction cell.

    Returns:
        The selected row and column, or None if every cell is resolved.
    """
    choice = None
    fewest = len(TILES) + 1
    minimum_choices = 2
    for i, j in cells:
        count = state.masks[i][j].bit_count()
        if 1 < count < fewest:
            choice, fewest = (i, j), count
            if count == minimum_choices:
                break
    return choice


def solve(grid: list[str]) -> int:
    """Find one complete circuit using depth-first search.

    Copy each search state before trying a shape and reject premature cycles.

    Args:
        grid: The original board, including known traces and obstructions.

    Returns:
        The weighted print time of the completed circuit.

    Raises:
        ValueError: If no single-loop solution exists.
    """
    cells = [(i, j) for i, row in enumerate(grid) for j, char in enumerate(row) if char != "#"]
    initial = _initial_state(grid, cells)
    if initial is None:
        message = "No single-loop solution found"
        raise ValueError(message)

    stack = [initial]
    while stack:
        state = stack.pop()
        choice = _choose_cell(state, cells)
        if choice is None:
            if _is_single_loop(grid, state, cells):
                return sum(BY_MASK[state.masks[i][j]].print_time * (1 + i + 1000 * j) for i, j in cells)
            continue

        i, j = choice
        for tile in reversed(TILES):
            if not (state.masks[i][j] & tile.mask):
                continue

            trial = state.copy()
            queue: deque[tuple[int, int]] = deque()
            if _set_mask(grid, trial, choice, tile.mask, queue) and _propagate(grid, trial, queue):
                stack.append(trial)

    message = "No single-loop solution found"
    raise ValueError(message)


def main() -> None:
    """Main entry point.

    Read the board and print the repaired circuit's print time.
    """
    grid = [line.rstrip(" \n") for line in sys.stdin]
    print(solve(grid))


if __name__ == "__main__":
    main()
