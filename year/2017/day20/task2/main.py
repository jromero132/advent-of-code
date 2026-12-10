# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2017 - Day 20, Task 2.

URL: https://adventofcode.com/2017/day/20
Author: Jose A. Romero
"""

import itertools
import math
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


def axis_collision_times(first: tuple[int, int, int], second: tuple[int, int, int]) -> set[int] | None:
    """Solve one coordinate's equal-position equation for nonnegative integer times."""
    p1, v1, a1 = first
    p2, v2, a2 = second
    a = a1 - a2
    b = a + 2 * (v1 - v2)
    c = 2 * (p1 - p2)
    if a == 0:
        if b == 0:
            return None if c == 0 else set()
        numerator = -c
        return {numerator // b} if numerator % b == 0 and numerator // b >= 0 else set()
    discriminant = b * b - 4 * a * c
    if discriminant < 0:
        return set()
    root = math.isqrt(discriminant)
    if root * root != discriminant:
        return set()
    times = set()
    for numerator in (-b - root, -b + root):
        denominator = 2 * a
        if numerator % denominator == 0 and numerator // denominator >= 0:
            times.add(numerator // denominator)
    return times


def collision_times(first: tuple[tuple[int, ...], ...], second: tuple[tuple[int, ...], ...]) -> set[int]:
    """Return all nonnegative integer times when two particles occupy one point."""
    possible: set[int] | None = None
    for axis in range(3):
        axis_times = axis_collision_times(
            (first[0][axis], first[1][axis], first[2][axis]),
            (second[0][axis], second[1][axis], second[2][axis]),
        )
        if axis_times is not None:
            possible = axis_times if possible is None else possible & axis_times
            if not possible:
                return set()
    return possible if possible is not None else {0}


def position_at(particle: tuple[tuple[int, ...], ...], time: int) -> tuple[int, int, int]:
    """Return a particle's exact integer position at a given time."""
    position, velocity, acceleration = particle
    return tuple(
        p + v * time + a * time * (time + 1) // 2 for p, v, a in zip(position, velocity, acceleration, strict=True)
    )


def remaining_particles(text: str) -> int:
    """Schedule exact collision events and remove all particles colliding together."""
    particles = parse_particles(text)
    events: dict[int, set[int]] = {}
    for first, second in itertools.combinations(range(len(particles)), 2):
        for time in collision_times(particles[first], particles[second]):
            events.setdefault(time, set()).update((first, second))
    alive = set(range(len(particles)))
    for time in sorted(events):
        positions: dict[tuple[int, int, int], list[int]] = {}
        for particle_id in alive:
            positions.setdefault(position_at(particles[particle_id], time), []).append(particle_id)
        for colliding in positions.values():
            if len(colliding) > 1:
                alive.difference_update(colliding)
    return len(alive)


def main() -> None:
    """Main entry point.

    Print the number of particles left after all exact-time collisions are resolved.
    """
    print(remaining_particles(sys.stdin.read()))


if __name__ == "__main__":
    main()
