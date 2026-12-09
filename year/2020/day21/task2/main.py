# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2020 - Day 21, Task 2.

URL: https://adventofcode.com/2020/day/21
Author: Jose A. Romero
"""

import sys
from collections import Counter


def analyze(text: str) -> tuple[Counter[str], dict[str, set[str]]]:
    """Count ingredient appearances and intersect each allergen's possible ingredients.

    Args:
        text: The foods and their labeled allergens.

    Returns:
        Ingredient appearance counts and candidate ingredients for each allergen.
    """
    counts: Counter[str] = Counter()
    candidates: dict[str, set[str]] = {}
    for line in text.splitlines():
        if not line:
            continue

        ingredients, _, labels = line.partition(" (contains ")
        food = ingredients.split()
        counts.update(food)
        for allergen in labels.removesuffix(")").split(", ") if labels else ():
            candidates[allergen] = candidates.get(allergen, set(food)) & set(food)

    return counts, candidates


def identify(candidates: dict[str, set[str]]) -> dict[str, str]:
    """Assign one distinct ingredient to every allergen.

    Args:
        candidates: The compatible ingredients for each allergen.

    Returns:
        An allergen-to-ingredient assignment.

    Raises:
        ValueError: If no consistent assignment exists.
    """

    def assign(chosen: dict[str, str], used: set[str]) -> dict[str, str] | None:
        """Try the most constrained remaining allergen first."""
        if len(chosen) == len(candidates):
            return chosen

        allergen = min(
            (name for name in candidates if name not in chosen),
            key=lambda name: len(candidates[name] - used),
        )

        for ingredient in sorted(candidates[allergen] - used):
            result = assign({**chosen, allergen: ingredient}, used | {ingredient})
            if result is not None:
                return result

        return None

    result = assign({}, set())

    if result is None:
        message = "No consistent allergen assignment exists"
        raise ValueError(message)

    return result


def main() -> None:
    """Main entry point.

    Resolve the same allergen candidates and list their ingredients in allergen-name order.
    """
    _, candidates = analyze(sys.stdin.read())
    allergens = identify(candidates)
    print(",".join(allergens[name] for name in sorted(allergens)))


if __name__ == "__main__":
    main()
