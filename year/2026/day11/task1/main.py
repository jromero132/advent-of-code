# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2026 - Day 11, Task 1.

URL: https://adventofcode.com/2026/day/11
Author: Jose A. Romero
"""

import sys


def main() -> None:
    """Main entry point.

    Execute the warehouse instructions for the initial accumulator value 2026.
    """
    acc = 2026
    for line in sys.stdin:
        instruction, _, condition = line.strip().partition(" if ")
        if condition:
            _, comparison, right_value = condition.split()
            assert comparison in ("<", ">"), f"Unsupported comparison: {comparison}"
            # A false condition leaves the accumulator unchanged.
            if (comparison == "<" and acc >= int(right_value)) or (comparison == ">" and acc <= int(right_value)):
                continue

        _, _, left, operator, right = instruction.split()
        assert operator in ("+", "-"), f"Unsupported operator: {operator}"
        if operator == "+":
            acc += int(right)
        else:  # operator == "-"
            acc = int(left) - acc

    print(acc)


if __name__ == "__main__":
    main()
