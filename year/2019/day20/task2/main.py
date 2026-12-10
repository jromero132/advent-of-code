# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2019 - Day 20, Task 2.

URL: https://adventofcode.com/2019/day/20
Author: Jose A. Romero
"""

import sys
from collections import defaultdict, deque

Point = tuple[int, int]
STEPS = ((-1, 0), (1, 0), (0, -1), (0, 1))


def parse_portals(text: str) -> tuple[set[Point], dict[str, list[Point]]]:
    """Locate open passages and read portal labels outward from their entrances.

    Args:
        text: The space-padded donut maze.

    Returns:
        The open coordinates and entrances grouped by label.
    """
    cells = {(r, c): cell for r, line in enumerate(text.splitlines()) for c, cell in enumerate(line)}
    floor = {point for point, cell in cells.items() if cell == "."}
    labels = defaultdict(list)
    for row, column in floor:
        for dr, dc in STEPS:
            first = cells.get((row + dr, column + dc), " ")
            second = cells.get((row + 2 * dr, column + 2 * dc), " ")
            if first.isupper() and second.isupper():
                label = first + second if dr > 0 or dc > 0 else second + first
                labels[label].append((row, column))
    return floor, labels


class Maze:
    """Represent walking passages and optional recursive portal transitions."""

    def __init__(self, text: str) -> None:
        """Read the maze's terminals and paired inner/outer portals.

        Args:
            text: The maze map.
        """
        self.floor, labels = parse_portals(text)
        (self.start,) = labels.pop("AA")
        (self.end,) = labels.pop("ZZ")
        rows, columns = zip(*self.floor, strict=True)
        boundaries = min(rows), max(rows), min(columns), max(columns)
        self.portals = {}
        for entrances in labels.values():
            left, right = entrances
            for point, destination in ((left, right), (right, left)):
                outer = point[0] in boundaries[:2] or point[1] in boundaries[2:]
                self.portals[point] = destination, -1 if outer else 1

        # A shortest one-counter path needs no more than N squared nested portal states.
        self.maximum_level = len(self.portals) ** 2

    def neighbors(self, position: Point, level: int, *, recursive: bool) -> list[tuple[Point, int]]:
        """List legal walking and warping moves at the current recursion level.

        Args:
            position: The current open cell.
            level: The current nesting depth.
            recursive: Whether inner and outer portals change depth.

        Returns:
            Reachable coordinates and their resulting depths.
        """
        row, column = position
        result = [
            ((row + dr, column + dc), level)
            for dr, dc in STEPS
            if (row + dr, column + dc) in self.floor
            and (not level or (row + dr, column + dc) not in (self.start, self.end))
        ]
        if position in self.portals:
            destination, change = self.portals[position]
            following = level + change if recursive else level
            if 0 <= following <= self.maximum_level:
                result.append((destination, following))
        return result


def shortest(text: str, *, recursive: bool = False) -> int:
    """Breadth-first-search the maze's coordinate and recursion-level states.

    Args:
        text: The donut maze.
        recursive: Whether to activate nested portal levels.

    Returns:
        The shortest distance between AA and ZZ at depth zero.

    Raises:
        ValueError: If no route reaches the exit.
    """
    maze = Maze(text)
    frontier = deque([(maze.start, 0, 0)])
    seen = {(maze.start, 0)}
    while frontier:
        position, level, distance = frontier.popleft()
        if position == maze.end and level == 0:
            return distance

        for state in maze.neighbors(position, level, recursive=recursive):
            if state not in seen:
                seen.add(state)
                frontier.append((*state, distance + 1))

    message = "The donut maze has no route from AA to ZZ"
    raise ValueError(message)


def main() -> None:
    """Main entry point.

    Extend the same maze search with recursion levels on inner and outer portals.
    """
    print(shortest(sys.stdin.read(), recursive=True))


if __name__ == "__main__":
    main()
