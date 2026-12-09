# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2026 - Day 5, Task 1.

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

    Sum distinct values reachable with at most three button presses.
    """
    ops = sys.stdin.read().split()
    values = {0}
    frontier = {0}
    for _ in range(3):
        next_frontier = {press_button(value, op) for value in frontier for op in ops} - values
        values.update(next_frontier)
        frontier = next_frontier

    print(sum(values))


if __name__ == "__main__":
    main()
