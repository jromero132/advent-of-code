# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2019 - Day 12, Task 2.

URL: https://adventofcode.com/2019/day/12
Author: Jose A. Romero
"""

import re
import sys
from itertools import combinations
from math import lcm


def parse_moons(text: str) -> list[list[int]]:
    """Parse each moon's three position coordinates.

    Args:
        text: The scan's coordinate lines.

    Returns:
        The moons' initial positions.
    """
    return [list(map(int, re.findall(r"-?\d+", line))) for line in text.splitlines() if line.strip()]


def advance(positions: list[int], velocities: list[int]) -> None:
    """Apply one dimension's simultaneous gravity and velocity updates.

    Args:
        positions: The mutable positions on one axis.
        velocities: The mutable velocities on the same axis.
    """
    for left, right in combinations(range(len(positions)), 2):
        change = (positions[right] > positions[left]) - (positions[right] < positions[left])
        velocities[left] += change
        velocities[right] -= change

    for index, velocity in enumerate(velocities):
        positions[index] += velocity


def energy(moons: list[list[int]], steps: int) -> int:
    """Simulate independent axes and calculate total potential-times-kinetic energy.

    Args:
        moons: The initial moon positions.
        steps: The number of time steps.

    Returns:
        The total energy after the simulation.
    """
    positions = [list(axis) for axis in zip(*moons, strict=True)]
    velocities = [[0] * len(moons) for _ in positions]

    for _ in range(steps):
        for axis, speed in zip(positions, velocities, strict=True):
            advance(axis, speed)

    return sum(
        sum(abs(axis[index]) for axis in positions) * sum(abs(axis[index]) for axis in velocities)
        for index in range(len(moons))
    )


def repetition(moons: list[list[int]]) -> int:
    """Find each axis's exact initial-state recurrence and combine the periods.

    Args:
        moons: The initial moon positions, with zero initial velocities.

    Returns:
        The first positive time when the complete initial state returns.
    """
    periods = []
    for initial in zip(*moons, strict=True):
        positions, velocities = list(initial), [0] * len(initial)
        steps = 0
        while True:
            advance(positions, velocities)
            steps += 1
            if tuple(positions) == initial and not any(velocities):
                periods.append(steps)
                break
    return lcm(*periods)


def main() -> None:
    """Main entry point.

    Reuse the independent axis simulation and combine the three exact recurrence periods.
    """
    print(repetition(parse_moons(sys.stdin.read())))


if __name__ == "__main__":
    main()
