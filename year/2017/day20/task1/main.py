# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2017 - Day 20, Task 1.

URL: https://adventofcode.com/2017/day/20
Author: Jose A. Romero
"""

import re
import sys


def parse_particles(text: str) -> list[tuple[tuple[int, ...], ...]]:
    """Parse each particle as position, velocity, and acceleration vectors."""
    particles = []
    for line in text.splitlines():
        if line.strip():
            values = tuple(map(int, re.findall(r"-?\d+", line)))
            particles.append((values[0:3], values[3:6], values[6:9]))
    return particles


def asymptotic_distance(particle: tuple[tuple[int, ...], ...]) -> tuple[int, int, int]:
    """Return exact polynomial coefficients for eventual Manhattan distance."""
    coefficients = [0, 0, 0]
    for position, velocity, acceleration in zip(*particle, strict=True):
        axis = [acceleration, acceleration + 2 * velocity, 2 * position]
        degree = next((index for index, value in enumerate(axis) if value), 2)
        sign = 1 if axis[degree] >= 0 else -1
        for index, value in enumerate(axis):
            coefficients[index] += sign * value
    return tuple(coefficients)


def main() -> None:
    """Main entry point.

    Identify and print the particle that remains closest to the origin in the long term.
    """
    particles = parse_particles(sys.stdin.read())
    print(min(range(len(particles)), key=lambda index: (asymptotic_distance(particles[index]), index)))


if __name__ == "__main__":
    main()
