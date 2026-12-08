# Copyright (c) 2016 - Jose A. Romero (jromero132)

"""Advent of Code 2016 - Day 9, Task 1.

URL: https://adventofcode.com/2016/day/9
Author: Jose A. Romero
"""

import sys


def decompress(msg: str) -> int:
    """Calculate the decompressed length of a compressed message.

    The function handles a custom compression format where certain sections are marked for
    repetition. It computes the total length of the message after decompression without actually
    expanding the entire string.

    Args:
        msg (str): The compressed message string to decompress.

    Returns:
        int: The total length of the decompressed message.

    """
    ans, i = 0, 0
    while i < len(msg):
        if msg[i] == "(":
            p = i + 1
            while msg[p] != ")":
                p += 1

            sequence, times = (int(x) for x in msg[i + 1 : p].split("x"))
            ans += sequence * times
            i = p + 1 + sequence

        else:
            ans += 1
            i += 1
    return ans


def main() -> None:
    """Main entry point.

    Read the compressed message from standard input and print its decompressed length.
    """
    line = sys.stdin.read().strip()
    print(decompress(line))


if __name__ == "__main__":
    main()
