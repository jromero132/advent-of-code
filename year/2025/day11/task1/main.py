# Copyright (c) 2025 - Jose A. Romero (jromero132)

"""Advent of Code 2025 - Day 11, Task 1.

URL: https://adventofcode.com/2025/day/11
Author: Jose A. Romero
"""

import sys


def main() -> None:
    """Main entry point.

    Count directed paths from the starting device to the output.
    """
    graph = {u: nodes.split() for u, nodes in (line.split(": ") for line in sys.stdin.read().splitlines())}

    ans = 0
    stack = [("you", "")]
    while stack:
        cur_node, parent_node = stack.pop()
        for next_node in graph[cur_node]:
            if next_node == "out":
                ans += 1

            elif next_node != parent_node:
                stack.append((next_node, cur_node))

    print(ans)


if __name__ == "__main__":
    main()
