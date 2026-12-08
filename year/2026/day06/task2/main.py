# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2026 - Day 6, Task 2.

URL: https://adventofcode.com/2026/day/6
Author: Jose A. Romero
"""

import sys
from collections import defaultdict
from math import atan2, cos, degrees, sin
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from collections.abc import Callable


def get_distances_from(start: int, graph: dict[int, set[int]]) -> dict[int, int]:
    """Compute shortest path distances from a node using breadth-first search.

    Args:
        start: The starting node.
        graph: A mapping from nodes to their neighbors.

    Returns:
        The distance to each reachable node.
    """
    dist = {start: 0}
    i, queue = 0, [start]
    while i < len(queue):
        u = queue[i]
        for v in graph[u]:
            if v not in dist:
                dist[v] = dist[u] + 1
                queue.append(v)
        i += 1
    return dist


def get_2d_transform(
    p1: tuple[float, float],
    p2: tuple[float, float],
    p1_prime: tuple[float, float],
    p2_prime: tuple[float, float],
) -> tuple[Callable[[float, float], tuple[float, float]], float, tuple[float, float]]:
    """Compute a rotation and translation from two corresponding point pairs.

    Args:
        p1: First point in the original coordinates.
        p2: Second point in the original coordinates.
        p1_prime: First point in the target coordinates.
        p2_prime: Second point in the target coordinates.

    Returns:
        The point transform, rotation in degrees, and translation vector.
    """
    x1, y1 = p1
    x2, y2 = p2
    x1_p, y1_p = p1_prime
    x2_p, y2_p = p2_prime

    # 1. Direction vectors
    dx, dy = x2 - x1, y2 - y1
    dx_p, dy_p = x2_p - x1_p, y2_p - y1_p

    # 2. Rotation angle (radians)
    theta = atan2(dy_p, dx_p) - atan2(dy, dx)
    cos_t = cos(theta)
    sin_t = sin(theta)

    # 3. Translation
    tx = x1_p - (x1 * cos_t - y1 * sin_t)
    ty = y1_p - (x1 * sin_t + y1 * cos_t)

    # Return a helper function to transform any point (x, y)
    def transform(x: float, y: float) -> tuple[float, float]:
        return (x * cos_t - y * sin_t + tx, x * sin_t + y * cos_t + ty)

    return transform, degrees(theta), (tx, ty)


def main() -> None:
    """Find the target node's position using known grid coordinates."""
    num_of_nodes_in_sample_test = 9
    num_of_neighbors_in_corner = 2

    graph = defaultdict(set)
    for line in sys.stdin:
        orig, dests = line.rstrip(" \n").split("-")
        u = int(orig)
        for dest in dests.split(","):
            v = int(dest)
            graph[u].add(v)
            graph[v].add(u)

    fixed_positions = {
        1: (47, 30) if len(graph) > num_of_nodes_in_sample_test else (11, 20),
        2: (29, 59) if len(graph) > num_of_nodes_in_sample_test else (10, 22),
        3: (56, 35) if len(graph) > num_of_nodes_in_sample_test else (12, 20),
    }
    target_node = 2026 if len(graph) > num_of_nodes_in_sample_test else 7

    # Get one of the 4 corners of the grid
    corner1 = next(u for u, neighbors in graph.items() if len(neighbors) == num_of_neighbors_in_corner)
    dist_to_corner1 = get_distances_from(corner1, graph)

    # Find one of the adjacent corners of the previous corner
    corner2 = min(
        (v for v in graph if len(graph[v]) == num_of_neighbors_in_corner and v != corner1),
        key=lambda x: dist_to_corner1[x],
    )
    dist_to_corner2 = get_distances_from(corner2, graph)

    grid_size = dist_to_corner1[corner2] + 1

    # Now for each of the fixed positions, find the current (x, y) position in the graph
    # Equations are:
    #   (A) dist_to_corner1 = x + y
    #   (B) dist_to_corner2 = (grid_size - 1 - x) + y
    # Then we can solve for dx and dy:
    #   (A) x = dist_to_corner1 - (dist_to_corner2 - (grid_size - 1 - x))
    #         = dist_to_corner1 - dist_to_corner2 + grid_size - 1 + x
    #   (B) y = dist_to_corner1 - x
    current_positions = {}
    for u in fixed_positions:
        x = (dist_to_corner1[u] - dist_to_corner2[u] + grid_size - 1) // 2
        y = dist_to_corner1[u] - x
        current_positions[u] = (x, y)

    # Now we need to find the transformation formula.
    transform, _, _ = get_2d_transform(
        current_positions[1],
        current_positions[2],
        fixed_positions[1],
        fixed_positions[2],
    )

    # Third fixed position can be used as a test
    assert tuple(int(x) for x in transform(*current_positions[3])) == fixed_positions[3]

    # Find the target node in the graph and transform its position if it exists
    assert target_node in graph
    x = (dist_to_corner1[target_node] - dist_to_corner2[target_node] + grid_size - 1) // 2
    y = dist_to_corner1[target_node] - x
    print(",".join(str(int(x)) for x in transform(x, y)))


if __name__ == "__main__":
    main()
