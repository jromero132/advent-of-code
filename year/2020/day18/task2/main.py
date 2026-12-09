# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2020 - Day 18, Task 2.

URL: https://adventofcode.com/2020/day/18
Author: Jose A. Romero
"""

import re
import sys


def evaluate(text: str, *, addition_first: bool = False) -> int:
    """Evaluate an expression with a precedence-climbing parser, without eval.

    Args:
        text: The expression, including optional parentheses and whitespace.
        addition_first: Whether addition binds more tightly than multiplication.

    Returns:
        The expression's exact integer value.
    """
    tokens = re.findall(r"\d+|[+*()]", text)
    precedence = {"+": 2 if addition_first else 1, "*": 1}
    position = 0

    def expression(minimum: int = 0) -> int:
        """Parse one expression until a closing parenthesis or lower-precedence operator."""
        nonlocal position
        symbol = tokens[position]
        position += 1
        if symbol == "(":
            value = expression()
            assert tokens[position] == ")"
            position += 1

        else:
            value = int(symbol)

        while position < len(tokens) and precedence.get(tokens[position], -1) >= minimum:
            operation = tokens[position]
            position += 1
            right = expression(precedence[operation] + 1)
            value = value + right if operation == "+" else value * right

        return value

    value = expression()
    assert position == len(tokens)
    return value


def main() -> None:
    """Main entry point.

    Reuse the parser with addition binding more tightly than multiplication.
    """
    print(sum(evaluate(line, addition_first=True) for line in sys.stdin if line.strip()))


if __name__ == "__main__":
    main()
