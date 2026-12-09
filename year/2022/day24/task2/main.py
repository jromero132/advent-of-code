# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2022 - Day 24, Task 2.

URL: https://adventofcode.com/2022/day/24
Author: Jose A. Romero
"""

import sys
from collections import deque
from math import lcm

Point = tuple[int, int]
DIRECTIONS = {">": (0, 1), "<": (0, -1), "^": (-1, 0), "v": (1, 0)}
MOVES = ((0, 0), *DIRECTIONS.values())
Weather = tuple[list[set[Point]], list[set[Point]]]


def blizzard_positions(grid: list[str]) -> Weather:
    """Precompute horizontal and vertical blizzard positions separately.

    Horizontal weather repeats after the valley width, vertical after its height.

    Args:
        grid: The valley map with its initial blizzards.

    Returns:
        The blocked positions for each horizontal and vertical time phase.
    """
    height, width = len(grid) - 2, len(grid[0]) - 2
    horizontal = [set() for _ in range(width)]
    vertical = [set() for _ in range(height)]
    for r, row in enumerate(grid):
        for c, tile in enumerate(row):
            if tile not in DIRECTIONS:
                continue

            dr, dc = DIRECTIONS[tile]
            if dc:
                for time, blocked in enumerate(horizontal):
                    blocked.add((r, 1 + (c - 1 + dc * time) % width))

            else:
                for time, blocked in enumerate(vertical):
                    blocked.add((1 + (r - 1 + dr * time) % height, c))
    return horizontal, vertical


def travel(grid: list[str], start: Point, end: Point, start_time: int = 0, *, weather: Weather | None = None) -> int:
    """Find the earliest arrival through the repeating blizzards.

    Use breadth-first search over positions and time phases, looking up precomputed weather.

    Args:
        grid: The valley map with its initial blizzards.
        start: The starting entrance or exit.
        end: The destination entrance or exit.
        start_time: The elapsed time when this journey begins.
        weather: Optional precomputed weather to reuse between journeys.

    Returns:
        The absolute time of the earliest arrival.

    Raises:
        ValueError: If no route reaches the destination.
    """
    height, width = len(grid) - 2, len(grid[0]) - 2
    period = lcm(height, width)
    horizontal, vertical = blizzard_positions(grid) if weather is None else weather
    queue = deque([(start, start_time)])
    visited = {(start, start_time % period)}
    while queue:
        (r, c), time = queue.popleft()
        if (r, c) == end:
            return time

        time += 1
        phase = time % period
        horizontal_blocked, vertical_blocked = horizontal[time % width], vertical[time % height]
        for dr, dc in MOVES:
            point = nr, nc = r + dr, c + dc
            state = point, phase
            if state in visited:
                continue

            if point not in (start, end):
                if not (1 <= nr <= height and 1 <= nc <= width):
                    continue
                if point in horizontal_blocked or point in vertical_blocked:
                    continue

            visited.add(state)
            queue.append((point, time))
    message = "No route reaches the destination"
    raise ValueError(message)


def main() -> None:
    """Main entry point.

    Cross the valley, return for the snacks, and cross again without resetting the weather.
    """
    grid = sys.stdin.read().splitlines()
    start, end = (0, grid[0].index(".")), (len(grid) - 1, grid[-1].index("."))
    weather = blizzard_positions(grid)
    time = travel(grid, start, end, weather=weather)
    time = travel(grid, end, start, time, weather=weather)
    print(travel(grid, start, end, time, weather=weather))


if __name__ == "__main__":
    main()
