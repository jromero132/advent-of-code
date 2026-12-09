# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2023 - Day 24, Task 2.

URL: https://adventofcode.com/2023/day/24
Author: Jose A. Romero
"""

import sys
from fractions import Fraction

Vector = tuple[int, int, int]
Hailstone = tuple[Vector, Vector]
VARIABLES = 6


def parse_hailstone(line: str) -> Hailstone:
    """Parse a hailstone's position and velocity.

    Unlike part 1, keep all three dimensions for collision checks.

    Args:
        line: A position and velocity separated by an at sign.

    Returns:
        The three-dimensional position and velocity.
    """
    position, velocity = line.split("@")
    x, y, z = map(int, position.split(","))
    vx, vy, vz = map(int, velocity.split(","))
    return (x, y, z), (vx, vy, vz)


def cross(first: Vector, second: Vector) -> Vector:
    """Calculate the cross product of two vectors.

    The cross product is zero when the vectors are parallel.

    Args:
        first: The first three-dimensional vector.
        second: The second three-dimensional vector.

    Returns:
        The cross product.
    """
    x1, y1, z1 = first
    x2, y2, z2 = second
    return y1 * z2 - z1 * y2, z1 * x2 - x1 * z2, x1 * y2 - y1 * x2


def pair_equations(first: Hailstone, second: Hailstone) -> list[list[int]]:
    """Build linear equations from a pair of hailstones.

    Subtract their cross-product collision equations to eliminate the nonlinear term
    involving the rock's position and velocity.

    Args:
        first: The first hailstone's position and velocity.
        second: The second hailstone's position and velocity.

    Returns:
        Three augmented equation rows for the rock's position and velocity.
    """
    p1, v1 = first
    p2, v2 = second
    ax, ay, az = (v2[i] - v1[i] for i in range(3))
    bx, by, bz = (p2[i] - p1[i] for i in range(3))
    c1, c2 = cross(p1, v1), cross(p2, v2)
    cx, cy, cz = (c2[i] - c1[i] for i in range(3))
    return [
        [0, az, -ay, 0, -bz, by, cx],
        [-az, 0, ax, bz, 0, -bx, cy],
        [ay, -ax, 0, -by, bx, 0, cz],
    ]


def add_equation(basis: dict[int, list[Fraction]], equation: list[int]) -> None:
    """Add an independent equation to the elimination basis.

    Eliminate existing pivots and normalize the first remaining coefficient.

    Args:
        basis: The current pivot columns and normalized equation rows.
        equation: An augmented row of integer coefficients.

    Raises:
        ValueError: If the equation contradicts the existing basis.
    """
    row = [Fraction(value) for value in equation]
    for pivot in sorted(basis):
        factor = row[pivot]
        if factor:
            row = [value - factor * known for value, known in zip(row, basis[pivot], strict=True)]

    pivot = next((i for i in range(VARIABLES) if row[i]), None)
    if pivot is None:
        if row[-1]:
            message = "Hailstone equations are inconsistent"
            raise ValueError(message)
        return

    factor = row[pivot]
    basis[pivot] = [value / factor for value in row]


def collides(rock: Hailstone, hailstone: Hailstone) -> bool:
    """Check that the rock collides with one hailstone.

    All coordinates must agree at the same nonnegative time.

    Args:
        rock: The rock's position and velocity.
        hailstone: The hailstone's position and velocity.

    Returns:
        Whether the rock hits the hailstone at or after time zero.
    """
    position, velocity = rock
    other_position, other_velocity = hailstone
    time = None
    for i in range(3):
        distance = other_position[i] - position[i]
        speed = velocity[i] - other_velocity[i]
        if speed == 0:
            if distance != 0:
                return False

        else:
            current = Fraction(distance, speed)
            if current < 0 or (time is not None and current != time):
                return False
            time = current

    return True


def find_rock(hailstones: list[Hailstone]) -> Hailstone:
    """Find the integer rock trajectory that hits every hailstone.

    Build a full-rank linear system using pairs with the first hailstone, solve it with
    exact fractions, and verify the resulting trajectory against every hailstone.

    Args:
        hailstones: The observed three-dimensional positions and velocities.

    Returns:
        The rock's initial position and velocity.

    Raises:
        ValueError: If the equations do not uniquely determine a valid integer trajectory.
    """
    basis: dict[int, list[Fraction]] = {}
    for hailstone in hailstones[1:]:
        for equation in pair_equations(hailstones[0], hailstone):
            add_equation(basis, equation)

        if len(basis) == VARIABLES:
            break

    if len(basis) < VARIABLES:
        message = "Hailstone equations do not uniquely determine the rock"
        raise ValueError(message)

    solution = [Fraction(0)] * VARIABLES
    for pivot in reversed(range(VARIABLES)):
        row = basis[pivot]
        solution[pivot] = row[-1] - sum(row[i] * solution[i] for i in range(pivot + 1, VARIABLES))

    if any(value.denominator != 1 for value in solution):
        message = "Rock position and velocity must be integers"
        raise ValueError(message)

    x, y, z, vx, vy, vz = map(int, solution)
    rock = (x, y, z), (vx, vy, vz)
    if not all(collides(rock, hailstone) for hailstone in hailstones):
        message = "Rock does not collide with every hailstone in the future"
        raise ValueError(message)

    return rock


def main() -> None:
    """Main entry point.

    Find the rock's trajectory and print the sum of its starting coordinates.
    """
    hailstones = [parse_hailstone(line) for line in sys.stdin if line.strip()]
    position, _ = find_rock(hailstones)
    print(sum(position))


if __name__ == "__main__":
    main()
