# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2017 - Day 12, Task 1.

URL: https://adventofcode.com/2017/day/12
Author: Jose A. Romero
"""

import sys


def parse_graph(text: str) -> dict[int, set[int]]:
    """Parse the bidirectional program connections into an adjacency map."""
    graph: dict[int, set[int]] = {}
    for line in text.splitlines():
        if not line.strip():
            continue
        source_text, targets_text = line.split("<->")
        source = int(source_text.strip())
        targets = {int(target.strip()) for target in targets_text.split(",")}
        graph.setdefault(source, set()).update(targets)
        for target in targets:
            graph.setdefault(target, set()).add(source)
    return graph


def component_size(graph: dict[int, set[int]], start: int) -> int:
    """Return the number of vertices reachable from a starting program."""
    pending = [start]
    visited = {start}
    while pending:
        for neighbor in graph.get(pending.pop(), set()):
            if neighbor not in visited:
                visited.add(neighbor)
                pending.append(neighbor)
    return len(visited)


def main() -> None:
    """Main entry point.

    Print the number of programs connected, directly or indirectly, to program zero.
    """
    print(component_size(parse_graph(sys.stdin.read()), 0))


if __name__ == "__main__":
    main()
