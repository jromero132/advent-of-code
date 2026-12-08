# Copyright (c) 2018 - Jose A. Romero (jromero132)

"""Advent of Code 2018 - Day 7, Task 1.

URL: https://adventofcode.com/2018/day/7
Author: Jose A. Romero
"""

import heapq
import sys
from collections import defaultdict


def main() -> None:
    """Main entry point.

    Reads a list of dependency rules from standard input and prints the order in which tasks
    should be completed.
    """
    edges, in_degree = defaultdict(list), defaultdict(int)
    for line in sys.stdin:
        parts = line.split()
        v, w = parts[1], parts[-3]
        edges[v].append(w)
        in_degree[w] += 1

    topo, ans = [], []
    for v in edges:
        if in_degree[v] == 0:
            heapq.heappush(topo, v)

    while topo:
        v = heapq.heappop(topo)
        ans.append(v)
        for w in edges[v]:
            in_degree[w] -= 1
            if in_degree[w] == 0:
                heapq.heappush(topo, w)

    print("".join(ans))


if __name__ == "__main__":
    main()
