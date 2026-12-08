# Copyright (c) 2021 - Jose A. Romero (jromero132)

"""Advent of Code 2021 - Day 1, Task 2.

URL: https://adventofcode.com/2021/day/1
Author: Jose A. Romero
"""

import sys


def main() -> None:
    """Main entry point.

    Count increases between consecutive three-measurement window sums.
    """
    ans, prev, cur, window = 0, 0, 0, []

    for _ in range(3):
        window.append(int(sys.stdin.readline()))
        prev += window[-1]

    for i, cur in enumerate(int(x) for x in sys.stdin):
        window.append(cur)
        tmp = cur + prev - window[i]
        ans += prev < tmp
        prev = tmp

    print(ans)


if __name__ == "__main__":
    main()
