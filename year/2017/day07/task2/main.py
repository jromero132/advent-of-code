# Copyright (c) 2017 - Jose A. Romero (jromero132)

"""Advent of Code 2017 - Day 7, Task 2.

URL: https://adventofcode.com/2017/day/7
Author: Jose A. Romero
"""

import sys
from collections import defaultdict


def dfs(
    graph: dict[str, list[str]],
    weight: dict[str, int],
    node: str,
    memo: dict[str, int],
) -> int:
    """Compute the total weight of a node in a directed graph.

    The function also detects if there is an imbalance in the weights of the child nodes and
    prints the corrected weight if necessary.

    Args:
        graph (dict[str, list[str]]): A dictionary representing the directed graph, where keys are
            node identifiers and values are lists of child node identifiers.
        weight (dict[str, int]): A dictionary mapping node identifiers to their respective
            weights.
        node (str): The identifier of the current node being processed.
        memo (dict[str, int]): A dictionary used to store previously computed weights for nodes to
            optimize performance.

    Returns:
        int: The total weight of the specified node, including the weights of its children.

    Raises:
        SystemExit: If a discrepancy in child weights is detected, the function will print the
        corrected weight and exit.
    """
    # Since it is assured that only one weight differs,
    # then there must be at least 3 values so they can differ
    min_num_children_for_imbalance = 3

    if node not in memo:
        if len(graph[node]) == 0:
            memo[node] = weight[node]

        else:
            child_weights = sorted(
                ((dfs(graph, weight, child, memo), child) for child in graph[node]),
                key=lambda x: x[0],
            )

            if len(child_weights) >= min_num_children_for_imbalance and (
                child_weights[0][0] != child_weights[1][0] or child_weights[1][0] != child_weights[-1][0]
            ):
                diff = child_weights[-1] if child_weights[0][0] == child_weights[1][0] else child_weights[0]
                print(weight[diff[1]] + child_weights[1][0] - diff[0])
                sys.exit(0)

            memo[node] = weight[node] + child_weights[0][0] * len(graph[node])
    return memo[node]


def main() -> None:
    """Main entry point.

    Reads a sequence of program definitions from standard input and prints the corrected weight of
    the program causing the imbalance.
    """
    num_of_program_ops = 2

    graph, weight, above = defaultdict(list), {}, set()
    for line in sys.stdin:
        program_def = line.strip().split(" -> ")
        program, w = program_def[0].split()
        weight[program] = int(w[1:-1])

        if len(program_def) == num_of_program_ops:
            for p in program_def[1].split(", "):
                graph[program].append(p)
                above.add(p)

    origin = (set(graph.keys()) - above).pop()
    dfs(graph, weight, origin, {})


if __name__ == "__main__":
    main()
