# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2020 - Day 16, Task 2.

URL: https://adventofcode.com/2020/day/16
Author: Jose A. Romero
"""

import re
import sys
from math import prod

Rules = dict[str, tuple[int, ...]]


def parse_notes(text: str) -> tuple[Rules, list[int], list[list[int]]]:
    """Parse field ranges, the personal ticket and nearby tickets.

    Args:
        text: The three sections of ticket notes.

    Returns:
        The field rules, personal ticket and nearby tickets.
    """
    fields, personal, nearby = text.strip().split("\n\n")
    rules = {}
    for line in fields.splitlines():
        name, ranges = line.split(": ")
        rules[name] = tuple(map(int, re.findall(r"\d+", ranges)))

    ticket = list(map(int, personal.splitlines()[1].split(",")))
    tickets = [list(map(int, line.split(","))) for line in nearby.splitlines()[1:]]
    return rules, ticket, tickets


def accepts(value: int, ranges: tuple[int, ...]) -> bool:
    """Check whether a value falls inside either inclusive field range.

    Args:
        value: The ticket value to check.
        ranges: The lower and upper endpoints of both allowed intervals.

    Returns:
        Whether the field accepts the value.
    """
    return ranges[0] <= value <= ranges[1] or ranges[2] <= value <= ranges[3]


def field_order(rules: Rules, tickets: list[list[int]]) -> dict[str, int]:
    """Find a one-to-one assignment of compatible fields to ticket columns.

    Args:
        rules: The named field ranges.
        tickets: The valid tickets used as evidence.

    Returns:
        The assigned column index for every field.

    Raises:
        ValueError: If no consistent assignment exists.
    """
    candidates = {
        name: {index for index in range(len(rules)) if all(accepts(ticket[index], ranges) for ticket in tickets)}
        for name, ranges in rules.items()
    }

    def assign(chosen: dict[str, int], used: set[int]) -> dict[str, int] | None:
        """Search the most constrained unassigned field first."""
        if len(chosen) == len(rules):
            return chosen

        name = min((name for name in rules if name not in chosen), key=lambda name: len(candidates[name] - used))
        for column in sorted(candidates[name] - used):
            result = assign({**chosen, name: column}, used | {column})
            if result is not None:
                return result

        return None

    result = assign({}, set())
    if result is None:
        message = "No consistent ticket field assignment exists"
        raise ValueError(message)

    return result


def solve(text: str, *, departures: bool = False) -> int:
    """Identify invalid ticket values or translate the departure fields.

    Args:
        text: The ticket notes.
        departures: Whether to multiply personal departure fields instead of invalid values.

    Returns:
        The scanning error rate or departure-field product.
    """
    rules, personal, tickets = parse_notes(text)
    valid = [personal]
    error_rate = 0
    for ticket in tickets:
        invalid = [value for value in ticket if not any(accepts(value, ranges) for ranges in rules.values())]
        error_rate += sum(invalid)
        if not invalid:
            valid.append(ticket)

    if not departures:
        return error_rate

    order = field_order(rules, valid)
    return prod(personal[column] for name, column in order.items() if name.startswith("departure"))


def main() -> None:
    """Main entry point.

    Discard invalid tickets, assign field columns and multiply personal departure values.
    """
    print(solve(sys.stdin.read(), departures=True))


if __name__ == "__main__":
    main()
