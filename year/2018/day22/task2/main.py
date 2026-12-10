# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2018 - Day 22, Task 2.

URL: https://adventofcode.com/2018/day/22
Author: Jose A. Romero
"""

import heapq
import re
import sys
from functools import cache


def main() -> None:  # noqa: C901
    """Main entry point.

    Find the fastest route to the target while carrying the torch.
    """
    depth, target_x, target_y = map(int, re.findall(r"\d+", sys.stdin.read()))

    @cache
    def terrain(x: int, y: int) -> int:
        if (x, y) in ((0, 0), (target_x, target_y)):
            geological = 0
        elif y == 0:
            geological = x * 16807
        elif x == 0:
            geological = y * 48271
        else:
            geological = erosion(x - 1, y) * erosion(x, y - 1)
        return (geological + depth) % 20183 % 3

    @cache
    def erosion(x: int, y: int) -> int:
        if (x, y) in ((0, 0), (target_x, target_y)):
            geological = 0
        elif y == 0:
            geological = x * 16807
        elif x == 0:
            geological = y * 48271
        else:
            geological = erosion(x - 1, y) * erosion(x, y - 1)
        return (geological + depth) % 20183

    allowed = ((0, 1), (1, 2), (0, 2))
    start = (0, 0, 0)
    queue = [(0, *start)]
    best = {start: 0}
    while queue:
        time, x, y, tool = heapq.heappop(queue)
        if time != best[(x, y, tool)]:
            continue
        if (x, y, tool) == (target_x, target_y, 0):
            print(time)
            return
        for next_tool in allowed[terrain(x, y)]:
            if next_tool != tool:
                state = (x, y, next_tool)
                candidate = time + 7
                if candidate < best.get(state, 10**20):
                    best[state] = candidate
                    heapq.heappush(queue, (candidate, *state))
        for dx, dy in ((0, -1), (-1, 0), (1, 0), (0, 1)):
            nx, ny = x + dx, y + dy
            if nx >= 0 and ny >= 0 and tool in allowed[terrain(nx, ny)]:
                state = (nx, ny, tool)
                candidate = time + 1
                if candidate < best.get(state, 10**20):
                    best[state] = candidate
                    heapq.heappush(queue, (candidate, *state))


if __name__ == "__main__":
    main()
