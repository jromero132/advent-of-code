# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2023 - Day 25, Task 1.

URL: https://adventofcode.com/2023/day/25
Author: Jose A. Romero
"""

import sys
from collections import deque

Graph = dict[str, set[str]]
WIRES_TO_REMOVE = 3


def parse_graph(lines: list[str]) -> Graph:
    """Build the undirected wiring graph.

    Add each connection in both directions, including components that appear only as neighbors.

    Args:
        lines: The component names and their connected components.

    Returns:
        The adjacent components for each component.
    """
    graph: Graph = {}
    for line in lines:
        if not line.strip():
            continue

        component, neighbors = line.split(":")
        graph.setdefault(component, set())
        for neighbor in neighbors.split():
            graph[component].add(neighbor)
            graph.setdefault(neighbor, set()).add(component)

    return graph


def find_cut(graph: Graph, source: str, target: str) -> set[str] | None:
    """Find a three-wire minimum cut between two components.

    Send flow along available paths, including residual edges that can undo earlier choices.
    Stop after four paths because their minimum cut cannot have only three wires.

    Args:
        graph: The undirected wiring graph.
        source: A component on the first side of the cut.
        target: A component on the second side of the cut.

    Returns:
        The source side of a three-wire cut, or None if the minimum cut has another size.
    """
    residual = {node: dict.fromkeys(neighbors, 1) for node, neighbors in graph.items()}
    flow = 0
    while flow <= WIRES_TO_REMOVE:
        parents: dict[str, str | None] = {source: None}
        queue = deque([source])
        while queue and target not in parents:
            node = queue.popleft()
            for neighbor, capacity in residual[node].items():
                if capacity > 0 and neighbor not in parents:
                    parents[neighbor] = node
                    queue.append(neighbor)

        if target not in parents:
            return set(parents) if flow == WIRES_TO_REMOVE else None

        node = target
        while node != source:
            parent = parents[node]
            assert parent is not None
            residual[parent][node] -= 1
            residual[node][parent] += 1
            node = parent
        flow += 1
    return None


def solve(graph: Graph) -> int:
    """Find the sizes of the two groups separated by three wires.

    Fix one source and search for a target on the other side of a three-wire minimum cut.

    Args:
        graph: The undirected wiring graph.

    Returns:
        The product of the sizes of the two groups.

    Raises:
        ValueError: If no three-wire minimum cut is found from the selected source.
    """
    if graph:
        source = next(iter(graph))
        for target in graph:
            if target == source:
                continue

            group = find_cut(graph, source, target)
            if group is not None:
                return len(group) * (len(graph) - len(group))

    message = "No three-wire minimum cut found"
    raise ValueError(message)


def main() -> None:
    """Main entry point.

    Read the wiring diagram and print the product of the disconnected group sizes.
    """
    print(solve(parse_graph(sys.stdin.read().splitlines())))


if __name__ == "__main__":
    main()
