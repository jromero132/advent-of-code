# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2019 - Day 18, Task 2.

URL: https://adventofcode.com/2019/day/18
Author: Jose A. Romero
"""

import sys
from collections import defaultdict, deque
from functools import cache
from heapq import heappop, heappush

STEPS = (1, -1, 1j, -1j)
Edge = tuple[str, int, int]


def key_bit(key: str) -> int:
    """Encode a lowercase key as a bit in the collected-key mask.

    Args:
        key: The key letter.

    Returns:
        Its single-bit mask.
    """
    return 1 << (ord(key) - ord("a"))


def parse_vault(text: str, *, divided: bool = False) -> tuple[dict[complex, str], list[complex]]:
    """Read the vault and optionally divide its entrance into four robot positions.

    Args:
        text: The vault map.
        divided: Whether to apply the part-two entrance modification.

    Returns:
        The traversable cells and starting robot coordinates.
    """
    maze = {
        complex(c, r): cell for r, line in enumerate(text.splitlines()) for c, cell in enumerate(line) if cell != "#"
    }
    starts = [point for point, cell in maze.items() if cell == "@"]
    if divided and len(starts) == 1:
        center = starts[0]
        for offset in (0, *STEPS):
            maze.pop(center + offset, None)

        starts = [center + dx + dy for dx in (-1, 1) for dy in (-1j, 1j)]
        for point in starts:
            maze[point] = "@"

    return maze, starts


def corridors(maze: dict[complex, str], start: complex) -> list[Edge]:
    """Find neighboring keys while retaining nondominated distance/door requirements.

    Args:
        maze: The traversable cells.
        start: The source key or robot entrance.

    Returns:
        Reachable next keys, corridor lengths and required door-key masks.
    """
    frontier = deque([(start, 0, 0)])
    labels = defaultdict(list)
    labels[start].append((0, 0))
    result = []
    while frontier:
        position, distance, doors = frontier.popleft()
        cell = maze[position]
        if position != start and cell.islower():
            result.append((cell, distance, doors))
            continue

        for step in STEPS:
            neighbor = position + step
            if neighbor not in maze:
                continue

            required = doors | (key_bit(maze[neighbor].lower()) if maze[neighbor].isupper() else 0)
            following = distance + 1
            if any(cost <= following and mask & required == mask for cost, mask in labels[neighbor]):
                continue

            labels[neighbor] = [
                (cost, mask)
                for cost, mask in labels[neighbor]
                if not (following <= cost and required & mask == required)
            ]
            labels[neighbor].append((following, required))
            frontier.append((neighbor, following, required))

    return result


def reachable_keys(graph: dict[str, list[Edge]], source: str, held: int) -> tuple[tuple[str, int], ...]:
    """Walk through collected keys, stopping at the first new key on each route.

    Args:
        graph: The compressed key-corridor graph.
        source: The current robot position.
        held: The collected-key mask.

    Returns:
        New keys and their shortest accessible distances.
    """
    frontier = [(0, source)]
    distances = {source: 0}
    result = []
    while frontier:
        cost, node = heappop(frontier)
        if cost != distances[node]:
            continue

        if node.islower() and not held & key_bit(node):
            result.append((node, cost))
            continue

        for target, length, doors in graph[node]:
            following = cost + length
            if not doors & ~held and following < distances.get(target, sys.maxsize):
                distances[target] = following
                heappush(frontier, (following, target))

    return tuple(result)


def collect_keys(text: str, *, divided: bool = False) -> int:
    """Search robot/key states on a compressed graph of corridors between keys.

    Args:
        text: The vault map.
        divided: Whether to use four robots.

    Returns:
        The minimum total number of robot steps to collect every key.

    Raises:
        ValueError: If some keys cannot be collected.
    """
    maze, starts = parse_vault(text, divided=divided)
    points = {cell: point for point, cell in maze.items() if cell.islower()}
    all_keys = sum(key_bit(key) for key in points)
    entrances = tuple(map(str, range(len(starts))))
    points.update(zip(entrances, starts, strict=True))
    graph = {name: corridors(maze, point) for name, point in points.items()}

    reachable = cache(lambda source, held: reachable_keys(graph, source, held))

    frontier = [(0, entrances, 0)]
    distances = {(entrances, 0): 0}
    while frontier:
        cost, robots, held = heappop(frontier)
        if cost != distances[robots, held]:
            continue

        if held == all_keys:
            return cost

        for index, source in enumerate(robots):
            for target, length in reachable(source, held):
                following = (*robots[:index], target, *robots[index + 1 :])
                state = following, held | key_bit(target)
                total = cost + length
                if total < distances.get(state, sys.maxsize):
                    distances[state] = total
                    heappush(frontier, (total, *state))

    message = "Not every vault key is reachable"
    raise ValueError(message)


def main() -> None:
    """Main entry point.

    Extend the same compressed key-state search to four cooperating robots.
    """
    print(collect_keys(sys.stdin.read(), divided=True))


if __name__ == "__main__":
    main()
