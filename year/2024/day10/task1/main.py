# Copyright (c) 2024 - Jose A. Romero (jromero132)

"""Advent of Code 2024 - Day 10, Task 1.

URL: https://adventofcode.com/2024/day/10
Author: Jose A. Romero
"""

import itertools
import sys

PEAK_HEIGHT = 9


def main() -> None:
    """Main entry point.

    Count distinct peak destinations reachable from every trailhead.
    """
    dirs_to_move = ((-1, 0), (0, 1), (1, 0), (0, -1))
    # '.' = -1 for sample inputs
    grid = [[-1 if x == "." else int(x) for x in line.strip()] for line in sys.stdin]
    n, m = len(grid), len(grid[0])
    dp = [[0] * m for _ in range(n)]
    queue = []
    cnt = 0
    for i, j in itertools.product(range(n), range(m)):
        if grid[i][j] == 0:
            queue.append((i, j))
            dp[i][j] = 1 << cnt
            cnt += 1

    p, ans = 0, 0
    while p < len(queue):
        r, c = queue[p]

        if grid[r][c] == PEAK_HEIGHT:
            ans += dp[r][c].bit_count()

        p += 1
        for dr, dc in dirs_to_move:
            nr, nc = r + dr, c + dc
            if 0 <= nr < n and 0 <= nc < m and grid[nr][nc] == grid[r][c] + 1:
                if dp[nr][nc] == 0:
                    queue.append((nr, nc))

                dp[nr][nc] |= dp[r][c]

    print(ans)


if __name__ == "__main__":
    main()
