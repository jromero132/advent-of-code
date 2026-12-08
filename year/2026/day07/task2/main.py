# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2026 - Day 7, Task 2.

URL: https://adventofcode.com/2026/day/7
Author: Jose A. Romero
"""

import sys
from collections import defaultdict
from fractions import Fraction

# A Row represents an equation with location coefficients and a two-element right-hand value list.
Row = tuple[dict[str, Fraction], list[Fraction]]


def read_equations() -> list[Row]:
    """Turn standard-input instructions into equations for both coordinates.

    Each row contains coefficients by location and a two-element list of right-hand values.
    For example, "A is between B and C" becomes 2*A - B - C = (0, 0). Fractions preserve
    exact values during later elimination.

    Returns:
        The parsed equations as coefficient dictionaries and [x, y] right-hand values.

    Raises:
        ValueError: If an instruction has an unrecognized format or invalid coordinates.
    """
    rows = []
    for line in sys.stdin:
        parts = line.split()
        if not parts:
            continue

        coefficients: dict[str, Fraction] = defaultdict(Fraction)
        match parts:
            case [name, "is", "at", coordinates]:
                # Simple assignment: A = (x, y)
                coefficients[name] += 1
                x, y = map(int, coordinates.split(","))

            case [name, "is", "between", left, "and", right]:
                # Midpoint assignment: A = (B + C) / 2 => 2 * A - B - C = (0, 0)
                coefficients[name] += 2
                coefficients[left] -= 1
                coefficients[right] -= 1
                x, y = 0, 0

            case [name, "is", offset, "from", origin]:
                # Offset assignment: A = B + (dx, dy) => A - B = (dx, dy)
                coefficients[name] += 1
                coefficients[origin] -= 1
                x, y = map(int, offset.split(","))

            case _:  # Unrecognized instruction
                msg = f"Unrecognized instruction: {line.rstrip()}"
                raise ValueError(msg)

        rows.append(({name: value for name, value in coefficients.items() if value}, [Fraction(x), Fraction(y)]))
    return rows


def eliminate_variable(pivot: Row, variable: str, rows: list[Row]) -> None:
    """Remove one location from the remaining equations using a pivot equation.

    Subtract a multiple of the pivot from each row containing the variable. Update both
    coordinate values and remove coefficients that become zero. The rows are modified in place.

    Args:
        pivot: Equation whose nonzero variable coefficient is used for elimination.
        variable: Location name to eliminate.
        rows: Remaining equations to modify; these must not include the pivot.

    Returns:
        None: Results are written to the supplied rows.

    Raises:
        KeyError: If an affected row contains the variable but the pivot does not.
        ZeroDivisionError: If an affected row uses a zero pivot coefficient.
        IndexError: If an affected row or the pivot lacks either coordinate value.
    """
    pivot_coefficients, pivot_result = pivot
    for coefficients, result in rows:
        if variable not in coefficients:
            continue

        factor = coefficients[variable] / pivot_coefficients[variable]
        for name, value in pivot_coefficients.items():
            new_value = coefficients.get(name, Fraction(0)) - factor * value
            if new_value:
                coefficients[name] = new_value

            else:
                coefficients.pop(name, None)

        # Update the right-hand side coordinates after eliminating the variable
        for i in range(2):
            result[i] -= factor * pivot_result[i]


def find_target(rows: list[Row], target: str) -> tuple[Fraction, Fraction]:
    """Solve for a target location using exact Gaussian elimination.

    Repeatedly choose a short pivot equation and eliminate a non-target location. Once only
    target coefficients remain, check the equations for consistency and extract the coordinates.
    The input list and its rows are modified in place.

    Args:
        rows: Equations containing location coefficients and [x, y] right-hand values.
        target: Name of the location whose coordinates should be found.

    Returns:
        The target's exact (x, y) coordinates as fractions.

    Raises:
        ValueError: If the instructions are inconsistent or do not uniquely determine the target.
    """
    while True:
        # Identify equations that still contain non-target variables for elimination
        candidates = [i for i, (coefficients, _) in enumerate(rows) if any(name != target for name in coefficients)]
        if not candidates:
            break

        # Select the pivot equation with the fewest variables for efficient elimination
        pivot_index = min(candidates, key=lambda i: len(rows[i][0]))
        pivot = rows.pop(pivot_index)

        # Choose a variable from the pivot equation that is not the target for elimination
        variable = next(name for name in pivot[0] if name != target)

        # Eliminate the chosen variable from all other equations using the pivot
        eliminate_variable(pivot, variable, rows)

    answer = None
    for coefficients, result in rows:
        if target not in coefficients:
            if any(result):
                msg = "The location instructions are inconsistent"
                raise ValueError(msg)
            continue

        value = (result[0] / coefficients[target], result[1] / coefficients[target])
        if answer is not None and value != answer:
            msg = "The location instructions are inconsistent"
            raise ValueError(msg)
        answer = value

    if answer is None:
        msg = f"The instructions do not uniquely determine {target}"
        raise ValueError(msg)

    return answer


def main() -> None:
    """Main entry point.

    Read location instructions from standard input and print the X's x,y coordinates.

    Returns:
        None: The coordinates are written to standard output.

    Raises:
        ValueError: If the instructions are invalid, inconsistent, or cannot determine the X.
    """
    print(",".join(map(str, find_target(read_equations(), "X"))))


if __name__ == "__main__":
    main()
