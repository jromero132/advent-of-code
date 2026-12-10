# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2019 - Day 17, Task 1.

URL: https://adventofcode.com/2019/day/17
Author: Jose A. Romero
"""

import sys
from collections import defaultdict, deque

INPUT_OPCODE = 3
JUMP_IF_TRUE = 5


class Intcode:
    """Run a resumable Intcode computer with sparse memory and queued input."""

    def __init__(self, program: list[int], inputs: tuple[int, ...] = ()) -> None:
        """Initialize an independent computer.

        Args:
            program: The initial memory cells.
            inputs: Values queued before execution begins.
        """
        self.memory = defaultdict(int, enumerate(program))
        self.inputs = deque(inputs)
        self.pointer = 0
        self.base = 0
        self.halted = False

    def copy(self) -> Intcode:
        """Clone the complete machine state.

        Returns:
            An independently mutable computer at the same instruction.
        """
        other = Intcode([])
        other.memory = self.memory.copy()
        other.inputs = self.inputs.copy()
        other.pointer, other.base, other.halted = self.pointer, self.base, self.halted
        return other

    def address(self, offset: int) -> int:
        """Resolve a parameter's position, immediate or relative address.

        Args:
            offset: The one-based parameter position.

        Returns:
            The effective memory address.
        """
        mode = self.memory[self.pointer] // 10 ** (offset + 1) % 10
        match mode:
            case 0:
                return self.memory[self.pointer + offset]

            case 1:
                return self.pointer + offset

            case 2:
                return self.base + self.memory[self.pointer + offset]

            case _:
                message = f"Unknown parameter mode: {mode}"
                raise ValueError(message)

    def arithmetic(self, opcode: int) -> None:
        """Execute arithmetic and comparison instructions.

        Args:
            opcode: The current operation number.
        """
        left, right = self.memory[self.address(1)], self.memory[self.address(2)]
        match opcode:
            case 1:
                value = left + right

            case 2:
                value = left * right

            case 7:
                value = int(left < right)

            case 8:
                value = int(left == right)

            case _:
                message = f"Unknown arithmetic opcode: {opcode}"
                raise ValueError(message)

        self.memory[self.address(3)] = value
        self.pointer += 4

    def execute(self, opcode: int) -> int | None:
        """Execute one instruction, returning an output only when one is emitted.

        Args:
            opcode: The current operation number.

        Returns:
            An emitted value, or no output.
        """
        match opcode:
            case 1 | 2 | 7 | 8:
                self.arithmetic(opcode)

            case 3:
                self.memory[self.address(1)] = self.inputs.popleft()
                self.pointer += 2

            case 4:
                value = self.memory[self.address(1)]
                self.pointer += 2
                return value

            case 5 | 6:
                condition = self.memory[self.address(1)] != 0
                self.pointer = (
                    self.memory[self.address(2)] if condition == (opcode == JUMP_IF_TRUE) else self.pointer + 3
                )

            case 9:
                self.base += self.memory[self.address(1)]
                self.pointer += 2

            case 99:
                self.halted = True

            case _:
                message = f"Unknown Intcode opcode: {opcode}"
                raise ValueError(message)

        return None

    def run(self, inputs: tuple[int, ...] = ()) -> int | None:
        """Resume until output, an unavailable input or a halt.

        Args:
            inputs: Additional values appended to the input queue.

        Returns:
            The next output, or no value when blocked or halted.
        """
        self.inputs.extend(inputs)
        while not self.halted:
            opcode = self.memory[self.pointer] % 100
            if opcode == INPUT_OPCODE and not self.inputs:
                return None

            value = self.execute(opcode)
            if value is not None:
                return value

        return None


ASCII_LIMIT = 255
ROBOT_DIRECTIONS = {"^": -1j, ">": 1, "v": 1j, "<": -1}
ROUTINE_LIMIT = 20
ROUTINE_COUNT = 3


def camera(program: list[int]) -> str:
    """Run the camera program and decode its ASCII image.

    Args:
        program: The scaffold controller's Intcode.

    Returns:
        The camera image.
    """
    computer = Intcode(program)
    pixels = []
    while (value := computer.run()) is not None:
        pixels.append(chr(value))
    return "".join(pixels)


def scaffold_map(image: str) -> tuple[set[complex], complex, complex]:
    """Read scaffold coordinates and the robot's initial pose.

    Args:
        image: The camera's ASCII map.

    Returns:
        The scaffold, robot position and facing direction.
    """
    scaffold = set()
    position, direction = 0j, -1j
    for row, line in enumerate(image.splitlines()):
        for column, cell in enumerate(line):
            point = complex(column, row)
            if cell in "#^>v<":
                scaffold.add(point)

            if cell in ROBOT_DIRECTIONS:
                position, direction = point, ROBOT_DIRECTIONS[cell]

    return scaffold, position, direction


def trace_route(scaffold: set[complex], position: complex, direction: complex) -> list[str]:
    """Follow maximal straight scaffold runs, backtracking at ambiguous turns.

    Args:
        scaffold: All scaffold coordinates.
        position: The initial robot coordinate.
        direction: The initial facing direction.

    Returns:
        Alternating turn and distance tokens covering the scaffold.

    Raises:
        ValueError: If no turn-and-run route covers the complete scaffold.
    """
    seen = set()

    def walk(point: complex, facing: complex, visited: frozenset[complex]) -> list[str] | None:
        """Try each turn while rejecting repeated, nonprogressing route states."""
        if visited >= scaffold:
            return []

        state = point, facing, visited
        if state in seen:
            return None

        seen.add(state)
        for turn, rotation in (("L", -1j), ("R", 1j)):
            following = facing * rotation
            cursor, steps = point, 0
            covered = set(visited)
            while cursor + following in scaffold:
                cursor += following
                steps += 1
                covered.add(cursor)

            if steps and (tail := walk(cursor, following, frozenset(covered))) is not None:
                return [turn, str(steps), *tail]

        return None

    result = walk(position, direction, frozenset({position}))
    if result is None:
        message = "No complete scaffold route was found"
        raise ValueError(message)
    return result


def search_compression(
    tokens: tuple[str, ...], index: int, functions: tuple[tuple[str, ...], ...], main: tuple[str, ...]
) -> tuple[tuple[str, ...], tuple[tuple[str, ...], ...]] | None:
    """Backtrack over complete movement pairs and previously defined functions.

    Args:
        tokens: The complete movement route.
        index: The next route token.
        functions: Functions defined so far.
        main: The current sequence of function labels.

    Returns:
        A bounded main routine and function definitions, or no valid compression.
    """
    if len(",".join(main)) > ROUTINE_LIMIT:
        return None

    if index == len(tokens):
        return main, functions

    for number, function in enumerate(functions):
        if tokens[index : index + len(function)] == function:
            result = search_compression(tokens, index + len(function), functions, (*main, chr(ord("A") + number)))
            if result is not None:
                return result

    if len(functions) == ROUTINE_COUNT:
        return None

    for end in range(index + 2, len(tokens) + 1, 2):
        function = tokens[index:end]
        if len(",".join(function)) > ROUTINE_LIMIT:
            break

        result = search_compression(tokens, end, (*functions, function), (*main, chr(ord("A") + len(functions))))
        if result is not None:
            return result

    return None


def movement_script(tokens: list[str]) -> str:
    """Compress movement tokens into a main routine and three function lines.

    Args:
        tokens: The complete scaffold route.

    Returns:
        The four movement lines and a no-video response.

    Raises:
        ValueError: If the route cannot fit the controller's routine limits.
    """
    result = search_compression(tuple(tokens), 0, (), ())
    if result is None:
        message = "The scaffold route cannot be compressed into three movement functions"
        raise ValueError(message)

    main, functions = result
    definitions = list(functions)
    while len(definitions) < ROUTINE_COUNT:
        definitions.append(definitions[0] if definitions else ("L", "1"))
    return "\n".join([",".join(main), *(",".join(function) for function in definitions), "n", ""])


def collect_dust(program: list[int]) -> int:
    """Derive and send a compressed route to the awakened vacuum robot.

    Args:
        program: The scaffold controller's Intcode.

    Returns:
        The final non-ASCII dust report.

    Raises:
        ValueError: If the robot does not finish with a dust report.
    """
    scaffold, position, direction = scaffold_map(camera(program))
    script = movement_script(trace_route(scaffold, position, direction))
    computer = Intcode(program, tuple(map(ord, script)))
    computer.memory[0] = 2
    dust = None
    while (value := computer.run()) is not None:
        if value > ASCII_LIMIT:
            dust = value

    if dust is None:
        message = "The vacuum robot did not report collected dust"
        raise ValueError(message)

    return dust


def main() -> None:
    """Main entry point.

    Find scaffold intersections and sum their row-times-column alignment parameters.
    """
    program = list(map(int, sys.stdin.read().strip().split(",")))
    scaffold, _, _ = scaffold_map(camera(program))
    print(
        sum(
            int(point.real * point.imag)
            for point in scaffold
            if all(point + step in scaffold for step in (1, -1, 1j, -1j))
        )
    )


if __name__ == "__main__":
    main()
