# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2026 - Day 11, Task 2.

URL: https://adventofcode.com/2026/day/11
Author: Jose A. Romero
"""

import sys


def merge_intervals(intervals: list[tuple[int, int]]) -> list[tuple[int, int]]:
    """Merge overlapping or adjacent inclusive intervals.

    Args:
        intervals: Inclusive ranges of possible accumulator values.

    Returns:
        Sorted, nonoverlapping ranges covering the same values.
    """
    merged: list[tuple[int, int]] = []
    for lo, hi in sorted(intervals):
        if merged and lo <= merged[-1][1] + 1:
            merged[-1] = (merged[-1][0], max(merged[-1][1], hi))
        else:
            merged.append((lo, hi))
    return merged


def main() -> None:
    """Main entry point.

    Count locations that produce item 2026 by tracing inclusive intervals backward.
    """
    # Initial accumulator interval is just the target value 2026, inclusive of both endpoints.
    acc = [(2026, 2026)]
    ops = []
    for line in sys.stdin:
        instruction, _, condition = line.strip().partition(" if ")
        ops.append((instruction, condition))

    for instruction, condition in ops[::-1]:
        _, _, left, operator, right = instruction.split()
        assert operator in ("+", "-"), f"Unsupported operator: {operator}"

        _, comparison, value = condition.split() if condition else (None, None, None)
        assert comparison in (None, "<", ">"), f"Unsupported comparison: {comparison}"
        value = None if value is None else int(value)

        previous = []
        for lo, hi in acc:
            # Reverse the operation, assuming it was applied.
            # acc = previous_acc + x => previous_acc = acc - x
            # acc = x - previous_acc => previous_acc = x - acc
            if operator == "+":
                x = int(right)
                active_lo, active_hi = lo - x, hi - x

            else:  # operator == "-"
                x = int(left)
                # Subtraction reverses the order of the interval endpoints.
                # "hi" becomes the lower bound
                # "lo" becomes the upper bound
                active_lo, active_hi = x - hi, x - lo

            if not condition:  # No condition means the operation was always applied.
                previous.append((active_lo, active_hi))
                continue

            # The condition tests the previous value, not the current output.
            # Keep both the applied branch and the unchanged, skipped branch.
            if comparison == "<":
                # For a "<" condition, the previous value must be less than the given value.
                active_hi = min(active_hi, value - 1)
                inactive_lo, inactive_hi = max(lo, value), hi

            else:  # comparison == ">"
                # For a ">" condition, the previous value must be greater than the given value.
                active_lo = max(active_lo, value + 1)
                inactive_lo, inactive_hi = lo, min(hi, value)

            # Only keep intervals that are valid (lo <= hi).
            if active_lo <= active_hi:
                previous.append((active_lo, active_hi))

            # Only keep intervals that are valid (lo <= hi) for the inactive branch as well.
            if inactive_lo <= inactive_hi:
                previous.append((inactive_lo, inactive_hi))

        acc = merge_intervals(previous)
    print(sum(hi - lo + 1 for lo, hi in acc))


if __name__ == "__main__":
    main()
