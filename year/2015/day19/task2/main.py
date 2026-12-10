# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2015 - Day 19, Task 2.

URL: https://adventofcode.com/2015/day/19
Author: Jose A. Romero
"""

import re
import sys
from collections import defaultdict, deque

MIN_BINARY_SYMBOLS = 2


def build_grammar(rules: list[tuple[str, tuple[str, ...]]]) -> tuple[dict, dict]:
    """Convert productions to weighted binary rules and unit edges."""
    binary_rules = defaultdict(list)
    unary_parents = defaultdict(list)
    for rule_index, (source, product) in enumerate(rules):
        if len(product) == 1:
            unary_parents[product[0]].append((source, 1))
            continue
        current = source
        for part_index in range(len(product) - 2):
            intermediate = f"@{rule_index}:{part_index}"
            binary_rules[product[part_index]].append((intermediate, current, 1 if part_index == 0 else 0))
            current = intermediate
        binary_rules[product[-2]].append((product[-1], current, 1 if len(product) == MIN_BINARY_SYMBOLS else 0))
    return binary_rules, unary_parents


def close_unary_rules(costs: dict[str, int], unary_parents: dict) -> None:
    """Propagate minimum costs through all unit productions."""
    queue = deque(costs.items())
    while queue:
        child, cost = queue.popleft()
        for parent, edge_cost in unary_parents[child]:
            candidate = cost + edge_cost
            if candidate < costs.get(parent, float("inf")):
                costs[parent] = candidate
                queue.append((parent, candidate))


def add_binary_derivations(
    costs: dict[str, int],
    start: int,
    end: int,
    chart: dict,
    binary_rules: dict,
) -> None:
    """Add the least costs for binary productions spanning one chart cell."""
    for split in range(start + 1, end):
        left_costs = chart[start, split]
        right_costs = chart[split, end]
        for left_symbol, left_cost in left_costs.items():
            for right_symbol, parent, rule_cost in binary_rules[left_symbol]:
                right_cost = right_costs.get(right_symbol)
                if right_cost is None:
                    continue
                candidate = left_cost + right_cost + rule_cost
                if candidate < costs.get(parent, float("inf")):
                    costs[parent] = candidate


def minimum_steps(rules: list[tuple[str, tuple[str, ...]]], target: tuple[str, ...]) -> int:
    """Find the exact minimum derivation length by weighted CFG parsing."""
    binary_rules, unary_parents = build_grammar(rules)
    size = len(target)
    chart = {}

    for length in range(1, size + 1):
        for start in range(size - length + 1):
            end = start + length
            costs = {}
            chart[start, end] = costs
            if length == 1:
                costs[target[start]] = 0
                close_unary_rules(costs, unary_parents)
                continue
            add_binary_derivations(costs, start, end, chart, binary_rules)
            close_unary_rules(costs, unary_parents)
    answer = chart.get((0, size), {}).get("e")
    if answer is None:
        raise ValueError
    return answer


def main() -> None:
    """Main entry point.

    Find the exact fewest replacements needed to create the target molecule.
    """
    rules = []
    target = ()
    for line in sys.stdin:
        if "=>" in line:
            source, product = line.split("=>")
            rules.append((source.strip(), tuple(re.findall(r"e|[A-Z][a-z]?", product.strip()))))
        elif line.strip():
            target = tuple(re.findall(r"e|[A-Z][a-z]?", line.strip()))
    print(minimum_steps(rules, target))


if __name__ == "__main__":
    main()
