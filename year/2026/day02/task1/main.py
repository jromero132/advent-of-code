# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2026 - Day 2, Task 1.

URL: https://adventofcode.com/2026/day/2
Author: Jose A. Romero
"""

import sys


def main() -> None:
    """Main entry point.

    Follow the color cycle and sum the required forward movement distances.
    """
    pattern = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}

    program = sys.stdin.read().strip()
    idx, ans = 0, 0
    for c in program:
        assert c in pattern, f"Unexpected character: {c}"
        next_idx = pattern[c]
        ans += len(pattern) if next_idx == idx else (next_idx - idx) % len(pattern)
        idx = next_idx

    print(ans)


if __name__ == "__main__":
    main()
