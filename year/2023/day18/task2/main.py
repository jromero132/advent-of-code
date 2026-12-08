# Copyright (c) 2023 - Jose A. Romero (jromero132)

"""Advent of Code 2023 - Day 18, Task 2.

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

    Decode the hexadecimal dig instructions and compute the lagoon's capacity.
    """
    polygon = [(0, 0)]
    for line in sys.stdin:
        color = line.split()[-1]
        n = int(color[2:-2], 16)
        match color[-2]:
            case "0":
                polygon.append((polygon[-1][0] + n, polygon[-1][1]))

            case "1":
                polygon.append((polygon[-1][0], polygon[-1][1] + n))

            case "2":
                polygon.append((polygon[-1][0] - n, polygon[-1][1]))

            case "3":
                polygon.append((polygon[-1][0], polygon[-1][1] - n))

    print(get_total_points(polygon))


if __name__ == "__main__":
    main()
