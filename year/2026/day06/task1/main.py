# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2026 - Day 6, Task 1.

URL: https://adventofcode.com/2026/day/6
Author: Jose A. Romero
"""

import sys
from collections import defaultdict


def main() -> None:
    """Find the grid node farthest from its nearest corner."""
    num_of_neighbors_in_corner = 2

    graph = defaultdict(set)
    for line in sys.stdin:
        orig, dests = line.rstrip(" \n").split("-")
        u = int(orig)
        for dest in dests.split(","):
            v = int(dest)
            graph[u].add(v)
            graph[v].add(u)

    # Get the 4 corners of the grid
    corners = [u for u, neighbors in graph.items() if len(neighbors) == num_of_neighbors_in_corner]
    dist = dict.fromkeys(corners, 0)
    i, queue = 0, corners
    while i < len(queue):
        u = queue[i]
        for v in graph[u]:
            if v not in dist:
                dist[v] = dist[u] + 1
                queue.append(v)
        i += 1

    print(max(dist, key=dist.get))


if __name__ == "__main__":
    main()
