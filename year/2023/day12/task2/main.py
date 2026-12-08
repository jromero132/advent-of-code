# Copyright (c) 2023 - Jose A. Romero (jromero132)

"""Advent of Code 2023 - Day 12, Task 2.

URL: https://adventofcode.com/2023/day/12
Author: Jose A. Romero
"""

import sys


def get_number_of_arrangements(s: list[str], i: int, sizes: list[int], j: int, memo: dict) -> int:
    """Count valid spring completions from the current indices using memoization.

    Args:
        s: Mutable spring symbols; trial replacements are restored before returning.
        i: The current spring index.
        sizes: Required damaged-spring group lengths.
        j: The next required group index.
        memo: Cached arrangement counts for previously visited states.

    Returns:
        The number of completions matching all remaining groups.
    """
    if i == len(s):
        return j == len(sizes)

    key = (s[i], i, j)
    if key not in memo:
        match s[i]:
            case ".":
                memo[key] = get_number_of_arrangements(s, i + 1, sizes, j, memo)

            case "#":
                if j == len(sizes) or i + sizes[j] > len(s) or "." in s[i : i + sizes[j]]:
                    memo[key] = 0

                else:
                    nxt = i + sizes[j]
                    if nxt < len(s) and s[nxt] == "#":
                        memo[key] = 0

                    else:
                        memo[key] = get_number_of_arrangements(
                            s,
                            nxt + (nxt < len(s) and s[nxt] == "?"),
                            sizes,
                            j + 1,
                            memo,
                        )

            case "?":
                s[i] = "."
                ans = get_number_of_arrangements(s, i, sizes, j, memo)
                s[i] = "#"
                ans += get_number_of_arrangements(s, i, sizes, j, memo)
                s[i] = "?"
                memo[key] = ans

    return memo[key]


def main() -> None:
    """Main entry point.

    Unfold spring records and count their valid arrangements with memoization.
    """
    ans = 0
    for line in sys.stdin:
        s, sizes = line.strip().split()
        s = list("?".join(s for _ in range(5)))
        sizes = [int(x) for x in sizes.split(",")] * 5
        ans += get_number_of_arrangements(s, 0, sizes, 0, {})

    print(ans)


if __name__ == "__main__":
    main()
