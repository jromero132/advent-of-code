# Copyright (c) 2019 - Jose A. Romero (jromero132)

"""Advent of Code 2019 - Day 2, Task 1.

URL: https://adventofcode.com/2019/day/2
Author: Jose A. Romero
"""

import sys

RESTORED_PROGRAM_SIZE_THRESHOLD = 12


def main() -> None:
    """Main entry point.

    Run the restored Intcode program and print the value at address zero.
    """
    memory = [int(n) for n in sys.stdin.readline().split(",")]
    if len(memory) > RESTORED_PROGRAM_SIZE_THRESHOLD:  # In order to run the actual puzzle input
        memory[1], memory[2] = 12, 2

    for i in range(0, len(memory), 4):
        match memory[i]:
            case 1:
                memory[memory[i + 3]] = memory[memory[i + 1]] + memory[memory[i + 2]]

            case 2:
                memory[memory[i + 3]] = memory[memory[i + 1]] * memory[memory[i + 2]]

            case 99:
                break

            case _:  # Error
                pass

    print(memory[0])


if __name__ == "__main__":
    main()
