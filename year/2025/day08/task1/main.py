# Copyright (c) 2025 - Jose A. Romero (jromero132)

"""Advent of Code 2025 - Day 8, Task 1.

URL: https://adventofcode.com/2025/day/8
Author: Jose A. Romero
"""

import sys
from math import prod

MAX_SAMPLE_JUNCTIONS = 20


class DisjointSetUnion:
    """Track connected components using union by size and path compression."""

    def __init__(self, n: int) -> None:
        """Create a separate component for each element.

        Args:
            n: The number of elements.
        """
        self.parent = [-1] * n

    def root(self, u: int) -> int:
        """Find a component representative and compress the traversed path.

        Args:
            u: The element whose component is queried.

        Returns:
            The representative element of the component.
        """
        if self.parent[u] < 0:
            return u

        self.parent[u] = self.root(self.parent[u])
        return self.parent[u]

    def join(self, u: int, v: int) -> None:
        """Merge the components containing the two elements.

        Args:
            u: The first element.
            v: The second element.
        """
        u = self.root(u)
        v = self.root(v)
        if u == v:
            return

        if self.parent[u] > self.parent[v]:
            u, v = v, u

        self.parent[u] += self.parent[v]
        self.parent[v] = u

    def get_set_size(self, u: int) -> int:
        """Return the number of elements in the queried component.

        Args:
            u: An element of the component.

        Returns:
            The component's size.
        """
        return abs(self.parent[self.root(u)])


def main() -> None:
    """Main entry point.

    Connect the closest junction boxes and multiply the largest circuit sizes.
    """
    points = [tuple(map(int, line.split(","))) for line in sys.stdin.read().splitlines()]
    n = len(points)

    array = []
    for i in range(n):
        array.extend(
            (sum((p1 - p2) ** 2 for p1, p2 in zip(points[i], points[j], strict=False)), i, j) for j in range(i + 1, n)
        )

    dsu = DisjointSetUnion(len(points))
    for _, p1, p2 in sorted(array)[: (1000 if len(points) > MAX_SAMPLE_JUNCTIONS else 10)]:
        dsu.join(p1, p2)

    sizes = sorted((dsu.get_set_size(i) for i in range(len(points)) if dsu.root(i) == i), reverse=True)
    print(prod(sizes[:3]))


if __name__ == "__main__":
    main()
