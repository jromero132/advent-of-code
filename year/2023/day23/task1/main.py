# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2023 - Day 23, Task 1.

URL: https://adventofcode.com/2023/day/23
Author: Jose A. Romero
"""

import sys

Point = tuple[int, int]
Graph = list[list[tuple[int, int]]]

DIRECTIONS = ((-1, 0), (1, 0), (0, -1), (0, 1))
SLOPES = {"^": (-1, 0), "v": (1, 0), "<": (0, -1), ">": (0, 1)}
CORRIDOR_NEIGHBORS = 2


def follow_corridor(
    neighbors: dict[Point, list[Point]],
    moves: dict[Point, list[Point]],
    junctions: set[Point],
    start: Point,
    first: Point,
) -> tuple[Point, int] | None:
    """Follow a corridor to its next junction.

    Stop if a slope requires returning to an already visited tile.

    Args:
        neighbors: Adjacent non-forest tiles, ignoring slope directions.
        moves: Allowed outgoing moves from each tile.
        junctions: The corridor endpoints and trail endpoints.
        start: The junction where the corridor begins.
        first: The first tile entered from the junction.

    Returns:
        The destination junction and distance, or None if the corridor is blocked.
    """
    previous, current, distance = start, first, 1
    while current not in junctions:
        options = neighbors[current]
        following = options[0] if options[1] == previous else options[1]
        if following not in moves[current]:
            return None

        previous, current = current, following
        distance += 1
    return current, distance


def build_graph(grid: list[str], *, slippery: bool) -> tuple[Graph, int, int]:
    """Compress the hiking map into weighted junctions.

    Keep each corridor as a separate edge, including parallel corridors.

    Args:
        grid: The rectangular hiking map.
        slippery: Whether slope tiles restrict the next move.

    Returns:
        The directed adjacency list and the start and end vertex indices.
    """
    n, m = len(grid), len(grid[0])
    start = (0, next(j for j, char in enumerate(grid[0]) if char != "#"))
    end = (n - 1, next(j for j, char in enumerate(grid[-1]) if char != "#"))
    neighbors: dict[Point, list[Point]] = {}
    for i, row in enumerate(grid):
        for j, char in enumerate(row):
            if char != "#":
                neighbors[i, j] = [
                    (i + di, j + dj)
                    for di, dj in DIRECTIONS
                    if 0 <= i + di < n and 0 <= j + dj < m and grid[i + di][j + dj] != "#"
                ]

    moves = {}
    for point, adjacent in neighbors.items():
        direction = SLOPES.get(grid[point[0]][point[1]]) if slippery else None
        if direction is None:
            moves[point] = adjacent

        else:
            target = (point[0] + direction[0], point[1] + direction[1])
            moves[point] = [target] if target in adjacent else []

    junctions = {point for point, adjacent in neighbors.items() if len(adjacent) != CORRIDOR_NEIGHBORS} | {start, end}
    vertices = sorted(junctions)
    indices = {point: index for index, point in enumerate(vertices)}
    graph: Graph = [[] for _ in vertices]
    for point in vertices:
        for first in moves[point]:
            result = follow_corridor(neighbors, moves, junctions, point, first)
            if result is not None:
                target, distance = result
                if target != point:
                    graph[indices[point]].append((indices[target], distance))

    return graph, indices[start], indices[end]


def longest_hike(graph: Graph, start: int, end: int) -> int:
    """Find the longest hike without revisiting a junction.

    Explore the compressed graph using an explicit depth-first search stack.

    Args:
        graph: Weighted outgoing edges for every junction.
        start: The start vertex index.
        end: The destination vertex index.

    Returns:
        The number of steps in the longest valid hike.

    Raises:
        ValueError: If the destination cannot be reached.
    """
    stack = [(start, 1 << start, 0)]
    best = -1
    while stack:
        node, visited, distance = stack.pop()
        if node == end:
            best = max(best, distance)
            continue

        for neighbor, length in graph[node]:
            bit = 1 << neighbor
            if not (visited & bit):
                stack.append((neighbor, visited | bit, distance + length))

    if best < 0:
        message = "No hike reaches the destination."
        raise ValueError(message)

    return best


def main() -> None:
    """Main entry point.

    Find the longest hike while obeying the slopes.
    """
    grid = sys.stdin.read().splitlines()
    graph, start, end = build_graph(grid, slippery=True)
    print(longest_hike(graph, start, end))


if __name__ == "__main__":
    main()
