# Copyright (c) 2024 - Jose A. Romero (jromero132)

"""Advent of Code 2024 - Day 23, Task 1.

URL: https://adventofcode.com/2024/day/23
Author: Jose A. Romero
"""

import sys
from collections import defaultdict


def is_clique(nodes: list, graph: dict[str, set]) -> bool:
    """Check whether every selected node connects to all other selected nodes.

    Args:
        nodes: The candidate clique members.
        graph: Neighbor sets keyed by node name.

    Returns:
        Whether the selected nodes form a clique.
    """
    s, n = set(nodes), len(nodes) - 1
    for node in nodes:
        s.remove(node)
        if len(graph[node] & s) != n:
            return False
        s.add(node)
    return True


def main() -> None:
    """Main entry point.

    Count connected computer triples containing a name with the required prefix.
    """
    graph = defaultdict(set)
    edges = []
    for line in sys.stdin:
        v, w = line.strip().split("-")
        edges.append((v, w))
        graph[v].add(w)
        graph[w].add(v)

    print(
        sum(
            node not in (v, w) and any(pc[0] == "t" for pc in (node, v, w)) and v in connections and w in connections
            for node, connections in graph.items()
            for v, w in edges
        )
        // 3,  # divided by 3 since each clique will be detected on each of the 3 nodes :P
    )


if __name__ == "__main__":
    main()
