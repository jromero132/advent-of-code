"""
Author: Jose A. Romero
Puzzle: Advent of Code (year=2026 ; day=2 ; task=1)
"""

import sys


def main() -> None:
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
