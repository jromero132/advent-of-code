# Copyright (c) 2016 - Jose A. Romero (jromero132)

"""Advent of Code 2016 - Day 8, Task 2.

URL: https://adventofcode.com/2016/day/8
Author: Jose A. Romero
"""

import itertools
import sys


def main() -> None:
    """Main entry point.

    Simulate the operations on the grid and display the final state of the grid.
    """
    max_num_of_operations_in_sample = 10

    operations = sys.stdin.read().strip().splitlines()
    n, m = (3, 7) if len(operations) <= max_num_of_operations_in_sample else (6, 50)
    grid = [[False] * m for _ in range(n)]
    for operation in operations:
        op_parts = operation.split()

        if op_parts[0] == "rect":  # turn on
            w, h = (int(x) for x in op_parts[1].split("x"))
            for i, j in itertools.product(range(h), range(w)):
                grid[i][j] = True

        else:
            idx = int(op_parts[2][2:])
            k = int(op_parts[-1])

            if op_parts[1] == "row":  # rotate row
                k %= m
                new_row = [0] * m
                for i in range(m):
                    new_row[k] = grid[idx][i]
                    k += 1
                    if k == m:
                        k = 0

                grid[idx] = new_row

            else:
                k %= n
                new_col = [0] * n
                for i in range(n):
                    new_col[k] = grid[i][idx]
                    k += 1
                    if k == n:
                        k = 0

                for i in range(n):
                    grid[i][idx] = new_col[i]

    print("\n".join("".join("█" if c else "░" for c in row) for row in grid))  # RURUCEOEIL


if __name__ == "__main__":
    main()
