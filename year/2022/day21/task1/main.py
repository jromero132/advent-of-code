# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2022 - Day 21, Task 1.

URL: https://adventofcode.com/2022/day/21
Author: Jose A. Romero
"""

import sys
from fractions import Fraction
from functools import cache
from operator import add, mul, sub, truediv

OPERATIONS = {"+": add, "-": sub, "*": mul, "/": truediv}


def root_value(jobs: dict[str, list[str]]) -> Fraction:
    """Evaluate the root monkey's expression exactly.

    Cache shared subexpressions and retain fractions instead of rounding intermediate divisions.

    Args:
        jobs: The monkey names and their number or expression tokens.

    Returns:
        The exact number yelled by root.
    """

    @cache
    def evaluate(name: str) -> Fraction:
        """Evaluate one monkey's job.

        Args:
            name: The monkey to evaluate.

        Returns:
            The monkey's exact result.
        """
        job = jobs[name]
        if len(job) == 1:
            return Fraction(job[0])

        left, operation, right = job
        return OPERATIONS[operation](evaluate(left), evaluate(right))

    return evaluate("root")


def main() -> None:
    """Main entry point.

    Read the monkey jobs and print the integer yelled by root.
    """
    jobs = {}
    for line in sys.stdin:
        if line.strip():
            name, job = line.split(":")
            jobs[name] = job.split()

    answer = root_value(jobs)
    assert answer.denominator == 1, "The root result must be an integer"
    print(answer.numerator)


if __name__ == "__main__":
    main()
