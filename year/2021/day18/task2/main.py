# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2021 - Day 18, Task 2.

URL: https://adventofcode.com/2021/day/18
Author: Jose A. Romero
"""

import re
import sys
from itertools import permutations

Number = list[tuple[int, int]]
MAX_PAIR_DEPTH = 4
SPLIT_AT = 10


def parse_number(text: str) -> Number:
    """Flatten a snailfish number into regular values and nesting depths.

    Args:
        text: A bracketed snailfish number.

    Returns:
        The regular numbers in left-to-right order with their depths.
    """
    depth = 0
    number = []
    for symbol in re.findall(r"\d+|[\[\]]", text):
        if symbol == "[":
            depth += 1

        elif symbol == "]":
            depth -= 1

        else:
            number.append((int(symbol), depth))

    return number


def add(left: Number, right: Number) -> Number:
    """Add two numbers and reduce with leftmost explosions before splits.

    Args:
        left: The first flattened operand, left unchanged.
        right: The second flattened operand, left unchanged.

    Returns:
        A new, fully reduced snailfish number.
    """
    number = [(value, depth + 1) for value, depth in left + right]
    while True:
        for i in range(len(number) - 1):
            value, depth = number[i]
            following, next_depth = number[i + 1]
            if depth > MAX_PAIR_DEPTH and depth == next_depth:
                if i:
                    previous, previous_depth = number[i - 1]
                    number[i - 1] = previous + value, previous_depth

                if i + 2 < len(number):
                    after, after_depth = number[i + 2]
                    number[i + 2] = after + following, after_depth

                number[i : i + 2] = [(0, depth - 1)]
                break

        else:
            for i, (value, depth) in enumerate(number):
                if value >= SPLIT_AT:
                    number[i : i + 1] = [(value // 2, depth + 1), ((value + 1) // 2, depth + 1)]
                    break

            else:
                return number


def magnitude(number: Number) -> int:
    """Evaluate magnitude by collapsing completed pairs on a stack.

    Args:
        number: The flattened snailfish number.

    Returns:
        The recursively weighted magnitude.
    """
    stack = []
    for value, depth in number:
        stack.append((value, depth))
        while len(stack) > 1 and stack[-1][1] == stack[-2][1]:
            right, pair_depth = stack.pop()
            left, _ = stack.pop()
            stack.append((3 * left + 2 * right, pair_depth - 1))
    return stack[0][0]


def main() -> None:
    """Main entry point.

    Reuse addition and magnitude for every ordered pair of distinct homework entries.
    """
    numbers = [parse_number(line) for line in sys.stdin if line.strip()]
    print(max(magnitude(add(left, right)) for left, right in permutations(numbers, 2)))


if __name__ == "__main__":
    main()
