# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2022 - Day 16, Task 1.

URL: https://adventofcode.com/2022/day/16
Author: Jose A. Romero
"""

import re
import sys
from collections import deque

Network = dict[str, list[str]]


def build_network(lines: list[str]) -> tuple[list[int], list[list[int]]]:
    """Reduce the tunnels to travel times between useful valves.

    Run breadth-first search through all tunnels, retaining only positive-flow destinations.
    The final distance row represents the starting valve AA.

    Args:
        lines: The valve descriptions, flow rates, and tunnel connections.

    Returns:
        The useful flow rates and distances from each useful valve and the start.
        Unreachable destinations have distance -1.
    """
    graph: Network = {}
    rates = {}
    for line in lines:
        if not line.strip():
            continue

        names = re.findall(r"[A-Z]{2}", line)
        graph[names[0]] = names[1:]
        rates[names[0]] = int(line.split("rate=")[1].split(";")[0])

    useful = [name for name, rate in rates.items() if rate > 0]
    distances = []
    for source in [*useful, "AA"]:
        steps = {source: 0}
        queue = deque([source])
        while queue:
            node = queue.popleft()
            for neighbor in graph[node]:
                if neighbor not in steps:
                    steps[neighbor] = steps[node] + 1
                    queue.append(neighbor)

        distances.append([steps.get(target, -1) for target in useful])
    return [rates[name] for name in useful], distances


def pressure_scores(rates: list[int], distances: list[list[int]], minutes: int) -> list[int]:
    """Find the best pressure for each exact set of opened valves.

    Explore opening orders with a bitmask, discarding states reached with no better pressure.
    Credit each opened valve for all its remaining production time.

    Args:
        rates: The positive flow rates of the useful valves.
        distances: Travel times between useful valves, with the starting row last.
        minutes: The time available to one worker.

    Returns:
        The maximum released pressure for each opened-valve mask.
    """
    scores = [0] * (1 << len(rates))
    stack = [(len(rates), minutes, 0, 0)]
    seen: dict[tuple[int, int, int], int] = {}
    while stack:
        node, time, opened, pressure = stack.pop()
        key = node, time, opened
        if seen.get(key, -1) >= pressure:
            continue

        seen[key] = pressure
        scores[opened] = max(scores[opened], pressure)
        for target, rate in enumerate(rates):
            bit = 1 << target
            remaining = time - distances[node][target] - 1
            if not opened & bit and distances[node][target] >= 0 and remaining > 0:
                stack.append((target, remaining, opened | bit, pressure + rate * remaining))

    return scores


def main() -> None:
    """Main entry point.

    Find the most pressure one worker can release in thirty minutes.
    """
    rates, distances = build_network(sys.stdin.read().splitlines())
    print(max(pressure_scores(rates, distances, 30)))


if __name__ == "__main__":
    main()
