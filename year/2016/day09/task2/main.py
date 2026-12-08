# Copyright (c) 2016 - Jose A. Romero (jromero132)

"""Advent of Code 2016 - Day 9, Task 2.

URL: https://adventofcode.com/2016/day/9
Author: Jose A. Romero
"""

import sys


def decompress(msg: str, start: int, end: int) -> int:
    """Recursively calculates the decompressed length of a compressed message.

    The function computes the total length of a message after decompression, supporting complex
    nested compression formats. It uses a recursive approach to handle multi-level compression
    markers.

    Args:
        msg (str): The compressed message string to decompress.
        start (int): The inclusive starting index for decompression.
        end (int): The exclusive ending index for decompression.

    Returns:
        int: The total length of the decompressed message segment.

    """
    ans, i = 0, start
    while i != end:
        if msg[i] == "(":
            p = i + 1
            while msg[p] != ")":
                p += 1
            sequence, times = (int(x) for x in msg[i + 1 : p].split("x"))
            ans += decompress(msg, p + 1, p + 1 + sequence) * times
            i = p + 1 + sequence

        else:
            ans += 1
            i += 1
    return ans


def main() -> None:
    """Main entry point.

    Read the compressed message from standard input and print its fully decompressed length.
    """
    line = sys.stdin.read().strip()
    print(decompress(line, 0, len(line)))


if __name__ == "__main__":
    main()
