# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2026 - Day 2, Task 2.

URL: https://adventofcode.com/2026/day/2
Author: Jose A. Romero
"""

import sys


def main() -> None:
    """Main entry point.

    Count color occurrences and compute the movement total for the reordered cycle.
    """
    pattern = "rvbgyo"

    program = sys.stdin.read().strip()

    count = dict.fromkeys(pattern, 0)
    for c in program:
        assert c in count, f"Unexpected character: {c}"
        count[c] += 1

    idx, ans = 0, 0
    while idx < len(pattern):
        ans += len(pattern) * (count[pattern[idx]] - (1 if idx > 0 else 0))
        j = idx + 1
        while j < len(pattern):
            if count[pattern[j]] > 0:
                ans += 6 - (j - idx)
                break
            j += 1
        idx = j

    print(ans)


if __name__ == "__main__":
    main()
