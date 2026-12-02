"""
Author: Jose A. Romero
Puzzle: Advent of Code (year=2026 ; day=2 ; task=2)
"""

import sys


def main() -> None:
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
