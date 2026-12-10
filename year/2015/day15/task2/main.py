# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2015 - Day 15, Task 2.

URL: https://adventofcode.com/2015/day/15
Author: Jose A. Romero
"""

import re
import sys

TEASPOON_TOTAL = 100
TARGET_CALORIES = 500


def best_score(ingredients: list[tuple[int, ...]]) -> int:
    """Return the best cookie score among recipes with exactly 500 calories."""
    best = 0

    def allocate(index: int, remaining: int, amounts: list[int]) -> None:
        nonlocal best
        if index == len(ingredients) - 1:
            amounts.append(remaining)
            totals = [
                sum(amount * ingredient[prop] for amount, ingredient in zip(amounts, ingredients, strict=True))
                for prop in range(5)
            ]
            if totals[4] == TARGET_CALORIES:
                score = 1
                for total in totals[:4]:
                    score *= max(0, total)
                best = max(best, score)
            amounts.pop()
            return
        for amount in range(remaining + 1):
            amounts.append(amount)
            allocate(index + 1, remaining - amount, amounts)
            amounts.pop()

    allocate(0, TEASPOON_TOTAL, [])
    return best


def main() -> None:
    """Main entry point.

    Find the highest-scoring 500-calorie cookie recipe.
    """
    ingredients = [tuple(map(int, re.findall(r"-?\d+", line))) for line in sys.stdin.read().splitlines()]
    print(best_score(ingredients))


if __name__ == "__main__":
    main()
