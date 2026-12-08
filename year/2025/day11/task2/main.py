# Copyright (c) 2025 - Jose A. Romero (jromero132)

"""Advent of Code 2025 - Day 11, Task 2.

URL: https://adventofcode.com/2025/day/11
Author: Jose A. Romero
"""

import sys
from functools import cache


def dfs_with_memoization(graph: dict[str, list[str]]) -> int:
    """Count output paths that visit both required devices using cached states.

    Args:
        graph: Outgoing edges keyed by device name.

    Returns:
        The number of qualifying paths from svr to out.
    """

    @cache
    def _wrapped_func(cur_node: str, parent_node: str, *, pass_dac: bool, pass_fft: bool) -> int:
        ans = 0
        for next_node in graph[cur_node]:
            if next_node == "out":
                ans += pass_dac and pass_fft
                continue

            if next_node != parent_node:
                ans += _wrapped_func(
                    next_node,
                    cur_node,
                    pass_dac=pass_dac or (next_node == "dac"),
                    pass_fft=pass_fft or (next_node == "fft"),
                )

        return ans

    return _wrapped_func("svr", "", pass_dac=False, pass_fft=False)


def main() -> None:
    """Main entry point.

    Count paths that visit both required devices before reaching the output.
    """
    graph = {u: nodes.split() for u, nodes in (line.split(": ") for line in sys.stdin.read().splitlines())}
    print(dfs_with_memoization(graph))


if __name__ == "__main__":
    main()
