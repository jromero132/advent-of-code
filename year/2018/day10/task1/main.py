# Copyright (c) 2018 - Jose A. Romero (jromero132)

"""Advent of Code 2018 - Day 10, Task 1.

URL: https://adventofcode.com/2018/day/10
Author: Jose A. Romero
"""

import sys
from copy import deepcopy


def get_box(points: list[list[list, list]]) -> tuple[int, int, int, int]:
    """Get the bounding box of the points.

    Args:
        points: A list of points, where each point is a list containing the position and velocity.

    Returns:
        A tuple (min_x, max_x, min_y, max_y) representing the bounding box.
    """
    min_x, min_y = points[0][0]
    max_x, max_y = points[0][0]
    for point in points[1:]:
        min_x = min(min_x, point[0][0])
        min_y = min(min_y, point[0][1])
        max_x = max(max_x, point[0][0])
        max_y = max(max_y, point[0][1])

    return min_x, max_x, min_y, max_y


def get_rect_area(points: list[list[list, list]]) -> int:
    """Calculate the bounding rectangle's area from moving point positions.

    Args:
        points: Moving points, each containing its current position and velocity.

    Returns:
        The area of the points' bounding rectangle.
    """
    min_x, max_x, min_y, max_y = get_box(points)
    return (max_x - min_x) * (max_y - min_y)


def main() -> None:
    """Main entry point.

    Advance the stars until their bounding box is smallest and display the message.
    """
    points = []
    for line in sys.stdin:
        _, p, v = line.strip().split("=")
        p = [int(x) for x in p.split(">")[0][1:].split(", ")]
        v = [int(x) for x in v[1:-1].split(", ")]
        points.append([p, v])

    # I assume that the optimal position for the message is at the smallest rectangle
    # area that contains all the points.
    min_rect, optimal_points = get_rect_area(points), deepcopy(points)
    for _ in range(2 * 10**4):  # This is the upper bound
        for point in points:
            point[0][0] += point[1][0]
            point[0][1] += point[1][1]

        if (new_area := get_rect_area(points)) < min_rect:
            min_rect = new_area
            optimal_points = deepcopy(points)

    min_x, max_x, min_y, max_y = get_box(optimal_points)
    grid = [[" "] * (max_x - min_x + 1) for _ in range(max_y - min_y + 1)]
    for point in optimal_points:
        grid[point[0][1] - min_y][point[0][0] - min_x] = "#"

    print("\n".join("".join(row).rstrip() for row in grid))


if __name__ == "__main__":
    main()
