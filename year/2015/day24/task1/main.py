# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2015 - Day 24, Task 1.

URL: https://adventofcode.com/2015/day/24
Author: Jose A. Romero
"""

import sys
from functools import cache
from itertools import combinations
from math import prod


def total_weight(weights: tuple[int, ...], mask: int) -> int:
    """Return the sum represented by a bit mask."""
    return sum(weight for index, weight in enumerate(weights) if mask & (1 << index))


@cache
def can_partition(weights: tuple[int, ...], target: int, mask: int, groups: int) -> bool:
    """Check whether the masked packages can form the requested groups."""
    if groups == 1:
        return total_weight(weights, mask) == target
    first = (mask & -mask).bit_length() - 1
    available = tuple(index for index in range(first + 1, len(weights)) if mask & (1 << index))
    search_state = (mask, groups, 0, weights[first], 1 << first)
    return choose_group(weights, target, available, search_state)


def choose_group(
    weights: tuple[int, ...],
    target: int,
    available: tuple[int, ...],
    search_state: tuple[int, int, int, int, int],
) -> bool:
    """Choose one target-weight group containing the lowest remaining package."""
    mask, groups, position, subtotal, selected = search_state
    if subtotal == target:
        return can_partition(weights, target, mask ^ selected, groups - 1)
    if subtotal > target:
        return False
    for offset in range(position, len(available)):
        index = available[offset]
        if choose_group(
            weights,
            target,
            available,
            (mask, groups, offset + 1, subtotal + weights[index], selected | (1 << index)),
        ):
            return True
    return False


def smallest_quantum_entanglement(weights: list[int], groups: int) -> int:
    """Find the least entanglement among smallest valid first compartments."""
    package_weights = tuple(weights)
    total = sum(package_weights)
    if total % groups:
        raise ValueError
    target = total // groups
    count = len(package_weights)
    full_mask = (1 << count) - 1
    for size in range(1, count):
        candidates = []
        for indices in combinations(range(count), size):
            if sum(package_weights[index] for index in indices) == target:
                mask = sum(1 << index for index in indices)
                candidates.append((prod(package_weights[index] for index in indices), mask))
        for entanglement, mask in sorted(candidates):
            if can_partition(package_weights, target, full_mask ^ mask, groups - 1):
                return entanglement
    raise ValueError


def main() -> None:
    """Main entry point.

    Balance the packages and minimize the first compartment's entanglement.
    """
    weights = [int(line) for line in sys.stdin if line.strip()]
    print(smallest_quantum_entanglement(weights, 3))


if __name__ == "__main__":
    main()
