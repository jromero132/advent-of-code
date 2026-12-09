# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2026 - Day 5, Task 2.

URL: https://adventofcode.com/2026/day/5
Author: Jose A. Romero
"""

import sys


def press_button(value: int, op: str) -> int:
    """Return the displayed value after pressing a button."""
    if op == "[bksp]":
        return value // 10

    if op == "[oct]":
        return int(f"{value:o}")

    if "->" in op:
        a, b = op[1:-1].split("->")
        return int(str(value).replace(a, b))

    if op[1] == "/":
        return value // int(op[2:-1])

    if op[1] == "*":
        return value * int(op[2:-1])

    return int(str(value) + op[1:-1])


def main() -> None:
    """Main entry point.

    Sum all distinct values reachable on the four-digit display.
    """
    max_display_number = 9999
    ops = sys.stdin.read().split()
    values = {0}
    frontier = {0}
    while frontier:
        next_frontier = {
            next_value
            for value in frontier
            for op in ops
            if (next_value := press_button(value, op)) <= max_display_number
        } - values
        values.update(next_frontier)
        frontier = next_frontier

    print(sum(values))


if __name__ == "__main__":
    main()
