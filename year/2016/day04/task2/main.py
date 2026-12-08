# Copyright (c) 2016 - Jose A. Romero (jromero132)

"""Advent of Code 2016 - Day 4, Task 2.

URL: https://adventofcode.com/2016/day/4
Author: Jose A. Romero
"""

import sys


def main() -> None:
    """Main entry point.

    Decrypt the room names and find the sector ID of the room named "northpole object storage".
    """
    for line in sys.stdin:
        parts = line.split("-")
        p1 = 1
        while p1 < len(parts[-1]) and parts[-1][p1].isdigit():
            p1 += 1

        sector_id = int(parts[-1][:p1])
        parts = "-".join(parts[:-1])
        decrypted_name = "".join(" " if c == "-" else chr((ord(c) - 97 + sector_id) % 26 + 97) for c in parts)

        if decrypted_name == "northpole object storage":
            print(sector_id)


if __name__ == "__main__":
    main()
