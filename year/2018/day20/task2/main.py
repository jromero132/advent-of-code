# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2018 - Day 20, Task 2.

URL: https://adventofcode.com/2018/day/20
Author: Jose A. Romero
"""

import sys
from collections import deque

MINIMUM_DISTANCE = 1000


def main() -> None:
    """Main entry point.

    Count rooms at least one thousand doors away.
    """
    expression = sys.stdin.read().strip()[1:-1]
    graph = {}
    positions = {(0, 0)}
    stack = []
    moves = {"N": (0, -1), "S": (0, 1), "E": (1, 0), "W": (-1, 0)}
    for symbol in expression:
        if symbol in moves:
            dx, dy = moves[symbol]
            following = set()
            for x, y in positions:
                neighbor = (x + dx, y + dy)
                graph.setdefault((x, y), set()).add(neighbor)
                graph.setdefault(neighbor, set()).add((x, y))
                following.add(neighbor)
            positions = following
        elif symbol == "(":
            stack.append((positions.copy(), set()))
        elif symbol == "|":
            starts, ends = stack[-1]
            ends.update(positions)
            positions = starts.copy()
        elif symbol == ")":
            starts, ends = stack.pop()
            ends.update(positions)
            positions = ends
    distances = {(0, 0): 0}
    queue = deque([(0, 0)])
    while queue:
        room = queue.popleft()
        for neighbor in graph.get(room, ()):
            if neighbor not in distances:
                distances[neighbor] = distances[room] + 1
                queue.append(neighbor)
    print(sum(distance >= MINIMUM_DISTANCE for distance in distances.values()))


if __name__ == "__main__":
    main()
