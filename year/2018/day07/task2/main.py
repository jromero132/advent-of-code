# Copyright (c) 2018 - Jose A. Romero (jromero132)

"""Advent of Code 2018 - Day 7, Task 2.

URL: https://adventofcode.com/2018/day/7
Author: Jose A. Romero
"""

import heapq
import sys
from collections import defaultdict


def main() -> None:
    """Main entry point.

    Reads a list of dependency rules from standard input and calculates the total time required to
    complete all tasks with multiple workers and task durations.
    """
    max_workers = 5

    edges, in_degree = defaultdict(list), defaultdict(int)
    for line in sys.stdin:
        parts = line.split()
        v, w = parts[1], parts[-3]
        edges[v].append(w)
        in_degree[w] += 1

    if len(edges) <= max_workers:  # Sample input case
        base_time = 0
        total_workers = 2

    else:
        base_time = 60
        total_workers = max_workers

    topo, workers, time = [], [], 0
    for v in edges:
        if in_degree[v] == 0:
            heapq.heappush(topo, v)

    while topo or workers:
        while topo and len(workers) < total_workers:
            v = heapq.heappop(topo)
            heapq.heappush(workers, (base_time + ord(v) - ord("A") + 1, v))

        t, v = heapq.heappop(workers)
        time += t
        for w in edges[v]:
            in_degree[w] -= 1
            if in_degree[w] == 0:
                heapq.heappush(topo, w)

        for i in range(len(workers)):
            workers[i] = (workers[i][0] - t, workers[i][1])

    print(time)


if __name__ == "__main__":
    main()
