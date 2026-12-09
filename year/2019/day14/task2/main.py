# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2019 - Day 14, Task 2.

URL: https://adventofcode.com/2019/day/14
Author: Jose A. Romero
"""

import sys
from collections import Counter

Reactions = dict[str, tuple[int, list[tuple[str, int]]]]


def parse_reactions(text: str) -> Reactions:
    """Read each chemical's batch size and required input chemicals.

    Args:
        text: The chemical reaction equations.

    Returns:
        The producing reaction for each non-ORE chemical.
    """
    reactions = {}
    for line in text.splitlines():
        if not line.strip():
            continue

        left, right = line.split(" => ")
        quantity, chemical = right.split()
        ingredients = []
        for ingredient in left.split(", "):
            amount, name = ingredient.split()
            ingredients.append((name, int(amount)))

        reactions[chemical] = int(quantity), ingredients

    return reactions


def ore_required(reactions: Reactions, fuel: int) -> int:
    """Expand whole reaction batches, reusing every available leftover chemical.

    Args:
        reactions: The chemical production recipes.
        fuel: The required number of fuel units.

    Returns:
        The total raw ORE consumed.
    """
    needed = Counter({"FUEL": fuel})
    leftovers = Counter()
    ore = 0
    while needed:
        chemical, amount = needed.popitem()
        if chemical == "ORE":
            ore += amount
            continue

        reused = min(amount, leftovers[chemical])
        amount -= reused
        leftovers[chemical] -= reused
        if not amount:
            continue

        output, ingredients = reactions[chemical]
        batches = (amount + output - 1) // output
        leftovers[chemical] += batches * output - amount
        for name, quantity in ingredients:
            needed[name] += batches * quantity

    return ore


def maximum_fuel(reactions: Reactions, budget: int) -> int:
    """Binary-search a monotone ORE cost after finding an infeasible upper bound.

    Args:
        reactions: The chemical production recipes.
        budget: The available ORE.

    Returns:
        The largest affordable integral amount of FUEL.
    """
    low, high = 0, 1
    while ore_required(reactions, high) <= budget:
        low, high = high, high * 2

    while high - low > 1:
        middle = (low + high) // 2
        if ore_required(reactions, middle) <= budget:
            low = middle

        else:
            high = middle

    return low


def main() -> None:
    """Main entry point.

    Binary-search the same reaction cost for a one-trillion-ORE budget.
    """
    print(maximum_fuel(parse_reactions(sys.stdin.read()), 1_000_000_000_000))


if __name__ == "__main__":
    main()
