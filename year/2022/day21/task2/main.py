# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2022 - Day 21, Task 2.

URL: https://adventofcode.com/2022/day/21
Author: Jose A. Romero
"""

import sys
from fractions import Fraction
from functools import cache
from operator import add, mul, sub, truediv

OPERATIONS = {"+": add, "-": sub, "*": mul, "/": truediv}


def invert(operation: str, known: Fraction, target: Fraction, *, unknown_left: bool) -> Fraction:
    """Invert an expression with one unknown operand.

    Args:
        operation: The arithmetic operator.
        known: The independent operand.
        target: The required result.
        unknown_left: Whether the unknown operand is on the left.

    Returns:
        The required value of the unknown operand.
    """
    match operation:
        case "+":
            return target - known

        case "-":
            return target + known if unknown_left else known - target

        case "*":
            return target / known

        case _:
            return target * known if unknown_left else known / target


def human_value(jobs: dict[str, list[str]]) -> Fraction:
    """Find the human value that makes root's two branches equal.

    Evaluate independent branches exactly, then invert operations along the human-dependent
    path. Preserve operand order for subtraction and division.

    Args:
        jobs: The monkey names and their number or expression tokens.

    Returns:
        The exact human value required by root's equality.
    """

    @cache
    def evaluate(name: str) -> Fraction | None:
        """Evaluate a job unless it depends on the human.

        Args:
            name: The monkey to evaluate.

        Returns:
            The exact result, or None for a human-dependent expression.
        """
        if name == "humn":
            return None

        job = jobs[name]
        if len(job) == 1:
            return Fraction(job[0])

        left, operation, right = job
        first, second = evaluate(left), evaluate(right)
        if first is None or second is None:
            return None

        return OPERATIONS[operation](first, second)

    left, _, right = jobs["root"]
    first, second = evaluate(left), evaluate(right)
    assert (first is None) != (second is None), "Exactly one root branch must depend on humn"
    name, target = (left, second) if first is None else (right, first)
    assert target is not None
    while name != "humn":
        left, operation, right = jobs[name]
        first, second = evaluate(left), evaluate(right)
        assert (first is None) != (second is None), "Exactly one operand must depend on humn"
        if first is None:
            assert second is not None
            target = invert(operation, second, target, unknown_left=True)
            name = left

        else:
            target = invert(operation, first, target, unknown_left=False)
            name = right

    return target


def main() -> None:
    """Main entry point.

    Solve root's equality and print the required integer human value.
    """
    jobs = {}
    for line in sys.stdin:
        if line.strip():
            name, job = line.split(":")
            jobs[name] = job.split()

    answer = human_value(jobs)
    assert answer.denominator == 1, "The human result must be an integer"
    print(answer.numerator)


if __name__ == "__main__":
    main()
