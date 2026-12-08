# Copyright (c) 2023 - Jose A. Romero (jromero132)

"""Advent of Code 2023 - Day 18, Task 1.

URL: https://adventofcode.com/2023/day/18
Author: Jose A. Romero
"""

import sys


def get_polygon_area(vertices: list[tuple[int]]) -> float:  # shoelace theorem
    """Calculate polygon area using the shoelace formula.

    Args:
        vertices: The polygon vertices in boundary order.

    Returns:
        The polygon's unsigned area.
    """
    n = len(vertices)
    return (
        abs(
            sum(
                vertices[i][0] * vertices[(i + 1) % n][1] - vertices[(i + 1) % n][0] * vertices[i][1] for i in range(n)
            ),
        )
        / 2
    )


def get_polygon_perimeter(vertices: list[tuple[int]]) -> int:
    """Sum Manhattan edge lengths around the closed polygon.

    Args:
        vertices: The polygon vertices in boundary order.

    Returns:
        The polygon's boundary length.
    """
    return sum(
        abs(v1[0] - v2[0]) + abs(v1[1] - v2[1]) for v1, v2 in zip(vertices, [*vertices[1:], vertices[0]], strict=False)
    )


def get_total_points(points: list[tuple[int]]) -> int:  # Pick's theorem
    """Count boundary and interior lattice points using Pick's theorem.

    Args:
        points: The polygon vertices in boundary order.

    Returns:
        The total number of covered lattice points.
    """
    return int(get_polygon_area(points) + get_polygon_perimeter(points) / 2) + 1


def main() -> None:
    """Main entry point.

    Trace the dig plan and count the lagoon's boundary and interior points.
    """
    polygon = [(0, 0)]
    for line in sys.stdin:
        d, n, _ = line.split()
        n = int(n)
        match d:
            case "R":
                polygon.append((polygon[-1][0] + n, polygon[-1][1]))

            case "D":
                polygon.append((polygon[-1][0], polygon[-1][1] + n))

            case "L":
                polygon.append((polygon[-1][0] - n, polygon[-1][1]))

            case "U":
                polygon.append((polygon[-1][0], polygon[-1][1] - n))

    print(get_total_points(polygon))


if __name__ == "__main__":
    main()
