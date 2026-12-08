# Copyright (c) 2017 - Jose A. Romero (jromero132)

"""Advent of Code 2017 - Day 8, Task 2.

URL: https://adventofcode.com/2017/day/8
Author: Jose A. Romero
"""

import operator
import sys
from collections import defaultdict

COMPARISONS = {
    "<": operator.lt,
    "<=": operator.le,
    ">": operator.gt,
    ">=": operator.ge,
    "==": operator.eq,
    "!=": operator.ne,
}


def main() -> None:
    """Main entry point.

    Reads instructions from standard input, evaluates conditions, and updates the register
    accordingly. Keeps track of the highest value held in any register during the process. Finally,
    prints the highest value encountered.
    """
    register = defaultdict(int)
    ans = 0
    for instruction in sys.stdin:
        operation, condition = instruction.strip().split(" if ")
        op_parts = operation.split()
        cond_register, comparison, value = condition.split()

        if COMPARISONS[comparison](register[cond_register], int(value)):
            register[op_parts[0]] += (1 if op_parts[1] == "inc" else -1) * int(op_parts[-1])
            ans = max(ans, register[op_parts[0]])

    print(ans)


if __name__ == "__main__":
    main()
