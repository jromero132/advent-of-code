# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2017 - Day 12, Task 2.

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


def group_count(graph: dict[int, set[int]]) -> int:
    """Count connected components in the program graph."""
    unseen = set(graph)
    groups = 0
    while unseen:
        groups += 1
        pending = [unseen.pop()]
        while pending:
            for neighbor in graph.get(pending.pop(), set()) & unseen:
                unseen.remove(neighbor)
                pending.append(neighbor)
    return groups


def main() -> None:
    """Main entry point.

    Print the number of disconnected groups in the program network.
    """
    print(group_count(parse_graph(sys.stdin.read())))


if __name__ == "__main__":
    main()
