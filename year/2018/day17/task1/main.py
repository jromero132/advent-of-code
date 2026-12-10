# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2018 - Day 17, Task 1.

URL: https://adventofcode.com/2018/day/17
Author: Jose A. Romero
"""

import re
import sys


def simulate(text: str) -> tuple[set[tuple[int, int]], set[tuple[int, int]], int, int]:  # noqa: C901, PLR0912, PLR0915
    """Simulate water flowing through clay veins.

    Args:
        text: Clay vein scan.

    Returns:
        Flowing water, settled water, and minimum and maximum clay y values.
    """
    clay = set()
    for line in text.splitlines():
        fixed, start, end = map(int, re.findall(r"\d+", line))
        if line.startswith("x"):
            clay.update((fixed, y) for y in range(start, end + 1))
        else:
            clay.update((x, fixed) for x in range(start, end + 1))
    minimum_y = min(y for _, y in clay)
    maximum_y = max(y for _, y in clay)
    flowing: set[tuple[int, int]] = set()
    settled: set[tuple[int, int]] = set()
    sources = [(500, 0)]
    pending = {(500, 0)}
    while sources:
        x, y = sources.pop()
        pending.discard((x, y))
        if (x, y) in flowing and (x, y + 1) not in clay and (x, y + 1) not in settled:
            continue
        while y <= maximum_y and (x, y) not in clay and (x, y) not in settled:
            flowing.add((x, y))
            if (x, y + 1) in clay or (x, y + 1) in settled:
                break
            y += 1
        if y > maximum_y or (x, y) in clay:
            continue
        if (x, y) in settled:
            continue
        while y >= 0:
            left, right = x, x
            left_wall = right_wall = False
            while True:
                if (left - 1, y) in clay:
                    left_wall = True
                    break
                left -= 1
                if (left, y + 1) not in clay and (left, y + 1) not in settled:
                    break
            while True:
                if (right + 1, y) in clay:
                    right_wall = True
                    break
                right += 1
                if (right, y + 1) not in clay and (right, y + 1) not in settled:
                    break
            for water_x in range(left, right + 1):
                flowing.add((water_x, y))
            if left_wall and right_wall:
                for water_x in range(left, right + 1):
                    flowing.discard((water_x, y))
                    settled.add((water_x, y))
                y -= 1
                continue
            if not left_wall:
                source = (left, y + 1)
                if source not in pending:
                    sources.append(source)
                    pending.add(source)
            if not right_wall:
                source = (right, y + 1)
                if source not in pending:
                    sources.append(source)
                    pending.add(source)
            break
    return flowing, settled, minimum_y, maximum_y


def main() -> None:
    """Main entry point.

    Count every tile the water reaches within the scanned vertical range.
    """
    flowing, settled, minimum_y, maximum_y = simulate(sys.stdin.read())
    print(sum(minimum_y <= y <= maximum_y for _, y in flowing | settled))


if __name__ == "__main__":
    main()
