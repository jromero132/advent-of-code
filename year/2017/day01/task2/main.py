# Copyright (c) 2017 - Jose A. Romero (jromero132)

"""Advent of Code 2017 - Day 1, Task 2.

URL: https://adventofcode.com/2017/day/1
Author: Jose A. Romero
"""


def main() -> None:
    """Main entry point.

    Reads a sequence of digits from standard input and prints the sum of all digits that match the
    digit halfway around the list, considering the list as circular.
    """
    line = input()
    step = len(line) // 2
    print(sum(int(line[i]) for i in range(len(line)) if line[i] == line[(i + step) % len(line)]))


if __name__ == "__main__":
    main()
