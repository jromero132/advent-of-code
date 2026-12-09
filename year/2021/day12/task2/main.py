# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2021 - Day 12, Task 2.

URL: https://adventofcode.com/2021/day/12
Author: Jose A. Romero
"""

import sys
from collections import defaultdict
from functools import cache


def count_paths(text: str, *, allow_double: bool = True) -> int:
    """Count cave paths using a small-cave bitmask and memoized traversal.

    Args:
        text: The undirected cave connections.
        allow_double: Whether one small cave may be visited twice.

    Returns:
        The number of paths from start to end.
    """
    graph = defaultdict(set)
    for line in text.splitlines():
        if line.strip():
            left, right = line.strip().split("-")
            graph[left].add(right)
            graph[right].add(left)

    bits = {cave: 1 << i for i, cave in enumerate(cave for cave in graph if cave.islower())}

    @cache
    def visit(cave: str, seen: int, revisits_left: int) -> int:
        """Count suffix paths from the current cave and visitation state."""
        if cave == "end":
            return 1

        count = 0
        for neighbor in graph[cave]:
            if neighbor == "start":
                continue

            bit = bits.get(neighbor, 0)
            if not seen & bit:
                count += visit(neighbor, seen | bit, revisits_left)

            elif revisits_left and neighbor != "end":
                count += visit(neighbor, seen, 0)

        return count

    return visit("start", bits.get("start", 0), int(allow_double))


def main() -> None:
    """Main entry point.

    Extend the same traversal to allow one small cave to be visited twice.
    """
    print(count_paths(sys.stdin.read()))


if __name__ == "__main__":
    main()
