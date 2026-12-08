# Copyright (c) 2015 - Jose A. Romero (jromero132)

"""Advent of Code 2015 - Day 7, Task 2.

URL: https://adventofcode.com/2015/day/7
Author: Jose A. Romero
"""

import sys


def dfs(lines: dict[str, tuple[str]], origin: str, data: dict[str, int]) -> int:
    """Evaluate the value of a wire recursively with memoization.

    Args:
        lines: A dictionary mapping wire names to their corresponding operations.
        origin: The wire whose value is to be evaluated.
        data: A dictionary used for memoization of already computed wire values.

    Returns:
        The integer value of the wire.
    """
    if origin.isdigit():
        return int(origin)

    if origin in data:
        return data[origin]

    op = lines[origin]
    match len(op):
        case 1:  # assignment
            res = dfs(lines, op[0], data)
            data[origin] = res
            return res

        case 2:  # not operator
            res = ~dfs(lines, op[1], data)
            data[origin] = res
            return res

        case 3:
            left, right = dfs(lines, op[0], data), dfs(lines, op[2], data)
            match op[1]:
                case "AND":
                    res = left & right

                case "OR":
                    res = left | right

                case "LSHIFT":
                    res = left << right

                case "RSHIFT":
                    res = left >> right

            data[origin] = res
            return res


def main() -> None:
    """Main entry point.

    Compute the value of the target wire after modifying the specified wire.
    """
    num_of_lines_for_testing = 10

    lines = [line.strip().split(" -> ") for line in sys.stdin]
    lines = {line[1]: tuple(line[0].split()) for line in lines}

    # 'f' is just for testing. f = 1968
    target = "f" if len(lines) <= num_of_lines_for_testing else "a"

    # 'x' is just for testing.
    var_to_change = "x" if len(lines) <= num_of_lines_for_testing else "b"

    res = dfs(lines, target, {})
    lines[var_to_change] = (str(res),)
    print(dfs(lines, target, {}))


if __name__ == "__main__":
    main()
