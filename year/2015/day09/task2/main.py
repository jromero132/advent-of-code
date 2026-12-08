# Copyright (c) 2015 - Jose A. Romero (jromero132)

"""Advent of Code 2015 - Day 9, Task 2.

URL: https://adventofcode.com/2015/day/9
Author: Jose A. Romero
"""

import sys
from collections import defaultdict
from itertools import pairwise, permutations


def main() -> None:
    """Main entry point.

    Compute the length of the longest path that visits each node exactly once.
    """
    edges = [line.strip().split() for line in sys.stdin]
    edges = [(line[0], line[2], int(line[4])) for line in edges]
    graph = defaultdict(dict)
    ans = 0
    for u, v, w in edges:
        graph[u][v] = w
        graph[v][u] = w
        ans += w

    # This is the Traveling Salesman Problem
    print(
        max(sum(graph[u][v] for u, v in pairwise(path)) for path in permutations(graph.keys())),
    )


if __name__ == "__main__":
    main()
