# Copyright (c) 2015 - Jose A. Romero (jromero132)

"""Advent of Code 2015 - Day 10, Task 2.

URL: https://adventofcode.com/2015/day/10
Author: Jose A. Romero
"""

import sys


def main() -> None:
    """Main entry point.

    Compute the length of the sequence after 50 iterations of the look-and-say process.
    """
    line = sys.stdin.read().strip()
    for _ in range(50):
        ans, cnt = "", 1
        for i in range(1, len(line)):
            if line[i] == line[i - 1]:
                cnt += 1

            else:
                ans += str(cnt) + line[i - 1]
                cnt = 1

        ans += str(cnt) + line[-1]
        line = ans
    print(len(ans))


if __name__ == "__main__":
    main()
