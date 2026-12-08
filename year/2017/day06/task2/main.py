# Copyright (c) 2017 - Jose A. Romero (jromero132)

"""Advent of Code 2017 - Day 6, Task 2.

URL: https://adventofcode.com/2017/day/6
Author: Jose A. Romero
"""

import sys


def get_index_of_max(memory: tuple[int]) -> int:
    """Find the index of the maximum value in a tuple of integers.

    This function iterates through the provided tuple and identifies the index of the largest
    integer. It returns the index of the first occurrence of the maximum value found.

    Args:
        memory (tuple[int]): A tuple of integers to search for the maximum value.

    Returns:
        int: The index of the maximum value in the tuple.

    """
    index_of_max = 0
    for i in range(1, len(memory)):
        if memory[i] > memory[index_of_max]:
            index_of_max = i
    return index_of_max


def redistribute_grid(memory: tuple[int]) -> tuple[int]:
    """Redistribute memory blocks across a grid based on the maximum value.

    This function takes a tuple representing memory blocks and redistributes them evenly across
    the grid, starting from the index of the maximum value. The maximum value is set to zero, and
    the blocks are distributed to the subsequent indices.

    Args:
        memory (tuple[int]): A tuple of integers representing memory blocks.

    Returns:
        tuple[int]: A new tuple representing the redistributed memory blocks.

    """
    n, idx = len(memory), get_index_of_max(memory)
    blocks, blocks_remaining = memory[idx] // n, memory[idx] % n
    result = list(memory)
    result[idx] = 0
    for i in range(1, n + 1):
        idx = idx + 1 if idx != n - 1 else 0
        result[idx] += blocks + (i <= blocks_remaining)
    return tuple(result)


def main() -> None:
    """Main entry point.

    Reads a space-separated list of integers from standard input, representing memory blocks,
    and performs the redistribution process until a repeated configuration is found. Prints the
    number of cycles in the loop.
    """
    grid = tuple(int(x) for x in sys.stdin.read().split())
    seen_states, max_seen, cur_seen = set(), 1, 0
    while True:
        if grid in seen_states:
            if cur_seen == max_seen:
                break

            cur_seen += 1
            seen_states = set()

        seen_states.add(grid)
        grid = redistribute_grid(grid)

    print(len(seen_states))


if __name__ == "__main__":
    main()
