# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2018 - Day 20, Task 1.

URL: https://adventofcode.com/2018/day/20
Author: Jose A. Romero
"""

import sys
from collections import deque


def distances(expression: str) -> dict[tuple[int, int], int]:
    """Build the room graph while evaluating regex branches.

    Args:
        expression: Anchored route expression.

    Returns:
        Shortest door counts from the starting room.
    """
    graph: dict[tuple[int, int], set[tuple[int, int]]] = {}
    positions = {(0, 0)}
    stack = []
    moves = {"N": (0, -1), "S": (0, 1), "E": (1, 0), "W": (-1, 0)}
    for symbol in expression.strip()[1:-1]:
        if symbol in moves:
            dx, dy = moves[symbol]
            following = set()
            for x, y in positions:
                next_room = (x + dx, y + dy)
                graph.setdefault((x, y), set()).add(next_room)
                graph.setdefault(next_room, set()).add((x, y))
                following.add(next_room)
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
    result = {(0, 0): 0}
    queue = deque([(0, 0)])
    while queue:
        room = queue.popleft()
        for neighbor in graph.get(room, ()):
            if neighbor not in result:
                result[neighbor] = result[room] + 1
                queue.append(neighbor)
    return result


def main() -> None:
    """Main entry point.

    Find the largest shortest-path room distance.
    """
    print(max(distances(sys.stdin.read()).values()))


if __name__ == "__main__":
    main()
